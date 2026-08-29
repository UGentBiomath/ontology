# Why the plant over-nitrifies

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** _unclaimed_
- **blocked by:**
- **map:** [[map]]

## Question

[[w32-close-tier-2-on-the-open-loop]] took the open loop to 42 of 99 metrics inside the
ring-test band and left one fault behind, with one signature in all three weathers:

| | dry | rain | storm |
|---|---|---|---|
| S_NH | −6.5% | −9.4% | −10.8% |
| S_NO | +1.8% | +3.1% | +3.3% |
| X_BA | +2.5% | +4.7% | +5.4% |
| X_P | +2.5% | +4.7% | +5.1% |
| X_S | −2.5% | −4.6% | −5.1% |
| EQI | −2.1% | −3.3% | −4.0% |

Too much ammonia is oxidised. Decomposing EQI by term against the Matlab column, the dry
gap is Kjeldahl nitrogen at −170.5 kg PU/d against +28.9 for nitrate, and TSS, COD and BOD5
together contribute −0.1: solids and carbon are right, nitrogen is not.

X_BA is the suspect the trajectory names. Reactor 5's autotrophs fall from 149.80 g COD/m3
at the open-loop steady state through 145.3 over the warm-up's first three and a half days
to 138.7 at the same weekday phase of the scored fortnight — still dropping about 0.6% a
week after 28 dynamic days, on a plant whose total solids inventory is converged to −19.5 kg
in 24 275 over the same week. Too many autotrophs is the direction that leaves too little
ammonia and too much nitrate, and X_P moving with X_BA is the decay-product signature of
the same thing.

What is unsettled is whether the transient is the protocol's or ours. The benchmark states
one warm-up fortnight from the steady state and its implementations reach the band from it,
so either their autotrophs settle faster than ours — which would make this an ASM1 or a
settler difference rather than a horizon — or the steady state we start from is not theirs
in the one state that matters. Tier 1 is met to ≤1% and 1% of X_BA is within the drift.

Rain and storm branch off the same warm-up, so they inherit the same excess and then wash
out harder, which is why the miss grows with the weather rather than being three faults.

## Notes

- A second warm-up fortnight costs about 375 s and would say directly whether the horizon
  is what is short. `scripts/bsm1_protocol.py` runs the chain.
- The declared tolerances buy a measured 0.018% at half the cost — available if iteration
  here needs to be faster, and still unspent since [[w29-run-the-protocols-weather-runs]].
- `data/bsm1/steady_state.csv` carries the published open-loop steady state per location,
  and `BSM1/openloop/olasm1init.m` carries the reference implementation's own.

## Progress — 2026-08-28

Both checks the notes proposed are now done, and they answer what was unsettled.

**The steady state is not the mismatch.** `olasm1init.m`'s `X_BA5` is 149.7971; the
steady-state run this plant starts every warm-up from reads 149.80 — 0.002% apart, an
order below tier 1's own 1% bar. `X_I5` and `X_S5` agree the same way. The state the
warm-up starts from is theirs, to the precision this comparison can tell.

**A second warm-up fortnight barely moves the gap.** Chained a second dry-weather
fortnight after the first (same forcing, same horizon, `wf:continuesFrom` the first
warm-up) and scored a dry run off the end of it, same as the real protocol:

| | after 1 fortnight | after 2 fortnights | gap closed |
|---|---|---|---|
| S_NH | −6.49% | −5.83% | 10% |
| S_NO | +1.81% | +1.66% | 8% |
| X_BA | +2.54% | +2.21% | 13% |
| X_P | +2.48% | +2.49% | 0% |
| X_S | −2.48% | −2.44% | 2% |
| EQI | −2.12% | −1.90% | 10% |

At 8–13% of the gap per fortnight and X_P not moving at all, the band is ten-odd
fortnights away, not one. The ring test's five implementations reach it after the single
fortnight the benchmark states.

