# Decide whether a condition being met is a nameable thing

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[h6-author-the-household-case]]
- **map:** [[map]]

## Question

Moved from `.tasks/wayfinder/w18-named-situations.md`, which was blocked on buffered storage
and sits past that map's destination.

Katsiri & Makropoulos (2016), *An ontology framework for decentralized water management and
analytics using wireless sensor networks* — DiHydro — puts a named predicate between the raw
threshold and the action it triggers: *tank needs topping up(x)*, *garden needs irrigation(x,y)*,
*leak(x)*, *pump failure(x)*. Rules derive them from observations, further rules link them to
actions. It is the one idea in that paper worth taking; the rest is a rules engine with an
actuator taxonomy, and `domain/control.ttl` took neither.

The question is whether WaterFRAME should carry such a name.

Against: a simulation does not need one. `wf:Conditional` already states the condition, and a
name for "this condition currently holds" is a second statement of what the tree says — the
duplication `core/reaction.ttl` rejected for aggregate symbols. Whether the condition holds
*right now* is runner state, which `domain/control.ttl` kept out of the graph along with the
switching latch.

For: "what is going on at this house" is a question a live installation asks constantly and a
simulation never does, and answering it by walking expression trees is poor. A named situation
is also the natural subject for an alert, an operator log entry, or a maintenance record —
none of which the ontology can currently hang off anything.

So the real question is whether WaterFRAME's scope includes the monitoring surface at all, or
stops at the simulator. Blocked on the house being authored, because the scenarios that make
the case are the storage ones and judging the idea before they exist means judging it on BSM1,
where it is plainly unnecessary.
