# A coefficient is stated on a basis

- **type:** `wayfinder:task`
- **status:** closed (out of scope)
- **assignee:** JD (scoped out 2026-09-08)
- **blocked by:** —
- **map:** [[map]]

## Question

A composition coefficient carries `wf:forConservative` and a ratio unit, and nothing checks
that the conservative it names is the one its unit's numerator measures. A nitrogen
coefficient stated in `wf:GM-COD-PER-GM-COD` passes every gate today.
`wf:NullDimensionKindIdentityShape` catches a mismatch across a *mapping*; it says nothing
about a coefficient wrong on its own.

[[h30-a-unit-names-the-substance-it-measures]] landed `wf:statedOnScaleOf`, which is what a
numerator comparison needs, and scoped this out on measuring how far it reaches: most
coefficients are exponent-0 self-ratios — `wf:GM-COD-PER-GM-COD` is a `wf:CODPerCODRatio`
with `wf:substanceExponent 0` — and 34 of them carry no `+1` substance at all. A numerator
check has nothing to compare against on those, so the shape reaches only the coefficients
stated as cross-substance ratios.

Two things to settle before it is worth building:

- **Whether the self-ratio case is checkable by another route.** An exponent-0 kind names one
  conservative and states it enters at power zero; whether that is enough to compare against
  the coefficient's own conservative, or whether the null-dimension kinds need their
  numerator named separately, decides whether the shape covers all coefficients or a third
  of them.
- **Whether the cross-substance minority is worth a shape on its own** if the answer to the
  first is no.

A probe over the graph as it stands found zero violations of either kind, so this is
hardening, not a repair.

## Out of scope

Scoped out 2026-09-08. Hardening against a violation that does not exist: the probe over the
graph found zero of either kind, and the shape would reach a third of the coefficients at
best. A gate that catches nothing is not what stands between the house's graph and someone
else running it.
