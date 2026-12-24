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
| `mycroft.ready.check` | When the skill loads, and after a `mycroft.ready.check` that fails |
| `mycroft.<name>.is_ready` | During a check, for each name that did not report ready, except the network, internet and `gui_connected` names |
| `ovos.PHAL.internet_check` | During a check, for a network or internet name, when the skill has no record of that connection |
| `gui.status.request` | During a check, for `gui_connected`, when the skill did not receive `mycroft.gui.available` |
| `mycroft.ready` | After a `mycroft.ready.check` that succeeds |
| `enclosure.eyes.on` | On `mycroft.ready` |
| `enclosure.eyes.blink` | On `mycroft.ready`, after the skill sends the spoken notice, with `side` set to `b` |

The sound and the spoken lines are not in this table.
The skill calls the `OVOSSkill` methods `acknowledge` and `speak_dialog` for them, and those methods send their own messages.

In the context of `mycroft.<name>.is_ready`, `source` is `skills` and `destination` is the name.
The answer has a `status` field.

The answer to `ovos.PHAL.internet_check` is `ovos.PHAL.internet_check.response`.
It has the `internet_connected` and `network_connected` fields.
`is_gui_connected` of `ovos-utils` sends `gui.status.request` for the skill.
The answer is `gui.status.request.response`, with a `connected` field.

The releases up to 0.9.4a1 do not send these two requests and do no direct check.

## One check

1. The skill takes each name in the list that did not report ready, one after the other.
   It sends the message for that name and waits up to 3 seconds for the answer.
   A network or internet name uses `ovos.PHAL.internet_check`, and `gui_connected` uses `gui.status.request`.
   The skill sends no message for a recorded connection, or for `gui_connected` after `mycroft.gui.available`.
   When no answer about the connection comes, the skill [checks the connection itself](settings.md#connection-and-gui-state).
2. When a name did not report ready, the skill waits 3 seconds and asks again.
3. The skill stops after a round that ends 60 seconds or more from the start.
4. When a check from `mycroft.ready.check` fails, the skill waits 5 seconds and sends `mycroft.ready.check` again.

There is no limit on the number of checks after a failure.

Each `mycroft.ready.check` that succeeds sends `mycroft.ready`.
The readiness question of a user does the same check, but it sends no `mycroft.ready` and no `mycroft.ready.check`.
When a program sends `mycroft.ready.check` to an assistant that is ready, the skill plays the sound and speaks again.

---
[← Prev](settings.md) · [Home](index.md)
