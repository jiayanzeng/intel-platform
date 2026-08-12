# TASKS-v0.50-EXECUTION.md — a bound that widens to admit its violation is not a bound

## Runbook amendments

None at authoring. Codex appends `Step N — <what changed> — <ISO date>` here
before committing any change to a step's **Objective**, **Acceptance criteria**,
or **Done when** text. Nothing else in this file requires disclosure.

---

## Reviewer errors recorded first

Two, both mine, both in v0.49's determinations.

**C68 named a stop and no reconstruction.** Its falsifier — a term above an upper
endpoint blocks close pending recomputation — says what halts, never what replaces
the window. That leaves one available move, widening the window to admit the term
that broke it, and the prohibition against restating a fired basis forbids exactly
that. The C61 defect one level up: there the falsifier stopped short of a
prohibition, here of its own remedy. DR84 and Step 4 supply the successor.

**C70 required an observation v0.49's own Step 4 made impossible.** Its completion
branch needed the next residue observation over *the same included-path population*,
the five record paths — while Step 4 of the same runbook required registering an
executable rule, which necessarily moves `config/invariant-rules.json` and the
scanner. Only the falsifying branch was ever live. DR85 makes the population derived.

Neither is an execution defect. Codex executed both as written.

## 0. Why this cycle exists

Entering runway is **13,028 bytes**, **0.06 high-water cycles**. The series is
**0.76 → 0.68 → 0.67 → 0.49 → 0.34 → 0.21 → 0.06**.

| | export ceiling | `STATE.md` boundary |
|---|---|---|
| no lever | **v0.50** | **v0.51** |
| reservoir spent | **v0.50**, already over | — |
| all three grants | **v0.56–v0.58** | **v0.53–v0.54** |

The export stop v0.49 projected for v0.50 is this cycle. Runway is smaller than any
growth term ever measured, and both v0.49 windows also failed at the delivered tree,
so the basis behind these projections is under replacement while the stop it projected
arrives. Any one of E, H, or J closes v0.50 under the ceiling with room; without one,
closing depends on a cycle-document pair smaller than any since v0.44, against a
growth term no longer bounded. None of this is a recommendation.

## 1. Findings carried in

Priority is blast radius. Quantities live in §6; the determinations that discharge
these live in §3 and §5.

- **F1, blocking.** The export stop is this cycle. After activation retires the v0.48
  pair, the cycle closes under the ceiling only if the closing pair meets the §6
  budget, which no pair since v0.44 has met.
- **F2, blocking.** Both C68 windows failed at the delivered audit child, the first
  tree at which a v0.49 same-kind term exists; C68's own text makes each
  close-blocking. The v0.49 close recorded that the slope did not change — correct at
  the pre-tag release parent, refuted at the tree now delivered.
- **F3, blocking.** A min-max window cannot be refuted by a term above it: admitting
  the term and retiring the oldest yields a wider window containing the term that
  broke its predecessor. R19 binds a series to one measurement *kind*, not to a bound
  that can fail, so nothing executes against this.
- **F4, major.** The v0.49 attribution population is not v0.48's. R19's registration
  moved the registry from **18 to 19 rules** and controls from **130 to 131**, and
  neither the registry nor the scanner is one of the five record paths over which the
  v0.48 term closed at zero residue. C70 therefore takes its falsifying branch.
- **F5, major.** The levers drift apart: Grant H's quantity moved for a second
  consecutive cycle, while bytes above attention after E+H+J rose across three
  measured trees. E and J are fixed regions and H tracks a shrinking pair, so growth
  outpaces recovery. Seven cycles have measured this without executing a lever.
- **F6, minor.** Eight tags stand behind the publication gate, `v0.17.9` through
  `v0.17.16`, `v0.17.6` permanently withheld. Commit distance beyond `main` grew from
  138 to **158**, steady at one tag and ~20 commits per cycle for a fourth cycle.

## 2. Grants — exact required content, all five dormant

None is assumed, implied, or partially in force. Each is in force only when the
operator has issued it with at least the content below, recorded verbatim before the
gated step runs. Any one may be issued alone, any subset in a single message; every
absent block is not-granted. Each states **what it removes**, not a byte figure;
quantities are measured at execution per DR87.

### Grant E — second `STATE.md` archival

