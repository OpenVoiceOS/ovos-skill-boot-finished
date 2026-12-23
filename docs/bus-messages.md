# Bus messages
<!-- agent-hint
covers: the messages that the skill reads and sends, and the timing of a readiness check
source: __init__.py
generated: no
verify: python3 docs/check_examples.py
see: settings.md
-->

This page is for a program that must know when the assistant is ready.

Such a program waits for `mycroft.ready`. This skill sends that message after its readiness check, so install the skill on that device.

## Messages that the skill reads

| Message | What the skill does |
| :--- | :--- |
| `mycroft.ready.check` | It does a readiness check. |
| `mycroft.ready` | It plays the sound, shows the eyes and speaks, as the settings permit. |
| `mycroft.network.connected` | It records that the network is connected. |
| `mycroft.internet.connected` | It records that the network and the internet are connected. |
| `mycroft.gui.available` | It records that a GUI is connected. |

## Messages that the skill sends

| Message | When |
| :--- | :--- |
| `mycroft.ready.check` | When the skill loads, and after a check that fails |
| `mycroft.<name>.is_ready` | During a check, one for each name that waits |
| `mycroft.ready` | After a check that succeeds |
| `enclosure.eyes.on` | On `mycroft.ready` |
| `enclosure.eyes.blink` | On `mycroft.ready`, after the spoken notice, with `side` set to `b` |

In the context of `mycroft.<name>.is_ready`, `source` is `skills` and `destination` is the name.
The answer has a `status` field.

## One check

1. The skill asks each name in the list. It waits up to 3 seconds for each answer.
2. When a name did not report ready, the skill waits 3 seconds and asks again.
3. The skill stops after a round that ends 60 seconds or more from the start.
4. When the check fails, the skill waits 5 seconds and sends `mycroft.ready.check` again.

There is no limit on the number of checks after a failure.

Each check that succeeds sends `mycroft.ready`.
When a program sends `mycroft.ready.check` to an assistant that is ready, the skill plays the sound and speaks again.

---
[← Prev](settings.md) · [Home](index.md)