So the horizon is not slightly short — it is the wrong axis. The steady state matches
and the horizon does not explain the drift, which leaves the other branch the question
opened: something that only acts once the plant is under diurnal forcing, since it is
absent from the (matching) steady state and does not wash out with more of the same
forcing. The settler's return-solids feedback and reactor 5's DO control are the two
paths a diurnal load reaches the autotrophs through that a constant load does not
exercise the same way — neither is ruled in or out yet.

## Progress — 2026-08-28, second pass

The horizon branch is now closed for good, and the drift has an asymptote that is
not zero.

**The gap converges, and not to zero.** Weekly means of reactor 5's autotroph mass
fraction `X_BA/TSS` across both warm-up fortnights, against the top of the ring-test
band for effluent `X_BA/TSS`:

| week | X_BA/TSS | gap | increment |
|---|---|---|---|
| 1 | 0.043920 | +5.06% | |
| 2 | 0.043261 | +3.48% | −1.578 |
| 3 | 0.042922 | +2.67% | −0.811 |
| 4 | 0.042755 | +2.27% | −0.399 |

The increments fall by a constant ratio — 0.514 then 0.492 — so the approach is
geometric with rho = 0.503 per week, a time constant of 10.2 days against the
plant's published sludge age of 9.14 d. Converging at the plant's own solids
time constant is what a correctly-running model does. Extrapolating that geometry
gives an asymptotic gap of **+1.87%**, against a band 0.44% wide.

So the plant is not on its way into the band and short of time. It is converging,
at the right rate, on an answer 1.9% outside it. No warm-up horizon reaches the band.

**The forcing's shape is not the difference.** `openloop.mdl`'s `BlockDefaults` set
`Interpolate on` for `FromWorkspace`, and the `DRYINFLUENT` "Plant input" block does
not override it: the reference interpolates the 15-minute influent linearly where
this plant holds it. Rerunning the dry chain with `wf:LinearInterpolation` on the
weather forcings moves nothing — S_NH −6.49% to −6.48%, X_BA +2.54% to +2.62%, still
12 of 33 in band. A real difference from the reference, and worth adopting for
fidelity, but not this fault.

**What the steady state now rules out.** All 65 reactor states agree with
`steady_state.csv` to within 0.004%, and the ten settler layers agree exactly (this
plant numbers layers from the overflow down, the reference from the underflow up).
`hyddelayv3` is not a missing element: `olasm1init.m` sets its time constant to
0.0001 d. Every open-loop handle — Q_intr, Q_r, Q_w, the three kLa values, the reactor
volumes — is constant to 0.000% through the scored fortnight. IQI matches to 0.00%.

**Where the error is.** Read as mass fractions of effluent TSS, which is what carries
the reactor's composition through the settler:

| | X_I | X_BH | X_BA | X_P | X_S |
|---|---|---|---|---|---|
| vs Matlab | −0.06% | −0.49% | +2.50% | +2.46% | −2.20% |

X_I is inert: it enters, it leaves, nothing acts on it. Its fraction being right to
0.06% says the hydraulics and the solids retention are right. What is wrong is
conversion — too much of the heterotroph mass has become X_P, and there are too many
autotrophs — in a plant whose every parameter reproduces the reference steady state.

## Notes

- The reference's own dynamic result sheet is `BSM1/Results/openloop_dyn.pdf`, and it
  carries time-domain observables the ring test does not: effluent S_NH over 4 g N/m3
  for 4.375 d (62.5%, 7 occasions), total N over 18 g N/m3 for 0.57292 d (8.1845%,
  5 occasions), counted on the 15-minute grid. This plant gives 60.119% on 7 occasions
  and 7.292% on 4 — one nitrogen excursion is missed outright.
- Every leg already writes every state at every solver step (`record.py`). The warm-up
  CSVs run to ~350 MB and are the transient at full resolution; nothing needs rerunning
  to look at one.

## Progress — 2026-08-28, third pass

