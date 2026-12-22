# Changelog

Each skill is versioned separately. Git tags look like `<skill>-v<version>`, for example `bpmn-drawio-v1.0.0-rc.2`.

## Documentation website / cfg-drawio 0.1.1 — 2026-12-22

Rebuilt GitHub Pages as a small static documentation site: searchable catalog, six dedicated skill pages, install guide and a separate preserved BPMN handbook. Added same-origin, content-hashed images/SVG/draw.io downloads, intrinsic image dimensions, responsive navigation, accessible lightbox and clipboard controls. Site generation reads canonical references and versions; deployment now checks links and desktop/mobile interactions before publishing. Removed the old monolithic index source.

CFG 0.1.1 compacts the loop example and keeps both return edges separate from the exit. Node labels, edge directions and CC remain unchanged. Existing releases are retained rather than overwritten.

## Six independent packages — 2026-12-22

Split the former general modeling skill into usecase-drawio, state-drawio, cfg-drawio and architecture-drawio. Sequence is now sequence-drawio. Every new package owns its renderer, parser, doctor, inspector/checker, tests, examples and packaging tool; no sibling installation is required. BPMN rc.3 adds self-contained example previews and consistent packaging. Retired broad legacy identifiers with a migration guide. Added source mappings, domain-specific references, fourteen reviewed preview pages, isolated ZIP tests/rendering, and clearer sequence parser errors.

## drawio-diagrams 0.1.1 / uml-drawio 0.1.2 — 2026-12-22

Documentation and discoverability release. Both ZIPs now include self-contained READMEs and PNG previews. Added precise UI names and default prompts, a shared diagram-selection guide, and a five-image gallery on GitHub Pages. Kept installed skill identifiers stable. No changes to model generation or inspector semantics; the existing 96-test suite is retained.

## drawio-diagrams 0.1.0 — 2026-12-22

First release for use case, derived state, numbered CFG and architecture artifacts. Includes four editable examples with PNG/SVG previews, a structural inspector and 15 unit tests. CFG complexity is withheld for invalid, unreachable, multiple-exit or non-terminating-arm models. Geometry/structure checks are not semantic certification.

## uml-drawio 0.1.1 — 2026-12-22

First published sequence package, based on the existing 0.1.0 workshop draft. Adds routing to the generic skill, preservation of manual edits, stale/missing render rejection and SVG hash checks. Six unit tests, an editable example and render previews. Activation inference remains limited across alternative operands; manual review is required.

## bpmn-drawio 1.0.0-rc.2 — 2026-10-22 (pre-release)

First public release, for trial and feedback.

### Added

- Event trigger/result matrix by position (OMG BPMN 2.0.2, tables 10.84–10.93): top-level start, subprocess start, interrupting/non-interrupting event-subprocess start, catch, throw, interrupting/non-interrupting boundary, end.
- Message flows checked by catch/throw direction; boundary events need an outgoing sequence flow; normal-flow intermediate events need incoming and outgoing flows; Link events must pair by name within one process level; gateways must split or merge.
- Recognition of Call Activity and native draw.io lanes; event symbols the renderer does not draw are reported as unsupported.
- Colour variants may not hide strokes or text; markers need enough contrast to tell catch from throw.
- Layout checks on rendered geometry: label overflow, labels leaving a lane/pool, labels on a container border, connectors crossing labels, overlapping connectors.
- Reports record the tool version and digest; `smoke_package.py` verifies the package from the extracted ZIP.
- Apache-2.0 license.

### Changed

- Bundled pattern files renamed to `assets/bpmn-patterns.drawio` and `assets/bpmn-patterns-color.drawio`.

### Testing

75 fast tests; 28 pages rendered with the draw.io viewer; 41 new notation cases (the previous candidate handled 15 correctly, this one 41).

### Known limitations

Windows and macOS not verified. SVG output in `preserve` text mode contains a random viewer id, so its hash changes between renders. Choreography, Conversation, executable BPMN XML and automatic layout are not supported.

## bpmn-drawio 1.0.0-rc.1

Internal candidate, not published.
