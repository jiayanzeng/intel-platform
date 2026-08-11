# TASKS-v0.47-EXECUTION.md — the projection names the wrong cycle

## Runbook amendments

None at authoring. Codex appends `Step N — <what changed> — <ISO date>` here
before committing any change to a step's **Objective**, **Acceptance criteria**,
or **Done when** text. Nothing else in this file requires disclosure.

---

## Reviewer error recorded first

The v0.46 runbook's F6 said lever anti-correlation "holds a third cycle" and explained
it by a property: Grant H tracks the prior pair, and pairs keep shrinking. Pairs
stopped shrinking in the same cycle that claim was written. The v0.46 pair is
**81,854 bytes** and the three-lever set rose to **237,291** after three cycles of
decline.

That is the error §0 of the same runbook diagnosed in v0.45's — treating a transient
as a rate — committed one section later in the opposite direction. Two smaller
instances: §0 stated the binding-constraint flip unconditionally when it holds only
under a lever policy, and §6 used a rolling band for export growth beside a
single-cycle point estimate for State growth without saying why. Corrections are F3,
F4, F5, and C57. No Codex execution error is implicated.


## 0. Why this cycle exists

Entering ceiling runway is **106,486 bytes**, or **0.49 high-water cycles**. The
series is **0.76 → 0.68 → 0.67 → 0.49**: the first entering tree below half a
high-water cycle, and the largest single-cycle fall in the governed record.

The non-cycle term did not cause it — that term fell again, to **30,425 bytes**, its
third consecutive decline. Three defects in how capacity is projected did, and they
are F1 through F3: one stage mismatch inside a governed row, one term excluded
because it was called non-recurring when it is merely bounded, and a construction
that names the cycle whose *entering tree* is over when the stop condition reads the
export at any point. Corrected, one stage for every term:

| | export ceiling | `STATE.md` boundary |
|---|---|---|
| stop fires, no lever | **v0.49–v0.50** | **v0.50–v0.51** |
| stop fires, one-time grants | **v0.57** | **v0.53** |

**The export ceiling binds with no lever; `STATE.md` binds once levers are pulled.**
v0.46 asserted that flip unconditionally. It is conditional, and which side of it the
project sits on depends on a decision not yet made.

Two to three cycles is the whole of the no-lever runway. This runbook corrects the
governed row, replaces the convention, puts the bounded reservoir into the
arithmetic, and re-derives every lever. It executes none of them.


## 1. Findings carried in

Priority is blast radius, not effort.

| # | Priority | Finding |
|---|---|---|
| F1 | **blocking-risk** | The closing binding comparison mixes stages — the DR62 class, inside a governed row. R-CLOSE projected the export from release-parent base **2,877,009** but `STATE.md` from the *entering-tree* base **310,265 / 143,476**. Same-kind at the release parent, State headroom is **115,590**, `ceil(115,590 / 29,049) = 4` gives **v0.50** — the same cycle as the export — and under Grant E `ceil(200,486 / 29,049) = 7` gives **v0.53**, not v0.54. "Export v0.50 precedes State v0.51" is an artifact, live in `STATE.md`, the ledger's Review-export capacity row, and the closing record. |
| F2 | **blocking-risk** | The projection names a cycle one later than the event the stop reads. `active + ceil(headroom / growth)` answers when an *entering tree* is over; the stop reads the export at any point, and the within-cycle peak is the audit child — the next entering tree. Six cycles of projections have named the cycle after the breach. Corrected, no-lever export fires **v0.49–v0.50**. |
| F3 | **blocking-risk** | Excluding the pair transform asserts it is zero, and it is not. The series is **−13,890 → −29,516 → +7,077**. It is bounded, not recurring: the retained set is **153,980 / 197,953**, so all future transforms sum to at most **+43,973**. Spending that reservoir moves the no-lever export stop from **v0.50** to **v0.49**. C50 excluded a bounded term for a property bounded terms also have. |
| F4 | **major** | The binding constraint is conditional on lever policy, not a property of the levers. No lever gives export **v0.49–v0.50** against State **v0.50–v0.51**; all three one-time grants give export **v0.57** against State **v0.53**. v0.46's F4 stated the flip unconditionally, so a reader could act on it without knowing which policy it assumed. |
| F5 | **major** | Lever anti-correlation reversed. The set measures **257,079 → 230,214 → 227,563 → 237,291** — the first increase — because Grant H tracks the prior pair and the v0.46 pair is **81,854**. The full set leaves the export **86,835 above** attention, up from **80,058**: a fourth consecutive cycle in which no combination clears it. |
| F6 | **major** | Cycle documents grew **13.5%** and took **14%** of their remaining boundary headroom. The pair series is **88,667 → 101,642 → 74,777 → 72,126 → 81,854**, the v0.46 runbook closed **8,727 bytes above** its **46,756-byte** authored blob, and retained-set headroom fell **51,050 → 43,973**. This is the reservoir F3 names, and the only one a runbook's own discipline controls. |
| F7 | **minor** | The two-term rolling band discards a third of the evidence and its falsifier fires structurally. Three adjacent terms exist — **31,420 / 31,332 / 30,425** — across a **995-byte / 3.2%** spread. A min-max over two points is refuted by nearly any third, so C49's replacement rule fires almost every cycle by construction: an update rule, not a falsifier. Both endpoints project the same cycle; the band's level decides, not its width. |
| F8 | **major** | Five release tags stand behind the publication gate — `v0.17.9` through `v0.17.13` — with `v0.17.6` separately and permanently withheld. The v0.46 release parent is **100 first-parent commits** beyond published `main`, so the entering audit child is expected at **102**, up from **84**: one tag and roughly eighteen commits per closed cycle. |
| F9 | informational | The audit-child reconciliation holds a fourth consecutive time with an identical split: the delivered export exceeds the recorded closing tree by **669 bytes** — **537** of `STATE.md` audit paragraph plus **132** of audit line in the closing progress record, zero residue. Four identical splits describe a template, but nothing in the tree pins one. |


