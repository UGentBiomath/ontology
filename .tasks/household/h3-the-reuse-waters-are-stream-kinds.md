# The reuse waters are stream kinds

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** claude (session 2026-09-03)
- **blocked by:** —
- **map:** [[map]]

## Question

`wf:StreamKind` carries eight media and none of them is potable, reclaimed, greywater,
rainwater or blackwater. The hole is already shipped, not hypothetical:
`ontology/tests/instances_control.ttl` types the greywater, reclaimed and potable supply
outlets of w8's ranked-supply example all as `wf:Effluent`, because there was nothing else to
say.

Settled 2026-09-02: **five new `wf:StreamKind` individuals, kept distinct from
`wf:WaterUsePurpose`.** A stream kind says what the water *is* — where it came from; a purpose
says what it is judged fit for. Greywater off a shower is greywater whether or not anyone
judges it, and one reclaimed water is fit for irrigation and unfit for drinking at the same
time, which a functional `wf:hasMedium` could not express if the axes were merged.

Remaining: the roster's exact membership and definitions, `skos:closeMatch` to ENVO where a
term exists, extending the `owl:AllDifferent`, and repairing `instances_control.ttl`.

**Re-typed from `task` to `grilling` 2026-09-03.** Naming five terms and writing their
definitions is design, and a first pass ran AFK on the strength of the `task` label. What it
produced sits uncommitted as a draft to react to, not as an answer.

**Open, raised by JD 2026-09-03.** Greywater and blackwater are also separable by the
concentrations they carry, and those ranges are what legislation and discharge permits are
written against. `domain/qualities.ttl` and `domain/compliance.ttl` already carry
measurements and limits. Whether a stream kind stays a bare label, gains a characteristic
concentration range, or is *defined* by one is the question this ticket now turns on.

## Resolution

**A medium is a bare label fixed by origin.** Five `wf:StreamKind` individuals join the roster
in `domain/treatment.ttl` — potable water, reclaimed water, greywater, blackwater, rainwater —
and the `owl:AllDifferent` grows to thirteen members.

The concentration-range alternative was taken seriously and rejected on two grounds. First, the
machinery already exists: a family-default parameter value *is* the typical number and an
instance override *is* this particular house, so a band on the medium would have been a third
place to say what two places already say. Second, and decisively, a concentration is a property
of the fixture that produced the water, not of the label — greywater is greywater because it
came off a shower, and the numbers that separate it from blackwater belong on the shower.
Numbers therefore live on units: a usage point's model carries what it emits, a treatment unit's
model carries what it removes, and the two are mirror images.

Asking what greywater typically carries stays a walk from the medium through the ports that
carry it to their units, their families and the defaults — seven patterns, and no materialised
shortcut, on the same grounds that kept the axes apart in the first place. Past a mixing
junction the walk yields the set of upstream contributors and their ranges; the mixed number is
what the flowsheet computes, and the graph does not invent it.

One greywater, kitchen drainage included, with the dark-greywater split noted rather than minted.

`wf:Influent` gives up its `skos:closeMatch` to ENVO's sewage: that term is defined as
wastewater contaminated with faeces or urine, which is blackwater exactly, and it moves there.
ENVO carries no greywater, blackwater or reclaimed-water term at all — checked against labels
and exact synonyms in the vendored `envo.owl`, not assumed.

`instances_control.ttl`'s ranked-supply example is repaired: its three supply outlets were all
typed `wf:Effluent` for want of anything else to say, and now carry the three media they always
meant. The washing-machine inlet accepts all three, which is what makes the rank a preference
rather than a wiring constraint.

Three CQs and one negative fixture. `cq281` walks the `owl:AllDifferent` list by hand because
OWL-RL does not materialise `owl:differentFrom` from it — verified against the harness, not
assumed. All three mutation-verified in one batched run, each mutation flipping exactly its own
CQ while `cq157`/`cq158` stayed green. 281 CQs, both gates green.

Four tickets came out of the grilling: [[h12-what-a-parameter-value-is-worth]],
[[h13-grades-jurisdictions-and-floors]], [[h14-the-asset-register-and-the-process-side]] and
[[h15-where-the-household-numbers-come-from]].
[[h4-a-usage-point-is-not-a-process-unit]] and [[h5-treatment-as-recovery-and-removal]] widened
to carry the emission and removal numbers rather than splitting.
