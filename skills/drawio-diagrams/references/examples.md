# Illustrative model examples

Open `../assets/model-examples.drawio` in draw.io. These are small teaching fixtures, not diagrams or execution evidence extracted from a customer's project. Repository previews live in `examples/general/`.

- **Use case:** a Buyer can view history and resolve a dispute in the Dispute portal. Authentication is a precondition, so there is no gratuitous `include` edge.
- **Derived dispute state:** history is projected to “No open dispute” or “Open dispute exists”. The close transition assumes the last open dispute is validly resolved. This is a reduced projection, not every business event or all API validations.
- **CFG:** the function below has one predicate, five numbered blocks and five edges. Under this model, `E - N + 2 = 5 - 5 + 2 = 2`. Example inputs `True` and `False` take the two branches; this does not demonstrate coverage of another function.
- **Architecture:** Web UI → gateway → service → database, with protocol labels. It is a dependency view and does not prove health, performance, or availability.

```python
def outcome(allowed):
    # 1: entry
    if allowed:          # 2
        value = "allow"  # 3
    else:
        value = "deny"   # 4
    return value         # 5
```

Validate the CFG separately from the other views:

```bash
python3 scripts/inspect_drawio.py assets/model-examples.drawio --page CFG --numbered-cfg
```