> Authorize a second structural archival of `STATE.md`: move the closed-cycle
> records through v0.38 into a new append-only file under `docs/state-archive/`,
> pin it at `structural` grade in the protected manifest, and leave the status
> header and the v0.39-forward records in place. No other byte moves.

The only grant touching both governed boundaries, so the only one changing which
binds; its region has measured the same size for six cycles.

### Grant G — publish `main` and the withheld release tags

> Authorize publishing, once, non-force and atomically: `origin` `main`
> fast-forward to the exact v0.49 audit child, and annotated tags `v0.17.9`,
> `v0.17.10`, `v0.17.11`, `v0.17.12`, `v0.17.13`, `v0.17.14`, `v0.17.15`, and
> `v0.17.16`, each at its verified local object. No other ref moves, and
> `v0.17.6` stays withheld.

Repairs F6; the only grant removing nothing from the export. Ref identities are
hypotheses, re-measured immediately before any push.

### Grant H — review retention depth of one cycle

> Authorize reducing the accepted review-export retention depth from two cycles
> to one, retaining only the active cycle's documents. The 3,000,000-byte ceiling
> and the 197,953-byte cycle-document boundary are both unchanged.

Removes the prior cycle's pair — here v0.49, not v0.48, which activation retires
regardless. Per DR86 the boundary slackens rather than moves.

### Grant J — `CHANGELOG.md` structural archival

> Authorize a structural archival of `CHANGELOG.md`: move the release entries
> from `v0.17.0` backward into a new append-only file under
> `docs/state-archive/`, pin it at `structural` grade in the protected manifest,
> and leave the document header, the Unreleased section, and the v0.17.1-forward
> entries in place. No other byte moves.

`changelog_version()` reads only the first `## vX.Y.Z` heading, so release authority
survives the move.

### Grant K — standing `STATE.md` archival authorization

> Authorize, as a standing rule rather than a single act, that at each cycle's
> close the closed-cycle records older than a stated depth move into the
> append-only `docs/state-archive/` set and are re-pinned at `structural` grade.
> The depth is stated once and does not change without a new authorization.

The only recurring grant, so the only quantity entering a slope rather than a base,
and per F5 the only one not overtaken by growth. Absent it nothing is invented.


## 3. Decisions taken — do not re-litigate

If a measurement refutes a stated basis, record the refutation, stop that step,
continue with the rest, and surface it at handoff.

### DR84 — a bound whose response to violation is to admit the violating term is not a bound

Per F3. A bound used to project a stop states the direction that refutes it *and* the
successor replacing it when refuted. A construction whose only defined response to an
out-of-range term is to include that term supplies no safety content and is not
recorded as supplying any. Min-max windows are not forbidden; one standing as a bound
without a replacement rule that can tighten rather than loosen is.

### DR85 — the attribution population is derived from the changed-path set

Per F4. A term's population is derived at the two trees producing it, from the paths
that actually differ, never carried from a prior cycle's list. Residues, shares, and
floors over different populations are not members of one series. Where a cycle's own
steps guarantee the population changes, no determination may require it to hold.

### DR86–DR89 — carried unchanged

**DR86** (DR80): no accepted boundary or ceiling moves. This is the cycle in which the
ceiling actually binds, where moving it becomes the obvious engineering answer; a
ceiling that moves when reached measures nothing. **DR87** (DR81): lever quantities are
re-derived every cycle, every stage, and against the active cycle — F5 is its second
consecutive confirmation. **DR88** (DR82): patch unless the cycle ships a new route or
an observable public surface, with R15's comparison the executable authority. **DR89**
(DR83): absent Grant G the cycle closes as a tagged local release with no push, as
v0.42 through v0.49 did; the default is not a failure state and requires no operator
contact.

## 4. Retained gate and stop conditions

The full local gate, both Python populations, golden, the registered invariant
self-test, `checklist-audit`, `version-check`, `export-check`, and `cycle-check` all
run as before. None is relaxed. Stop the affected step, record, and continue
elsewhere when any of these hold:

- Any lever or growth term at the entering tree differs from §6 by more than 1%. The
  measurement governs and this document is corrected.
