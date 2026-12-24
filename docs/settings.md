# Settings
<!-- agent-hint
covers: the settings keys, the values of ready_settings and the readiness rules
source: __init__.py, settingsmeta.yml
generated: no
verify: python3 docs/check_examples.py
see: bus-messages.md, voice-commands.md
-->

This page tells you how to choose what "ready" means, and how to make the device quiet.

The settings file of the skill is usually `~/.config/mycroft/skills/ovos-skill-boot-finished.openvoiceos/settings.json`.
It is not `mycroft.conf`.

## A device without a speaker

```json
{
  "ready_settings": ["skills"],
  "speak_ready": false,
  "ready_sound": false
}
```

This device is ready when `ovos-core` reports ready. It does not speak and does not play a sound.

## Keys

| Key | Default | Effect |
| :--- | :--- | :--- |
| `speak_ready` | `true` | The skill says `ready.dialog` when it receives `mycroft.ready`. |
| `ready_sound` | `true` | The skill plays the acknowledge sound when it receives `mycroft.ready`. |
| `ready_settings` | not set | The list of things to wait for. |

The `sounds.acknowledge` key of `mycroft.conf` selects the sound file.

`settingsmeta.yml` describes only `speak_ready` for a settings user interface.

## The default list

When `ready_settings` is not set, the skill waits for these:

1. `skills`, the status of `ovos-core`.
2. Each installed skill. This includes skill packages and skill folders in the skill directories.

The source on the `dev` branch leaves out the skills in `skills.blacklisted_skills` of `mycroft.conf`.
The releases from 0.4.7 to 0.9.4a1 do not leave them out: they also wait for blacklisted skills.
A blacklisted skill does not load, so with one of those releases, set `ready_settings`.

A skill in the list that does not answer keeps the assistant not ready.
For example, a skill that fails to load does not report ready.

## Values of ready_settings

| Value | The skill waits until |
| :--- | :--- |
| `network` or `network_skills` | it records a network connection |
| `internet` or `internet_skills` | it records an internet connection |
| `gui_connected` | it receives `mycroft.gui.available`, or a GUI answers that a client is connected |
| any other name | the program with that name answers `mycroft.<name>.is_ready` with a true `status` |

The names that OpenVoiceOS programs use are:

| Name | Program |
| :--- | :--- |
| `skills` | `ovos-core`, the skill manager |
| `intents` | `ovos-core`, the intent service |
| `voice` | `ovos-dinkum-listener` |
| `audio` | `ovos-audio` |
| `gui_service` | `ovos-gui` |
| `PHAL` | `ovos-PHAL` |
| a skill ID, for example `ovos-skill-volume.openvoiceos` | that skill |

The name `gui` does not work. `ovos-gui` reports its status as `gui_service`.
The name `speech` does not work. The listener reports its status as `voice`.

When `ready_settings` is an empty list, the assistant is ready at once.

## Connection and GUI state

The source on the `dev` branch asks for these states, because the skill can load after the messages that announce them.

The skill records a connection from `mycroft.network.connected` or `mycroft.internet.connected`.
`mycroft.internet.connected` records the network and the internet.
When a check needs a connection that has no record, the skill sends `ovos.PHAL.internet_check`.
It waits up to 3 seconds for the answer.
The plugin `ovos-PHAL-plugin-connectivity-events` gives this answer.

When no answer comes, the skill does a direct check with `is_connected_http` of `ovos-utils`.
That check sends a request to the `web_url` address of the `network_tests` key of `mycroft.conf`.
If that request gets no HTTP response, it tries the `web_url_secondary` address.
A success records the network and the internet. A failure records nothing.
The check sets no time limit on a request.

The skill keeps a recorded connection while it runs. It does not read the messages that report a lost connection.

For `gui_connected`, when `mycroft.gui.available` did not arrive, the skill sends `gui.status.request`.
It waits up to 3 seconds for the answer.
`ovos-gui` answers that a client is connected when one of its adapters has a client.

The releases up to 0.9.4a1 do not ask for these states.
They count only the messages that arrive after the skill loads.

## Limits

- Without an answer from the plugin, a network that has no internet access does not pass the direct check.
  For `network`, the skill then needs `mycroft.network.connected`.
- With no GUI client and no `mycroft.gui.available` message, `gui_connected` keeps the assistant not ready.
- A wrong name in the list keeps the assistant not ready. The skill then repeats the check without end.
- The skill declares that it needs no network and no internet to load.
  With `skills.use_deferred_loading` set to `true`, `ovos-core` loads it at startup.
  A skill that needs a connection to load does not report ready without that connection.
  That key is `false` by default.
- The releases up to 0.9.4a1 do not declare this. With deferred loading, they load only after the internet connects.

---
[← Prev](voice-commands.md) · [Home](index.md) · [Next →](bus-messages.md)
