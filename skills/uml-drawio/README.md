# uml-drawio — UML sequence diagrams

Version **0.1.2**. Create editable draw.io sequence diagrams with actor, boundary, control and entity lifeline heads, calls/replies, activation bars and combined fragments. This skill covers **sequence diagrams**; use `drawio-diagrams` for use cases, state views, CFGs and architecture.

## Install and try

Copy `uml-drawio/` into your agent's skills directory (Codex: `~/.codex/skills/uml-drawio/`). Rendering reuses `bpmn-drawio`, installed beside it, with an external draw.io checkout and Chrome/Chromium. Use a renderer report containing source and SVG hashes; update an older renderer before relying on the overlap checker.

> Use $uml-drawio to draw the supplied interaction as an editable sequence diagram. Map participants and messages to the source, export PNG and inspect calls, replies and alt operands.

[Agent instructions](SKILL.md) · [Example input](assets/example-borrow.seq).

![Illustrative sequence with BCE lifelines and an alt fragment](assets/previews/01-borrow-a-book.png)

The example is a small teaching fixture, not execution evidence or a production transaction protocol.

## Build, render, check

From this skill folder:

```bash
python3 scripts/sequence_builder.py assets/example-borrow.seq -o example.drawio
python3 ../bpmn-drawio/scripts/render_drawio.py example.drawio --drawio-root PATH_TO_DRAWIO --output-dir preview
python3 scripts/check_overlap.py example.drawio preview
python3 -B -m unittest discover -s tests
```

Supported input: participants, calls, replies, asynchronous messages, notes and `alt`/`opt`/`loop`. Unsupported lines fail explicitly. Six unit tests cover builder behavior and rejection of missing/stale render reports or modified SVGs.

Activation bars are inferred and need manual review in alternative operands. An overlap pass does not prove UML or business correctness. The editable `.drawio` plus a fresh PNG/SVG, source scope and unresolved assumptions form the handoff.