## 2. Grants — exact required content, all five dormant

None is assumed, implied, or partially in force. Each is in force only when the
operator has issued it with at least the content below; Codex records the grant text
verbatim before the gated step runs. Any one may be issued alone, and any subset in a
single message. One message carrying several blocks issues each of them; Codex treats
every absent block as not-granted, never as implied. Each grant states **what it
removes**, not a byte figure; Step 3 measures every quantity at the entering tree per
DR68.

### Grant E — second `STATE.md` archival

> Authorize a second structural archival of `STATE.md`: move the closed-cycle
> records through v0.38 into a new append-only file under `docs/state-archive/`,
> pin it at `structural` grade in the protected manifest, and leave the status
> header and the v0.39-forward records in place. No other byte moves.

Removes the region between the first v0.38 record and the permanent-tail marker. The
only one-time grant touching both governed boundaries, so the only one that changes
which boundary binds.

### Grant G — publish `main` and the withheld release tags

> Authorize publishing, once, non-force and atomically: `origin` `main`
> fast-forward to the exact v0.46 audit child, and annotated tags `v0.17.9`,
> `v0.17.10`, `v0.17.11`, `v0.17.12`, and `v0.17.13`, each at its verified local
> object. No other ref moves, and `v0.17.6` stays withheld.

Repairs F8, and is the only grant that removes nothing from the export. Ref identities
are hypotheses at authoring time; Codex re-measures every object immediately before
any push, and a grant does not transfer to different objects.

### Grant H — review retention depth of one cycle

> Authorize reducing the accepted review-export retention depth from two cycles
> to one, retaining only the active cycle's documents. The 3,000,000-byte ceiling
> and the 197,953-byte cycle-document boundary are both unchanged.

Removes the immediately prior cycle's runbook and progress record. The boundary clause
is explicit because **197,953** was derived under a depth-2 retained set; per DR67 it
does not move if the depth changes, it only becomes slacker.

### Grant J — `CHANGELOG.md` structural archival

> Authorize a structural archival of `CHANGELOG.md`: move the release entries
> from `v0.17.0` backward into a new append-only file under
> `docs/state-archive/`, pin it at `structural` grade in the protected manifest,
> and leave the document header, the Unreleased section, and the v0.17.1-forward
> entries in place. No other byte moves.

`changelog_version()` reads only the first `## vX.Y.Z` heading, so release authority
survives the move; the archive directory is already excluded through the
manifest-derived structural class.

### Grant K — standing `STATE.md` archival authorization

> Authorize, as a standing rule rather than a single act, that at each cycle's
> R-CLOSE `STATE.md` records for cycles closed more than six cycles before the
> active cycle are moved into an append-only file under `docs/state-archive/`
> and pinned at `structural` grade, with the status header and the permanent
> tail untouched. This standing authorization covers only that rule; every
> other structural-archive write remains ask-first, and the 3,000,000-byte
> ceiling is unchanged.

The only grant that changes the slope rather than the level; `STATE.md` supplied
**93.4%** of non-cycle growth this cycle, after 92.7% and 83.8%. It is also the only
grant that moves an ask-first boundary, and it does so by the operator's own act
rather than by a cycle widening its own authority. The six-cycle depth is the
reviewer's proposal, not a measurement; C58 settles it.


## 3. Decisions taken — do not re-litigate

If a measurement refutes a stated basis, record the refutation, stop that step,
continue with the rest, and surface it at handoff.

### DR65 — a fired stage mismatch is corrected forward in the row that carries it

Per F1. The closed record is immutable and is not edited. The correction is a new
dated observation in the live ledger row and a new dated `STATE.md` record, each
naming the superseded figure, the stage that produced it, and the same-kind result. A
correction that states the right number without naming the wrong one leaves a reader
no way to tell which record is current.

### DR66 — a boundary comparison uses one stage for every term in it

The general form of F1. Any "X binds before Y" is derived from bases, headrooms, and
growth terms all measured at the same tree, and that tree is named in the statement.
A comparison whose terms come from different stages is not a weaker comparison; it is
not a comparison.

### DR67 — no accepted boundary or ceiling moves in this cycle

