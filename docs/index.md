# Finished Booting Skill documentation
<!-- agent-hint
covers: the reading order of the documentation and the readiness flow
source: __init__.py
generated: no
verify: python3 docs/check_examples.py
see: ../README.md
-->

The skill decides when the assistant is ready, and it tells you.

```mermaid
flowchart TD
    A[The skill loads] --> B[mycroft.ready.check]
    B --> C{Do all services report ready?}
    C -- yes --> D[mycroft.ready]
    C -- "no, after 60 seconds" --> E[Wait 5 seconds]
    E --> B
    D --> F[Sound, eyes and spoken notice]
```

For the install command, see the [README](../README.md).

| Page | What you get there |
| :--- | :--- |
| [Voice commands](voice-commands.md) | The sentences to say, the answers and the languages |
| [Settings](settings.md) | How to choose what "ready" means, and how to make the device quiet |
| [Bus messages](bus-messages.md) | The messages that another program can use |
