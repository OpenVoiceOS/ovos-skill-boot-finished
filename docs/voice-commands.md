# Voice commands
<!-- agent-hint
covers: the three intents, their answers and the sentences for each language
source: __init__.py, locale/
generated: no
verify: python3 docs/check_examples.py
see: settings.md, bus-messages.md
-->

This page gives the sentences that the skill answers, and what it does for each one.

## Intents

| Intent file | What the skill does | It answers |
| :--- | :--- | :--- |
| `are_you_ready.intent` | It checks the services and reports the result. | A line of `confirm_ready.dialog` or of `deny_ready.dialog` |
| `enable_ready_notification.intent` | It sets `speak_ready` to `true`. | `confirm_speak_ready.dialog` |
| `disable_ready_notification.intent` | It sets `speak_ready` to `false`. | `confirm_no_speak_ready.dialog` |

The English answers are:

| Dialog | Lines |
| :--- | :--- |
| `ready.dialog` | "I am ready!" |
| `confirm_ready.dialog` | "All services are up and running." / "Everything is up and operational." / "My system has finished booting and is ready." / "My system is fully ready." / "My system is ready to go." |
| `deny_ready.dialog` | "My system is not fully ready yet." / "My system is still booting, please wait." / "Not everything is ready yet." / "Some services are still starting up." / "The system isn't fully operational yet, please give me some more time." |
| `confirm_speak_ready.dialog` | "Okay. I will tell you when I am ready after restarts." |
| `confirm_no_speak_ready.dialog` | "Okay. I will stop notifying you when I am ready." |

The skill says `ready.dialog` when it receives `mycroft.ready` and `speak_ready` is `true`.

## The readiness question takes time

The skill does the check before it answers.
When all services report ready, it answers at once.
When a service does not report ready, the skill tries again for about 60 seconds.
A long list of services that do not answer makes this time longer.

## Commands that look alike

The sentences to enable and to disable the notice use almost the same words.
Each of the two intents has a `.blacklist` file in each language.
A phrase from that file in your sentence blocks the intent.
In English, "disable", "turn off", "deactivate", "switch off" and "stop" block the enable intent.
In English, "enable", "turn on", "activate" and "switch on" block the disable intent.

In English, "sound" and "notification" select the same intent. Both words change only `speak_ready`.

## Languages

Each sentence below comes from the `.intent` files of that language.
The files accept other wordings, and each file is in `locale/<language>/intent/`.

| Language | Ask if it is ready | Enable the notice | Disable the notice |
| :--- | :--- | :--- | :--- |
| pt-PT | estás pronto? | ativar sons de inicio | desativar som de inicio |
| pt-BR | O seu sistema está pronto | ligar a notificação de inicialização | desativar o som de início |
| es-CO | Está el sistema listo | activar sonido de inicio | desactivar sonido de inicio |
| fr-FR | Est-ce que le système est prêt | active la notification de démarrage | désactive la notification de démarrage |
| it-IT | Il sistema è pronto | attiva le notifiche all'avvio | disattiva le notifiche all'avvio |
| de-DE | Ist das System bereit | schalte ein Boot-Benachrichtigung | schalte aus Boot-Benachrichtigung |
| nl-NL | Is het systeem klaar | opstart melding activeren | opstart melding deactiveren |
| da-DK | Er systemet klar | aktiver klar lyd | deaktiver klar lyd |
| kab | ma yewjed unagraw | rmed ilɣa n uwjeb | sens ilɣa n uwjeb |
| hi-IN | not supported | not supported | not supported |
| bn-IN | not supported | not supported | not supported |
| mwr | not supported | not supported | not supported |
| ca-ES | S'han engegat tots els serveis | activa la notificació d'inici | desactiva la notificació d'inici |
| en-US | Is the system ready | enable ready notifications | disable ready notifications |
| es-ES | Estás listo | activar notificación de inicio | apagar notificación de inicio |
| eu-ES | sistema prest dago | gaitu prest dagoela adierazteko soinua | desgaitu prest dagoela adierazteko soinua |
| fa-IR | سیستم آماده است | صدای آماده را فعال کنید | صدای آماده را غیرفعال کنید |
| gl-ES | Está o sistema listo | activar son de inicio | desactivar son de inicio |
| pl-PL | Czy system jest gotowy | włącz dźwięk rozpoczątkowy | wyłącz dźwięk startowy |
| ru-RU | Готова ли система | включить звук запуска | отключить звук запуска |
| sv-SE | Är systemet redo | aktivera redo ljud | inaktivera redo ljud |

To correct a sentence, use OVOS Localize.

---
[Home](index.md) · [Next →](settings.md)