DR61 unchanged. The 3,000,000-byte export ceiling, the 453,741-byte `STATE.md`
boundary, the 1,048,576-byte manifest boundary, and the 197,953-byte cycle-document
boundary each stand. Raising a boundary because the thing it bounds grew is the
prohibited shape at every one of them, and it is the shape a cycle at 0.49 high-water
cycles is most tempted by.

### DR68 — lever quantities are re-derived every cycle and every stage

DR62 unchanged. No lever figure, pair figure, growth term, or document size enters a
governed row, a grant, or an acceptance criterion by being copied from a prior cycle
**or from an earlier stage of this cycle**.

### DR69 — the version disposition rule, carried unchanged

Patch unless the cycle ships a new route or an observable public surface. R15's public
response-domain comparison is the executable authority.

### DR70 — the close defaults to unpublished-local

Absent Grant G the cycle closes as a tagged local release with no push, as v0.42
through v0.46 did. The default is not a failure state and requires no operator
contact. Codex records the tag count and commit distance standing behind the gate.


## 4. Retained gate and stop conditions

The full local gate, both Python populations, golden, the registered invariant
self-test, `checklist-audit`, `version-check`, `export-check`, and `cycle-check` all
run as before. None is relaxed.

Stop the affected step, record, and continue elsewhere when any of these hold:

- Any lever or growth term, measured at the entering tree, differs from §6 by more
  than 1%. The measurement governs and this document is corrected.
- `export-check` reports the export at or above 3,000,000 bytes at any point. This is
  a hard stop for the cycle, not the step: nothing else commits until the export is
  back under the ceiling. Per F2 it runs and is recorded at every implementation
  commit, not only where a step names it.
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

### C55 — what the governed projection names

Per F2. Codex determines what the governed row reports: the cycle in which the stop
fires, both cycles each labelled by the event it names, or the entering convention
retained with an explicit statement of the one-cycle offset. Falsifier: any form under
which a reader acting on the reported cycle first meets the stop condition in an
earlier one.

### C56 — how the bounded pair-transform reservoir enters the projection

Per F3, the reservoir is **43,973 bytes**. Codex determines whether it enters as a
band endpoint that consumes it, a named subtraction from headroom, or a per-cycle
draw with a stated exhaustion cycle. Falsifier: any treatment under which the
reservoir is spent in full and the projected cycle does not move, or under which it
contributes more than the boundary permits.

### C57 — one growth-basis rule for both boundaries

Per F4 and F7. Codex determines one rule and applies it to both terms: window length,
whether both share it, and the retirement rule for a term that leaves it. Three
adjacent terms now exist for each. Falsifier: a rule under which two boundaries
measured at the same tree are still derived by different constructions, or a window
whose own update rule is reported as a falsifier.

### C58 — the archival depth in Grant K, if issued

Six cycles is the reviewer's proposal. Codex determines the depth that leaves
`STATE.md` approximately steady at measured growth while keeping every section
reference resolvable and the permanent tail intact. Falsifier: a depth at which the
first application moves a record a live reference still needs, or at which State
continues to grow across three consecutive cycles.

### C59 — attribution of the non-State residue

The residue is **2,002 bytes** by subtraction. Codex determines the attribution by
path from the two trees, including the generated export-metadata term, and whether
**5,102 → 2,283 → 2,002** supports a floor. Falsifier: components that do not sum to
the measured term, or a claimed floor three observations do not support.

### C60 — anything E0 surfaces

A refuted entering hypothesis is a finding with a determination attached, not an
obstacle to route around.


## 6. The arithmetic, stated once

Ceiling **3,000,000**. Denominator **215,306**. Attention boundary **2,569,388**.
Entering export **2,893,514**, of which **153,980** is the retained cycle-document
set. Runway **106,486 bytes / 3.55% / 0.49 high-water cycles**; **324,126 above**
attention. `STATE.md` is **338,688 / 453,741**, leaving **115,053**. The retained set
leaves **43,973** against its **197,953** boundary.

**What v0.46 did.** Audit-child to audit-child, the convention under which v0.44's
and v0.45's recorded terms both reproduce exactly.

| Term | v0.44 | v0.45 | v0.46 |
|---|---:|---:|---:|
| net export change | +17,530 | +1,816 | **+37,502** |
| retained-pair transform | −13,890 | −29,516 | **+7,077** |
| non-cycle growth | +31,420 | +31,332 | **+30,425** |
| — of which `STATE.md` | +26,318 | +29,049 | **+28,423** |
| — of which everything else | +5,102 | +2,283 | **+2,002** |
| `STATE.md` share of non-cycle | 83.8% | 92.7% | **93.4%** |

The transform is the v0.44 pair leaving at **−74,777** against the v0.46 pair
entering at **+81,854**. The residue is a subtraction, not a path attribution; C59
settles it.

**The activation transform.** Depth 2 changes the retained set from the v0.45 and
v0.46 pairs to the v0.46 and v0.47 pairs.

| Term | Bytes |
|---|---|
| entering export | 2,893,514 |
| v0.45 pair leaves at activation | −72,126 |
| this runbook's authored blob enters | +45,198 |
| initial `PROGRESS-v0.47.md` enters | measured at ACTIVATE |
| other activation export change | measured at ACTIVATE |