- `export-check` reports the export at or above the ceiling at any point. A hard stop
  for the cycle, not the step: nothing else commits until the export is back under it,
  and it runs at every implementation commit. Per F1 this is expected to be reachable
  on the no-lever path; C76 governs what the cycle then does, and raising the ceiling
  is not among the options.
- `STATE.md` or the retained cycle-document set reaches its governed boundary.
- A remote ref named by Grant G already exists, or resolves to an object other than
  the one measured immediately beforehand.
- Any untracked path outside the E0 activation window, or any protected byte,
  closed-cycle record, observation, or fixture differing from its pinned state.

## 5. Codex-owned determinations

Each is decided and recorded by Codex with its basis and the observation that would
have changed it. None is routed to the operator.

**C73 — what replaces the min-max window.** Discharge DR84 for both governed growth
series: state the quantity each bounds, the direction that refutes it, and what a
refuting observation produces next. The successor must be constructible from
observations in hand and is recorded against the same three same-kind observations
the window had. A construction answering an above-range term by widening is refused
by name. *Falsifier:* a successor yielding a looser projection than the window it
replaces on the v0.47–v0.49 terms.

**C74 — the derived population for the v0.49 terms.** Discharge DR85: take the
changed-path set between the two named audit children by construction, attribute the
whole non-cycle term across it with no unexplained residue, and mark each path
records or code. The five-path list is a prior result, not an input. *Falsifier:* any
unattributed byte, or a diff path absent from the attribution.

**C75 — which branch of C70 fires.** Settle whether the v0.49 residue is
population-different, refuting C63's floor, or same-population, completing it as the
sixth observation. The changed-path set decides; the residue's size does not.
*Falsifier:* if that set holds only the five record paths, F4 falls.

**C76 — how v0.50 closes when no lever is issued.** The decision this cycle turns on.
Before Step 5, determine the closing export the cycle is on track for and select
among: a reduced cycle-document footprint; an early close at smaller scope; or a
ceiling-stop close in which the hard stop fires and the cycle closes without a tag.
The selection comes from measurement at the current tree and is recorded with the
figure producing it. *Falsifier:* a selection whose stated closing export exceeds the
ceiling is not a close, and it is remade before Step 8 assembles.

**C77 — the archival depth in Grant K, if issued.** Stated once, derived from the
region the rule selects at this tree, unchanged without a new authorization. Absent
the grant nothing is invented. *Falsifier:* a depth chosen to hit a byte target
rather than a record boundary.

**C78 — anything E0 surfaces.** Any refuted Step 1 hypothesis becomes a determination
here with its measurement, its consequence for §6, and what it changes downstream.

## 6. The arithmetic, stated once

Ceiling **3,000,000**. Denominator **215,306**. Attention boundary **2,569,388**.
Entering export **2,986,972**, of which **152,257** is the retained cycle-document
set. Runway **13,028 bytes / 0.43% / 0.06 high-water cycles**; **417,584 above**
attention, which therefore continues to fire. Entering `STATE.md` is **424,248 /
453,741**, headroom **29,493**. The retained set against its **197,953** boundary
leaves reservoir **45,696** — larger than the runway, so spending it is unavailable:
it would put the export at **3,032,668**, over by **32,668**.

**The v0.49 same-kind terms**, audit child `d944834a…` to audit child `a03db20a…`:

| quantity | value |
|---|---:|
| export delta | **+32,418** |
| retained-pair transform, **−76,919 + 73,874** | **−3,045** |
| non-cycle term | **35,463** |
| `STATE.md` term | **28,980** |
| residue | **6,483** |
| `CHANGELOG.md` term | **+1,295** |

`STATE.md` supplies **81.72%**, down from **94.64%** at v0.48. The delta, transform,
and `STATE.md` and `CHANGELOG.md` terms are exact; the residue split is C74's.
`config/invariant-rules.json` carries R19 as about **1,964** raw bytes, so the
residue is not the five-path figure its predecessors were.

**Both windows failed**, against C68's export window **29,223–30,495** and `STATE.md`
window **27,719–28,861**:

| series | v0.49 term | upper endpoint | over by |
|---|---:|---:|---:|
| export | **35,463** | 30,495 | **4,968** |
| `STATE.md` | **28,980** | 28,861 | **119** |

Rolling them forward gives **29,223–35,463** and **27,719–28,980** — the projection
basis below, and the only same-kind construction available at authoring. Per DR84 no
safety content is claimed for them; C73 replaces them.

