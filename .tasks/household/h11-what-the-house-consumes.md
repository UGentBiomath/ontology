# What the house consumes

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[h7-run-the-household]]
- **map:** [[map]]

## Question

Energy is in this map's destination as **consumption**, not supply: pump power from head, flow
and efficiency, and energy per unit volume treated. Optimising over that number is
`.tasks/design-studies/`'s business; the supply side — grid, rooftop PV, panel, battery — is
this map's fog.

`main`'s `index.ttl` already names the parameters: `e_mbr_kwh_per_m3`, `water_density`,
`gravity_constant`, `head_rw`, `head_pw`, `head_pgw`, `pump_efficiency`. The arithmetic is
writable in the current language.

Open: whether an energy consumption is a performance index over a run — `domain/performance.ttl`
and `core/evaluation.ttl` already carry the machinery BSM1's OCI used — or a state of the
plant model itself. The two answers put the number in different places and only one of them
survives a run being replayed.
