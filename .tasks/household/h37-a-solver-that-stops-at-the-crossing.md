# A solver that stops at the crossing

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** claude (h37 session, 2026-09-09)
- **blocked by:** [[h33-a-vessel-that-asks-for-water]]
- **map:** [[map]]

## Question

[[h33-a-vessel-that-asks-for-water]] needs a switch that latches: on at `V_on`, off at
`V_on + band`, held in between. Nothing in `WaterFRAME/` can carry that, and the graph
claims it can.

- `waterframe/solvers.py:20-35` declares `detectsEvents: True` for the LSODA and BDF
  providers; `_integrate` at `:100` calls `solve_ivp` with no `events=`.
- `waterframe/check.py:79` blocks a model carrying a `wf:Conditional` when no provider of
  its solver detects events, which is the pairing `cq162` checks. With the roster above,
  that gate passes on a false claim.
- `waterframe/run.py`'s header says hybrid integration is not implemented.
- `wf:hysteresisBand`, `wf:minimumDwell` and `wf:initiallyHolds` are in
  `domain/control.ttl` §5 with one test fixture and appear in no Python file.

`examples/tank.ttl` gets away with a conditional because its branch pins a state at a
floor: the right-hand side goes to zero and LSODA stiffens rather than returning a wrong
answer. A refill switch pushes the state back across its own threshold, so it does not.

What this ticket owes: segmented integration that stops at a crossing and restarts with the
branch flipped, the latch carried between segments rather than inside the right-hand side,
and the roster telling the truth about what each provider detects. Whether `wf:minimumDwell`
is implemented alongside the band is this ticket's call — h33 needs no dwell.

Blocks [[h38-the-level-switch-lands]].


## Answer

**A band is what makes a conditional latch; without one nothing changes.** Only a
`wf:Conditional` carrying a `wf:hysteresisBand` becomes a switch. Every other conditional is
still evaluated where it stands, so `examples/tank.ttl`'s floor clamp and BSM1's minimum and
maximum arms compile exactly as before and their trajectories are unmoved. The band is also
what the ontology already says a latching switch is, so the reading costs no new vocabulary.

**The latch is a `Switch` on the System, not a flag in the right-hand side.** `build.Switch`
carries the branch in force, a margin closure, a band closure and the condition; the
conditional's own closure reads `switch.held` and evaluates one branch. `System.switches`
hands them to the runner. Nothing in the right-hand side decides a branch, which is the
point: an adaptive integrator evaluates it at rejected steps and at times it later walks
back, so a branch decided there is decided many times over and remembered by nothing.

**A run is a sequence of segments.** `run` integrates from the current instant to the
horizon with one terminal event per switch, and on a root flips that switch and restarts at
the crossing with the state the event returned. Samples are joined across segments; where
the configuration names an output step the segments simply carry on down the same list, and
where it does not, the instant a segment restarts at is dropped because the segment before
it already reported it. `run` resets every latch to what the graph stated before it starts,
so one System integrated twice gives one trajectory twice.

**The crossing is a signed distance, not a boolean.** `_margin` turns the condition into
`left - right` with the sign that makes it positive where the condition holds, which needs
the condition to be a comparison — `wf:LessThan`, `wf:AtMost`, `wf:GreaterThan`, `wf:AtLeast`
— and `check` blocks a band whose condition is anything else, on the same footing as
everything else that would otherwise surface as an exception inside `build`. The event
watched is `margin + band` falling to zero while the condition is held, and `margin` rising
to zero while it is not. That asymmetry is [[h33-a-vessel-that-asks-for-water]]'s "on at
`V_on`, off at `V_on + band`" read generally: **a condition in force keeps holding until it
is violated by the band; out of force it takes force the moment it is satisfied.** The
demo band's comment in `instances_control.ttl` described the other convention and was
corrected.

**The band, not a counter, is what stops the chatter.** After a flip the switch sits a full
band away from its own next root, so a segment cannot end where it began. A run that
restarts 10 000 times has a switch with nothing holding it — a zero band is the way to
author one — and says so rather than integrating forever.

**A switch whose state leaves it no choice takes the branch the state implies.** Inside the
band both branches are legal and `wf:initiallyHolds` stands; outside it only one is, so a
latch stated against the state a run begins in gives way. The same rule is what lets two
switches crossing at the same instant both take effect when only one of them stopped the
segment, and it means an unstated `wf:initiallyHolds` is read off the initial state rather
than being an error.

**`wf:hysteresisBand` reads as either form.** A `qudt:QuantityValue` compiles to a literal
and a `wf:ParameterSymbol` to a slot, through the same `_node_closure` every other operand
goes through, so the range widening [[h38-the-level-switch-lands]] owes needs no second pass
over the Python.

**`wf:minimumDwell` is refused, not faked.** h33 needs no dwell and a band sized to fill the
vessel does what one would. A dwell is a time, and `build` reads a literal in whatever unit
the graph states it in without converting — the machinery to hold a branch for ten minutes
does not exist and inventing it here would be a number with no source. `check` blocks an
expression that states one. The vocabulary keeps it; this deployment does not offer it.

**The roster's claim is now true.** `wf:detectsEvents true` for the LSODA and BDF providers
was a claim `_integrate` did not honour; it passes `events=` and reports the root that ended
each segment. `check.py`'s conditional gate and `cq162` are unchanged and now rest on
something real. `run.py`'s "hybrid integration is not implemented" header and the matching
paragraph in `docs/simulation-pipeline.md` are replaced by what the runner does.

Eleven tests in `tests/test_switch.py`, on a hand-written System as `run`'s contract invites:
the switch turns on at the threshold and off a band above it, the first crossing lands where
the draw puts it, two refills are counted off the trajectory as `rw_refill_count` will be,
the samples come back once each in order with and without an output step, one System run
twice gives one trajectory, a stated latch gives way outside the band and stands inside it,
an unstated one is read off the initial state, a zero band is reported rather than
integrated, and both new `check` findings fire. `validate.sh` and `test-cqs.sh` green;
pipeline suite green.
