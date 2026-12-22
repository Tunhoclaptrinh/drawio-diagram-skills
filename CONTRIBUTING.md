# Contributing

Bug reports, clearer examples and targeted checks are welcome in English or Vietnamese.

## Report a reproducible issue

Provide a minimal non-private draw.io/sequence source, the skill version, exact command, output/check report, viewer commit and browser/OS version. Distinguish a false rejection, a missed structural/notation error, a source-model mismatch and a visual defect. Cite the relevant primary standard when proposing a notation rule. Do not attach client data or exam submissions.

## Change one independent package

Keep its SKILL.md concise and route detail to its own references. Include required code, examples and previews inside that package; do not call another skill's files. If a neutral renderer fix applies to five packages, update their copies together and verify each extraction independently. Preserve source behavior and manual edits; do not change business logic to satisfy a checker.

For a new automated check, add a valid case and an invalid case that demonstrate an observable invariant. State what still needs manual review. Use Python 3.10+ standard library for core tooling.

## Before a PR

From the changed skill folder:

```bash
python3 -B -m unittest discover -s tests
python3 scripts/package_skill.py --output-dir output/package --drawio-root PATH_TO_DRAWIO
```

Open each affected PNG and inspect its mapping, notation, text and connectors. Run `tools/package_skills.py` from the workshop when shared copies changed. Do not commit output/cache/vendor folders. Synthetic previews under assets/previews are release assets and should be refreshed only when the examples or rendering change.

## Versions and releases

Each folder owns VERSION, README, LICENSE, NOTICE, references, assets, scripts and tests. Tags use `<skill>-v<version>`; `-rc.N` is a pre-release. Record material changes in CHANGELOG and follow RELEASING. Never move published tags. Contributions follow Apache-2.0.
