# TASKS-v0.48-EXECUTION.md — a refutation test without a direction

## Runbook amendments

None at authoring. Codex appends `Step N — <what changed> — <ISO date>` here
before committing any change to a step's **Objective**, **Acceptance criteria**,
or **Done when** text. Nothing else in this file requires disclosure.

---

## Reviewer error recorded first

The v0.47 runbook's §6 trajectory table reported a single stop-fire cycle in four
of its five rows where the two band endpoints produce a two-cycle range. The
adjacent "entering tree over" column showed those ranges correctly — **v0.49–v0.50**,
**v0.58–v0.59**, **v0.51–v0.52**, **v0.54–v0.55** — and the column a reader acts on
collapsed each one without saying so. Codex executed all four as ranges:
**v0.48–v0.49**, **v0.57–v0.58**, **v0.50–v0.51**, **v0.53–v0.54**.

Three collapses took the earlier endpoint. The reservoir row took the **later** one,
reporting **v0.49** when the band also permits **v0.48**. That is C55's own falsifier —
"any form under which a reader acting on the reported cycle first meets the stop
condition in an earlier one" — fired in the row describing the most aggressive draw, by
the runbook that wrote the falsifier one section earlier. DR71 corrects it. No Codex
error is implicated; Step 3's executed record was right where §6 was wrong.


## 0. Why this cycle exists

Entering ceiling runway is **72,470 bytes**, or **0.34 high-water cycles**. The series
is **0.76 → 0.68 → 0.67 → 0.49 → 0.34**: a second consecutive record low.

It is also the least decision-relevant number here, per F3: the entering tree is the
within-cycle peak, activation returns **81,854 bytes**, and the projection is driven by
non-cycle growth, which the pair term does not enter. What moved is the growth basis
itself — F1 and F2. Corrected, one stage for every term:

| | export ceiling | `STATE.md` boundary |
|---|---|---|
| stop fires, no lever | **v0.50** | **v0.51** |
| stop fires, reservoir spent | **v0.49** | — |
| stop fires, one-time grants | **v0.57–v0.58** | **v0.53–v0.54** |

**The export ceiling still binds with no lever; `STATE.md` still binds once levers are
pulled.** Neither side moved; the basis beneath both did. Five cycles have measured this
and executed no lever, and the no-lever stop is two cycles out. This runbook corrects
the basis, re-derives every quantity, and executes none of them.


## 1. Findings carried in

Priority is blast radius, not effort.

| # | Priority | Finding |
|---|---|---|
| F1 | **blocking-risk** | The realized v0.47 non-cycle term is **29,223**, not the **30,425** the handoff carries. Audit-child to audit-child: net **+34,016**, pair transform **+4,793** (v0.45 pair out at **−72,126**, v0.47 pair in at **+76,919**), leaving **+29,223** — below C57's band **30,425–31,420**, so its stated falsifier has fired. The closing record was correct: the term is not measurable until the audit child exists. The carry is the defect. Corrected band: **29,223–31,332**. |
| F2 | **blocking-risk** | C57's min-max band is a refutation test with no direction, applied to a monotone series. Export terms **31,420 → 31,332 → 30,425 → 29,223** decline every cycle, so each new term falls below the floor and forces "recomputation" by construction — the defect v0.47's F7 diagnosed in C49's two-term band, reproduced at width three. Direction carries the safety content: *above* the band the stop is earlier than projected, *below* it is later. Treating both as one event leaves the governed row unable to distinguish being safely wrong from dangerously wrong. C61 replaces it. |
| F3 | **major** | Entering and operating position diverge by more than the runway itself. Entering runway is **72,470 bytes / 0.34 high-water cycles**; activation removes the v0.46 pair at **−81,854**, a credit larger than that whole runway. A reader acting on **0.34** concludes the project is inside one cycle of a hard stop. It is not, and the projection — which excludes the oscillating pair term — is unchanged at **v0.50**. Both are true and both must be carried. |
| F4 | **major** | The lever set fell to **232,356** and the attention gap *widened* to **125,786** from **103,821** at the v0.47 release parent. H fell **81,854 → 76,919**, tracking the prior pair; E at **84,896** and J at **70,541** reproduce for a fourth cycle, both regions historical and stage-stable. The set measures **257,079 → 230,214 → 227,563 → 237,291 → 232,356**: a fifth cycle in which no combination clears attention. |
| F5 | **major** | Five cycles of capacity accounting have executed no lever. Grants E, G, H, J, and K have been dormant since first offered, and the no-lever stop is now **v0.49–v0.50**. The only term this runbook's own discipline controls is the cycle-document pair, bounded at **39,180 bytes** across all future cycles combined. This runbook is authored above v0.47's **45,197-byte** blob, so it spends part of that bound rather than returning any; ACTIVATE measures its exact size and H10 the consequence. Every other lever needs a grant. |
| F6 | **major** | `STATE.md` supplied **94.9%** of non-cycle growth, a fourth consecutive rise after 83.8%, 92.7%, 93.4%. The residue fell to **1,504**: **5,102 → 2,283 → 2,002 → 1,504**, four monotone declines. C59 declined a floor on three observations; the fourth is the observation it said it lacked. |
| F7 | **minor** | Six grant-eligible release tags stand behind the publication gate — `v0.17.9` through `v0.17.14` — with `v0.17.6` separately and permanently withheld. The v0.47 release parent is **118** first-parent commits beyond published `main`, so the entering audit child is expected at **120**, up from 102: one tag and ~18 commits per closed cycle, holding steady. |
| F8 | informational | The audit-child reconciliation holds a fifth consecutive time with an identical split: the delivered export exceeds the recorded closing tree by **669 bytes** — **537** of `STATE.md` audit paragraph plus **132** of audit line in the closing progress record, zero residue. Five identical splits describe a template; nothing in the tree pins one. |


## 2. Grants — exact required content, all five dormant

None is assumed, implied, or partially in force. Each is in force only when the
operator has issued it with at least the content below; Codex records the text verbatim
before the gated step runs. Any one may be issued alone, any subset in a single message;
every absent block is not-granted, never implied. Each grant states **what it removes**,
not a byte figure; Step 3 measures every quantity at the entering tree per DR75.

