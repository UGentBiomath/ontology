# 1. The household case adds fallback supplies the source topology does not draw

Date: 2026-09-04

## Status

Accepted

## Context

`ontology/examples/household.ttl` is authored from `household_case1.ttl` on the `main`
branch, which is the scenario specification for the case-1 house: four tanks, three
treatment units, eight usage points, and the pipes between them.

In that source topology, seven of the eight usage points have exactly one supply. Only
the bath and shower is drawn with two. Four fixtures — the bathroom sink, the washing
machine, the dishwasher and the toilet — are fed from the purified-greywater tank and
from nothing else.

A tank has a floor. At its floor it yields nothing, and a fixture supplied by it alone
stops. So on the source topology a reuse house fails closed: when the greywater runs
out, the toilet does not flush. The behaviour the household map exists to demonstrate —
a draw falling back to potable when the reclaimed water runs out — cannot occur in it,
because there is nothing to fall back to.

## Decision

The authored household case gives each of the four purified-greywater-fed fixtures a
second supply from the potable tank, ranked below the reclaimed one.

These four streams are **not in the source topology**. They are an addition made by the
authoring, on the engineering judgement that a reuse installation whose fixtures stop
when the reuse tank empties is not one that gets built.

## Consequences

The authored case is no longer a faithful transcription of `household_case1.ttl`. A
reader comparing the two files will find four streams in one and not the other, and this
record is why.

Every claim the household case makes about how often the house falls back to potable
water, and about how much potable water it uses, depends on this addition. Those numbers
describe the house as authored here, not the house as specified on `main`.

If the physical case-1 house turns out to have no potable bypass on these fixtures, this
decision is wrong and the four streams come out — along with any result that rests on
them.
