# drawio-diagrams

Use case, state, control-flow graph (CFG) and software architecture diagrams as editable native draw.io files. Version **0.1.1**. For sequence diagrams, use `uml-drawio`; for BPMN, use `bpmn-drawio`.

## Start

Copy this whole folder into your agent's skills directory, for example `~/.codex/skills/drawio-diagrams/` for Codex. Read [SKILL.md](SKILL.md) for the agent workflow and [notation notes](references/notation.md) for the selected view.

Example request:

> Use $drawio-diagrams to draw a numbered CFG from this function. Keep a source-to-node mapping, label binary branches T/F, export PNG and state which checks ran.

## Editable examples and previews

[Open the four-page draw.io](assets/model-examples.drawio) · [Scope and CFG mapping](references/examples.md).

| View | Preview |
|---|---|
| Use case: actor goals within a system boundary | ![Use case](assets/previews/01-use-case.png) |
| State projection derived from dispute history | ![Derived state](assets/previews/02-derived-dispute-state.png) |
| Numbered CFG: five nodes, five edges, CC = 2 under this model | ![CFG](assets/previews/03-cfg.png) |
| Architecture: UI, gateway, service and owned database | ![Architecture](assets/previews/04-architecture.png) |

These are illustrative teaching models, not a customer's requirements or runtime evidence. The PNGs are included in the ZIP so this README also works offline.

## Run checks

From this skill folder:

```bash
python3 scripts/inspect_drawio.py assets/model-examples.drawio
python3 scripts/inspect_drawio.py assets/model-examples.drawio --page CFG --numbered-cfg
python3 -B -m unittest discover -s tests
```

The 15 unit tests cover parsing, references and selected CFG invariants. They do not validate UML meaning, feasible paths or the correctness of a diagram against application code. Rendering uses an external draw.io exporter, such as the sibling BPMN skill's renderer, and Chrome/Chromium. Keep the editable source, render each page and review it visually.