### Grant E — second `STATE.md` archival

> Authorize a second structural archival of `STATE.md`: move the closed-cycle
> records through v0.38 into a new append-only file under `docs/state-archive/`,
> pin it at `structural` grade in the protected manifest, and leave the status
> header and the v0.39-forward records in place. No other byte moves.

Removes the region between the first v0.38 record and the permanent-tail marker. The
only one-time grant touching both governed boundaries, so the only one changing which
boundary binds.

### Grant G — publish `main` and the withheld release tags

> Authorize publishing, once, non-force and atomically: `origin` `main`
> fast-forward to the exact v0.47 audit child, and annotated tags `v0.17.9`,
> `v0.17.10`, `v0.17.11`, `v0.17.12`, `v0.17.13`, and `v0.17.14`, each at its
> verified local object. No other ref moves, and `v0.17.6` stays withheld.

Repairs F7; the only grant removing nothing from the export. Ref identities are
authoring-time hypotheses; Codex re-measures every object immediately before any push,
and a grant does not transfer to different objects.

### Grant H — review retention depth of one cycle

> Authorize reducing the accepted review-export retention depth from two cycles
> to one, retaining only the active cycle's documents. The 3,000,000-byte ceiling
> and the 197,953-byte cycle-document boundary are both unchanged.

Removes the immediately prior cycle's runbook and progress record. The boundary clause is
explicit because **197,953** was derived under a depth-2 retained set; per DR74 it does
not move if the depth changes, only becomes slacker.

### Grant J — `CHANGELOG.md` structural archival

> Authorize a structural archival of `CHANGELOG.md`: move the release entries
> from `v0.17.0` backward into a new append-only file under
> `docs/state-archive/`, pin it at `structural` grade in the protected manifest,
> and leave the document header, the Unreleased section, and the v0.17.1-forward
> entries in place. No other byte moves.

`changelog_version()` reads only the first `## vX.Y.Z` heading, so release authority
survives the move; the archive directory is already excluded through the manifest-derived
structural class.

### Grant K — standing `STATE.md` archival authorization

> Authorize, as a standing rule rather than a single act, that at each cycle's
> R-CLOSE `STATE.md` records for cycles closed more than six cycles before the
> active cycle are moved into an append-only file under `docs/state-archive/`
> and pinned at `structural` grade, with the status header and the permanent
> tail untouched. This standing authorization covers only that rule; every
> other structural-archive write remains ask-first, and the 3,000,000-byte
> ceiling is unchanged.

The only grant that changes the slope rather than the level; per F6 `STATE.md` supplied
**94.9%** of non-cycle growth. It is also the only one moving an ask-first boundary, and
does so by the operator's own act rather than a cycle widening its own authority. The
six-cycle depth is the reviewer's proposal, not a measurement; C64 settles it.


## 3. Decisions taken — do not re-litigate

If a measurement refutes a stated basis, record the refutation, stop that step,
continue with the rest, and surface it at handoff.

### DR71 — a projected cycle derived from a band is reported as the range the band produces

Per the reviewer error. When two growth endpoints yield two cycles, both are reported,
in the same form, in every column naming a cycle; a single value is written only when
the endpoints agree. Collapsing a range silently publishes a confidence the inputs do
not support and invites a reader to plan against a cycle the basis already permits to
be earlier.

### DR72 — a term measurable only at a later tree is corrected forward at that tree

Per F1. A closing record that could not have measured a term is not wrong and is not
edited. The correction is a new dated observation at the first tree where the term
exists, naming the superseded figure, the stage that produced it, and the same-kind
result. A handoff carrying the prior cycle's figure into the slot where this cycle's
now exists is the defect, corrected forward like any other.

### DR73 — a refutation test over a directional boundary declares its direction

The general form of F2. Any falsifier guarding a projection toward a ceiling states
which side is unsafe and what each side obliges. A test firing identically in both
directions reports its own update schedule, not a refutation.

### DR74 — no accepted boundary or ceiling moves in this cycle

DR67 unchanged. The 3,000,000-byte export ceiling, the 453,741-byte `STATE.md`
boundary, the 1,048,576-byte manifest boundary, and the 197,953-byte cycle-document
boundary each stand. Raising a boundary because the thing it bounds grew is the
prohibited shape at every one, and the shape a cycle at 0.34 high-water cycles is most
tempted by.

### DR75 — lever quantities are re-derived every cycle and every stage

DR68 unchanged. No lever figure, pair figure, growth term, or document size enters a
governed row, a grant, or an acceptance criterion by being copied from a prior cycle
**or from an earlier stage of this cycle**.

### DR76 — the version disposition rule, carried unchanged

Patch unless the cycle ships a new route or an observable public surface. R15's public
response-domain comparison is the executable authority.

### DR77 — the close defaults to unpublished-local

Absent Grant G the cycle closes as a tagged local release with no push, as v0.42
through v0.47 did. The default is not a failure state and requires no operator
contact. Codex records the tag count and commit distance standing behind the gate.


## 4. Retained gate and stop conditions

The full local gate, both Python populations, golden, the registered invariant
self-test, `checklist-audit`, `version-check`, `export-check`, and `cycle-check` all
run as before. None is relaxed.

Stop the affected step, record, and continue elsewhere when any of these hold:

- Any lever or growth term, measured at the entering tree, differs from §6 by more than
  1%. The measurement governs and this document is corrected.
- `export-check` reports the export at or above 3,000,000 bytes at any point. A hard stop
  for the cycle, not the step: nothing else commits until the export is back under the
  ceiling. It runs and is recorded at every implementation commit, not only where a step
  names it.
- `STATE.md` reaches its governed artifact byte boundary.
- The retained cycle-document set reaches its governed boundary before Step 7.
- A remote ref named by Grant G already exists, or resolves to an object other than
  the one measured immediately beforehand.
- `git status --porcelain` reports any untracked path outside the activation window
  described in E0.
- Any protected byte, closed-cycle record, observation, or fixture differs from its
  pinned or committed state.


## 5. Codex-owned determinations

Each is decided and recorded by Codex with its basis and the observation that would
have changed it. None is routed to the operator.

### C61 — the growth basis, made directional