**Levers at the entering tree**, each by construction:

| grant | construction | bytes |
|---|---|---:|
| E | `STATE.md` first v0.38 record at offset **295,388** to permanent-tail marker at **380,284** | **84,896** |
| H | the v0.49 pair, **49,444 + 24,430** | **73,874** |
| J | `CHANGELOG.md` first `## v0.17.0` heading at offset **22,426** to EOF at **92,967** | **70,541** |
| | total | **229,311** |

H was **78,383** for v0.49 and is **4,509** smaller here; the prior figure is the
v0.48 pair and carrying it is the F5 defect.

**Trajectories**, base cycle v0.50, every endpoint retained. Two-lever combinations
fall between the single-lever and all-three rows and are derived at Step 3:

| policy | export base / headroom | fires | over |
|---|---:|---|---|
| no lever | 2,986,972 / 13,028 | **v0.50** | v0.51 |
| E | 2,902,076 / 97,924 | **v0.52–v0.53** | v0.53–v0.54 |
| H | 2,913,098 / 86,902 | **v0.52** | v0.53 |
| J | 2,916,431 / 83,569 | **v0.52** | v0.53 |
| E+H+J | 2,757,661 / 242,339 | **v0.56–v0.58** | v0.57–v0.59 |

`STATE.md` without E is **424,248 / 29,493** and fires in **v0.51**; with E,
**339,352 / 114,389**, firing **v0.53–v0.54**. The v0.51 label carries a warning the
export labels do not: headroom exceeds the rolled upper endpoint by only **513
bytes**, and the last two terms rose. E+H+J still leaves export **188,273 above**
attention, against **151,347** one cycle ago.

**The no-lever close budget.** Activation retires the v0.48 pair, **78,383**, so the
cycle closes under the ceiling when the closing pair plus the non-cycle term stays
under **91,411**: the pair under **55,948** at the realized v0.49 term, or **62,188**
at the smallest ever measured, against v0.49's **73,874**.

The budget binds the pair, so both documents carry a share. At v0.49's **66.9%**
runbook split the loose budget allows a closing runbook of **41,604** and a progress
record of **20,584**; the tight budget, **37,429** and **18,519**. Holding the
progress record at v0.49's **24,430** would exempt a third of the pair from the
discipline this cycle imposes, so it does not.

This runbook's authored blob is **40,559 bytes** against v0.49's **45,635**, a
**11.1%** reduction and the smallest of the series; at v0.49's authored-to-closing
growth of **3,809** it closes near **44,368**, over the loose runbook allowance by
**2,764**. Hold the progress record to its **20,584** share and take the non-cycle
term at the smallest ever measured, and the closing export still lands near
**3,002,764** — the same **2,764** above the ceiling.

So the reduction is real and it is not sufficient, and the shortfall is not a matter
of prose: at the most favourable growth assumption available, this runbook does not
close v0.50 under the ceiling, and no achievable further cut to it does. A lever is
the only construction that closes this cycle. Step 8 reports both documents against
these allowances, and C76 decides against measurement rather than against this
paragraph.

Every figure here is an authoring-time construction over one delivered export. Step 1
settles each by execution, and where the two disagree the measurement governs.

## 7. Dependency gates

No dependency, toolchain floor, or workflow file is in scope. Rust floors remain
offline **1.78** and net **1.86** with the paired 1.85 declared-MSRV refusal; Python
populations remain **3.11** and **3.12**. A C73 control requiring a new dependency or
network access is a stop condition on Step 4. Per F4 any rule registered there
enlarges the population C74 must attribute; that is expected, not a reason to skip it.

## Declared scope

The standing always-allowed set remains `STATE.md`, this runbook, and
`docs/cycles/PROGRESS-v0.50.md`, consulted before forbid. Release-authority
precedence applies only at R-CLOSE. Every pattern is a literal repository glob.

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

`docs/*.md` does not cross a path separator, so `docs/cycles/**` and
`docs/state-archive/**` stay governed by their own rows. The archive path and the
manifest are touched only by Step 5 under Grant E, J, or K; `CHANGELOG.md` is
reachable at R-CLOSE by release-authority precedence and at Step 5 under Grant J.

---

## ACTIVATE

Ordered. The first action is not the declaration.

