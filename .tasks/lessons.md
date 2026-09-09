
## Never restore files with `git checkout --` while work is uncommitted (2026-07-27)

Ran negative controls by mutating a `.ttl`, re-running the gate, then
`git checkout -- <file>` to restore. Three files still held uncommitted step-3
work; the checkout silently threw it away. Cost: ~20 minutes re-typing edits
whose exact text only existed in the transcript.

**Rule:** a negative control mutates a file that may be dirty, so restore from a
copy, never from git:

```bash
cp "$f" /tmp/ctl.bak ; <mutate> ; ./test-cqs.sh ; cp /tmp/ctl.bak "$f"
```

`git stash`/`git checkout` are for restoring to a *commit*, and a negative
control is not at a commit. Better still: commit the step first, then run its
controls — a green gate is a fine thing to commit before proving it can go red.

## Report findings in plain English, not in the file's own vocabulary (2026-08-04)

Closed w1 and reported it back in the notation the artifact is written in —
`wf:mappingCoefficient`, `wf:StreamKind`, "degenerate case of a flow-weighted
mixing rule". JD's reply: "English dammit!!!". The findings were right and
unreadable.

**Rule:** the ticket file, the map and the TTL carry the precise terms — that is
what they are for. The chat reply summarising them does not. Say what broke in
words a plant engineer would use: "there is no word for a place where two flows
join", not "`wf:ModelInterface` has cardinality 1 on `wf:interfaceFrom`". Name the
term once, in parentheses, only if JD will need to grep for it.

Same rule for the lead: open with what was learned, not with the commit table.

**Broken again 2026-08-25**, in a grilling round on w23 — "Q3 english dammit!".
The rule is not about *findings reports*, it is about everything JD reads in the
chat. A grilling question is the worst place to break it: he cannot answer a
question he has to decode first. Options offered in a round get stated in plant
words — "a tank that only stores, with no biology in it" — and the property names
stay in the ticket where the work happens.

## A stub that omits the axiom is pretending (2026-08-05)

Designed a forcing role borne by a time series on top of hand-typed BFO stubs
that carried labels and transitivity but no domains, ranges or disjointness.
JD's reply: "we're pretending to be BFO while not being BFO." Real BFO's
*bearer of* has range specifically-dependent-continuant, so an information
artifact can bear nothing — the design died one fact too late.

**Rule:** before designing on a stubbed external term, check the upstream
file for the axioms the stub omits — domain, range, disjointness — and treat
what's missing as unknown, not as permission. Better: import the real thing
when it's in profile (bfo-core was DL-clean all along) instead of stubbing.

## Physical edge cases don't override the modeller's convention (2026-08-07)

Proposed making `wf:AerationBasin` and `wf:AnoxicBasin` disjoint, then dropped
the axiom during the grilling on the grounds that simultaneous
nitrification–denitrification is a real operating mode. JD, after the ticket
shipped: "a tank should be either aerobic *or* anoxic at any given time."

The biology was right and the design was wrong. SND happens inside a floc; the
class is about how a vessel is operated, and in a flowsheet that is a choice
between two alternatives. An axiom that admits every physically observable case
constrains nothing.

**Rule:** when a real-world edge case argues against an axiom, say so once and
still default to the domain convention — the constraint is what earns its keep,
and JD is the one who knows which exceptions a model has to represent. Applies
with double force when the edge case is one I raised rather than one he did.

## Ground a structural claim in a rule, not in the example (2026-08-25)

Told JD in w19 that BSM1's flowsheet has no algebraic loop and therefore no
tear was needed. He pushed back: "surely flow is a symbol, and recycles through
the secondary train create at least one of them?"

The conclusion held, but the argument I gave was that BSM1 traces out acyclic —
which is an observation about one plant, and if a second plant behaved
differently the whole design would fall over. The real reason is two rulings
this project had already made: a tank's outlet composition *is* a state, so the
integrator cuts the composition cycle; and w12's flows-and-never-fractions is
what stops the flow cycle. Those make the *vocabulary* unable to express an
algebraic loop, which is a far stronger claim and also shows exactly where one
could still come from — a hand-authored expression tree.