**The reaction model is not the fault.** Every row of the declared stoichiometric
matrix matches `asm1.c` term for term, including the two cells easiest to get wrong:
hydrolysis of entrapped organic nitrogen is declared as `rho_7 (X_ND/X_S)`, a ratio
of the hydrolysis rate rather than a rate of its own, and the alkalinity cell of
autotrophic growth, `(-i_XB - 2/Y_A)/14`, is algebraically the reference's
`-(i_XB/14 + 1/(7 Y_A))`. `i_XB` is 0.08, `i_XP` 0.06, `f_P` 0.08. The decay rows
carry `i_XB - f_P i_XP` on X_ND, as they must.

`asm1.c` clamps every state to zero before evaluating a rate. No state goes negative
in either the dry or the storm run, so the clamp is inactive on both sides.

**The settlers hold different state.** `settler1dv4.c` carries 80 states: ten layers
of TSS, and ten layers each of the seven solubles. The six particulate components
have no state in it at all. `mdlOutputs` computes them algebraically from the
settler's feed:

    gamma = x[9]/u[13]        bottom layer TSS / feed TSS
    gamma_eff = x[0]/u[13]    top layer TSS / feed TSS
    y[2..6] = u[2..6]*gamma           X_I, X_S, X_BH, X_BA, X_P in the underflow
    y[11]   = u[11]*gamma             X_ND in the underflow
    y[18..22], y[27] = ... *gamma_eff  the same six in the effluent

This plant's settler carries all thirteen components in all ten layers: 130 states.
Its underflow composition is therefore a lagged, layer-mixed version of the feed's;
the reference's is the feed's own composition at that instant, rescaled by the
aggregate TSS ratio.

Under constant influent the two are identical, which is why the steady state agrees
to 0.004% and the blanket profile agrees exactly. Under diurnal forcing they are not:
the return sludge is about four times the influent solids flux, so a lag in its
composition feeds a differently-timed biomass mixture back into reactor 1 every cycle,
and growth being nonlinear, the periodic attractor's mean composition moves with it.
It cannot wash out with more of the same forcing, and it does not depend on the shape
of the influent between samples.

The observed error is composition and nothing else — aggregate TSS +0.12%, X_I −0.06%,
against X_BA +2.50% and X_P +2.46%. X_I is the component whose feed fraction varies
least over a cycle, and it is the one that comes out right.

[[w32-close-tier-2-on-the-open-loop]] recorded the reference settler as not worth
acting on. That was measured on the blanket, which does agree; it did not cover which
components the settler holds state for.

## Notes

- Testing this means making the settler's six particulates algebraic in `gamma` and
  `gamma_eff` rather than layer states, taking it from 130 states to the reference's
  80. Not a parameter change — a change to what the settler model declares.

## Progress — 2026-08-28, fourth pass

**The settler's state structure is not the fault either.** Recomputing this plant's
own trajectory the reference's way — the six particulates taken from the settler feed
and scaled by gamma, rather than carried through ten layers — moves both paths
almost nothing:

| | as scored | gamma-scaled | Matlab |
|---|---|---|---|
| effluent X_BA | +2.54% | +2.48% | |
| effluent X_P | +2.48% | +2.42% | |
| return sludge X_BA | 271.733 | 271.607 | +0.05% apart |

The autotroph fraction of the returned COD is 3.2059% carried through layers against
3.2044% scaled. Mixed-liquor composition has the sludge age for a time constant, so it
barely moves within a day, and no lag in the solids path can shift it by 2.5%. That
closes the whole class of transport and hold-up explanations, not just this one.

The rest of the settler matches `settler1dv4.c` where it counts: the settling velocity
and its two clamps, the non-settleable subtraction on the feed's TSS, the flux
limitation including the clarification-zone exception on `X_t`, the zero fluxes at both
ends, the three bulk-flow balances and the feed layer's position.

**What the ring test itself states.** `BSM1_ringtest_090519.xls`, row 6 of each
open-loop sheet: dry is 150 d to steady state then 28 days of dry weather with
evaluation on the last 7; rain and storm are 150 d, then 14 d dry, then 14 d of their
own weather, evaluation on the last 7. Both are the chain this plant runs. Row 7:
evaluation is on 15-minute data with zero-order hold between measurements, which is
what `_held` already does.