1. Fill every observation cell in `docs/DEFERRED.md` from measurement, in the
   worktree, before the activation commit, and advance
   `- **Ledger observation cycle:**` to `v0.50` with the update date. An unchanged
   carry-forward is rejected; discharge it by measuring, never by relaxing the check.
2. Correct the Review-export capacity row in the same pass: a dated v0.50 observation
   naming each superseded window and the term that broke it. Subject and trigger
   cells do not move. The row carries the failure, not a rolled-forward window.
3. Move the `AGENTS.md` active-cycle declaration to v0.50, keeping every
   cycle-specific path above the `## 0.` boundary; create
   `docs/cycles/PROGRESS-v0.50.md`; commit this runbook.
4. Advance the review retention pattern through the derived value for the currently
   accepted depth. Grant H changes the depth only at Step 2. A disagreement between
   the derived value and `repomix.config.json` is the finding — record it before
   changing either side.
5. Measure the export immediately after the activation commit, recording the
   retention shift as an observed transform and the post-activation runway beside the
   entering one in bytes and high-water cycles. Read `STATE.md` against its artifact
   boundary at the same commit.
6. Measure this runbook's authored blob against the prior-cycle figures in §6, and
   project the closing pair from it against the budgets there. That projection is
   C76's entering input.

**Acceptance criteria.** `cycle-check` resolves v0.50 from the declaration alone and
passes on its first post-activation run; the retention set derives to the accepted
depth ending at the active cycle; runway and attention state are reported from an
executed export, runway first, with the post-activation reading written beside the
entering one and the transform separating them; `STATE.md` is read against its
artifact boundary at the same commit; the capacity row names both failed windows and
the term that broke each; the projected closing pair is stated against both budgets;
no ledger observation cell remains a template.

**Done when** the cycle is declared, every governed table is populated from
derivation, and the failed windows are recorded as failed in the live row.

## Step 1 · E0 — entering-state reconstruction

Hypotheses from reading a source export. No repository command produced any of them.
A refuted hypothesis is a finding. Where a hypothesis names §6, the figures there are
the claim under test and are not re-copied.

| # | Hypothesis | How to settle |
|---|---|---|
| H1 | Release parent `7380b25c…` → closing commit `fe99d7da…` ← annotated object `cb69afe7…`; audit child `a03db20a…` is its immediate child and entering HEAD, and a detached `v0.17.16` checkout still passes `cycle-check` | `rev-parse`, `cat-file`, first-parent walk; detached checkout, run, remove |
| H2 | Remote `main` is `993813c7…`; `v0.17.7` and `v0.17.8` present; `v0.17.6` and `v0.17.9`–`v0.17.16` absent; the entering audit child is **158** first-parent commits beyond `main` | executed readback |
| H3 | Every §6 opening figure reproduces at the entering tree — export, runway, attention margin, `STATE.md`, retained set, reservoir — at **158** tracked entries and 2 retained cycles | `export-check`, project root; measure the tree |
| H4 | The closing-tree-to-audit-child difference is **+729**: `STATE.md` **+537** and **192** elsewhere. Unlike v0.49's H5 no two-path assumption is asserted | diff the two commits; attribute every byte |
| H5 | The v0.49 pair is **132** above its recorded closing figure of **73,742**, that gap being closing-tree against audit-child stage rather than an error in either | measure both trees; boundary control |
| H6 | F2 holds and both v0.49 terms exceed C68's upper endpoints by the §6 margins | measure both audit children; decompose by path |
| H7 | F4 holds: the changed-path set is wider than the five record paths and contains at least `config/invariant-rules.json` | derive the diff; attribute the residue |
| H8 | F5 holds: each lever measures §6's figure by §6's construction, H against the active cycle | derive the set; measure each region |
| H9 | Activation removes the v0.48 pair and adds this runbook plus the progress skeleton, so the post-activation export sits below the entering tree. The margin is derived at the commit, with this runbook's contribution separate | measure at the activation commit |
| H10 | Registry 19 rules / 131 controls; exemptions 9; retractions 3; the canonical ledger holds 34 rows; the v0.49 closing checklist reconciles at its own recorded population | run the tools; derive, never copy |