**Rule:** when a design rests on some structure being impossible, find the rule
that forbids it. If the only evidence is that the example at hand doesn't do it,
the design is resting on luck and should say so out loud. JD's instinct for
"that sounds too convenient" has now been right twice; treat it as a prompt to
go looking for the rule, not to re-defend the example.

## Never restore with `git checkout` while work is uncommitted (2026-08-26)

Mutation-testing w25's new CQs meant breaking the graph, running the gate, and
putting the file back. The restore step was `git checkout -- <file>`, and the
files being mutated held the entire session's uncommitted authoring. The first
restore wiped it — the whole Takács rewrite and the settler's model instances,
gone in the middle of a loop that then ran six more times against a reverted
tree and reported nonsense.

It was recoverable only because the edits had been made through scripted
replacements whose text was in the session transcript, so replaying four
commands rebuilt the files exactly. Had they been hand-typed into an editor
they would have been gone.

**Rule:** `git checkout --`, `git restore`, `git stash` and `git reset` are for
reverting to a committed state, never for undoing a temporary edit. To undo a
temporary edit, copy the file first and copy it back — and verify the restore
(`diff -q`) before believing any result that followed it. Corollary: a
mutation-test loop that reports every mutation as harmless is more likely a
broken harness than seven weak tests.

## Do not assert an absence you have not searched for (2026-08-29)

Opening w34 I reported two "real gaps" the ticket had missed: that the ASM1
reactor family declared no `X_TSS`, and that the Takács family declared no
layer volume. The first was wrong. `wf:ASM1_X_TSS` had existed since w24, as a
derived symbol aggregating `wf:TSS`, with its own competency question. What was
actually missing was much smaller — the five reactors never hung it as a model
variable, so four of them were unreachable from a binding. I had grepped the
plant file and not the family instances, then reported the absence as a fact
about the ontology rather than about the file I had looked in.

JD's reply was four questions in a row asking what any of it meant, which is
what an overstated finding buys: the conversation went to repairing my framing
instead of to the decision the ticket existed to make.

**Rule:** before writing "X does not exist", grep the whole `ontology/` tree for
the term, including `tests/instances_*.ttl` — families are declared there, not
beside the plant that uses them. Then state the gap at the size it actually is.
"The symbol exists and nothing binds it" and "the symbol does not exist" call
for different work, and only one of them was true.

**Corollary:** do not open a HITL question with the findings compressed. Put the
concrete numbers and the mechanism in plain English first, and ask once the
reader has what the options are made of.

## A number about the plant is not a number about the model (2026-08-31)

Opening w36 I put the frontier to JD as five questions about where a sensor's
lag should live, and recommended stating the measuring range as a parameter of
the sensor's model family and the blower's saturation as a constant of the
controller law. He rejected the framing whole:

> "we were always making sure to split the model-side ontology and the
> real-world side ontology. Your set of questions seems to want to patch the
> real world and focus on the model, and that's wrong. hysteresis and max/min
> ranges are about a sensor, not its model"

He was right, and the check is one question: **is this measurable independently
of any model?** A response time, a measuring range, a precision, a tank volume,
a pump's capacity — yes, all of them, with a tape measure or a step test. A
lag-stage count, a settler's ten layers, ASM1's µ̂_H — no: they exist because
the equations do. The first set are qualities of the thing and belong to the
module that owns the thing; the second are the model's own.

**Rule:** before writing a number into a parameter set, ask whether the number
is true of the plant when nobody is simulating it. If it is, it belongs on the
bearer, and the parameter reaches it with `wf:representsQuantity`.

**Second rule, from the same exchange.** I proposed doing this for the
instruments only and leaving the reactor volumes where they were, on the
grounds that a plant-wide retrofit was a separate effort. JD: *"nope. If we use
real-life attributes in the models (which is super important!) we need to make
that happen now, not treat different entities differently."* A rule applied to
one kind of entity and not its neighbour is not a rule, it is an exception with
a plan attached. Land the whole domain or do not start it — the same lesson as
[[design in domains, not concepts]], reached from the other side.

