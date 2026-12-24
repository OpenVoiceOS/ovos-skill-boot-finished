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
| `network` or `network_skills` | it receives `mycroft.network.connected` or `mycroft.internet.connected` |
| `internet` or `internet_skills` | it receives `mycroft.internet.connected` |
| `gui_connected` | it receives `mycroft.gui.available` |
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

## Limits

- The skill does not ask for the connection state.
  It counts a connection message only when the message arrives after the skill loads.
- The skill only listens for `mycroft.gui.available`.
  `ovos-gui` does not send it.
  Do not list `gui_connected` unless a program of your setup sends that message.
- A wrong name in the list keeps the assistant not ready. The skill then repeats the check without end.
- The skill does not declare runtime requirements.
  When `skills.use_deferred_loading` is `true`, `ovos-core` loads the skill only after the internet connects.
  That key is `false` by default.

---
[← Prev](voice-commands.md) · [Home](index.md) · [Next →](bus-messages.md)
