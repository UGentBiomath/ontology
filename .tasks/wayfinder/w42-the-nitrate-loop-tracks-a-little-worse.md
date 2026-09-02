# The nitrate loop tracks a little worse than the reference's

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** —
- **blocked by:** —
- **map:** [[map]]

## Question

With the probes in the loop and the tracking errors scored against the reactor's own
state — [[w40-the-scored-error-is-against-the-truth]] — the closed loop reproduces
`perf_controller.m`'s basis, and 28 of 30 controller indices land inside 3% of Matlab.
The two that do not are the nitrate loop's absolute tracking error, and they miss the
same way in every weather.

| statistic | dry | rain | storm |
| --- | --- | --- | --- |
| `MeanAbsoluteError_N` | +3.78% | +2.92% | +2.42% |
| `IntegralAbsoluteError_N` | +3.77% | +2.92% | +2.42% |
| `ErrorStandardDeviation_N` | +2.01% | +1.55% | +0.90% |
| `MaximumError_N` | +0.66% | +0.82% | −1.59% |
| `MeanAbsoluteError_COD` | +0.10% | +0.03% | −0.19% |
| `IntegralAbsoluteError_COD` | +0.10% | +0.03% | −0.19% |
| `ErrorStandardDeviation_COD` | −0.61% | −0.33% | −0.61% |
| `MaximumError_COD` | +0.77% | −0.21% | +0.11% |

The two misses are one quantity: an integral over the window and a mean over it, whose
ratio is exactly the seven days. So this is one finding, not two.

What makes it worth a ticket rather than a tolerance is the asymmetry. Every
oxygen-scale statistic sits inside 0.8% and changes sign between weathers, which is what
a numerical residual looks like. The nitrate ones are positive in all three, ordered
dry > rain > storm, and the mean and the spread move together — our nitrate loop holds
its setpoint slightly less well than the reference's, by a margin that shrinks as the
weather gets wetter.

## What the two loops do not share

- **The probe.** Nitrate: T90 = 10 min as a chain of eight lags, range 0–20 g N/m3,
  scatter 0.5 g N/m3. Oxygen: T90 = 1 min as two lags, range 0–10 g/m3, scatter
  0.25 g/m3. Eight stages at ten minutes is by far the slowest element in either loop.
- **The handle.** The nitrate loop drives the internal recycle flow, three units upstream
  of what it reads; the oxygen loop drives the transfer coefficient of the reactor it
  reads. The nitrate handle's own statistics are the *better* pair — every `_flow`
  spread and range is inside 3% while the `_perDay` ones are 12–16% out — so whatever
  this is, it does not show up the same way on the handle side.

## Leads, none of them checked

- The eight-stage constant. `c` = 11.7709 is what puts ninety percent of a step in ten
  minutes across eight stages; a chain that settles slightly too slowly would widen the
  error without biasing its sign the way a gain error would.
- The scatter's units. 2.5% of range is 0.5 on a nitrate scale quoted as N and 0.25 on an
  oxygen scale quoted as COD. A channel scaled on the wrong one of those would show on
  one loop only.
- The sampling. The reference reads its probes on a fixed interval; if the noise column
  is interpolated where it should be held, the loop sees a smoother signal than the
  reference's and tracks a different trajectory through it.

## Notes

- Not a blocker for anything. The index is gated and reports `NO` on dry weather, which
  is the finding staying visible rather than a threshold bent around it —
  [[w40-the-scored-error-is-against-the-truth]] said a miss here is a finding.
- Rain and storm already pass at 3%. Only dry weather misses, and by 0.8 of a point.
