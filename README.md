# drawio-diagram-skills

[![Skills CI](https://github.com/Tunhoclaptrinh/drawio-diagram-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/Tunhoclaptrinh/drawio-diagram-skills/actions/workflows/ci.yml) · [Live gallery](https://tunhoclaptrinh.github.io/drawio-diagram-skills/) · [Releases](https://github.com/Tunhoclaptrinh/drawio-diagram-skills/releases) · **English** / [Tiếng Việt](README.vi.md)

Six independent skill packages for editable native draw.io diagrams. Install one folder: its agent instructions, examples, PNG/SVG previews, renderer, checks, tests and packaging tool are all included. **No sibling skill is required.**

## Pick a package

| Skill | Scope | Version |
|---|---|---|
| [bpmn-drawio](skills/bpmn-drawio/README.md) | BPMN process/collaboration | [`1.0.0-rc.3`](https://github.com/Tunhoclaptrinh/drawio-diagram-skills/releases/tag/bpmn-drawio-v1.0.0-rc.3) |
| [usecase-drawio](skills/usecase-drawio/README.md) | UML use case | [`0.1.0`](https://github.com/Tunhoclaptrinh/drawio-diagram-skills/releases/tag/usecase-drawio-v0.1.0) |
| [state-drawio](skills/state-drawio/README.md) | State machine / derived-state view | [`0.1.0`](https://github.com/Tunhoclaptrinh/drawio-diagram-skills/releases/tag/state-drawio-v0.1.0) |
| [cfg-drawio](skills/cfg-drawio/README.md) | Source-code control-flow graph | [`0.1.1`](https://github.com/Tunhoclaptrinh/drawio-diagram-skills/releases/tag/cfg-drawio-v0.1.1) |
| [architecture-drawio](skills/architecture-drawio/README.md) | Software architecture | [`0.1.0`](https://github.com/Tunhoclaptrinh/drawio-diagram-skills/releases/tag/architecture-drawio-v0.1.0) |
| [sequence-drawio](skills/sequence-drawio/README.md) | UML sequence / BCE | [`0.1.0`](https://github.com/Tunhoclaptrinh/drawio-diagram-skills/releases/tag/sequence-drawio-v0.1.0) |

This repository is the development workshop and release catalog. It is not a runtime dependency. Each package has a detailed Vietnamese README, notation/modeling notes, worked examples with assumptions, CLI commands and explicit limitations. The agent instructions and tools are in English.

## Install only what you need

1. Download the chosen skill's ZIP and SHA256 file from Releases; verify the hash and extract it.
2. Copy the folder named after the skill into `~/.codex/skills/` for Codex or `~/.claude/skills/` for Claude Code.
3. Follow the README inside that folder. You do not need the other five skills or this workshop.

Examples: `$usecase-drawio` for actor goals, `$cfg-drawio` for source-code control flow, `$sequence-drawio` for an interaction. [Migration from the former broad identifiers](docs/migration.md).

## Worked examples

- **BPMN:** monochrome and color versions of one reservation process, plus advanced patterns and a coverage matrix.
- **Use case:** actor goals; mandatory include and conditional extend with correct dependency directions.
- **State:** order lifecycle and a dispute projection derived from history.
- **CFG:** if/else, a loop and short-circuit operands, with source mappings and scoped CC calculations.
- **Architecture:** synchronous request dependencies and an outbox/consumer model with data ownership.
- **Sequence:** calls/replies, alternatives, and asynchronous redelivery with deduplication.

Fourteen example pages are rendered with the real viewer and visually reviewed. They are explicitly illustrative, not claims about a customer project or executed application tests. Every package includes its own previews for offline reading. [Gallery](https://tunhoclaptrinh.github.io/drawio-diagram-skills/#new-skills) · [Package guide](docs/diagram-guide.md) · [BPMN guide](docs/user-guide.md).

## Infrastructure requirements

Python 3.10+ and its standard library. Rendering needs Chrome/Chromium and an external official draw.io checkout; the tested viewer commit is `17b367b91dbab91804f852645788d7ffb46dcb79`. These are infrastructure prerequisites, not sibling skill dependencies. No Docker/Node is needed, no vendor source is bundled, and running a skill does not download software. Each folder includes `scripts/doctor.py`.

## Verify a single package

From that skill's folder:

```bash
python3 -B -m unittest discover -s tests
python3 scripts/package_skill.py --output-dir output/package
# Optional: real rendering from an isolated ZIP extraction:
python3 scripts/package_skill.py --output-dir output/package --drawio-root PATH_TO_DRAWIO
```

The packager extracts its ZIP into a temporary directory containing exactly one skill, verifies file hashes and runs that skill's tests. With the viewer supplied, it renders using scripts from that extraction. Archives use deterministic timestamps and include a file manifest and a ZIP SHA256.

Workshop orchestration: `python3 tools/package_skills.py --output-dir dist`. CI runs the isolated package checks on Python 3.10/3.12/3.14; a manually dispatched job also renders every package independently.

## Limits and maintenance

Checks are selective. They are not full UML/BPMN certification, business validation, process soundness, program coverage or performance benchmarks. Read the source and inspect every exported page. Sequence activation inference needs manual review in alternatives. Linux is tested; Windows/macOS have not been fully verified. BPMN rc.3 remains a pre-release.

The neutral rendering helpers are deliberately copied into each of the five newer packages to keep them self-contained. A renderer change must be propagated and checked across those copies; there are no cross-skill imports at runtime.

[Contributing](CONTRIBUTING.md) · [Releasing](RELEASING.md) · [Changelog](CHANGELOG.md). [Apache-2.0](LICENSE); preserve LICENSE/NOTICE. Not affiliated with or endorsed by OMG, JGraph/draw.io or Bizagi.

## Documentation website

The site is generated from canonical skill references and assets. The home page is a compact catalog; each skill has its own page, installation guide, examples and source downloads. The extended BPMN material has a separate handbook. Static assets use content hashes and are served from the same origin.

```bash
python3 tools/build_site.py
python3 tools/check_site.py _site
python3 -m http.server 8000 --bind 127.0.0.1 --directory _site
```

Node 24 and Chrome are needed only for the optional browser checks, not for the site runtime or skill tooling. [Website source and checks](docs/site/README.md). Generated `_site/` is ignored; Pages builds and tests it before deployment.