Per F1, F2, and DR73. Codex determines one rule covering both boundaries and states, as
part of it, which side is unsafe and what each obliges: a term above the basis moves the
stop earlier and requires the governed row recomputed before the cycle closes; a term
below moves it later and is an update. Window, length, and retirement rule are Codex's
to set; four adjacent terms now exist for each boundary. Falsifier: any rule under which
a term above and a term below produce the same recorded obligation, or under which the
reported cycle can be earlier than the rule's own unsafe endpoint.

### C62 — the reservoir under a set that turns over

C56 established the reservoir as a once-only bound subtracted from no-lever headroom,
because the cycle-document component is permanently capped at **197,953**. That reasoning
survives the set turning over each cycle; the figure does not. The bound is **39,180** at
this entering tree, not v0.47's 43,973 or 51,003. Codex re-derives it at each stage it
reports and determines whether the subtraction is reported once or per stage. Falsifier:
a reservoir figure carried across stages, or a treatment under which spending it in full
does not move the projected cycle.

### C63 — whether the residue supports a floor at four observations

Per F6 the residue is **5,102 → 2,283 → 2,002 → 1,504**, four monotone declines; C59
declined a floor on three. Codex determines whether four support one, and if so what it
is and what would refute it. Falsifier: a claimed floor below a figure the series has
already produced, or a refusal not stating how many observations would suffice.

### C64 — the archival depth in Grant K, if issued

Six cycles is the reviewer's proposal. Codex determines the depth that leaves
`STATE.md` approximately steady at measured growth while keeping every section
reference resolvable and the permanent tail intact. Falsifier: a depth at which the
first application moves a record a live reference still needs, or at which State
continues to grow across three consecutive cycles.

### C65 — how the entering peak and the operating position are both reported

Per F3. The entering tree is the within-cycle peak and this cycle's activation credit
exceeds the entering runway. Codex determines how the governed row carries both without
either reading as the whole picture: which leads, which stage each is measured at, and
what a reader does with the difference. Falsifier: any form under which a reader takes
the entering figure for the operating one, or the activation credit reads as recurring
relief.

### C66 — anything E0 surfaces

A refuted entering hypothesis is a finding with a determination attached, not an
obstacle to route around.


## 6. The arithmetic, stated once

Ceiling **3,000,000**. Denominator **215,306**. Attention boundary **2,569,388**.
Entering export **2,927,530**, of which **158,773** is the retained cycle-document
set. Runway **72,470 bytes / 2.42% / 0.34 high-water cycles**; **358,142 above**
attention. `STATE.md` is **366,407 / 453,741**, leaving **87,334**. The retained set
leaves **39,180** against its **197,953** boundary.

**What v0.47 did.** Audit-child to audit-child, the convention under which v0.44 through
v0.46 each reproduce exactly. Prior terms appear as series in F2 and F6.

| Term | v0.46 | v0.47 |
|---|---:|---:|
| net export change | +37,502 | **+34,016** |
| retained-pair transform | +7,077 | **+4,793** |
| non-cycle growth | +30,425 | **+29,223** |
| — of which `STATE.md` | +28,423 | **+27,719** |
| — of which everything else | +2,002 | **+1,504** |
| `STATE.md` share of non-cycle | 93.4% | **94.9%** |

The transform is the v0.45 pair leaving at **−72,126** against the v0.47 pair entering at
**+76,919**. Per F1, **29,223** is the term C57's band excludes and the handoff's
**30,425** predates.

**The activation transform.** Depth 2 changes the retained set from the v0.46 and
v0.47 pairs to the v0.47 and v0.48 pairs.

| Term | Bytes |
|---|---|
| entering export | 2,927,530 |
| v0.46 pair leaves at activation | −81,854 |
| this runbook's authored blob enters | measured at ACTIVATE |
| initial `PROGRESS-v0.48.md` enters | measured at ACTIVATE |
| other activation export change | measured at ACTIVATE |

Per DR75 the last three terms are not carried from v0.47's values. Per F3 the credit
is larger than the entering runway and is not recurring relief; Step 3 records the
post-activation position beside the entering one.

**The levers, as constructions.** Re-derived at the entering tree. E and J reproduce
their prior figures because their regions are historical, new records enter above
them, and the permanent tail is byte-stable at **43,964**; H does not, because it
tracks the prior pair.

| Grant | Removes | Measured |
|---|---|---|
| E | `STATE.md` byte 237,547 to the permanent-tail marker at 322,443 | 84,896 |
| H | the v0.47 runbook and progress record | 76,919 |
| J | `CHANGELOG.md` byte 19,817 through end of file | 70,541 |
| E + H + J | | 232,356 |
| K | recurring, ≈ one cycle of `STATE.md` records | ≈27,719 per cycle |

Applied in full at the entering tree the export becomes **2,695,174** — still
**125,786 above** attention, leaving **304,826 bytes / 1.42 high-water cycles** below
the ceiling. There is therefore no positive attention allowance at any stage this
cycle: **125,787 bytes** would still have to come out to end strictly below it.

**The trajectory, per boundary, both conventions.** `active + ceil((boundary − base)
/ growth)` names the cycle whose *entering tree* is over; the stop fires one cycle
earlier. Per DR71 every cycle the band produces is reported. Export growth is the
corrected adjacent band **29,223–31,332**, State growth **27,719–29,049**. Every base
is measured at the entering tree.

| Boundary | Policy | Base | Headroom | Growth | Entering tree over | Stop fires |
|---|---|---:|---:|---:|---:|---:|
| export ceiling | no lever | 2,927,530 | 72,470 | 29,223–31,332 | v0.51 | **v0.50** |
| export ceiling | no lever, reservoir spent | 2,927,530 | 33,290 | 29,223–31,332 | v0.50 | **v0.49** |
| export ceiling | E + H + J | 2,695,174 | 304,826 | 29,223–31,332 | v0.58–v0.59 | **v0.57–v0.58** |
| `STATE.md` boundary | no lever | 366,407 | 87,334 | 27,719–29,049 | v0.52 | **v0.51** |
| `STATE.md` boundary | Grant E | 281,511 | 172,230 | 27,719–29,049 | v0.54–v0.55 | **v0.53–v0.54** |