Per DR68 the last two terms are not carried from v0.46's values. Per F6 the figure
that matters is the closing one, and Step 7 records it.

**The levers, as constructions.** Re-derived at the entering tree. E and J reproduce
their prior figures because their regions are historical and new records enter above
them; H does not, because it tracks the prior pair.

| Grant | Removes | Measured |
|---|---|---|
| E | `STATE.md` byte 209,828 to the permanent-tail marker at 294,724 | 84,896 |
| H | the v0.46 runbook and progress record | 81,854 |
| J | `CHANGELOG.md` byte 18,468 through end of file | 70,541 |
| E + H + J | | 237,291 |
| K | recurring, ≈ one cycle of `STATE.md` records | ≈28,423 per cycle |

The set measures **257,079 → 230,214 → 227,563 → 237,291** across four cycles with
nothing spent. Applied in full at the entering tree the export becomes **2,656,223**
— still **86,835 above** attention, leaving **343,777 bytes / 1.60 high-water
cycles** below the ceiling. There is therefore no positive attention allowance at any
stage this cycle: **86,835 bytes** would still have to come out.

**The trajectory, per boundary, both conventions.** `active + ceil((boundary − base)
/ growth)` names the cycle whose *entering tree* is over; the stop fires one cycle
earlier, per F2 and C55. Export growth is the rolling adjacent band
**30,425–31,332**, State growth **28,423–29,049**. Every base is measured at the
entering tree, per DR66.

| Boundary | Policy | Base | Headroom | Growth | Entering tree over | Stop fires |
|---|---|---:|---:|---:|---:|---:|
| export ceiling | no lever | 2,893,514 | 106,486 | 30,425–31,332 | v0.51 | **v0.50** |
| export ceiling | no lever, reservoir spent | 2,893,514 | 62,513 | 30,425–31,332 | v0.49–v0.50 | **v0.49** |
| export ceiling | E + H + J | 2,656,223 | 343,777 | 30,425–31,332 | v0.58–v0.59 | **v0.57** |
| `STATE.md` boundary | no lever | 338,688 | 115,053 | 28,423–29,049 | v0.51–v0.52 | **v0.50** |
| `STATE.md` boundary | Grant E | 253,792 | 199,949 | 28,423–29,049 | v0.54–v0.55 | **v0.53** |

The reservoir row subtracts the **43,973-byte** cycle-document headroom from export
headroom, per F3; it is a bound, not a forecast, and C56 settles how it is reported.

**Binding constraint: the export ceiling with no lever, `STATE.md` with the one-time
grants.** Which is closer is not a property of the system. It is the answer to a
comparison whose inputs a grant changes.

E0 and Step 3 settle every figure here against the entering tree. Their
command-backed records, not appearance in this section, establish the results.


## 7. Dependency gates

- Step 3 measures the levers and trajectories; it executes none.
- Grant H applies at Step 2 and only there, because the retention depth governs what
  Step 7's export measures.
- Grants E, J, and K write structural-archive bytes at Step 4 and only there. Grant
  K's standing rule, if issued, applies from this cycle's R-CLOSE forward and its
  first application is recorded as a first application, not as routine.
- Grant E changes both governed bases in §6, so its outcome is settled before the
  closing capacity report is assembled.
- Step 6 runs only if Step 7 will produce a release parent requiring hosted evidence.
- No step that newly tracks a file is accepted until every gate classifying tracked
  files has been run at the tracked state.


## Declared scope

The standing always-allowed set remains `STATE.md`, this runbook, and
`docs/cycles/PROGRESS-v0.47.md`. Release-authority precedence applies only at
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
under Grant J. This runbook and `PROGRESS-v0.47.md` reach the worktree through the
standing status set, consulted before forbid.

---

## ACTIVATE

Ordered. The first action is not the declaration.

1. Fill every observation cell in `docs/DEFERRED.md` from measurement, in the
   worktree, before the activation commit. Advance
   `- **Ledger observation cycle:**` to `v0.47` and the update date. Per the
   registered stale-cycle mutation an unchanged carry-forward is rejected; discharge
   it by measuring, never by relaxing the check.
2. Correct the Review-export capacity row per DR65 in the same pass: a new dated
   v0.47 observation naming the superseded **v0.50 / v0.51** binding pair, the stage
   mismatch that produced it, and the same-kind result. Subject and trigger cells do
   not move.
3. Move the `AGENTS.md` active-cycle declaration to v0.47, keeping every
   cycle-specific path above the `## 0.` boundary; create
   `docs/cycles/PROGRESS-v0.47.md`; commit this runbook.
4. Advance the review retention pattern through the derived value for the depth
   currently accepted. Grant H changes the depth only at Step 2, never here. A
   disagreement between the derived value and `repomix.config.json` is the finding —
   record it before changing either side.
5. Measure the export immediately after the activation commit and record the
   retention shift as an observed transform rather than an expected one.
6. Measure `STATE.md` against its artifact boundary at the same commit, so both
   boundaries have an activation-stage reading rather than one.