**Third, on where a new term goes.** I defaulted the new quality vocabulary to
`core/`. JD was surprised, and the repo already had the answer: `sewer.ttl`
mints `wf:hasCategory` and `wf:hasDefect` for conduits, `treatment.ttl` mints
`wf:hasStage` for process units. The module that owns the bearer owns the link.
Core keeps only what a volume, a diameter and a response time genuinely share —
here, one relation from a quality to its magnitude. A generic property with
domain "material entity" and range "quality" would have been an alias of
`obo:BFO_0000196` carrying no constraint, which is code for nothing.

## A "task" ticket that still names terms is a design ticket (2026-09-03)

Took h3 on the household map, saw `wayfinder:task` and "Settled 2026-09-02" in the
body, and built the whole thing AFK — five terms minted, defined, aligned, tested.
JD: *"I don't like that you went ahead and coded instead of asking and grilling…
you went ahead and steamrolled over all that."* What he would have said in the
round I skipped: greywater and blackwater are also separable by the pollutant
concentrations they carry, and those ranges are what permits and legislation are
written against — a whole axis the labels I wrote have no room for.

The map does license execution. It licenses building a design that is settled; it
does not license settling one. The ticket's own leftovers list gave the game away —
"the roster's exact membership and definitions" is the design, not the cleanup after
it.

**Rule:** before running a ticket AFK, read what it says is *left*, not what it says
is settled. If anything left names a term, writes a definition, or decides what a
term's content is, it is a grilling ticket wearing the wrong label. Re-type it and
ask. The type on the ticket is a claim about the work; the leftovers list is the
evidence, and the evidence wins.

Corollary for the file this lands in: a draft built before the round is an artifact
to react to, not an answer. Say so, leave it uncommitted, and open the round.

## A SHACL constraint's `$this` does not reach inside a UNION (2026-09-03)

h12's spread shapes were written with `{ ... } UNION { ... }` inside `sh:select`.
Both passed the main audit and one silently failed its negative fixture: pyshacl
binds `$this` through rdflib's `initBindings`, and rdflib does not propagate an
initial binding into UNION branches. The branch matches nothing, the constraint
returns no rows, and the shape conforms on data it was written to reject. The
sibling shape *did* fire — for the wrong reason, because its UNION bound loose
variables from anywhere in the graph while the real test sat in an outer
`FILTER NOT EXISTS`.

**Rule:** never put `$this` inside a UNION in `sh:select`. Split the disjunction
into two `sh:sparql` constraints on the same node shape — the report then still
names that shape, which `sh:property` with a blank-node property shape does not,
and `support/negatives.py` matches on the named shape.

Corollary: a shape with no negative fixture is an untested shape. The main audit
proves only that committed data conforms, which a constraint matching nothing
also achieves.

## An ontology question is never one use case's question (2026-09-04)

Opening h5's round, I framed the whole design around the three units the house
happens to contain — a family per unit type, symbols named after MBR and RO.
JD: "this is an ontology design question. Whatever we come up with has to be
readily applied to all the process units we've defined so far, NOT just this use
case." `domain/treatment.ttl` carries thirteen process-unit classes; a design
that fits three of them is a case study wearing an ontology's clothes.

**Rule:** before proposing any term that a use case motivated, list every class
already in the ontology the term would have to serve, and test the proposal
against the awkward ones — a UV reactor and a stripping tower break a "removal
fraction" that a membrane makes look obvious. If the design only works for the
units in front of you, it is the wrong design, however well it runs.

Corollary: the generalisation is usually already carved somewhere in the
ontology. `core/process.ttl` had separated separation from conversion from mass
transfer, and every unit class already declares which it enacts — the axis the
answer needed was sitting there before the question was asked.

## Plain English in the reply, always (2026-09-04)

Same round: the questions went out packed with CURIEs and internal term names.
JD: "ENGLISH PLEASE." A grilling round is read by a person deciding something,
not by a reasoner.

