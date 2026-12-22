---
name: sequence-drawio
description: Create and review editable UML sequence diagrams with BCE lifeline heads, calls/replies, activation bars and combined fragments from supplied requirements or code. Includes its own renderer and overlap checker.
license: Apache-2.0
---

# UML sequence / BCE with draw.io

Read the actual source and the requested scope first. Preserve manual edits and separate source facts, assumptions, proposed behavior and observed execution. Use this diagram type only when it answers the user's question.

Read [references/modeling.md](references/modeling.md) for notation/abstraction choices and [references/examples.md](references/examples.md) only when a worked example helps. The examples are illustrative, not a customer's project evidence.

Create native editable `.drawio`, with stable IDs, connected endpoints and readable labels. Keep the source-to-element mapping. Do not fabricate a human-authored draft, a test result or runtime evidence.

## Build and verify

Use this package's own tools; no sibling skill is required. From the skill folder:

```bash
mkdir -p output
python3 scripts/sequence_builder.py assets/example-borrow.seq assets/order-alternatives.seq assets/asynchronous-delivery.seq -o output/example.drawio
python3 scripts/render_drawio.py output/example.drawio --drawio-root PATH_TO_DRAWIO --output-dir output/preview --text-mode preserve
python3 scripts/check_overlap.py output/example.drawio output/preview
```

Re-run the overlap command after rendering. It needs fresh source/SVG reports and Chrome.

Open every final page and correct overlaps, clipped text, ambiguous crossings, lost labels and wrong arrowheads. Re-render after an edit. Structural/geometry passes do not prove semantic correctness or source coverage. If rendering cannot run, deliver the source and state that visual verification remains incomplete.

Hand over editable source, previews, source/version/scope and concise modeling decisions. Use [README.md](README.md) for installation, examples and CLI details; Chrome plus an external official draw.io checkout are infrastructure requirements, not another skill dependency.