The reservoir row subtracts the **39,180-byte** cycle-document headroom from export
headroom; it is a bound, not a forecast, and C62 settles how it is reported.

**Binding constraint: the export ceiling with no lever, `STATE.md` with the one-time
grants.** Unchanged from v0.47. Which is closer is not a property of the system; it is
the answer to a comparison whose inputs a grant changes.

E0 and Step 3 settle every figure here against the entering tree. Their
command-backed records, not appearance in this section, establish the results.


## 7. Dependency gates

- Grant H applies at Step 2 and only there, because the retention depth governs what
  Step 7's export measures.
- Grant E changes both governed bases in §6, so its outcome is settled before the
  closing capacity report is assembled. Grant K's standing rule, if issued, applies from
  this cycle's R-CLOSE forward and its first application is recorded as a first
  application, not as routine.
- Step 6 runs only if Step 7 will produce a release parent requiring hosted evidence.


## Declared scope

The standing always-allowed set remains `STATE.md`, this runbook, and
`docs/cycles/PROGRESS-v0.48.md`. Release-authority precedence applies only at
R-CLOSE. Every pattern is a literal repository glob.

| Scope class | Path or value |
|---|---|
| `scope_version` | `1` |
| `disposition_intent` | `release` |
| `allow` | `AGENTS.md` |
| `allow` | `ARCHITECTURE.md` |
| `allow` | `docs/*.md` |
| `allow` | `tools/cycle_check.py` |
| `allow` | `tools/export_check.py` |
| `allow` | `tools/invariant_scan.py` |
| `allow` | `tools/version_check.py` |
| `allow` | `tools/checklist_audit.py` |
| `allow` | `config/invariant-rules.json` |
| `allow` | `config/checklist-exemptions.json` |
| `allow` | `config/protected-artifacts.json` |
| `allow` | `docs/state-archive/**` |
| `allow` | `shell/tests/**` |
| `allow` | `repomix.config.json` |
| `allow` | `run` |
| `forbid` | `tools/model_profiles.py` |
| `forbid` | `tools/evidence_artifacts.py` |
| `forbid` | `tools/domain_manifest.py` |
| `forbid` | `tools/audit_deferred.py` |
| `forbid` | `tools/progress_check.py` |
| `forbid` | `.github/workflows/**` |
| `forbid` | `config/core.json` |
| `forbid` | `config/entities.json` |
| `forbid` | `config/schedule.json` |
| `forbid` | `config/subscriptions*.json` |
| `forbid` | `observations/**` |
| `forbid` | `fixtures/**` |
| `forbid` | `crates/**` |
| `forbid` | `apps/**` |
| `forbid` | `docs/cycles/**` |
| `release_authority` | `Cargo.toml` |
| `release_authority` | `Cargo.lock` |
| `release_authority` | `crates/*/Cargo.toml` |
| `release_authority` | `apps/*/Cargo.toml` |
| `release_authority` | `shell/intel_shell/__init__.py` |
| `release_authority` | `shell/intel_shell/app.py` |
| `release_authority` | `CHANGELOG.md` |
| `release_authority` | `README.md` |

`docs/*.md` does not cross a path separator, so it reaches `docs/DEFERRED.md` and
`docs/intel-platform-OPERATIONS.md` while `docs/cycles/**` and `docs/state-archive/**`
stay governed by their own rows. `docs/state-archive/**` and
`config/protected-artifacts.json` are touched only by Step 4 under Grant E, J, or K.
`CHANGELOG.md` is reachable at R-CLOSE by release-authority precedence and at Step 4
under Grant J. This runbook and `PROGRESS-v0.48.md` reach the worktree through the
standing status set, consulted before forbid.

---

## ACTIVATE

Ordered. The first action is not the declaration.

1. Fill every observation cell in `docs/DEFERRED.md` from measurement, in the
   worktree, before the activation commit. Advance
   `- **Ledger observation cycle:**` to `v0.48` and the update date. Per the
   registered stale-cycle mutation an unchanged carry-forward is rejected; discharge
   it by measuring, never by relaxing the check.
2. Correct the Review-export capacity row per DR72 in the same pass: a new dated
   v0.48 observation naming the superseded **30,425-byte** non-cycle term, the stage
   that produced it, and the realized **29,223**. Subject and trigger cells do not
   move.
3. Move the `AGENTS.md` active-cycle declaration to v0.48, keeping every
   cycle-specific path above the `## 0.` boundary; create
   `docs/cycles/PROGRESS-v0.48.md`; commit this runbook.
4. Advance the review retention pattern through the derived value for the depth
   currently accepted. Grant H changes the depth only at Step 2, never here. A
   disagreement between the derived value and `repomix.config.json` is the finding —
   record it before changing either side.
5. Measure the export immediately after the activation commit and record the
   retention shift as an observed transform rather than an expected one. Per F3 record
   the post-activation runway beside the entering one, in bytes and high-water cycles.
6. Measure `STATE.md` against its artifact boundary at the same commit, so both
   boundaries have an activation-stage reading rather than one.
7. Measure this runbook's authored blob and report it against v0.47's **45,197 bytes**,
   per F5. It is the one export term this cycle's own discipline sets.

**Acceptance criteria.** `cycle-check` resolves v0.48 from the declaration alone and
passes on its first post-activation run; the retention set derives to the accepted depth
ending at the active cycle; runway and attention state are reported from an executed
export, runway first; the post-activation runway is recorded beside the entering one
with the transform separating them; `STATE.md` is measured against its artifact boundary
at the same commit; the DR72 correction names the superseded figure and its stage; no
ledger observation cell remains a template, each carrying a real date and the active
cycle name.

**Done when** the cycle is declared, every governed table is populated from
derivation, and the superseded growth term is corrected in the live row.


## Step 1 · E0 — entering-state reconstruction

Hypotheses from reading a source export. No repository command produced any of them.
A refuted hypothesis is a finding, not an error to route around.

