---
name: architecture-drawio
description: Create and review editable software architecture diagrams grounded in requirements or code, with explicit boundaries, data ownership and labeled synchronous/asynchronous interactions. Use for architecture views, not runtime proof or sequence timing.
license: Apache-2.0
---

# Software architecture views with draw.io

Read the actual source and the requested scope first. Preserve manual edits and separate source facts, assumptions, proposed behavior and observed execution. Use this diagram type only when it answers the user's question.

Read [references/modeling.md](references/modeling.md) for notation/abstraction choices and [references/examples.md](references/examples.md) only when a worked example helps. The examples are illustrative, not a customer's project evidence.

Create native editable `.drawio`, with stable IDs, connected endpoints and readable labels. Keep the source-to-element mapping. Do not fabricate a human-authored draft, a test result or runtime evidence.

## Build and verify

Use this package's own tools; no sibling skill is required. From the skill folder:

```bash
mkdir -p output
python3 scripts/inspect_drawio.py assets/examples.drawio --report output/checks.json
python3 scripts/render_drawio.py assets/examples.drawio --drawio-root PATH_TO_DRAWIO --output-dir output/preview --text-mode plain
```

Open every final page and correct overlaps, clipped text, ambiguous crossings, lost labels and wrong arrowheads. Re-render after an edit. Structural/geometry passes do not prove semantic correctness or source coverage. If rendering cannot run, deliver the source and state that visual verification remains incomplete.

Hand over editable source, previews, source/version/scope and concise modeling decisions. Use [README.md](README.md) for installation, examples and CLI details; Chrome plus an external official draw.io checkout are infrastructure requirements, not another skill dependency.