**Rule:** the reply names things the way an engineer says them out loud — "the
fraction of solids a clarifier captures", not the symbol that will hold it. The
CURIEs go in the files where they belong. This is `feedback_plain_english_reporting`
and it applies to grilling rounds hardest, because that is where the temptation
to show the design is strongest.

## SHACL-SPARQL forbids VALUES, and an aborted run is not a conformance result (2026-09-04)

h5's three removal constraints were written with `VALUES ?symbol { ... }` to pick
out the two symbols a removal can be for. SHACL-SPARQL bans the VALUES clause
outright. pyshacl aborts the *entire* validation run with "A SPARQL Constraint
must not contain a VALUES clause" — not just the offending shape — so every
other shape stops being checked. The exit code was right; the report was not.
It said `SHACL conformance: FAIL` with that one line of prose where the
conformance report belongs, which reads like data violating a shape when in
fact no shape ran at all.

**Rule:** never write VALUES in a `sh:select`. Use `FILTER (?x IN (a, b))`.
The harness now separates the two: `support/audit.py` reports `DID NOT RUN`
and fails when pyshacl returns an exception in place of a report graph, or when
the shapes graph declares no node shape, and `support/negatives.py` says
"validation aborted" instead of crashing.

Sits alongside the UNION lesson above: both are ways a shape can look right,
report nothing, and be mistaken for a pass.

## Recommend a form the sources can actually fill (2026-09-04)

h4's grilling recommended modelling a fixture as adding a load over its feed
rather than fixing an outlet composition, because only the added-load form lets a
constituent accumulate around a reuse loop. The argument was sound about the
physics and never checked the data. JD: "how do you get the volumes for the
loads??" A load needs a per-use volume the characterization literature mostly
does not report, and h15 had already said so in the file the recommendation was
built on.

**Rule:** before recommending a shape, ask what has to be true of the numbers to
populate it, and check the research already in hand for whether they exist. A form
the sources cannot fill is not a better model, it is an empty one.

## A settled decision can be reopened when what it rested on changed (2026-09-04)

The same round proposed a property chain to make h5's class-side arrow reach a
roster of individuals, rather than reopening the 2026-09-02 call that made usage
point kinds individuals. JD: "I would rather we have a consistent method of
reaching values, so if that means turning kinds into classes I don't really mind,
UNLESS you can explain to me that the drawback would be large." There was no large
drawback: the reasoning for individuals came from `wf:StreamKind`, which is
*pointed at* by a property, and it had stopped applying the day a kind started
carrying numbers.

**Rule:** when a settled decision forces a mechanism that exists nowhere else,
check what the decision rested on before building the mechanism. Two ways of
reaching the same thing is a worse cost than one reversal.

## A harness that changes the system it measures measures nothing (2026-09-07)

Chasing a 17.6-minute SHACL gate, I attributed the cost per shape *file* by
deactivating the other shapes and timing each file alone. The numbers looked
decisive (`time-shapes.ttl` 78.3s, `treatment-shapes.ttl` 11.2s) and were
worthless: four of the thirteen files errored out on an unresolved prefix and
never ran a constraint at all, and deactivation moved where the remaining cost
landed. I reported those numbers and started planning rewrites on them. Timing
every shape in one *unmodified* run put 983 of 1084 seconds in a single shape
that the per-file attribution had ranked mid-pack.

**Rule:** to attribute cost inside a system, instrument the real run and let the
whole thing execute — patch a timer around the unit, don't remove its siblings.
If the harness must disable, skip or stub anything to get its numbers, the
numbers describe the harness. And check the harness's own error output before
reading its results: a unit that crashed early looks exactly like a fast one.

## An extraction that matches nothing reports nothing (2026-09-07)

The batched harness meant to mutation-verify `cq303`-`cq309` pulled each CQ's
verdict out of the audit report by grepping for `PASS` and `FAIL`. `audit.py`
writes neither near a competency question — it writes a ✅ or ❌ bullet naming
the query file. Every mutation ran, every extraction matched zero lines, and
the harness printed a clean sheet. Seven unverified CQs looked verified.