**Acceptance criteria.** `cycle-check` resolves v0.47 from the declaration alone and
passes on its first post-activation run; the retention set derives to the accepted
depth ending at the active cycle; the ceiling runway and attention state are both
reported from an executed export, runway first; the `STATE.md` artifact-boundary
position is reported from an executed measurement at the same commit; the DR65
correction names the superseded figure and the stage that produced it; no ledger
observation cell remains a template, and each carries a real date and the active
cycle name.

**Done when** the cycle is declared, every governed table is populated from
derivation, and the fired stage mismatch is corrected in the live row.


## Step 1 · E0 — entering-state reconstruction

Hypotheses from reading a source export. No repository command produced any of them.
A refuted hypothesis is a finding, not an error to route around.

| # | Hypothesis | How to settle |
|---|---|---|
| H1 | Release parent `505b285d031cd07be6acd06c673d60a3de473813` → closing commit `ad92ba306a1931a30afb74f84ea3f2c7973530b4` ← annotated object `60be86275cd438d9c197e8a8779b21dbb1308c99`; audit child `40bfae62cb6531a93b8b490fe1e2acf2cb222952` is its immediate child and entering HEAD | `rev-parse`, `cat-file`, first-parent walk |
| H2 | Remote `main` is `993813c755e9f759a4ee165954c7a1df984f6b10`; `v0.17.7` and `v0.17.8` present; `v0.17.6` and `v0.17.9`–`v0.17.13` absent; the entering audit child is **102** first-parent commits beyond `main` | executed readback |
| H3 | A detached checkout of `v0.17.13` still passes `cycle-check` | detached checkout, run, remove |
| H4 | The entering export is **2,893,514 bytes / 158 tracked entries / 2 retained cycles**, with **106,486 bytes / 0.49 high-water cycles** of runway and **324,126 above** attention | `export-check`, project root |
| H5 | F9 holds: the entering export exceeds v0.46's recorded closing tree by exactly **669** bytes, being **537** of `STATE.md` and **132** of `PROGRESS-v0.46.md`, and nothing else | diff the two commits; attribute every byte |
| H6 | Retained cycle documents total **153,980** raw bytes across 4 paths against the **197,953** boundary; the v0.45 pair is **72,126**, the v0.46 pair **81,854** | measure the tree; boundary control |
| H7 | F3 holds: v0.46's net export change was **+37,502** = **+7,077** transform plus **+30,425** non-cycle growth, the transform positive for the first time | measure both trees; decompose |
| H8 | `STATE.md` is **338,688 / 453,741** and grew **28,423**, **93.4%** of the non-cycle term, leaving a **2,002-byte** residue | measure State at both trees |
| H9 | F5 holds: Grant H removes the v0.46 pair at **81,854**; E is **84,896** from `STATE.md` byte 209,828 to the marker at 294,724; J is **70,541** from `CHANGELOG.md` byte 18,468; the total rose to **237,291** | derive the set; measure each region |
| H10 | F1 holds: same-kind at the v0.46 release parent, State headroom is **115,590** and the projection is **v0.50**, not the recorded v0.51 — and **v0.53**, not v0.54, under Grant E | recompute both from one stage |
| H11 | The untracked population is empty and stays empty outside the activation window | `git status --porcelain` |
| H12 | Registry 18 rules / 130 controls; exemptions 9; retractions 3; ledger 34 rows; the v0.46 closing checklist reconciles at 364 checked / 355 matched / 9 exemptions / 3 retractions | run the tools; derive, never copy |

**Expected untracked set.** Empty at every point except between creating this runbook
and the activation commit that tracks it, when it is exactly this runbook and
`PROGRESS-v0.47.md`. Any other untracked path at any point is a stop condition.

Plus the standing entering measurements: full `./run ci-local`, `invariant-scan
--self-test`, both complete Python populations, and golden — counts, not adjectives.

**Acceptance criteria.** Every hypothesis carries a dated verdict: confirmed, refuted,
or unmeasurable with a stated reason; H2 and H3 are settled by executing rather than
citing prior records; H5 attributes every byte or records the residue explicitly; H7,
H8, H9, and H10 are each settled by construction at a named tree rather than by
reading this document; H10 is recomputed rather than compared against the reviewer's
arithmetic; no figure here is established by appearing here.

**Done when** the entering state is reconstructed from execution alone.


## Step 2 · RETENTION — set the depth

Runs whether or not Grant H is present. If issued, change `CYCLE_RETENTION_DEPTH`,
re-derive the retention pattern from it, and record `applied`. If absent once this
step completes, record `not-granted` — not `not-applicable`, which would claim the
step could not have executed.

If Grant H is issued the **197,953-byte** cycle-document boundary does not move, per
DR67 and the grant's own text. Record what the boundary then bounds and what its
headroom becomes; do not re-derive the figure from a depth-1 assumption.

**Acceptance criteria.** The retention pattern derives from the accepted depth rather
than being restated; the depth disposition is written in the form the deferred-ledger
authority section requires; the retained set after the change derives to the accepted
depth ending at the active cycle; the cycle-document boundary figure is unchanged and
its post-change headroom is stated; `cycle-check` and the deferral audit both pass at
the post-commit state.