| # | Hypothesis | How to settle |
|---|---|---|
| H1 | Release parent `357feb5bf4ec6d5a166524bd923b87ab1a175f97` → closing commit `fa024c693742fc0cea586ee0811053419481768b` ← annotated object `3690a2799ca553849ad5a53526e89c7d2bd464d2`; audit child `abdaf808f7dbeef5a3a9a8a8ffca9d6d89f68014` is its immediate child and entering HEAD | `rev-parse`, `cat-file`, first-parent walk |
| H2 | Remote `main` is `993813c755e9f759a4ee165954c7a1df984f6b10`; `v0.17.7` and `v0.17.8` present; `v0.17.6` and `v0.17.9`–`v0.17.14` absent; the entering audit child is **120** first-parent commits beyond `main` | executed readback |
| H3 | A detached checkout of `v0.17.14` still passes `cycle-check` | detached checkout, run, remove |
| H4 | The entering export is **2,927,530 bytes / 158 tracked entries / 2 retained cycles**, with **72,470 bytes / 0.34 high-water cycles** of runway and **358,142 above** attention | `export-check`, project root |
| H5 | F8 holds: the entering export exceeds v0.47's recorded closing tree by exactly **669** bytes, being **537** of `STATE.md` and **132** of `PROGRESS-v0.47.md`, and nothing else | diff the two commits; attribute every byte |
| H6 | Retained cycle documents total **158,773** raw bytes across 4 paths against the **197,953** boundary; the v0.46 pair is **81,854**, the v0.47 pair **76,919** | measure the tree; boundary control |
| H7 | F1 holds: v0.47's net export change was **+34,016** = **+4,793** transform plus **+29,223** non-cycle growth, and **29,223** falls below C57's governed band | measure both trees; decompose |
| H8 | `STATE.md` is **366,407 / 453,741** and grew **27,719**, **94.9%** of the non-cycle term, leaving a **1,504-byte** residue | measure State at both trees |
| H9 | F4 holds: Grant H removes the v0.47 pair at **76,919**; E is **84,896** from `STATE.md` byte 237,547 to the marker at 322,443; J is **70,541** from `CHANGELOG.md` byte 19,817; the total fell to **232,356** | derive the set; measure each region |
| H10 | The activation transform removes **81,854**, more than the entering runway of **72,470** and more than this runbook plus the initial progress record put back, so the post-activation export sits below the entering tree. The margin is the credit less what enters, of which this runbook is the largest single term; it is derived at the commit, not from this table | measure at the activation commit; report the runbook's own contribution separately |
| H11 | The untracked population is empty and stays empty outside the activation window | `git status --porcelain` |
| H12 | Registry 18 rules / 130 controls; exemptions 9; retractions 3; ledger 34 rows; the v0.47 closing checklist reconciles at 372 checked / 363 matched / 9 exemptions / 3 retractions | run the tools; derive, never copy |

**Expected untracked set.** Empty at every point except between creating this runbook
and the activation commit that tracks it, when it is exactly this runbook and
`PROGRESS-v0.48.md`. Any other untracked path at any point is a stop condition.

Plus the standing entering measurements: full `./run ci-local`, `invariant-scan
--self-test`, both complete Python populations, and golden — counts, not adjectives.

**Acceptance criteria.** Every hypothesis carries a dated verdict: confirmed, refuted,
or unmeasurable with a stated reason; H2 and H3 are settled by executing rather than
citing prior records; H5 attributes every byte or records the residue; H7–H10 are each
settled by construction at a named tree rather than by reading this document; no figure
here is established by appearing here.

**Done when** the entering state is reconstructed from execution alone.


## Step 2 · RETENTION — set the depth

Runs whether or not Grant H is present. If issued, change `CYCLE_RETENTION_DEPTH`,
re-derive the retention pattern from it, and record `applied`. If absent once this step
completes, record `not-granted` — not `not-applicable`, which would claim the step could
not have executed.

If Grant H is issued the **197,953-byte** cycle-document boundary does not move, per
DR74 and the grant's own text. Record what the boundary then bounds and what its
headroom becomes; do not re-derive the figure from a depth-1 assumption.

**Acceptance criteria.** The retention pattern derives from the accepted depth rather
than being restated; the depth disposition is written in the form the deferred-ledger
authority section requires; the retained set derives to that depth ending at the active
cycle; the cycle-document boundary figure is unchanged and its post-change headroom
stated; `cycle-check` and the deferral audit pass at the post-commit state.

**Done when** the retention depth is set from the grant outcome and the derived
pattern agrees with it.


## Step 3 · CAPACITY — one basis, with a direction

No lever executes here. This step establishes what is true so Steps 4 and 7 and the
operator all work from one measurement.

1. Re-derive the denominator from the governed series rather than copying it, and
   record whether any later adjacent increase exceeds **215,306**.
2. Measure each lever by its construction at the entering tree, in raw repository
   bytes: the `STATE.md` region between its first v0.38 record and the permanent-tail
   marker; the immediately prior cycle's runbook and progress pair; the
   `CHANGELOG.md` region from its first `## v0.17.0` heading to end of file. If Grant
   K is issued, also measure the region its rule selects.
3. Decompose v0.47's export delta into the pair that left, the pair that entered, and
   non-cycle growth, and attribute the non-cycle term by path per C63.
4. Settle C61, C62, C63, and C65, and record each determination with the figure it
   governs. C61 states which side of its basis is unsafe before any projection uses it.
5. Project, per C61 and DR71, the cycle at which each boundary the term drives is
   reached, with every base, headroom, and growth term measured at one named tree:
   the export ceiling and the `STATE.md` artifact boundary, with no lever, with all
   three one-time grants, and — if Grant K is issued — with the recurring offset
   applied. Report every cycle the basis produces. Name which boundary binds under
   each policy.
6. Derive both allowances in bytes: what this cycle may add after activation and
   still end below the ceiling with no lever, and what must be removed to end below
   attention with all levers issued.
7. Record any figure in §6 or a governed row that disagrees with its construction,
   and by how much. Per DR75 the construction wins.

**Acceptance criteria.** Each lever and growth term carries a figure produced by a
command at a named tree, not carried from §6, a governed row, or the v0.47 handoff;
every term inside one binding comparison is measured at the same named tree; the
non-cycle term is attributed by path with components summing to it; each projection
reports every cycle its basis produces and the event that cycle names; the basis states
its unsafe direction and what each side obliges; the reservoir carries the bound that
produced it and the stage measured; the binding constraint is named under each policy;
entering and post-activation positions are both reported with the transform between
them; the report leads with the binding stop-fire cycle.

