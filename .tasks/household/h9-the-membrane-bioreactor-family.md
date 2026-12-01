# The membrane bioreactor family

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[h7-run-the-household]]
- **map:** [[map]]

## Question

[[h5-treatment-as-recovery-and-removal]] gives the MBR a recovery fraction and a removal
fraction so the house can run. The destination asks for a dynamic model.

Open: which published model, at what fidelity, and over which component roster. ASM1 already
exists in `ontology/models/asm1.ttl` and an MBR is a bioreactor plus a membrane — so the
question may reduce to a membrane separation family composed with a biokinetic aspect the
ontology already has, rather than a new biology. The legacy
`src/case_studies/household/physics/mbr_odes.py` is prior art to read, not to port.