**Done when** the retention depth is set from the grant outcome and the derived
pattern agrees with it.


## Step 3 · CAPACITY — one stage, one rule, the event the stop reads

No lever executes here. This step establishes what is true so Steps 4 and 7 and the
operator all work from one measurement.

1. Re-derive the denominator from the governed series rather than copying it, and
   record whether any later adjacent increase exceeds **215,306**.
2. Measure each lever by its construction at the entering tree, in raw repository
   bytes: the `STATE.md` region between its first v0.38 record and the permanent-tail
   marker; the immediately prior cycle's runbook and progress pair; the
   `CHANGELOG.md` region from its first `## v0.17.0` heading to end of file. If Grant
   K is issued, also measure the region its rule selects.
3. Decompose v0.46's export delta into the pair that left, the pair that entered, and
   non-cycle growth, and attribute the non-cycle term by path per C59.
4. Settle C55, C56, and C57, and record each determination with the figure it governs.
5. Project, per C55 and DR66, the cycle at which each boundary the term drives is
   reached, with every base, headroom, and growth term measured at one named tree:
   the export ceiling and the `STATE.md` artifact boundary, with no lever, with all
   three one-time grants, and — if Grant K is issued — with the recurring offset
   applied. Name which boundary binds under each policy.
6. Derive both allowances in bytes: what this cycle may add after activation and
   still end below the ceiling with no lever, and what must be removed to end below
   attention with all levers issued.
7. Record any figure in §6 or a governed row that disagrees with its construction,
   and by how much. Per DR68 the construction wins.

**Acceptance criteria.** Each lever and growth term carries a figure produced by a
command at a named tree, not carried from §6 or a governed row; every term inside one
binding comparison is measured at the same named tree; the non-cycle term is
attributed by path with components summing to it; each projection states which event
its cycle names; the reservoir's treatment carries the bound that produced it; one
growth-basis rule covers both boundaries or the difference is justified; the binding
constraint is named under each policy; the report leads with the binding cycle in
which the stop condition fires.

**Done when** both trajectories are measured at one stage, attributed, and
falsifiable, and no governed row still carries an uncorrected inherited quantity or a
cross-stage comparison.


## Step 4 · ARCHIVE — dormant, Grants E, J, and K

Runs only under Grant E, Grant J, Grant K, or any combination. Absent all three,
record `not granted` against each, name the unspent quantity, and continue.

For each issued one-time grant: move the named region into a new append-only file
under `docs/state-archive/`, leave the source document's header and retained region
in place, pin the archive at `structural` grade, and re-pin the source. Grant E's
region is bounded by the first v0.38 record and the permanent-tail marker; Grant J's
by the first `## v0.17.0` heading and end of file, with `changelog_version()` still
resolving from the retained head afterward.

If Grant K is issued, record its text verbatim, settle the depth per C58, apply the
rule once, and record the application as the rule's first exercise together with what
it will select next cycle, somewhere a later reader will find without reading this
runbook.

If Grant E executes, re-measure both governed bases afterward: per F4 it is the only
one-time grant that changes which boundary binds.

**Acceptance criteria.** Each issued grant's text is recorded verbatim before its
move; no archived byte is edited in transit; every section reference into a moved
region still resolves; `version-check` derives the same release identity before and
after; the manifest verifies with every pin matching; the archive directory is
excluded through the manifest-derived structural class rather than a new pattern;
Grant K's rule is recorded with its depth, basis, and next selection; each unissued
grant records its unspent quantity.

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
re-measured immediately beforehand and each reading recorded; a pre-existing or
divergent remote ref stops the step; the push creates exactly the named refs and no
others; post-push readback confirms each object and target independently of the push
output; absent the grant, executed readback confirms `main`, every tag, and `v0.17.6`
unmoved.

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

Select the version by DR69 from R15's executable comparison. Derive the release
identity from all five authorities rather than asserting it. Record the governed
export measurement at the release parent and the cycle-ending audit at the closing
tree in the immediate child. Record the closing pair against its boundary in closing
bytes per F6, and state this runbook's authored-to-closing difference so the next
cycle's budget is built on the right stage. Every figure in the closing capacity
report is measured at the release parent, per DR66.

**Acceptance criteria.** The release identity derives from every executable authority
with no hardcoded expectation; the release-parent export and the closing-tree audit
are both recorded with the audit's delta attributed; the governed capacity row leads
with the binding cycle in which the stop condition fires and names which boundary
binds under which policy; every term inside one comparison is measured at the named
release parent; the attention row carries exactly one dated disposition in one
substantive form and states whether the full lever set would suffice; the retained
set is measured in closing bytes against its boundary with its remaining reservoir
stated; the checklist reconciles with every box resolving to a commit; no tag is
created before the pre-tag gate has passed at that tree; the closing record's release
parent is the immediate parent of the closing commit.

**Done when** the cycle is closed, tagged locally, and audited, with publication state
exactly what Step 5 established.