**What remains.** An exact steady state proves the two right-hand sides agree at one
point, not that they agree anywhere else, and the settler runs far from that point
under load — gamma swings 1.55 to 2.49 over a day. Eliminating candidates one run at
a time has now cost four passes. The move that localises instead of eliminating is to
transcribe `asm1.c`, `settler1dv4.c` and the plant's mixers and splitters directly,
evaluate both right-hand sides on states drawn from this plant's own recorded
trajectory, and difference them component by component. Any disagreement names its
own equation.

## Progress — 2026-08-28, fifth pass

**Found it. The settler's outlets.** Our settler reports what a layer holds; BSM1's
rebuilds every particulate at its outlets from the settler feed's composition, scaled
by that layer's share of the feed's solids. That one rule is the whole deviation.

**The yardstick.** `asm1.c`, `settler1dv4.c` and the plant's mixers and splitters,
transcribed into numpy (`w33_refplant.py`). Checked against `Results/openloop_ss.pdf`
before being used for anything: the mixed AS feed, the settler underflow and the
settler effluent all come out to 1e-5, which is the precision the appendix is printed
to, and the published state is a rest point — reactor residuals at most 5e-4 of their
own convection terms, settler residual flux 1e-7 of the feed flux, solubles 1e-13.

**Differencing the two right-hand sides** at twenty states drawn from the recorded dry
fortnight: every soluble in every reactor agrees to 1e-11, reactors 2 to 5 agree
outright, and the disagreement sits in exactly two places — reactor 1's particulates,
which is its inlet and so the return sludge, and the settler's TSS in layers 5 to 10,
in equal and opposite pairs, which is a flux between neighbours.

**Scoring the yardstick** through the same chain, the same influent reader and the same
evaluation window puts it at 22/23 inside the ring-test band, missing only X_P by 0.05%
below the floor. That clears the protocol, the influent, the evaluation rule and the
horizon at once: what is left is the equations.

**Pricing each departure.** The same reactors under a settler switchable on two axes —
the solids flux limited per component or on the total suspension, the outlets reporting
layer states or the feed scaled by gamma:

| flux limited on | outlets | S_NH | X_BA | R5 X_BA | in band |
|---|---|---|---|---|---|
| per component | layer states | -6.49% | +2.54% | 141.13 | 7/23 |
| total solids | layer states | -6.46% | +2.55% | 141.13 | 7/23 |
| total solids | feed x gamma | +0.07% | -0.10% | 138.91 | 22/23 |

The third row reproduces the transcribed reference to five figures, which is the check
that the two axes are the only difference there is. The flux rule costs nothing. The
outlet rule costs everything.

**Why so much, from so little.** On our own fortnight the two outlet rules put the
return sludge 0.1% apart in the mean — X_BA 272.407 against 272.279, X_S 103.10
against 103.98 — and the blanket's make-up follows the feed's with a 75-minute lag at
r = 1.000. What amplifies it is the loop: the return and the internal recycle carry
four times the influent flow, and the sludge age is nine days, so a bias that small in
what comes back does not wash out. It integrates.

The reference's rule does not conserve a particulate across the settler — only total
solids. Ours does. Under the diurnal cycle the blanket takes up solids and gives them
back; ours carries their composition with them, the reference's cannot. That is the
mechanism, and it is a modelling difference rather than a defect on either side: BSM1's
settler is a total-solids model, and Takács 1991 as published has no components in it.
Our per-component settler is a generalisation of it, and it is not the benchmark.

**The fork.** Reproducing BSM1 means adopting its settler. Either the module's state
becomes total solids plus the seven solubles per layer, with outlet composition derived
from the feed — which is Takács as published, and 120 fewer states — or the layers stay
per-component and only the outlets change, which matches the benchmark at the boundary
while the layers say something the outlets do not report. The first is the honest one.

