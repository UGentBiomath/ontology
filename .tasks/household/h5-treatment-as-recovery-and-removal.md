# The treatment units as recovery and removal fractions

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[h12-what-a-parameter-value-is-worth]], [[h15-where-the-household-numbers-come-from]]
- **map:** [[map]]

## Question

The house has a membrane bioreactor, a reverse-osmosis skid and an infiltration unit. None has
a model family, and real ones are [[h9-the-membrane-bioreactor-family]] and
[[h10-the-reverse-osmosis-family]].

For the house to run at all, each needs a family now, and the honest cheap one is what the
previous attempt used: a recovery fraction on the flow and a removal fraction per component —
two algebraic expressions the eighteen-operator language writes today. The legacy
`src/case_studies/household/composition/lumped.py` is the shape, not the source.

The point of this ticket is that **every gram of new physics in the first house run should be
in the storage**, not in the treatment units. A removal fraction is honest for that purpose
and keeps the family roster closed.

Open: one family generic over the component with a per-component removal coefficient, or one
family per unit type. The coefficient shape is `wf:definedBy`'s widened range (w5), so a
removal may be a bare literal or an expression.

**Confirmed 2026-09-03.** The removal fractions are family-default parameter values with a
plausible range and a citation, the shape [[h12-what-a-parameter-value-is-worth]] settles,
and the mirror image of what [[h4-a-usage-point-is-not-a-process-unit]] adds on the
emission side. [[h15-where-the-household-numbers-come-from]] supplies the values.