**Expected untracked set.** Empty everywhere except between creating this runbook and
the activation commit that tracks it, when it is exactly this runbook and
`PROGRESS-v0.50.md`. Any other untracked path is a stop condition. Plus the standing
entering measurements: full `./run ci-local`, `invariant-scan --self-test`, both
Python populations, and golden — counts, not adjectives.

**Acceptance criteria.** Every hypothesis carries a dated verdict: confirmed, refuted,
or unmeasurable with a stated reason; H1 and H2 are settled by executing rather than
citing prior records; H4 attributes every byte or names the residue and what produced
it; H3 and H5 through H9 are each settled by construction at a named tree rather than
by reading this document; no figure is established by appearing here.

**Done when** the entering state is reconstructed from execution alone.

## Step 2 · RETENTION — set the depth

Runs whether or not Grant H is present. If issued, change `CYCLE_RETENTION_DEPTH`,
re-derive the retention pattern from it, and record `applied`. If absent once this
step completes, record `not-granted` — not `not-applicable`, which would claim the
step could not have executed.

Per F5, Grant H's quantity is derived against the active cycle before it is measured.
Under depth 2 the v0.48 pair leaves at activation regardless; what H removes is the
v0.49 pair. A disposition citing the v0.48 pair's size is a DR87 defect even if that
size is correctly measured.

**Acceptance criteria.** The retention pattern derives from the accepted depth rather
than being restated; the depth disposition is written in the form the deferred-ledger
authority section requires; the retained set derives to that depth ending at the
active cycle; the grant's construction is evaluated against the active cycle before
any figure is attached to it; the cycle-document boundary is unchanged and its
post-change headroom stated; `cycle-check` and the deferral audit pass at the
post-commit state.

**Done when** the retention depth is set from the grant outcome and the derived
pattern agrees with it.

## Step 3 · CAPACITY — derive the population, then the terms

No lever executes here. This step establishes what is true so Steps 4, 5, 8 and the
operator all work from one measurement.

1. Re-derive the denominator from the governed series rather than copying it, and
   record whether any later adjacent increase exceeds it.
2. Measure each lever by its §6 construction at the entering tree, in raw bytes, with
   Grant H's pair identified against the active cycle first, and derive the two-lever
   combinations §6 leaves out. If Grant K is issued, measure the region its rule
   selects.
3. Discharge C74, then C75 from the same set.
4. Re-derive the reservoir at each stage independently, recording whether spending it
   is available at all against that stage's export headroom.

**Acceptance criteria.** The denominator is re-derived rather than copied; every lever
is measured by construction at the entering tree and against the active cycle; the
changed-path set is derived from the diff rather than carried, with every byte of the
non-cycle term attributed across it; C75 is settled from that set rather than from the
residue's size; each stage's reservoir is derived independently and its availability
stated against that stage's headroom; each projection carries its inputs, its
falsifier, and the event its label names; no rolled window is presented as a bound.

**Done when** one measured basis exists for the whole cycle and every projection on it
is falsifiable.

## Step 4 · BASIS — replace the window that absorbs its own falsification

**Objective.** Discharge DR84 with something that executes. C68's windows failed and
the only move they define is the one the prohibitions forbid, so the cycle produces a
successor basis and a registered rule that fails when the successor is misapplied.

1. Settle C73 for both governed growth series, on the same v0.47–v0.49 observations
   the window had.
2. Register the rule with an executable `fail_before` and a site-specific file and
   line assertion, so the planted control fails first at a named site and passes only
   after the successor is in place. A structural claim that passes vacuously is not
   the control.
3. Give the rule a nonempty witness set drawn from the governed series.

**Acceptance criteria.** The successor basis is constructible from observations
already in hand rather than deferred; its refutation direction is stated and a
refuting observation produces a defined next basis; the planted control fails at a
named file and line before the change and passes after; the witness set is nonempty
and derived from the governed series; the self-test passes at the post-commit state
with no existing rule's reach reduced; the C73 comparison against the retired window
uses identical inputs.

**Done when** an executable rule stands between a failed bound and a wider one.

## Step 5 · ARCHIVE — dormant, Grants E, J, and K

Runs whether or not any grant is present. For each of E, J, and K record `applied`
with its measured quantity, or `not-granted` with the quantity the grant would have
recovered, derived at this tree. Grant K additionally settles C77 only if issued.