**Rule:** before trusting a harness that parses another tool's output, run the
tool once and check the pattern against its real text. A parser that finds
nothing is indistinguishable from a run that found nothing wrong, so make the
harness fail loudly when a match count is zero rather than reporting the empty
result. Same family as the two above: a check that never ran reads as a pass.

## A pinned submodule is not the checkout you are editing (2026-09-07)

`WaterFRAME/tests/conftest.py` defaults its ontology root to `WaterFRAME/ontology`,
which is a git submodule pinned 29 commits behind `newstart`. Every run of the
pipeline suite in this session read that pin rather than the checkout being edited.
The first run failed one test and I read the failure as caused by my own change; it
was the pinned ontology disagreeing with a golden fixture generated from a newer one.
Under the pin the suite reports `45 passed, 19 skipped` — the skips are the tank,
priority and rationing tests, whose examples do not exist at that commit. Against the
real checkout it is `67 passed`.

**Rule:** run the pipeline suite as
`WATERFRAME_ONTOLOGY=<the ontology checkout> uv run pytest tests`, and read the skip
count before believing a green line — nineteen silent skips is what a wrong root looks
like. When a test fails right after an edit, check what the test actually loaded before
attributing the failure to the edit.

## Fit the term to the claim, not to the mechanism (2026-09-08)

Grilling h32, I recommended declaring the household's four tracked substances as
`wf:UntrackedSymbol`. Its definition is "a symbol whose quantity the model family
neither solves for, is supplied with, nor computes" — and every tank in the house
integrates COD mass, so the family does solve for it. The term fit the *mechanism*
I had found (nothing in the vocabulary declares those names today) rather than the
*claim* being made (these are the substances the house carries). JD rejected it on
sight: "why do the substances we are TRACKING have to be defined as UNTRACKED".

The forced fit was a symptom. The real state of the graph is that `wf:quantifies`
links a measurement parameter to a substance in `domain/qualities.ttl` and nowhere
else, so no model symbol anywhere says what it is a quantity of. Every candidate
answer I generated was a way around that absence.

**Rule:** when no existing term fits a design without stretching its definition,
the missing term is the finding — say so and check whether a domain is absent,
rather than nominating the nearest term and defending the stretch. Read the
candidate's definition back against the claim before recommending it: if the
definition has to be widened for the recommendation to be true, it is the wrong
term.

## Explain in the domain expert's words, not the pipeline's (2026-09-08)

The same round put "component", "symbol", "coordinate", "conservative", "slot" and
"aggregate totals across the five join families" into questions meant to elicit a
design decision. All six are internal pipeline vocabulary; JD is the water engineer
this ontology is for, and the reply was "WHAT THE FUCK DOES EACH OF THEM MEAN".

**Rule:** a question put to JD is written in the domain's words. Internal names are
either replaced by what they mean or defined in one line before first use, and any
cost quoted for a decision says what someone would actually have to do. The CURIEs
stay in the files.

Repeated the same day in a new surface: a question built on "cq286's second UNION
branch dies once a family is narrowed by a kind" — no pipeline jargon in it at all,
and still unreadable, because it assumed the reader had the query open. The reply
was "no idea what the hell you're talking about". A question that cites a file's
internals is asking JD to go read that file first.

**Also:** name the situation in the world before naming what stands for it. The
version that worked opened with what was actually there — two published claims
about greywater COD that disagree, and a test whose whole job is to show both —
and only then asked where they should hang.

## The pipeline suite reads a pinned submodule, not the checkout you edited

`WaterFRAME/waterframe/`'s tests read `ontology/` as a git submodule, pinned to a
SHA that is usually far behind the branch being worked on — 71 commits behind on
2026-09-08. Running `uv run pytest tests/` there tests the ontology as it was, not
as it is, and the failures that produces look exactly like breakage from the change
just made.

`tests/conftest.py` already parameterises this. Always run it as:

```sh
WATERFRAME_ONTOLOGY=/path/to/ontology/checkout uv run pytest tests/
```

