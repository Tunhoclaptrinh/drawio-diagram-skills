---
name: uml-drawio
description: Draw UML sequence diagrams as editable draw.io files with actor, boundary, control and entity lifeline heads, activation bars and combined fragments, then check the render for overlaps. Use for sequence diagrams of a system or use case; not for BPMN (use bpmn-drawio).
license: Apache-2.0
---

# UML sequence diagrams with draw.io

## Scope

This skill produces UML sequence diagrams. Use `drawio-diagrams` for use cases, state diagrams, CFGs and architecture; use `bpmn-drawio` for BPMN. In particular, a CFG used for white-box testing is not a sequence diagram or a generic flowchart.

Prefer revising an existing correct editable drawing over recreating it from an old generator. Preserve manual edits, source scope and version. Do not fabricate a rough draft or authoring history to present AI-assisted work as independently created.

## Model first

- Take participants and messages from the code or the stated requirements; do not invent steps.
- Start with the human or external actor who triggers the scenario.
- Replies travel back the way the call went (through the gateway or BFF if the call did).
- Head kinds: `actor`, `external`, `boundary` (UI), `gateway`, `control` (logic), `entity`, `database`, `queue`.
  Actors and lifelines are UML; boundary, control and entity are Jacobson's analysis stereotypes, as in
  Visual Paradigm or StarUML. The queue shape is neither; say so if asked.

## Source format

See `assets/example-borrow.seq`. Supported: `participant A as Label <<kind>>`, `->>` call, `-->>` reply,
`-)` asynchronous, `Note over A,B: text`, `alt`/`else`, `opt`, `loop`, `end`, and `%% title: ...`.
Anything else is rejected.

## Build, render, check

```bash
python3 scripts/sequence_builder.py one.seq two.seq -o out.drawio
python3 ../bpmn-drawio/scripts/render_drawio.py out.drawio --drawio-root PATH_TO_DRAWIO --output-dir preview
python3 scripts/check_overlap.py out.drawio preview
```

`check_overlap.py` needs `google-chrome`; its messages cover geometry only and can miss a line that grazes
a shape. Open every PNG at a readable scale before handing over. Verify that a diagram's participants, calls and replies match the supplied requirements or code, then inspect arrowheads, labels, combined fragments and activation bars. Geometry checks do not establish UML or business correctness. Re-render after changes; an older preview cannot validate edited XML. Hand over the `.drawio` and the images, with source/version and any unverified assumptions stated.

Known limit: activation bars are inferred. In a later `alt` operand a reply may have no bar; check by eye.
