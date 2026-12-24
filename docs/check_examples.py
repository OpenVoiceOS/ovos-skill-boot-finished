#!/usr/bin/env python3
"""Compare the tables and sentences of the README and docs/ with the source.

Reads the source files as text or as an AST. Exits 1 on a difference.
"""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCALE = ROOT / "locale"
LEADERS = ["pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT", "de-DE", "nl-NL", "da-DK",
           "kab", "hi-IN", "bn-IN", "mwr"]
INTENTS = ["are_you_ready", "enable_ready_notification", "disable_ready_notification"]
ENCLOSURE = {"eyes_on": "enclosure.eyes.on", "eyes_blink": "enclosure.eyes.blink"}

errors = []
counts = {}


def check(label, ok, detail=""):
    counts[label] = counts.get(label, 0) + 1
    if not ok:
        errors.append(f"{label}: {detail}")


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def rows(page, header):
    """Cells of each row of the table whose first header cell is ``header``."""
    out, inside = [], False
    for line in read(page).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|"):
            inside = False
        elif cells[0] == header:
            inside = True
        elif inside and not cells[0].startswith(":"):
            out.append(cells)
    return out


def ticked(text):
    return re.findall(r"`([^`]+)`", text)


def lines_of(path):
    return [l.strip() for l in path.read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")]


def expand(template):
    group = re.search(r"\(([^()\[\]]*)\)|\[([^()\[\]]*)\]", template)
    if not group:
        return [template]
    options = group.group(1).split("|") if group.group(1) is not None else [group.group(2), ""]
    return [s for o in options
            for s in expand(template[:group.start()] + o + template[group.end():])]


def normal(text):
    return " ".join(re.sub(r"[?¿!.,]", " ", text.lower()).split())


def intent_of(lang, sentence):
    return [name for name in INTENTS
            if any(normal(sentence) == normal(s)
                   for line in lines_of(LOCALE / lang / "intent" / f"{name}.intent")
                   for s in expand(line))]


tree = ast.parse(read("__init__.py"))
defaults, listened, sent, special, handlers, numbers = {}, set(), set(), {}, {}, {}
for node in ast.walk(tree):
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
        owner = ast.unparse(node.func.value)
        attr = node.func.attr
        if owner == "self.settings" and attr == "get":
            defaults[node.args[0].value] = str(node.args[1].value).lower()
        if attr == "add_event":
            listened.add(node.args[0].value)
        if owner == "self.enclosure" and attr in ENCLOSURE:
            sent.add(ENCLOSURE[attr])
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        if node.func.id == "is_gui_connected":  # ovos-utils sends the query
            sent.add("gui.status.request")
        if node.func.id == "Message":
            arg = node.args[0]
            sent.add(arg.value if isinstance(arg, ast.Constant)
                     else "".join(v.value if isinstance(v, ast.Constant) else "<name>"
                                  for v in arg.values))
    if isinstance(node, ast.Compare) and isinstance(node.ops[0], ast.GtE):
        numbers["limit"] = node.comparators[0].value
    if isinstance(node, ast.Compare) and isinstance(node.ops[0], ast.In) \
            and ast.unparse(node.left) == "ser":
        for name in ast.literal_eval(node.comparators[0]):
            special[name] = True
    if isinstance(node, ast.FunctionDef):
        for call in ast.walk(node):
            if isinstance(call, ast.Call) and ast.unparse(call.func) == "sleep":
                numbers[node.name] = call.args[0].value
        for deco in node.decorator_list:
            if isinstance(deco, ast.Call) and ast.unparse(deco.func) == "intent_handler":
                dialogs = {c.args[0].value for c in ast.walk(node)
                           if isinstance(c, ast.Call)
                           and ast.unparse(c.func) == "self.speak_dialog"}
                handlers[deco.args[0].value] = dialogs
defaults["ready_settings"] = "not set"

# settings
for page in ("README.md", "docs/settings.md"):
    table = {ticked(r[0])[0]: r[1].strip("`") for r in rows(page, "Key")}
    check("settings", table == defaults, f"{page} has {table}, source has {defaults}")
for block in re.findall(r"```json\n(.*?)```", read("docs/settings.md"), re.S):
    keys = set(json.loads(block))
    check("json", keys <= set(defaults), f"unknown keys {keys - set(defaults)}")

# ready_settings special values
documented = {n for r in rows("docs/settings.md", "Value") for n in ticked(r[0])
              if "<" not in n}
check("values", documented == set(special), f"page {documented}, source {set(special)}")

# bus messages
for header_index, expected in enumerate((listened, sent)):
    tables = []
    current = None
    for line in read("docs/bus-messages.md").splitlines():
        if line.startswith("| Message |"):
            current = set()
            tables.append(current)
        elif line.startswith("| `") and current is not None:
            current.add(ticked(line.split("|")[1])[0])
    found = tables[header_index]
    check("messages", found == expected, f"page {sorted(found)}, source {sorted(expected)}")

# timing
bus = read("docs/bus-messages.md")
poll, retry = numbers["is_device_ready"], numbers["handle_check_device_readiness"]
for phrase in (f"waits {poll} seconds and asks again", f"ends {numbers['limit']} seconds or more",
               f"waits {retry} seconds and sends"):
    check("timing", phrase in bus, f"missing '{phrase}'")

# intents
table = {ticked(r[0])[0]: r for r in rows("docs/voice-commands.md", "Intent file")}
check("intents", set(table) == set(handlers), f"page {set(table)}, source {set(handlers)}")
for name, row in table.items():
    named = {n.removesuffix(".dialog") for n in ticked(row[2])}
    check("intents", named == handlers.get(name), f"{name}: page {named}")

# English dialog lines
dialogs = {p.stem: lines_of(p) for p in (LOCALE / "en-US" / "dialog").glob("*.dialog")}
table = {ticked(r[0])[0].removesuffix(".dialog"): re.findall(r'"([^"]+)"', r[1])
         for r in rows("docs/voice-commands.md", "Dialog")}
check("dialogs", table == dialogs, f"page {table}, locale {dialogs}")

# README examples
for row in rows("README.md", "You say"):
    said = row[0].strip('"')
    matched = intent_of("en-US", said)
    check("examples", len(matched) == 1, f"'{said}' matches {matched}")
    allowed = {l for d in handlers.get(f"{matched[0]}.intent", set()) for l in dialogs[d]} \
        if matched else set()
    for answer in re.findall(r'"([^"]+)"', row[2]):
        check("answers", answer in allowed, f"'{answer}' does not answer '{said}'")
readme = read("README.md")
for sentence, lang in re.findall(r'"([^"]+)" \(([a-z]{2}-[A-Z]{2})\)', readme):
    check("examples", intent_of(lang, sentence) == ["are_you_ready"], f"{lang} '{sentence}'")

# languages
shipped = {p.name for p in LOCALE.iterdir() if p.is_dir()}
table = rows("docs/voice-commands.md", "Language")
order = LEADERS + sorted((shipped - set(LEADERS)), key=str.lower)
check("languages", [r[0] for r in table] == order, f"rows {[r[0] for r in table]}, want {order}")
for row in table:
    lang = row[0]
    if lang not in shipped:
        check("languages", row[1:] == ["not supported"] * 3, f"{lang} is not in locale/")
        continue
    for name, sentence in zip(INTENTS, row[1:]):
        check("sentences", intent_of(lang, sentence) == [name], f"{lang} {name}: '{sentence}'")

# English blacklist words
page = read("docs/voice-commands.md")
for intent, label in (("enable", "enable"), ("disable", "disable")):
    words = lines_of(LOCALE / "en-US" / "intent" / f"{intent}_ready_notification.blacklist")
    sentence = re.search(rf"In English, (.*) block the {label} intent\.", page).group(1)
    quoted = re.findall(r'"([^"]+)"', sentence)
    check("blacklists", quoted == words, f"{intent}: page {quoted}, locale {words}")

# package and skill id
project = tomllib.loads(read("pyproject.toml"))["project"]
skill_id = next(iter(project["entry-points"]["ovos.plugin.skill"]))
check("package", f"--prerelease=allow {project['name']}\n" in readme, "install line")
for name in ("docs/settings.md", "AGENTS.md"):
    check("package", skill_id in read(name), f"{name} lacks {skill_id}")

print("compared:", ", ".join(f"{k} {v}" for k, v in counts.items()))
for error in errors:
    print("DIFF", error)
print(f"differences: {len(errors)}")
sys.exit(1 if errors else 0)
