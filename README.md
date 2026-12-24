# Finished Booting Skill
<!-- agent-hint
covers: what the skill does, how to install it, what to say to it, its settings
source: __init__.py, pyproject.toml, settingsmeta.yml, locale/
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) skill tells you when the assistant is ready after it starts.
It waits for the services of the assistant to report ready, and then it sends the `mycroft.ready` message.
On that message it plays a sound, blinks the enclosure eyes and says that it is ready.

## Install

```bash
uv pip install --prerelease=allow ovos-skill-boot-finished
```

The `--prerelease=allow` flag is necessary because the newest stable release, 0.5.0, has fewer languages than this documentation describes.

Install the package into the environment that runs OpenVoiceOS, then restart OpenVoiceOS.
The prerelease requires `ovos-workshop>=9.8.0a1`, so that environment must run the prerelease packages of OpenVoiceOS.
The `skills-audio` extra of `ovos-core` includes this skill.

## What to say

| You say | Result | It answers |
| :--- | :--- | :--- |
| "Is the system ready?" | The skill checks the services | "My system is ready to go." or "My system is not fully ready yet." |
| "Have you finished booting?" | The skill checks the services | "Everything is up and operational." or "Some services are still starting up." |
| "Enable ready notifications" | The skill speaks when the assistant is ready | "Okay. I will tell you when I am ready after restarts." |
| "Disable ready notifications" | The skill does not speak when the assistant is ready | "Okay. I will stop notifying you when I am ready." |

The answer to a question about readiness is one of several dialog lines.
When the assistant is not ready, the answer comes after about 60 seconds or more.

The two notification commands change only the spoken notice.
They do not change the sound, also when you say "disable ready sounds". Set `ready_sound` for the sound.

The same question in other languages: "estás pronto?" (pt-PT), "Est-ce que le système est prêt" (fr-FR), "Ist das System bereit" (de-DE).
[Voice commands](docs/voice-commands.md) lists all languages.

## Settings

| Key | Default | Effect |
| :--- | :--- | :--- |
| `speak_ready` | `true` | The skill says that it is ready. |
| `ready_sound` | `true` | The skill plays a sound when it is ready. |
| `ready_settings` | not set | The list of services and skills to wait for. |

When `ready_settings` is not set, the skill waits for `ovos-core` and for each installed skill that is not blacklisted.
The releases from 0.4.7 to 0.9.4a1 also wait for blacklisted skills.
A skill that does not answer keeps the assistant not ready.
[Settings](docs/settings.md) gives the values of the list.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Documentation index](docs/index.md) | The reading order of the pages |
| [Voice commands](docs/voice-commands.md) | Intents, answers and languages |
| [Settings](docs/settings.md) | Each setting and each `ready_settings` value |
| [Bus messages](docs/bus-messages.md) | The messages that the skill reads and sends |
| [Technical manual: production operations](https://openvoiceos.github.io/beta-technical-manual/production-operations/) | Readiness checks and headless devices |

## Credits

The skill comes from [NeonGeckoCom/skill-core_ready](https://github.com/NeonGeckoCom/skill-core_ready).

## License

Apache License 2.0, see [LICENSE.md](LICENSE.md).
`__init__.py` keeps the BSD-3-Clause notice of Neongecko.com Inc.