## Cycle closing record

- **Cycle closed:** 2026-08-11
- **Release disposition:** release (as of 2026-08-11)
- **Release:** `v0.17.14`
- **Release commit:** `357feb5bf4ec6d5a166524bd923b87ab1a175f97`
- **Evidence candidate:** `eee9dd42263938dfb914002a00672cb12f00842d`
- **Candidate hosted run:** `31466716729` attempt 1
- **Disposition reason:** DR69 selects patch v0.17.14. The cycle corrects the
  stop-fire event convention, applies one rolling three-observation growth
  rule to both governed boundaries, accounts for the bounded retained-pair
  reservoir, measures dormant grants, authenticates exact hosted evidence,
  and changes governing records and release authorities only. R15 derives
  **0 differences across 6 routes / 31 status-media variants / 112 field
  occurrences**; no production runtime behavior, dependency, publisher
  configuration, protected byte, entitlement/licensing outcome, public route,
  response field/type, or serialized `/v1/*` value-domain value moved. Neither
  minor clause fires.
- **Release identity:** `version-check` derives 0.17.14 from all five
  executable authorities and reports **3** offline pins, **22** offline-floor
  restatements, **2** net-floor restatements, and **3** release restatements
  across **604** tracked files. The untagged release parent is this closing
  record's immediate parent. This tree contains no tag-object field.
- **Anchored evidence:** exact candidate `eee9dd42…` and hosted run 31466716729
  pass **9/9** blocking identities and persist **9 receipts / 9 Sigstore
  bundles**, accepted **9 / rejected 0** by the release-grade verifier under
  GitHub CLI **2.96.0**. The later version-only release parent passes **22/22**
  local identities; Python 3.11.4 and 3.12.13 each pass **404/404**, registered
  self-test passes **18/18 rules / 130 controls**, and golden passes **11/11**.
  Both hosted population comparisons derive equivalent **404** tests from
  local **404/404** and hosted **403 passed + 1** named, reasoned, `on_site`
  skip. The zero-receipt verifier invocation is excluded because its empty
  witness set measured no receipts.
- **Pre-tag gate verdict:** PASS at the assembled closing worktree. Direct
  local v0.17.14 resolution returned absent; `cycle-check` reported
  `local-tag-reconciliation=pre-tag`,
  `tag-independent-assertions=verified`, and exact release parent
  `357feb5bf4ec6d5a166524bd923b87ab1a175f97` before any tag existed.
- **Post-tag control at the assembled worktree:** not applicable. Local
  v0.17.14 resolution is absent at this pre-tag boundary, so no post-tag PASS
  or tag object is claimed in the closing tree.
- **Governed review-export measurement:** exact release parent exports
  **2,910,500 bytes / 158 tracked entries / 2 retained cycles**. **Binding
  stop-fire cycle first:** with the exact release-parent reservoir spent,
  no-lever export fires in **v0.49**; without that draw export fires in
  **v0.50** before State in **v0.51**. Under all three unissued one-time
  grants, State binds in **v0.54** before export in **v0.58**. Current runway
  is **89,500 bytes / 2.98% / 0.42 high-water cycles** and the export is
  **341,112 bytes above** attention.
- **Recovery attribution:** Grants E, H, and J were not issued. Their exact
  release-parent constructions are **84,896**, cycle-relative **81,854**, and
  **70,541 bytes**, totaling **237,291**. Applying all three produces
  **2,673,209 bytes**, still **103,821 bytes above** attention; none executed.
  Release-parent State is **360,976 / 453,741 bytes**; Grant E yields
  **276,080 / 177,661 headroom**. The exact parent retained-set reservoir is
  **51,003 bytes** and may be spent once. Release-parent growth from activation
  is **41,813 bytes** against the **131,312-byte** strict allowance. The slope
  did not change.
- **Artifact-boundary acceptance:** assembled State is **365,870 /
  453,741 bytes**. The manifest remains **200,440 / 1,048,576 bytes**; the
  latest timed pair matches **3/3 artifacts / 339 pins** in **0.10 s / 0.11 s
  real**.
- **Cycle-document acceptance:** the retained set is **158,641 raw bytes / 4
  paths** against **197,953 bytes**, leaving **39,312 bytes**. The closing
  v0.47 pair is **76,787 raw bytes** against the retained v0.46 pair's
  **81,854 raw bytes**. This runbook is **6,344 bytes** above its **45,197-byte**
  authored blob.
- **Deferral acceptance:** PASS. All **34/34** canonical ledger rows carry
  their latest dated v0.47 close observations. Attention and retained-set
  dispositions are bound to executable measurements; no live subject or
  trigger moved.
- **Divergence acceptance:** PASS. Published v0.17.8 reset the epoch at exact
  remote main. The release parent is its **118-first-parent-commit descendant**
  and carries no measured runtime-behavior or public-surface difference, so no
  count starts and neither trigger fires.
- **Publication acceptance:** PASS at the pre-tag boundary. Executed readback
  keeps `main=993813c755e9f759a4ee165954c7a1df984f6b10`, the v0.47 evidence
  ref exact, published tags exact, and v0.17.6 plus v0.17.9-v0.17.14 absent.
  Grant G was not issued; no publication, main movement, tag movement,
  deletion, or force operation occurred.