Scripts: `w33_refplant.py` (the transcription), `w33_refcheck.py` (its check against the
published steady state), `w33_diff_rhs.py` (the differencing), `w33_refrun.py` and
`w33_variants.py` (the scored runs).

## Progress — 2026-08-29, sixth pass: the settler becomes a total-solids model

The fork is taken at its first branch. The Takács module now transports what Takács
1991 transports.

**The shape.** `X_TSS` stops being an aggregate over the thirteen and becomes the
settler's suspension state, one number per control volume, carrying the five region
balances with their settling terms. `C` stays the state symbol but stands for what is
held *in solution*, which makes it identically zero for anything that settles, so the
settler holds no state for a particulate at all. Its balances lose their settling terms
and reduce to pure convection — which collapses the five regions to three distinct
right-hand sides, since above the feed the surface volume and its neighbours obey the
same equation and below it so do the floor's. What an outlet carries is one new derived
symbol, generic over all thirteen:

    C_out = f_s C_f (X_TSS / X_f) + C

`settler1dv4.c`'s `mdlOutputs` in one expression with no conditional. The two terms
never both fire: a settleable component's `C` is zero and a dissolved one's `f_s` is.

**What the builder needed.** One predicate, `wf:lumpedByCoefficient`, on a state symbol:
it names the kind of coefficient whose non-zero value marks the components the symbol
carries no state for. `wf:hasSettleabilityCoefficient` was already in the graph with the
right numbers on the right thirteen. Six sites in `build.py` expanded every generic
symbol over the whole roster; they now go through one helper that reads the declared
narrowing and falls back to the roster, so nothing outside the settler changes. What a
symbol lumps stands at zero, which is what lets one generic expression over the whole
roster evaluate where the model resolves nothing.

Minting `wf:GM-TSS-PER-M2-DAY` fell out of it: the settling flux used to be a flux of a
neutral component and is now a flux of solids, and `dimcheck.py` said so in twenty-two
places.

The state vector drops from 195 to 145.

**The numbers.** Dry open loop, against the ring test:

| | before | after | reference transcription |
|---|---|---|---|
| EQI | 6548.3 | **6691.5** | 6691.5 |
| effluent S_NH | 4.4499 (-6.49%) | **4.7625** (+0.07%) | 4.7625 |
| effluent S_NO | 8.9837 (+1.81%) | **8.8262** (+0.03%) | 8.8262 |
| effluent X_BA | 0.55592 (+2.54%) | **0.54165** (-0.10%) | 0.54165 |
| effluent TSS | 12.999 | **12.984** | 12.984 |

Five figures against the transcription on every index. Over the twenty-three metrics the
earlier variants were scored on, the dry open loop goes from **7/23 to 22/23** — X_P at
0.10% below the band floor is the single miss, and the transcribed reference misses it
too.

Across all three weathers and all thirty-three metrics the ring test reports, the open
loop goes from 41/99 to **79/99**. What is left out is not this: the dry misses past X_P
are `OperationalCostIndex` and the two sludge-production indices, and the same three
carry the rain (7.6%) and storm (1.6%) misses — [[w34-sludge-production-reads-the-windows-ends]]'s
signature, still open. Rain and storm also leave three percentiles a few tenths of a
percent outside a band those two weathers report narrowly.

`./validate.sh` and `./test-cqs.sh` both pass — 220 dimensional checks sound, 22
continuity balances closed, SHACL conforming. `cq164`, `cq177` and `cq202` were restated
over the solids profile; `cq225`, `cq226` and `cq227` are new: nothing that settles is
started at a value of its own, an outlet's settleable share comes from the feed scaled,
and its dissolved share comes from the volume itself.

One trap worth naming: the ontology is checked out twice — once standalone and once as
the super-repo's submodule — and `scripts/bsm1_protocol` defaults to the submodule copy.
A run that ignores an edit is reading the other tree; pass `--ontology` at the working
one.