**Done when** both trajectories are measured at one stage, attributed, directional,
and falsifiable, and no governed row still carries an uncorrected inherited quantity
or a collapsed range.


## Step 4 · ARCHIVE — dormant, Grants E, J, and K

Runs only under Grant E, Grant J, Grant K, or any combination. Absent all three,
record `not granted` against each, name the unspent quantity, and continue.

For each issued one-time grant: move the named region into a new append-only file under
`docs/state-archive/`, leave the source document's header and retained region in place,
pin the archive at `structural` grade, and re-pin the source. Grant E's region is bounded
by the first v0.38 record and the permanent-tail marker; Grant J's by the first
`## v0.17.0` heading and end of file, with `changelog_version()` still resolving from the
retained head afterward.

If Grant K is issued, record its text verbatim, settle the depth per C64, apply the rule
once, and record the application as the rule's first exercise together with what it will
select next cycle, somewhere a later reader will find without reading this runbook.

If Grant E executes, re-measure both governed bases afterward: it is the only one-time
grant changing which boundary binds.

**Acceptance criteria.** Each issued grant's text is recorded verbatim before its move;
no archived byte is edited in transit; every section reference into a moved region still
resolves; `version-check` derives the same release identity before and after; the
manifest verifies with every pin matching; the archive directory is excluded through the
manifest-derived structural class rather than a new pattern; Grant K's rule is recorded
with depth, basis, and next selection; each unissued grant records its unspent quantity.

**Done when** every issued grant has executed and every unissued one is recorded as
not granted with its lever named.


## Step 5 · PUBLISH — dormant, Grant G

Runs only under Grant G. Absent it, record `not granted`, confirm by executed
readback that nothing moved, record how many release tags and first-parent commits
now stand behind the gate, and continue to a local close.

Re-measure every ref immediately before the push and record the readings. Push
non-force, atomically, exactly the refs the grant names. `v0.17.6` is untouched.
Afterward verify by fresh readback and record it with its date, the annotated
objects, and their targets.

**Acceptance criteria.** The grant text is recorded verbatim; every ref identity is
re-measured immediately beforehand and each reading recorded; a pre-existing or divergent
remote ref stops the step; the push creates exactly the named refs and no others;
post-push readback confirms each object and target independently of the push output;
absent the grant, readback confirms `main`, every tag, and `v0.17.6` unmoved.

**Done when** the publication state is what an executed readback says it is.


## Step 6 · RE-MEASURE — hosted, conditional

Runs only if Step 7 will produce a release parent requiring hosted evidence. Pin the
evidence candidate, run the hosted workflow, and verify the receipt and bundle set at
release grade under the exact pinned CLI version.

**Acceptance criteria.** The candidate commit is exact and recorded before the run;
blocking identities and attestations are reported as accepted-over-total; hosted and
local test populations are reconciled with every skip named and reasoned; a rejected
artifact stops the step; an invocation whose witness set is empty is excluded before
verification rather than reported as a result.

**Done when** the evidence set is anchored to an exact commit and an exact run.


## Step 7 · R-CLOSE

Assemble the release parent, then close over it. Option C throughout: untagged
release parent, separate closing commit carrying the record, annotated tag over the
closing commit, immediate audit child carrying the closing-tree export measurement
and its delta.

Select the version by DR76 from R15's executable comparison. Derive the release
identity from all five authorities rather than asserting it. Record the governed
export measurement at the release parent and the cycle-ending audit at the closing
tree in the immediate child. Record the closing pair against its boundary in closing
bytes, and state this runbook's authored-to-closing difference so the next cycle's
budget is built on the right stage. Every figure in the closing capacity report is
measured at the release parent.

**Acceptance criteria.** The release identity derives from every executable authority
with no hardcoded expectation; the release-parent export and closing-tree audit are both
recorded with the audit's delta attributed; the governed capacity row leads with the
binding stop-fire cycle, reports every cycle its basis produces, and names which boundary
binds under which policy; every term inside one comparison is measured at the named
release parent; the attention row carries exactly one dated disposition in one
substantive form and states whether the full lever set would suffice; the retained set is
measured in closing bytes against its boundary with its remaining reservoir stated at
that stage; the checklist reconciles with every box resolving to a commit; no tag is
created before the pre-tag gate passed at that tree; the closing record's release parent
is the immediate parent of the closing commit.

**Done when** the cycle is closed, tagged locally, and audited, with publication state
exactly what Step 5 established.


## Cycle closing record

- **Cycle closed:** 2026-08-11
- **Release disposition:** release (as of 2026-08-11)
- **Release:** `v0.17.15`
- **Release commit:** `1b01cb3fc7de6c61758a8bfb75eae4bd89e1ebef`
- **Evidence candidate:** `46b5e1961591b476f767554b0289301996a33f93`
- **Candidate hosted run:** `31487022672` attempt 1
- **Disposition reason:** DR76 selects patch v0.17.15. The cycle replaces an
  undirected capacity falsifier with a directional rolling envelope,
  independently binds entering and activation stages, accounts for the
  bounded retained-pair reservoir, measures dormant grants, authenticates
  exact hosted evidence, and changes governing records and release authorities
  only. R15 derives **0 differences across 6 routes / 31 status-media variants
  / 112 field occurrences**; no production runtime behavior, dependency,
  publisher configuration, protected byte, entitlement/licensing outcome,
  public route, response field/type, or serialized `/v1/*` value-domain value
  moved. Neither minor clause fires.
- **Release identity:** `version-check` derives 0.17.15 from all five
  executable authorities and reports **3** offline pins, **22** offline-floor
  restatements, **2** net-floor restatements, and **3** release restatements
  across **606** tracked files. The untagged release parent is this closing
  record's immediate parent. This tree contains no tag-object field.