- **Checklist acceptance:** PASS at the assembled worktree: **372 checked / 3
  retracted / 363 matched / 363 commits resolved / 9 exemptions**; v0.47 is
  **8/8 checked / 8 matched / 8 commits resolved**.
- **Scope acceptance:** PASS. Only declared release authorities and active
  State/runbook/progress/Architecture/canonical-ledger records move at
  R-CLOSE. No dependency graph, protected byte, fixture, observation,
  closed-cycle document, publisher request, workflow, or unauthorized remote
  ref moves.
- **Stop conditions:** none. Every accepted local, hosted, artifact, capacity,
  lifecycle, and scope gate passes.
- **Golden-E2E delta:** **0**. Exact release-parent golden passes **11/11**.
- **v0.48 findings:** no-lever export is binding at v0.49 with the bounded
  reservoir spent or v0.50 without it; the all-three policy is State-bound at
  v0.54; full E/H/J still misses attention by **103,821 bytes**; all five
  grants remain unissued; six grant-eligible release tags stand behind the
  publication gate; the release parent is **118 first-parent commits** beyond
  published main; and closing cycle-document headroom is **39,312 bytes**.


## Governed artifact byte-boundary authority

- governed artifact byte boundary: path=`STATE.md`; bytes=`453741`
- governed artifact byte boundary: path=`config/protected-artifacts.json`; bytes=`1048576`

**Carried forward byte-identically.** A change to either figure is an architectural
change requiring its own justification and operator authorization. The 3,000,000-byte
export ceiling and the 197,953-byte cycle-document boundary remain separately governed
and, per DR67, are not moved. Per F2 and F3 the reported *cycle* at which each
boundary is reached changes this cycle; that is a convention correction under C55 and
C56, not a boundary change.


## Deferred ledger authority

The canonical population, its unchanged subject and trigger cells, current v0.47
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
  prior cycle or an earlier stage where a construction at this tree can produce it.
- No comparison whose terms are measured at different stages, and no such comparison
  repaired by relabelling rather than recomputing.
- No basis retained after its own stated falsifier has fired; a fired falsifier is
  discharged by replacement, never restatement.
- No term dropped from a projection because it is not recurring. A bounded term enters
  with its bound; only a measured zero enters as zero.
- No projection recorded without its inputs, its falsifier, and the event its reported
  cycle names.
- No relief claim that names a later boundary without naming an earlier one it does
  not move.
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

*Box ids match the `PROGRESS-v0.47.md` entry ids exactly.*

---

## Handoff

One report: each DR executed and whether any measurement refuted its basis; each
C-determination with its reasoning and falsifier; every stop condition triggered or an
explicit none; all five grant outcomes, executed or not-granted with the quantity or
gap named; the entering, post-activation, and closing exports with ceiling runway at
each in bytes and high-water cycles; `STATE.md` against its artifact boundary at the
same three points; the non-cycle growth term attributed by path; the measured
retained-pair transform and what remains of the reservoir; the projected cycle for
each boundary under each policy, with the tree every term was measured at, the event
the cycle names, and which one binds; the DR65 correction as executed; the closing
cycle-document pair in closing bytes against its boundary; this runbook's
authored-to-closing difference; the tags and first-parent commits standing behind the
publication gate; and the v0.48 findings list — findings, not proposed acceptance
criteria.

Then the capacity position as arithmetic rather than a recommendation: the binding
cycle with and without each lever, what remains unspent, this cycle's measured growth
against the allowance Step 3 derived, and whether the slope changed. If it did not,
say so in those words. State the closing runway in high-water cycles against this
cycle's entering **0.49**. The operator decides what follows.


## Provenance

Authored by Claude from the v0.46 delivered export and the v0.46 Codex report.
Everything here is a read of that export or arithmetic over it; no repository command
was executed at authoring time.

Measured by the reviewer at authoring: the export's byte count and file population;
the four retained cycle-document raw sizes and both pair figures; the 669-byte
difference against v0.46's recorded closing tree and its exact 537/132 attribution,
located and measured in both files; the `STATE.md` permanent-tail marker and
first-v0.38-record offsets; the `CHANGELOG.md` lever offset; `STATE.md` against its
artifact boundary; the v0.46 growth decomposition with its State share and residue;
the recomputation of v0.46's two closing State projections at a single stage; and
every derived figure in §6.

Validated by reconstruction: the exact 669-byte reconciliation with zero residue
confirms the delivered byte count and Codex's `export-check` figure are same-kind,
which is what licenses deriving v0.46's terms from their difference.

Read but not verified: every commit, tag, and remote-ref identity; all gate counts;
the hosted evidence result; and the 102-commit unpublished distance. These are
Codex's report, carried as hypotheses for E0. The manifest's 200,440 bytes are
excluded from the export and cannot be measured here at all.

Not measured: whether the delivered export corresponds to the audit child rather than
some later tree. The 669-byte reconciliation is consistent with it and does not prove
it.
