# Notation choices and checks

## Use case

Model an actor's goal and observable result, not a list of UI clicks or every HTTP operation. Put actors outside the system boundary and goals inside; associate only the actors that participate. State the system scope so an external service is not accidentally treated as an internal actor.

An `include` dependency points from the including use case to the included use case. An `extend` dependency points from the extension to the extended base and needs a condition/extension point where applicable. Generalization points to the parent with a hollow triangle. Do not add include/extend just to connect related features. Authentication can be a precondition; it need not become an include edge on every goal. Review these relations manually; XML connectivity does not validate their semantics.

## State machine

Name the entity or derived condition whose states are shown. Label transitions with an event, optional guard and effect when useful: `event [guard] / effect`. Keep states and actions distinct. Initial/final markers must describe the actual lifecycle, not decorate every page.

A stateless engine can recompute a state from event history. Show that explicitly rather than suggesting the engine persists its own workflow state. Distinguish domain transitions from API authorization/validation failures. Map each state and transition to code, events or explicit requirements; separate invalid transitions and event sequences from isolated predicate tests.

## Control-flow graph

A flowchart explains a procedure; a CFG models transfers of control between statements or basic blocks. Do not label a decorative activity flow as the CFG used to calculate complexity.

For this user's SQA course profile, use circles with node numbers, arrows for transfers and T/F on binary predicate edges. Put statements and conditions in a nearby node mapping table. This is a presentation profile matching the user's course, not a universal requirement that every CFG must use circles or that Vietnamese D/S labels are inherently invalid.

Choose the abstraction before counting nodes. A basic block can contain several sequential statements. If short-circuit operands are represented as separate decisions, show their separate evaluation paths; if a teaching example treats a compound predicate as one decision, state that convention and do not claim condition or MC/DC coverage from branch coverage alone. Show a loop's back edge and any actual exit; do not invent an exit for a non-terminating loop. `return`, `break`, `continue`, exception edges and empty-input paths must be considered when they are in scope. A loop is not necessarily recursion or a stack algorithm.

For an explicitly represented, connected graph with one entry and one exit (including a synthetic exit joining multiple returns), cyclomatic complexity is `E - N + 2`. With binary decisions, `P + 1` is a cross-check under the same model. A multi-way decision needs its outgoing alternatives accounted for; merely counting decision nodes as P is insufficient. Add the common exit before using the single-exit formula. A basis set is not all execution paths; infeasible paths need explanation rather than invented input data.

The helper's numbered-CFG mode expects a pure CFG page, numeric labels on circles and T/F for two-way branches. It only reports complexity when there is a unique entry, unique exit and all nodes are reachable from the entry and can reach the common exit. Its result describes the drawn graph, not the source program until the mapping is reviewed.

## Architecture and call diagrams

Use boundaries for deployment/process or data ownership only when supported by the source. Give each arrow a meaning: HTTP request/reply, asynchronous event or data access. Show gateway/broker boundaries and where the data lives. Do not draw a UI calling every service directly when code routes through a gateway, or present a historical simulator as the current payment provider.

A read-only static architecture view does not establish runtime health, resilience, performance or completed payment. Reuse the actual versioned source diagram when possible and keep runtime-specific facts in a caption or note.