This is the step F1 and F5 both point at, and the only one whose outcome changes
whether the cycle can close. Per C76 the closing route is selected before it runs, so
its outcome is recorded against a decision already made rather than used to justify
one afterward. Nothing here is a recommendation.

**Acceptance criteria.** Each disposition is recorded as applied or not-granted with a
quantity derived at this tree and none copied from §6 or a prior cycle; the archive
path and the manifest stay untouched unless a grant is in force; under any applied
grant the export and both governed boundaries are read at the post-commit state and
the manifest re-verified; absent all three, the gap between what they would recover
and what the ceiling requires is stated.

**Done when** all three dispositions are recorded with derived quantities.

## Step 6 · PUBLISH — dormant, Grant G

Runs whether or not Grant G is present. Absent it, record `not-granted` per DR89.
Present it, re-measure every named object immediately beforehand, confirm by fresh
`ls-remote` that no target ref exists, then push non-force and atomically.

**Acceptance criteria.** The disposition is recorded as applied or not-granted; the
tag count and commit distance behind the gate are derived at this tree; under the
grant every ref identity is re-measured immediately before the push and the readback
recorded; no ref moves beyond the grant's exact list; `v0.17.6` is untouched.

**Done when** the publication disposition is recorded and no unauthorized ref moved.

## Step 7 · RE-MEASURE — hosted, conditional

Authenticate an exact release-grade evidence candidate against a hosted run. The
evidence-ref push is covered by the standing authority in `AGENTS.md` when every
condition there holds; a pre-existing ref is a finding.

**Acceptance criteria.** The candidate commit is exact and named; the hosted run and
attempt are recorded; blocking identities, receipts, and attestations are each
reported as counts with rejections stated even when zero; both population comparisons
derive their equivalence rather than asserting it; any named, reasoned skip carries
its reason; the evidence ref is confirmed absent immediately before the push and
created exactly once.

**Done when** hosted evidence is anchored to an exact candidate or its absence is
recorded with the reason.

## Step 8 · R-CLOSE

Select the version by DR88 from R15's executable comparison. Assemble the release
parent, run the pre-tag gate, close per DR89 unless Grant G is in force, and record
the closing export, `STATE.md`, cycle-document pair, and manifest against their
boundaries. Per C76, a ceiling-stop close is recorded here and creates no tag.

**Acceptance criteria.** The version derives from all five executable authorities and
R15's comparison, not from the disposition intent; the pre-tag gate passes at the
assembled worktree before any tag exists; the closing tree's export and both boundary
readings are executed at that tree; the closing runbook and progress sizes are each
reported against the authored blob and against the budgets this cycle set for them;
the tag, if created, peels to the closing commit and no ref moves beyond what DR89 or
an issued Grant G permits; the immediate audit child records the closing export as a
measured delta rather than a newer governed figure; an export at or above the ceiling
at close is recorded as the fired stop it is.

**Done when** the cycle is closed and every governed row carries a closing measurement.

## Governed artifact byte-boundary authority

- governed artifact byte boundary: path=`STATE.md`; bytes=`453741`
- governed artifact byte boundary: path=`config/protected-artifacts.json`; bytes=`1048576`

**Carried forward byte-identically.** A change to either figure is an architectural
change requiring its own justification and operator authorization. The export ceiling
and the cycle-document boundary remain separately governed and, per DR86, are not
moved — including in the cycle in which the ceiling binds, the only cycle in which the
prohibition has ever cost anything.

## Deferred ledger authority

The canonical population, its unchanged subject and trigger cells, current v0.50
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
- No archived record, closed-cycle document, observation, fixture, or immutable local
  record edited. Moving a dated measurement is permitted; changing one is not.
  Corrections are forward and dated. `docs/state-archive/**` and
  `config/protected-artifacts.json` are touched only by Step 5 under Grant E, J, or K.
- No standing authorization assumed, widened, or extended beyond the exact rule its
  grant states. A cycle never widens its own authority.
- No push beyond Grant G's exact refs and the standing evidence-ref authority; no
  force-push, ref deletion, or tag movement anywhere, ever; no tag created before the
  pre-tag gate has passed at that tree. The `v0.17.6` tag, its object, and its target
  are never moved, deleted, re-pointed, or published.