- **Anchored evidence:** exact candidate `46b5e196…` and hosted run 31487022672
  pass **9/9** blocking identities and persist **9 receipts / 9 Sigstore
  bundles**, accepted **9 / rejected 0** by the release-grade verifier under
  GitHub CLI **2.96.0**. The later version-only release parent passes **22/22**
  local identities; Python 3.11.4 and 3.12.13 each pass **404/404**, registered
  self-test passes **18/18 rules / 130 controls**, and golden passes **11/11**.
  Both hosted population comparisons derive equivalent **404** tests from
  local **404/404** and hosted **403 passed + 1** named, reasoned, `on_site`
  skip.
- **Pre-tag gate verdict:** PASS at the assembled closing worktree. Direct
  local v0.17.15 resolution returned absent; `cycle-check` reported
  `local-tag-reconciliation=pre-tag`,
  `tag-independent-assertions=verified`, and exact release parent
  `1b01cb3fc7de6c61758a8bfb75eae4bd89e1ebef` before any tag existed.
- **Post-tag control at the assembled worktree:** not applicable. Local
  v0.17.15 resolution is absent at this pre-tag boundary, so no post-tag PASS
  or tag object is claimed in the closing tree.
- **Governed review-export measurement:** exact release parent exports
  **2,936,631 bytes / 158 tracked entries / 2 retained cycles**. **Binding
  stop-fire cycles first:** with the exact release-parent reservoir spent,
  no-lever export fires in **v0.49**; without that draw export and State both
  fire in **v0.51**. Under all three unissued one-time grants, State binds in
  **v0.54-v0.55** before export in **v0.58-v0.60**. Current runway is **63,369
  bytes / 2.11% / 0.29 high-water cycles** and the export is **367,243 bytes
  above** attention. The closing runway is below the entering **0.34** and
  post-activation **0.50** readings.
- **Recovery attribution:** Grants E, H, and J were not issued. Their exact
  release-parent constructions are **84,896**, cycle-relative **76,919**, and
  **70,541 bytes**, totaling **232,356**. Applying all three produces
  **2,704,275 bytes**, still **134,887 bytes above** attention and requiring
  **134,888** further bytes removed to end below it; none executed.
  Release-parent State is **390,155 / 453,741 bytes**; Grant E yields
  **305,259 / 148,482 headroom**. The exact parent retained-set reservoir is
  **55,726 bytes** and may be spent once. Release-parent growth from activation
  is **43,555 bytes** against the **106,923-byte** strict allowance. Exact
  release-parent non-cycle attribution is Architecture **+904**, Changelog
  **+1,314**, README **-47**, State **+23,748**, and the deferred ledger
  **-272**, totaling **25,647** without residue. The rolling export range
  changes safely later to **25,647-30,425** and State to **23,748-28,423**;
  neither upper endpoint moves earlier.
- **Artifact-boundary acceptance:** assembled State is **394,731 /
  453,741 bytes**. The manifest remains **200,440 / 1,048,576 bytes**; the
  latest timed pair matches **3/3 artifacts / 339 pins** in **0.11 s / 0.09 s
  real**.
- **Cycle-document acceptance:** the retained set is **155,170 raw
  bytes / 4 paths** against **197,953 bytes**, leaving **42,783
  bytes**. The closing v0.48 pair is **78,251 raw bytes** against the
  retained v0.47 pair's **76,919 raw bytes**. This runbook is
  **7,029 bytes** above its **47,340-byte** authored blob. The
  exact retained-pair transform from the entering set to the release-parent
  set is **-16,546 bytes**; it remains a bounded level change, not slope.
- **Deferral acceptance:** PASS. All **34/34** canonical ledger rows carry
  their latest dated v0.48 close observations. Attention and retained-set
  dispositions are bound to executable measurements; no live subject or
  trigger moved.
- **Divergence acceptance:** PASS. Published v0.17.8 reset the epoch at exact
  remote main. The release parent is its **136-first-parent-commit descendant**
  and carries no measured runtime-behavior or public-surface difference, so no
  count starts and neither trigger fires.
- **Publication acceptance:** PASS at the pre-tag boundary. Executed readback
  keeps `main=993813c755e9f759a4ee165954c7a1df984f6b10`, the v0.48 evidence ref
  exact, published tags exact, and v0.17.6 plus v0.17.9-v0.17.15 absent. Grant
  G was not issued; no publication, main movement, tag movement, deletion, or
  force operation occurred.
- **Checklist acceptance:** PASS at the assembled worktree: **380 checked / 3
  retracted / 371 matched / 371 commits resolved / 9 exemptions**; v0.48 is
  **8/8 checked / 8 matched / 8 commits resolved**.
- **Scope acceptance:** PASS. Only declared release authorities and active
  State/runbook/progress/Architecture/canonical-ledger records move at
  R-CLOSE. No dependency graph, protected byte, fixture, observation,
  closed-cycle document, publisher request, workflow, or unauthorized remote
  ref moves.
- **Stop conditions:** none. Every accepted local, hosted, artifact, capacity,
  lifecycle, and scope gate passes.
- **Golden-E2E delta:** **0**. Exact release-parent golden passes **11/11**.
- **v0.49 findings:** the release-parent non-cycle term falls safely below the
  prior directional lower bound; no-lever export is binding in v0.49 with the
  bounded reservoir spent or v0.51 without it; the all-three policy is
  State-bound in v0.54-v0.55; full E/H/J still misses attention by **134,887
  bytes**; all five grants remain unissued; seven grant-eligible release tags
  stand behind the publication gate; the release parent is **136 first-parent
  commits** beyond published main; and closing cycle-document headroom is
  **42,783 bytes**.


## Governed artifact byte-boundary authority

- governed artifact byte boundary: path=`STATE.md`; bytes=`453741`
- governed artifact byte boundary: path=`config/protected-artifacts.json`; bytes=`1048576`

**Carried forward byte-identically.** A change to either figure is an architectural
change requiring its own justification and operator authorization. The 3,000,000-byte
export ceiling and the 197,953-byte cycle-document boundary remain separately governed
and, per DR74, are not moved. Per F1 and C61 the growth *basis* beneath each projection
changes this cycle; that is a basis correction, not a boundary change.


## Deferred ledger authority

The canonical population, its unchanged subject and trigger cells, current v0.48
observations, and active actions live only in `docs/DEFERRED.md`. This runbook does
not reproduce that table.

