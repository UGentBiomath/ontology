# The reverse osmosis family

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[h7-run-the-household]]
- **map:** [[map]]

## Question

[[h5-treatment-as-recovery-and-removal]] gives the RO skid a recovery fraction and a rejection
fraction so the house can run. The destination asks for a dynamic model.

Open: which published model — solution-diffusion with a concentration-polarisation term is the
usual starting point — and what it needs that the ontology cannot state. `ontology/models/` has
no pressure-driven separation yet, and `core/units.ttl` has no osmotic-pressure kind. The
legacy `src/case_studies/household/physics/ro_equations.py` is prior art to read, not to port.
