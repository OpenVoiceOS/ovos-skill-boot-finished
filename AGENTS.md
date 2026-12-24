# AGENTS.md

This OVOS skill waits for the services of the assistant, sends `mycroft.ready` and tells the user.
It answers three intents: ask if ready, enable the spoken notice, disable the spoken notice.

## Map

| Path | Content |
| :--- | :--- |
| `__init__.py` | `BootFinishedSkill`, the only source module |
| `locale/<lang>/intent/` | `.intent` sentences and `.blacklist` phrases |
| `locale/<lang>/dialog/` | spoken answers |
| `locale/<lang>/skill.json` | name, description, examples, tags |
| `settingsmeta.yml` | the `speak_ready` setting for a user interface |
| `pyproject.toml` | package, entry point `ovos-skill-boot-finished.openvoiceos` |
| `version.py` | version, written by the release workflows. Do not edit it. |
| `test/unittests/` | handlers, blacklist files, connection and GUI state, offline load |
| `test/end2end/` | plugin loading, dialog parity, golden and negative utterances, intents |
| `docs/` | user documentation. `docs/check_examples.py` compares it with the source. |

## Commands

The workflows `build-tests.yml`, `coverage.yml` and `ovoscope.yml` install the `test` extra and run `pytest`.

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]" "ovos-core[plugins]" pytest
.venv/bin/pytest test/
.venv/bin/pytest test/end2end/
```

`lint.yml` runs `ruff check` and `actionlint`. A `ruff` finding does not fail the job. An `actionlint` finding in a workflow file fails it.

```bash
ruff check .
python3 docs/check_examples.py
```

## Rules that a test or a workflow enforces

- Each `speak_dialog` name is in `HANDLER_DIALOGS` of `test_dialog_parity.py`, or is `ready`.
- A locale that has an intent has each dialog that the handler of that intent speaks.
- A locale with the enable or disable intent has both `.intent` files and both `.blacklist` files.
- A sentence of one of those two intents passes its own blacklist and is blocked by the other one.
- Each locale with `.intent` files has `test/end2end/golden_utterances_<lang>.jsonl`.
- At least 90% of the routing checks go right (`ovoscope_min_routing_rate` in `pyproject.toml`).
  A golden row must reach its intent, and a negative row must reach no intent of this skill.
  A row that routes wrong skips its test and lowers the rate, so read the skipped tests.
  A negative row that routes right does not count in the rate.
- The `en-US` dialog files share no line (`test_intents_en_us.py`).
- The default wait list leaves out blacklisted skills (`test_plugin.py`).
- `skill-check.yml` fails when `locale/en-US` is missing.

## Branches

Open a pull request to `dev`. A merge to `dev` publishes an alpha (`release_workflow.yml`).
A merge that changes only Markdown files and images of the documentation publishes no alpha.