- **Ledger migration result:** `completed`
- **Retention-depth disposition:** `not-granted`
- **Retention depth:** `2` cycles

Step 2 measures Grant H's presence on execution date and replaces both retention
fields from that outcome. The entering accepted depth is `2` cycles.

---

## Standing prohibitions

- Ledger consolidation relocates; it never drops, merges, or rewords a subject or
  trigger. A subject leaves only by dated completion.
- `docs/state-archive/**` and `config/protected-artifacts.json` are touched only by
  Step 4 and only under Grant E, J, or K.
- No archived record edited in transit. Moving a dated measurement is permitted;
  changing one is not.
- No closed-cycle document, observation, fixture, or immutable local record edited;
  corrections are forward and dated.
- No standing authorization assumed, widened, or extended beyond the exact rule its
  grant states. A cycle never widens its own authority.
- No push beyond Grant G's exact refs and the standing evidence-ref authority. No
  force-push, ref deletion, or tag movement anywhere, ever.
- The `v0.17.6` tag, its object, and its target are never moved, deleted, re-pointed,
  or published.
- No tag created before the pre-tag gate has passed at that tree.
- No wire request of any kind, and no control adopted that requires network access to
  succeed.
- No lever quantity, boundary input, population figure, or document size copied from a
  prior cycle, an earlier stage, or a handoff report where a construction at this tree
  can produce it.
- No comparison whose terms are measured at different stages, and no such comparison
  repaired by relabelling rather than recomputing.
- No projected cycle reported as a single value where the basis produces a range.
- No refutation test recorded without the direction that makes it one.
- No basis retained after its own stated falsifier has fired; a fired falsifier is
  discharged by replacement, never restatement.
- No term dropped from a projection because it is not recurring. A bounded term enters
  with its bound; only a measured zero enters as zero.
- No projection recorded without its inputs, its falsifier, and the event its reported
  cycle names.
- No relief claim that names a later boundary without naming an earlier one it does
  not move, and no one-time activation credit reported as a change in slope.
- No expectation, anchor, or figure copied from a checker's own output where the
  construction can produce it independently.
- No acceptance criterion discharged by inspection where a registered self-testing
  rule with an executable `fail_before` can exist, and none discharged by an
  executable whose witness set is empty.
- No hardcoded scope list where the scope can be derived.
- No step that newly tracks a file is accepted until every gate that classifies
  tracked files has been run at the tracked state.
- No change that reduces the reach of an existing control, or widens a trigger, to
  make a failure disappear. The retired amendment exclusion is not reintroduced under
  any name, and neither the export ceiling nor any artifact boundary is moved.
- No retraction added without quoting the bar and obtaining an operator decision.


## Cycle checklist

- [x] ACTIVATE
- [x] E0
- [x] RETENTION
- [x] CAPACITY
- [x] ARCHIVE
- [x] PUBLISH
- [x] RE-MEASURE
- [x] R-CLOSE

*Box ids match the `PROGRESS-v0.48.md` entry ids exactly.*

---

## Handoff

One report: each DR executed and whether any measurement refuted its basis; each
C-determination with its reasoning and falsifier; every stop condition triggered or an
explicit none; all five grant outcomes, executed or not-granted with the quantity or gap
named; the entering, post-activation, and closing exports with runway at each in bytes
and high-water cycles; `STATE.md` against its artifact boundary at the same three points;
the non-cycle term attributed by path; the measured pair transform and what remains of
the reservoir at the stage measured; the projected cycle for each boundary under each
policy, reported as the range the basis produces, with the tree every term was measured
at, the event the cycle names, and which binds; the DR72 correction as executed; the
closing cycle-document pair in closing bytes against its boundary; this runbook's
authored-to-closing difference; the tags and first-parent commits behind the publication
gate; and the v0.49 findings list — findings, not proposed acceptance criteria.

Then the capacity position as arithmetic rather than recommendation: the binding cycle
with and without each lever, what remains unspent, this cycle's measured growth against
the allowance Step 3 derived, and whether the slope changed. If it did not, say so in
those words, and do not report the activation credit as though it had. State the closing
runway in high-water cycles against this cycle's entering **0.34** and its
post-activation reading. Five cycles have measured this and executed nothing; state the
count. The operator decides what follows.


## Provenance

Authored by Claude from the v0.47 delivered export and the v0.47 Codex report.
Everything here is a read of that export or arithmetic over it; no repository command
was executed at authoring time.

Measured at authoring: the export's byte count and file population; the four retained
cycle-document sizes and both pair figures; the 669-byte difference against v0.47's
recorded closing tree with its 537/132 attribution located in both files; the
`STATE.md` permanent-tail offset via the registered `STATE_ARCHIVE_PERMANENT_TAIL`
literal and the first-v0.38-record offset; the `CHANGELOG.md` lever offset; `STATE.md`
against its artifact boundary; the v0.47 growth decomposition with its State share and
residue; the depth-2 retention pattern for v0.48, reproduced against the tracked v0.47
configuration to confirm the derivation; and every derived figure in §6.

Validated by reconstruction: the 669-byte reconciliation with zero residue confirms the
delivered byte count and Codex's `export-check` figure are same-kind, which licenses
deriving v0.47's terms from their difference. The projection convention was validated by
reproducing all five of v0.47's recorded closing stop-fire cycles from their recorded
bases, headrooms, and bands before being applied here.

Corrected at authoring, two reviewer errors: an initial measurement undercounted each
file by its trailing newline and produced an apparent two-byte disagreement with Codex's
closing figures — the disagreement was the reviewer's, and every Codex figure reconciles
exactly once sizes are taken on-disk; and taking `## 1. Architecture` for the
permanent-tail marker inflated Grant E by 44 bytes, where the registered literal is the
authority and E reproduces at **84,896**.

Read but not verified: every commit, tag, and remote-ref identity; all gate counts; the
hosted evidence result; and the 118-commit unpublished distance. These are Codex's
report, carried as hypotheses for E0. The manifest's 200,440 bytes are excluded from the
export and cannot be measured here at all.

Not measured: whether the delivered export is the audit child rather than a later tree.
The 669-byte reconciliation and the exact match between the delivered file size and
Codex's recorded audit-child figure are consistent with it and do not prove it.
