---
name: drawio-diagrams
description: Create, revise, export, or review editable draw.io use case diagrams, state diagrams, control-flow graphs (CFG), and software architecture diagrams from requirements or source code. Route BPMN and UML sequence diagrams to their specialized skills. Use for diagram artifacts, not building the draw.io application.
---

# Draw.io diagrams grounded in the source

## Select the model

- Use the requested diagram type. A flowchart, CFG, UML state machine, use case diagram and BPMN process answer different questions; do not substitute one simply because its shapes are easier.
- For BPMN, use the installed `bpmn-drawio` skill. For UML sequence diagrams, use `uml-drawio`. Keep their modeling and rendering rules rather than applying generic arrows to those notations.
- For use case, state, CFG and architecture work, read only the relevant section of [references/notation.md](references/notation.md).

## Ground and preserve

Read the actual requirements, relevant functions and tests, and any supplied course example. Fix the source version and scope. Distinguish facts, assumptions, proposed behavior and observed execution; a diagram must not silently promote one into another.

Prefer reusing an existing correct editable diagram. Preserve manual edits and keep the source-to-node mapping when revising. An embedded PDF image can be reused when the task only needs a figure; if recreating editable shapes, say it is a reconstruction and verify its relationships against the source. Do not fabricate a student-authored rough draft, an authoring history or test execution evidence.

## Build and export

Create a normal editable `.drawio`, with a clearly named page per requested view. Give each graph's cells stable IDs, connect edges to real endpoints and use container-relative geometry consistently. Keep labels descriptive and explanations outside overloaded nodes.

Use an orderly reading direction, adequate text spacing and deliberate routes. Straight lines are fine when clear; use orthogonal routing for crowded layouts. Do not alter control flow, split a requested model or add a business decision merely to avoid a crossing. Default to readable black labels on a light background; use restrained color to distinguish roles or layers. Colors are presentation choices unless the supplied convention assigns meaning.

Export PNG for reading and SVG when useful for resizing. A plain and colored pair is optional unless requested or required by the specialized skill. Never imply that a simplified style establishes human authorship.

## Verify what is actually delivered

Run the structural helper from this skill:

```bash
python3 scripts/inspect_drawio.py result.drawio --report checks.json
# For a standalone course-style CFG page only:
python3 scripts/inspect_drawio.py result.drawio --page "CFG" --numbered-cfg --report cfg-checks.json
```

The helper checks XML, IDs, references and selected CFG properties. It does not prove UML semantics, correctness against code, feasible paths, coverage or visual quality.

Render with an available draw.io exporter. The sibling `bpmn-drawio/scripts/render_drawio.py` also renders general native draw.io shapes when a local official checkout and Chrome/Chromium are present. Its BPMN audit is not a validator for other notations. Do not download or rebuild a vendor checkout just to use the skill unless the task needs and authorizes that setup.

Open every final exported page, inspect at a readable size and correct clipped text, crossings that resemble joins, overlaps, lost labels and wrong arrowheads. Re-render after edits. If rendering is unavailable, hand over the editable source and state that the visual check remains unperformed; do not claim a clean XML parse is a visual review.

Link the source and previews together. For CFG/testing material, include a concise table of node IDs, source statements and branch meanings; keep graph structure checks separate from test results. For report figures, use a short caption stating the model and source scope.

## Reusable example

`assets/model-examples.drawio` contains four small, explicitly illustrative pages: use case, derived dispute state, numbered CFG and service architecture. Adapt the scope and relationships to the user’s source; do not treat the example business rules as project facts. The CFG source mapping and preview are in `references/examples.md`. Tests run with `python3 -B -m unittest discover -s tests`.