- No wire request of any kind, and no control requiring network access to succeed.
- No lever quantity, boundary input, population figure, or document size copied from a
  prior cycle, an earlier stage, a checker's own output, or a handoff report where a
  construction at this tree can produce it. No cycle-relative quantity carried across
  cycles: the relation is re-evaluated before the figure is.
- No comparison whose terms are measured at different stages or over different
  populations, and none repaired by relabelling rather than recomputing. A member
  measured elsewhere is absent, not adjusted; no residue, share, or floor crosses a
  population change.
- No bound retained whose only defined response to an out-of-range term is to admit
  that term. Widening is not recomputation. No basis retained after its own falsifier
  has fired; a fired falsifier is discharged by replacement, never restatement.
- No projected cycle reported as a single value where the basis produces a range, and
  no projection recorded without its inputs, its falsifier, and the event its cycle
  label names. No term dropped because it is not recurring: a bounded term enters with
  its bound, and only a measured zero enters as zero.
- No refutation test recorded without the direction that makes it one, and none whose
  falsifier stops short of a prohibition governing it or of its own successor basis.
- No relief claim naming a later boundary without naming an earlier one it does not
  move, and no one-time activation credit reported as a change in slope.
- No acceptance criterion discharged by inspection where a registered self-testing
  rule with an executable `fail_before` can exist, none discharged by an executable
  whose witness set is empty, and no determination whose satisfying condition the same
  runbook's own steps make unreachable.
- No hardcoded scope list where the scope can be derived, and no step that newly
  tracks a file accepted until every gate classifying tracked files has run at the
  tracked state.
- No change that reduces the reach of an existing control, or widens a trigger, to
  make a failure disappear. The retired amendment exclusion is not reintroduced under
  any name, and neither the export ceiling nor any artifact boundary is moved.
- No retraction added without quoting the bar and obtaining an operator decision.

## Cycle checklist

- [x] ACTIVATE
- [ ] E0
- [ ] RETENTION
- [ ] CAPACITY
- [ ] BASIS
- [ ] ARCHIVE
- [ ] PUBLISH
- [ ] RE-MEASURE
- [ ] R-CLOSE

*Box ids match the `PROGRESS-v0.50.md` entry ids exactly.*

---

## Handoff

One report: each DR executed and whether any measurement refuted its basis; each
C-determination with its reasoning and falsifier; every stop condition triggered or an
explicit none; all five grant outcomes with the quantity or gap named; the entering,
post-activation, and closing exports with runway at each; the derived changed-path
population and the full attribution over it; both governed boundary readings; each
cycle document against its §6 allowance; and the route C76 selected with the
measurement that produced it.

## Provenance

Authored 2026-08-12 by the reviewer against delivered audit child
`a03db20a5f9b6d39d30e8bbf78d5cdbdd46c082b`, a **2,986,972-byte** repomix export, and
the v0.49 handoff report.

Two reviewer errors are recorded at the head of this file rather than here, because an
error is what a reader should see first. Two more were caught during authoring. The
first draft of §6 presented the rolled-forward windows as this cycle's basis, the
construction DR84 prohibits; they are now marked as a basis under replacement. That
draft also ran to **49,182** authored bytes — larger than v0.49's **45,635** — while
arguing the pair must shrink, and was rewritten rather than delivered. Its successors
mis-derived this runbook's own budget by holding the progress record at v0.49's size,
exempting a third of the pair from the discipline the cycle imposes; §6 now allocates
proportionally.

Reconciliation: every reported figure matched the delivered export except the
cycle-document set, reported at **152,125 / 4 paths** and measured here at
**152,257**. The **132-byte** difference is the v0.49 pair at the tagged closing tree
against the same pair at the delivered audit child — both correct at their own stage,
neither an error. The report's statement that the same-kind slope did not change was
correct at the pre-tag release parent and is refuted at the delivered audit child.

Pre-flight: executed against `tools/cycle_check.py` and `tools/checklist_audit.py` at
the delivered tree — open-state, step-heading form under both parsers, step-to-box
correspondence, the cross-step acceptance-criterion rule, declared-scope parse,
byte-boundary lines, retention-disposition form, and canonical-heading restatement.
The harness was controlled by planting a wrong step separator, a cross-step measured
quantity, and a malformed boundary line, and confirming each was caught.