Read the conftest before concluding a test harness cannot see your work. The knob
was there; a whole baseline run was spent proving a stale pin was stale.

## A partial grep makes a confident claim about the whole tree

In h32 I wrote that only `models/asm1.ttl` and `models/two-film.ttl` declare
processes, having grepped `ontology/models/` and `ontology/domain/` and nothing
else. `ontology/examples/minimal-plant.ttl` declares a teaching family of its own.
That claim was the entire basis for calling a `roster()` change behaviour-preserving,
and the pipeline suite came back 13-red on the minimal plant.

The existing lesson covers "term X is missing". This is its mirror — "nothing else
does X" — and it fails the same way. Both need `grep -rln <term> ontology/` over the
whole tree, never a hand-listed set of directories.

## A comment in the file is not a constraint from the domain

In h34 I found that `wf:FixedCompositionSource` declares no inlet composition, and
`domain/premise.ttl` says a constituent no unit removes therefore cannot accumulate
around a reuse loop "in this family". I took that as a fixed point and spent a whole
round of questions designing around it — where to record that a fixture cannot pass a
substance through, which check should block on it, which ticket should inherit it.

JD: "saying it takes in greywater was just a very convenient shorthand for designing
systems. I have no clue when it became a God directive."

The comment was a modelling convenience someone wrote down, and a convenience that
makes the model unusable is a bug in the convenience. The right move was one question
earlier: why does this family have no inlet composition, and what does adding one cost?

**How to apply:** when a design keeps bending around one stated limitation, put the
limitation itself on the frontier before designing around it. A `##` block comment
records a past decision, and past decisions are exactly what a wayfinder ticket is
allowed to reopen. Ask what it costs to lift before asking who inherits the damage.

## A number chosen from the example is not a design

In h26 the walk from a fixture back through its supply junctions could not be written as
a property path. I recommended bounding it — three junctions, four supplies — and shipping
a shape that enforced the bound, on the ground that the house needs at most two.

JD: "the problem is that there is no obvious number at which to put the bound. We want
this ontology to be general-purpose, not be fitted to the household example."

The bound was not a fact about preference among water supplies; it was the household case
read back as a rule. The general mechanism existed and was cheap — a recursive
`sh:SPARQLRule` under `iterate_rules`, one keyword the harness already accepts — and I
had stopped looking because "SPARQL cannot express this" had been written down in the
ticket. It was true of property paths and false of the harness.

**How to apply:** when a recommendation's constant comes from the worked example rather
than from the domain, it is not a decision, and offering it as one costs a round. Before
accepting an expressiveness limit, check what the harness actually runs — this repo
reasons with owlrl and derives with pyshacl rules, and those three have different
ceilings.

## The tool that printed a generated file is part of the deliverable

`ontology/examples/household.ttl` is 3200 lines of mechanical repetition, so I wrote a
generator and headed its docstring "Throwaway: the .ttl is the artefact, this is the
typing that produced it."

JD: "don't throw away the generator when you are done, I think it might come in handy to
generate alternate layouts!"

The generator holds the house's layout as tables — vessels, fixtures, junctions, rationing
chains, switches. That is the design; the Turtle is one printing of it. Discarding it
would have left the repository with the output and no way back to the input, and an
alternate topology would have meant hand-editing 3200 lines.

**How to apply:** when a file is generated because it is too repetitive to hand-write, the
generator lands in the repository with it, and the same comment-hygiene rules apply to its
docstring. Ask whether the input to the generation is a thing someone would want to change
again — for a topology, a parameter sweep or a table of instances, it always is.

## Python in this repository is run through uv, never as `python3`

A probe script invoked as `python3 probe.py` was blocked by a hook: "use uv/uvx instead."
Every gate and harness in the repository already runs that way — `validate.sh`,
`test-cqs.sh` and `support/*.py` are PEP 723 scripts with inline dependencies — so a bare
interpreter is reading a different environment from the one the gates read.

**How to apply:** `uv run python` for a throwaway probe, `uv run pytest` for tests,
`uv run <script>.py` for anything under `support/`. There is no case for `python3` here.
