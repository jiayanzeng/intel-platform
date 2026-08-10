# TASKS-v0.44-EXECUTION.md — the levers are cycle-relative, and the ceiling is the constraint

## Runbook amendments

None at authoring. Codex appends `Step N — <what changed> — <ISO date>` here
before committing any change to a step's **Objective**, **Acceptance criteria**,
or **Done when** text. Nothing else in this file requires disclosure.

---

## 0. Why this cycle exists

The entering export sits **163,334 bytes below the hard 3,000,000-byte ceiling**,
which is **0.76** governed high-water growth cycles. No cycle has entered below
one cycle of runway before. Activation alone repairs part of that, because the
oldest retained cycle pair leaves the export when the active cycle advances —
but the repair is worth about one cycle, not more, and the trend that produced it
is unchanged.

Three cycles have recorded the attention predicate as fired and attributed the
shortfall to an unissued lever. This cycle stops carrying lever figures forward
at all, because they are cycle-relative and go stale silently. What Grant H
recovers is whatever the retained set drops when the depth changes, and that is a
different quantity every cycle. The same is true of the archival regions as their
source documents grow.

The cycle also retires a bounded piece of history. The three untracked amendment
inputs have been protected by a standing prohibition, an enumerated Repomix
exclusion, and an expected-untracked-set clause since v0.39. The operator has
copied them outside the repository. Removing the exclusion is deliberate: it
restores `export-check`'s untracked rejection over `docs/cycles/`.

---

## 1. Findings carried in

Priority is blast radius, not effort.

| # | Priority | Finding |
|---|---|---|
| F1 | **blocking-risk** | The entering export leaves **163,334 bytes / 0.76 high-water cycles** below the 3,000,000-byte ceiling. The complete activation transform restores it to **209,202 bytes / 0.97 cycles**. If later growth equals v0.43's **104,232 bytes** and no grant is issued, runway falls to **104,970 bytes / 0.49 cycles**. The direction, not the level, is the finding. |
| F2 | **blocking-risk** | Lever figures carried between cycles are wrong by construction. Grant H's recorded **88,665** was the v0.42 pair. At v0.44 that pair leaves the export at activation with no grant at all, and Grant H instead drops the v0.43 pair — a different and larger quantity. Any cycle that reuses a prior lever figure double-counts. |
| F3 | **major** | Whether attention clears at close is now decided by this cycle's own growth rather than by lever availability. From the exact post-activation base, the three raw constructions supply **257,079 bytes** and leave a strict **35,668-byte** growth allowance before attention; the next byte fires it. v0.43 added **104,232**. The margin is real and thin. |
| F4 | **major** | `v0.17.9` and `v0.17.10` are both closed, local, and unpublished; remote `main` trails the entering audit child by 46 first-parent commits. Two closed releases now sit behind one publication gate. |
| F5 | **major** | Raw repository bytes and Repomix content bytes differ by one terminal newline per file. The v0.42 pair is **88,667** raw against the **88,665** carried in Architecture and the ledger. This is the same artifact v0.43's H7 found on `STATE.md`. Boundaries are measured in raw bytes; content-payload figures must not be carried into them. |
| F6 | **minor** | The ledger row `Amendment-input exclusion is an enumerated prefix list` states its trigger in terms of the exact pattern this cycle deletes. Removing the pattern without discharging the row leaves a trigger with no subject. |
| F7 | informational | The delivered export measures **2,836,666 bytes** against v0.43's recorded closing **2,835,998**. The **668-byte** difference reconciles exactly to the audit child: **537** bytes of `STATE.md` audit paragraph plus the **131**-byte audit line appended to the prior cycle's progress record. Both figures are correct at their own commits. No discrepancy exists. |
| F8 | reviewer error | The reviewer's first pass at this runbook asserted that archival could not clear attention under any combination of levers. That conclusion used the prior cycle's Grant H figure and therefore double-counted the pair that activation removes for free. It was wrong. The corrected arithmetic is §6, and F2 is the general form of the mistake. It is recorded here rather than silently fixed. |

---

## 2. Grants — exact required content, all four dormant

None is assumed, implied, or partially in force. Each is in force only when the
operator has issued it with at least the content below; Codex records the grant
text verbatim before the gated step runs. Any one may be issued alone, and any
subset may be issued in a single message.

Each grant's recovery is stated as **what it removes**, not as a byte figure.
Step 3 measures the quantity at the entering tree. This is the direct response to
F2, and it is why no number appears in a grant heading.

### Grant E — second `STATE.md` archival

> Authorize a second structural archival of `STATE.md`: move the closed-cycle
> records through v0.38 into a new append-only file under `docs/state-archive/`,
> pin it at `structural` grade in the protected manifest, and leave the status
> header and the v0.39-forward records in place. No other byte moves.

Removes the region between the first v0.38 record and the permanent-tail marker.

### Grant G — publish `main`, `v0.17.9`, and `v0.17.10`

> Authorize publishing, once, non-force and atomically: `origin` `main`
> fast-forward to the exact v0.43 audit child, annotated tag `v0.17.9` at its
> verified local object, and annotated tag `v0.17.10` at its verified local
> object. No other ref moves, and `v0.17.6` stays withheld.

Repairs F4 entirely. Ref identities are hypotheses at authoring time; Codex
re-measures every object immediately before any push, and a grant does not
transfer to different objects. A pre-existing remote ref is a finding, not a
detail.

### Grant H — review retention depth of one cycle

> Authorize reducing the accepted review-export retention depth from two cycles
> to one, retaining only the active cycle's documents. The 3,000,000-byte ceiling
> is unchanged.

Removes the immediately prior cycle's runbook and progress record. This is the
only lever that recurs; every other lever is spent once. Its quantity grows with
the prior cycle's document sizes, so it is worth more now than when it was first
offered.

### Grant J — `CHANGELOG.md` structural archival

> Authorize a structural archival of `CHANGELOG.md`: move the release entries
> from `v0.17.0` backward into a new append-only file under
> `docs/state-archive/`, pin it at `structural` grade in the protected manifest,
> and leave the document header, the Unreleased section, and the v0.17.1-forward
> entries in place. No other byte moves.

Newly identified this cycle. `changelog_version()` reads only the first
`## vX.Y.Z` heading, so release authority survives the move; the archive
directory is already excluded through the manifest-derived structural class, so
no new Repomix pattern is required.

### Issuing more than one

One message carrying several of the blocks above issues each of them. Codex
records which blocks appeared and treats every absent block as not-granted,
never as implied.

---

## 3. Decisions taken — do not re-litigate

If a measurement refutes a stated basis, record the refutation, stop that step,
continue with the rest, and surface it at handoff.

### DR46 — the 3,000,000-byte ceiling does not move in this cycle

The ceiling is the figure that makes every other capacity control meaningful.
Raising it because the export grew is the prohibited shape: a change that reduces
the reach of an existing control so a failure disappears. If the levers prove
insufficient across v0.44 as well, the ceiling becomes an operator decision taken
deliberately with the arithmetic in front of it — not a reflex inside a cycle
that is already short of room.

### DR47 — ceiling runway is the governing capacity figure; attention is disposed, not chased

Attention distance has driven three cycles of deferral and decided nothing,
because it fires on a two-cycle reserve calibrated to an outlier. Ceiling runway
is what actually fails a cycle. Codex reports both, and reports runway first, in
bytes and in high-water cycles. The attention row still receives a dated
disposition against the measured state: `unheld-lever` while any named lever
remains unissued and recoverable, `measured-change` once the issued levers have
executed and the baseline and current figures differ. Exactly one disposition
prefix and one matching form appear in the cell. Clearing attention is a welcome
side effect of the levers, never a target that justifies a further deferral.

### DR48 — lever quantities are re-derived every cycle, never carried

No lever figure enters a governed row, a grant, or an acceptance criterion by
being copied from a prior cycle. Each is measured at the entering tree by the
construction that defines it. This is the durable fix for F2, and it applies to
Architecture's attention row and the canonical ledger as much as to this runbook.

### DR49 — the cycle's own growth is a capacity term with a budget

The margin in F3 is smaller than v0.43's progress record. The reviewer's runbook
is authored at roughly two-thirds the size of v0.43's for that reason, and the
progress record inherits the same discipline: entries record measurements and
verdicts, not narration of the work. If the pair approaches its boundary at
close, the answer is a shorter record, never a boundary edit.

### DR50 — the expected untracked set is authored as two states, not edited mid-cycle

The operator's instruction was to empty E0's expected-untracked-set in the same
commit that retires the files. Written literally that means editing this
runbook's E0 section at Step 2, which would either fall inside a contract field
and require an amendment disclosure, or sit outside one and evade it — both bad.
Instead E0 declares both states up front: exactly three entering, exactly zero
from Step 2 onward. The set is emptied durably and no mid-cycle runbook edit is
required. This satisfies the instruction's intent and removes its only failure
mode.

### DR51 — version disposition rule, carried unchanged

Patch unless the cycle ships a new route or an observable public surface. R15's
public response-domain comparison is the executable authority for that clause;
prose adjudication does not select a version.

### DR52 — the close defaults to unpublished-local

Absent Grant G the cycle closes as a tagged local release with no push, exactly
as v0.42 and v0.43 did. The default is not a failure state and requires no
operator contact.

---

## 4. Retained gate and stop conditions

The full local gate, both Python populations, golden, the registered invariant
self-test, `checklist-audit`, `version-check`, `export-check`, and `cycle-check`
all run as before. None is relaxed for this cycle.

Stop the affected step, record, and continue elsewhere when any of these hold:

- Any lever, when measured at the entering tree, differs from §6's projection by
  more than 1%. The measurement governs and this document is corrected.
- `export-check` reports the export at or above 3,000,000 bytes at any point.
  This is a hard stop for the cycle, not for the step: nothing else commits until
  the export is back under the ceiling.
- The retained cycle-document set reaches its governed boundary before Step 7.
- A remote ref named by Grant G already exists, or resolves to an object other
  than the one measured immediately beforehand.
- `git status --porcelain` reports an untracked path outside the two states E0
  declares.
- Any protected byte, closed-cycle record, observation, or fixture differs from
  its pinned or committed state.

---

## 5. Codex-owned determinations

Each is decided and recorded by Codex with its basis and the observation that
would have changed it. None is routed to the operator.

### C38 — where the retired exclusion's ledger row lands

The row `Amendment-input exclusion is an enumerated prefix list` has a trigger
naming a pattern this cycle deletes. Codex determines whether it takes a dated
completion, or is restated against the successor condition — an untracked file
appearing under `docs/cycles/` at all. Falsifier: if any tracked file still
depends on the enumerated form after Step 2, completion is wrong.

### C39 — the shape of the retirement commit

The operator requires one commit carrying the file removals, the lifted
prohibition, the vacated Repomix pattern, and the README correction. Codex
determines whether the ledger disposition from C38 belongs in that commit or in
the activation commit, and records which gates classify tracked files before and
after. Falsifier: any gate that classifies tracked files running only at the
pre-removal state.

### C40 — how the archives from Grants E and J relate

If both are issued, Codex determines whether they land as one archive file or
two, and pins accordingly. Falsifier: a single file that makes either source
document's region boundary unstatable, or that forces a later archival to edit an
existing archived byte.

### C41 — whether the entering denominator still holds

The **215,306**-byte denominator descends from the v0.34→v0.35 adjacent governed
delta. Codex re-derives it from the governed series rather than copying it, and
records whether any later adjacent increase exceeds it. Falsifier: a larger
adjacent governed increase anywhere in the series, which replaces the basis and
lowers both boundaries.

### C42 — how a lever is expressed in a governed row after DR48

Governed rows currently carry lever byte figures inline, which is exactly how F2
propagated. Codex determines whether a row states the construction and its
cycle-dated measurement, or states the figure with an explicit measurement date
and cycle. Falsifier: any form under which a reader can copy a figure into a
later cycle without the copy failing a check.

### C43 — anything E0 surfaces

A refuted entering hypothesis is a finding with a determination attached, not an
obstacle to route around.

## Deferred completions

| Deferred item | Dated completion |
|---|---|
| Amendment-input exclusion is an enumerated prefix list | 2026-08-10 — v0.44 Step 2 retired the three untracked inputs and their family exclusion together. The post-removal untracked population is zero; any successor under `docs/cycles/` enters Repomix and is rejected by `export-check` as untracked. R18 permits only dated State and versioned cycle-record occurrences and rejects planted current references. |

---

## 6. The arithmetic, stated once

Ceiling **3,000,000**. Denominator **215,306**. Attention boundary
**3,000,000 − (2 × 215,306) = 2,569,388**. Entering export **2,836,666**, of
which **190,309** is the retained cycle-document set.

**The activation transform.** Advancing the active cycle to v0.44 at depth 2
changes the retained set from the v0.42 and v0.43 pairs to the v0.43 and v0.44
pairs. The v0.42 pair leaves with no grant. This runbook enters.

| Term | Bytes |
|---|---|
| entering export | 2,836,666 |
| complete measured activation transform | −45,868 |
| exact activation-commit base, before any grant or later growth | 2,790,798 |

That base is **221,410 above attention** and **209,202 below the ceiling**, or
**0.97** high-water cycles of runway. The complete transform is authoritative;
the retained-set terms alone do not account for every activation record byte.

**The levers, as constructions.** The figures below are raw repository bytes
measured at exact entering tree `d1af2757…` on 2026-08-10.

| Grant | Removes | Measured raw bytes |
|---|---|---|
| E | `STATE.md` first-v0.38-record to permanent-tail region | 84,896 |
| H | the v0.43 runbook and progress record | 101,642 |
| J | `CHANGELOG.md` from its first `## v0.17.0` heading to end of file | 70,541 |
| E + H + J | | 257,079 |

Runway is stated first per DR47; attention distance is positive while the
construction remains above the boundary.

| Construction | Ceiling runway (bytes / high-water cycles) | Resulting export | Attention distance |
|---|---:|---:|---:|
| none | 163,334 / 0.76 | 2,836,666 | +267,278 |
| E | 248,230 / 1.15 | 2,751,770 | +182,382 |
| H | 264,976 / 1.23 | 2,735,024 | +165,636 |
| J | 233,875 / 1.09 | 2,766,125 | +196,737 |
| E + H | 349,872 / 1.63 | 2,650,128 | +80,740 |
| E + J | 318,771 / 1.48 | 2,681,229 | +111,841 |
| H + J | 335,517 / 1.56 | 2,664,483 | +95,095 |
| E + H + J | 420,413 / 1.95 | 2,579,587 | +10,199 |

**What that buys.** From the exact activation base, all three raw constructions
produce **2,533,719 bytes** before later growth. The maximum addition that still
ends strictly below attention is **35,668 bytes**; **35,669** reaches the
boundary and fires the trigger. With no lever, the maximum addition that still
ends strictly below the ceiling is **209,201 bytes**; **209,202** reaches the
ceiling. These strict allowances cover the progress record plus growth in
State, Architecture, tooling, and tests.

For reference, v0.43's total growth was **104,232**: only **12,023** of it was
cycle-document change, and **92,209** was everything else. A cycle that grows
that way does not clear attention even with all three levers issued.

| This cycle's post-activation growth | No grant | All three |
|---|---|---|
| 45,000 | 0.76 cycles runway, attention +266,410 | 1.96 cycles runway, attention +9,331 |
| 80,000 | 0.60 cycles runway, attention +301,410 | 1.79 cycles runway, attention +44,331 |
| 137,000 | **0.34 cycles runway**, attention +358,410 | 1.53 cycles runway, attention +101,331 |

The row that matters is the first column. Without a grant, this cycle ends
between **0.34 and 0.76** cycles of ceiling runway, and v0.45 would enter worse
than v0.44 did. With all three, it ends between **1.53 and 1.96**. That is what
the grants buy; attention clearing is a knife-edge side effect of growth below
the strict **35,668-byte** allowance and should not drive the decision.

Retained cycle documents: boundary **197,953**, v0.43 pair **101,642**. At depth
2 the v0.44 pair must stay under **96,311**. Exact corrective-RETIRE audit tree
`52364ce…` is **150,617 bytes / 4 paths**, so the v0.44 pair is **48,975 bytes**
and leaves **47,336 bytes** to the boundary. At depth 1 the pair would stay under
**197,953**.

The **215,306-byte** denominator was re-derived by `cycle-check` as the maximum
positive adjacent governed increase, v0.34 **2,527,180 →** v0.35 **2,742,486**;
no later adjacent increase exceeds it. The authored Grant J and combined
projections were each one raw terminal-newline byte low and are corrected above.

---

## 7. Dependency gates

- Step 3 measures the levers; it does not execute them. Steps 4 and 5 execute
  under their grants.
- Grant H is applied at Step 2 and only there, because the retention depth
  governs what Step 7's export measures.
- Grant J's archive is written at Step 4 alongside Grant E's, because both write
  structural-archive bytes and both re-pin the manifest.
- Step 6 runs only if Step 7 will produce a release parent requiring hosted
  evidence.
- No step that newly tracks a file is accepted until every gate classifying
  tracked files has been run at the tracked state.

---

## Declared scope

The standing always-allowed set remains `STATE.md`, this runbook, and
`docs/cycles/PROGRESS-v0.44.md`. Release-authority precedence applies only at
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
`docs/intel-platform-OPERATIONS.md` while `docs/cycles/**` and
`docs/state-archive/**` stay governed by their own rows.
`docs/state-archive/**` and `config/protected-artifacts.json` are touched only by
Step 4 and only under Grant E or Grant J. `CHANGELOG.md` is reachable at R-CLOSE
by release-authority precedence and at Step 4 only under Grant J. This runbook
and `PROGRESS-v0.44.md` reach the worktree through the standing status set,
consulted before forbid.

---

## ACTIVATE

Ordered. The first action is not the declaration.

1. Fill every observation cell in `docs/DEFERRED.md` from measurement, in the
   worktree, before the activation commit. Advance
   `- **Ledger observation cycle:**` to `v0.44` and the update date. A template
   cell naming the cycle without an ISO date fails `check_trigger_freshness` once
   per row; that failure is predicted here and is discharged by measuring, never
   by relaxing the check or copying v0.43's cells forward.
2. Move the `AGENTS.md` active-cycle declaration to v0.44, keeping every
   cycle-specific path above the `## 0.` boundary; create
   `docs/cycles/PROGRESS-v0.44.md`; commit this runbook.
3. Advance the review retention pattern through the derived value for the depth
   currently accepted. Grant H changes the depth only at Step 2, never here. A
   disagreement between the derived value and `repomix.config.json` is the
   finding — record it before changing either side.
4. Measure the export immediately after the activation commit and record the
   retention shift as an observed transform rather than an expected one.

**Acceptance criteria.** `cycle-check` resolves v0.44 from the declaration alone
and passes on its first post-activation run; the retention set derives to the
accepted depth ending at the active cycle; the attention state and the ceiling
runway are both reported from an executed export rather than asserted; no ledger
observation cell remains a template, and each carries a real date and the active
cycle name.

**Done when** the cycle is declared and every governed table is populated from
derivation.

---

## Step 1 · E0 — entering-state reconstruction

Hypotheses from reading a source export. No repository command produced any of
them. A refuted hypothesis is a finding, not an error to route around.

| # | Hypothesis | How to settle |
|---|---|---|
| H1 | Release parent `414179733ec1b5bc9291c06aca4f06103816bb73` → closing commit `e2c454592e2f76155894f5133a01a191eb92667c` ← annotated object `ae49b49fb1160c15a3c83729d2cf6f2236511ff4`; audit child `d1af27577a5c77e051df80a3461e8674c87d95e3` is its immediate child and entering HEAD | `rev-parse`, `cat-file`, first-parent walk |
| H2 | Remote `main` is `993813c755e9f759a4ee165954c7a1df984f6b10`; `v0.17.7` and `v0.17.8` present; `v0.17.6`, `v0.17.9`, and `v0.17.10` absent; the unpublished distance is 46 first-parent commits | R17's executed reading, captured rather than restated |
| H3 | A detached checkout of `v0.17.10` still passes `cycle-check` | detached checkout, run it, remove the worktree |
| H4 | The entering export is **2,836,666 bytes / 158 tracked entries / 2 retained cycles**, **267,278 above** attention and **163,334 / 0.76 high-water cycles** below the ceiling | export at the entering tree; run `export-check` from the project root |
| H5 | F7 holds: the entering export exceeds v0.43's recorded closing figure by exactly 668 bytes, and that difference is the audit child's two records and nothing else | diff the audit child against the closing commit; attribute every byte |
| H6 | Retained cycle documents total **190,309** raw bytes across 4 paths against the **197,953** boundary; the v0.42 pair is **88,667** and the v0.43 pair **101,642** | measure the tree; run the boundary control |
| H7 | F2 holds: advancing to v0.44 at depth 2 drops the v0.42 pair with no grant, so Grant H's lever at this cycle is the v0.43 pair | derive the retained set at the active cycle both before and after activation |
| H8 | F5 holds: the raw-byte and Repomix-content figures for the same file differ by one terminal newline, and Architecture's **88,665** is the content form | compare raw sizes against export payload sizes for the four retained documents |
| H9 | Exactly three untracked paths exist, all under `docs/cycles/`, and no tracked file names any of them | `git status --porcelain`; grep the tracked set |
| H10 | Registry 17 rules / 128 controls; exemptions 9; retractions 3; ledger 35 rows; the v0.43 closing checklist reconciles | run the tools; derive rather than copy |

**Expected untracked set.** Two states, both exact, declared here so that no
mid-cycle edit to this section is required:

| From | Expected `git status --porcelain` untracked paths |
|---|---|
| entering through Step 2 | exactly the three historical amendment inputs under `docs/cycles/`, plus this runbook and the progress record until the activation commit tracks them |
| Step 2 onward | none |

Any other untracked path at any point is a stop condition.

Plus the standing entering measurements: full `./run ci-local`,
`invariant-scan --self-test`, both complete Python populations, and golden —
counts, not adjectives.

**Acceptance criteria.** Every hypothesis carries a dated verdict: confirmed,
refuted, or unmeasurable with a stated reason. H2 and H3 are settled by executing
rather than by citing prior records. H5 attributes every byte of the difference
or records the residue explicitly. H7 and H8 are settled by construction at the
entering tree, not by reading this document. No figure here is treated as
established by appearing here.

**Done when** the entering state is reconstructed from execution alone.

---

## Step 2 · RETIRE — retire the amendment-input family, and set retention

One commit carries the whole retirement, so no intermediate state exists in which
the files are gone but their protections remain.

1. Delete the three untracked amendment inputs from `docs/cycles/`. The operator
   has copied them outside the repository; this cycle does not preserve them.
2. Remove `docs/cycles/AMENDMENT-{r4,v0.36}-*.md` from `repomix.config.json`.
   This is deliberate and is not the cleanup of a dead pattern: with the
   exclusion gone, Repomix collects any future untracked file under
   `docs/cycles/`, and `export-check`'s untracked rejection fails on it. The
   vacated exclusion is the control.
3. Correct the `README.md` claim that the three inputs remain visible in Git
   status. The surrounding paragraph's account of the export imaging its checked
   tree stays; only the sentence made false by item 1 changes.
4. Discharge the ledger row per C38.
5. The standing prohibition protecting these files is absent from this runbook's
   prohibitions and is not reintroduced.

`STATE.md`'s v0.39 EXPORT-TRUTH record also describes the exclusion. It is a
closed record and is not edited. The correction is forward and dated.

**2b — retention depth.** This step runs whether or not Grant H is present. If
Grant H is issued, change `CYCLE_RETENTION_DEPTH`, re-derive the retention
pattern from it, and record `applied`. If Grant H is absent once this step
completes, record `not-granted` — not `not-applicable`, which would claim the
step could not have executed.

**Acceptance criteria.** The retirement lands as one commit; `export-check`
passes at the post-removal tree with an untracked population of zero;
`git status --porcelain` is empty; no tracked file names a retired input or the
vacated pattern except as dated history; the ledger row carries a dated
disposition; the retention pattern derives from the accepted depth rather than
being restated; every gate that classifies tracked files has run at the
post-commit state.

**Done when** the family is retired, its protections are gone with it, and the
export rejects its successor.

---

## Step 3 · CAPACITY — measure the levers as constructions

No lever executes here. This step establishes what is true so Steps 4 and 7 and
the operator all work from one measurement.

1. Re-derive the denominator per C41 from the governed series.
2. Measure each lever by its construction at the entering tree: the `STATE.md`
   region between its first v0.38 record and the permanent-tail marker; the
   prior cycle's runbook and progress pair; the `CHANGELOG.md` region from its
   first `## v0.17.0` heading to end of file. Raw repository bytes, per F5.
3. For each single lever and each combination, derive the resulting export, the
   ceiling runway in bytes and in high-water cycles, and the attention distance —
   runway first, per DR47.
4. Derive the allowance: how much this cycle may add after activation while
   still ending under attention with all levers issued, and separately while
   still ending under the ceiling with none issued.
5. Record whether any lever figure in §6 or in any governed row disagrees with
   its construction, and by how much. Per DR48 the construction wins and the
   document is corrected.

**Acceptance criteria.** Each lever carries a figure produced by a command at the
entering tree rather than carried from §6 or from a governed row; the allowance
in item 4 is derived from those figures and stated in bytes; the denominator is
re-derived rather than copied; a lever disagreeing with §6 by more than 1%
corrects this document; the report leads with ceiling runway.

**Done when** every lever is a construction with a dated figure, and no governed
row still carries an uncorrected inherited quantity.

---

## Step 4 · ARCHIVE — dormant, Grants E and J

Runs only under Grant E, Grant J, or both. Absent both, record `not granted`
against each, name the unspent quantity, and continue.

For each issued grant: move the named region into a new append-only file under
`docs/state-archive/`, leave the source document's header and retained region in
place, pin the archive at `structural` grade, and re-pin the source document.
Structural-archive bytes are written only here and only under a grant.

Grant E's region is bounded by the first v0.38 record and the permanent-tail
marker. Grant J's is bounded by the first `## v0.17.0` heading and end of file;
`changelog_version()` must still resolve from the retained head afterward.

**Acceptance criteria.** Each issued grant's text is recorded verbatim before its
move; no archived byte is edited in transit; every section reference into a moved
region still resolves; `version-check` derives the same release identity before
and after; the manifest verifies with every pin matching; the archive directory
is excluded through the manifest-derived structural class rather than a new
pattern; each unissued grant records its unspent quantity.

**Done when** every issued grant has executed and every unissued one is recorded
as not granted with its lever named.

---

## Step 5 · PUBLISH — dormant, Grant G

Runs only under Grant G. Absent it, record `not granted`, confirm by executed
readback that nothing moved, and continue to a local close.

Re-measure every ref immediately before the push and record the readings. Push
non-force, atomically, exactly the refs the grant names. `v0.17.6` is untouched.
After the push, verify by fresh readback and record the post-push verification
with its date, the annotated objects, and their targets.

**Acceptance criteria.** The grant text is recorded verbatim; every ref identity
is re-measured immediately beforehand and each reading is recorded; a
pre-existing or divergent remote ref stops the step; the push creates exactly the
named refs and no others; post-push readback confirms each object and target
independently of the push output; absent the grant, executed readback confirms
`main`, every tag, and `v0.17.6` unmoved.

**Done when** the publication state is what an executed readback says it is.

---

## Step 6 · RE-MEASURE — hosted, conditional

Runs when Step 7 will produce a release parent requiring hosted evidence. Pin the
evidence candidate, run the hosted workflow, and verify the receipt and bundle
set at release grade under the exact pinned CLI version.

**Acceptance criteria.** The candidate commit is exact and recorded before the
run; blocking identities and attestations are reported as accepted-over-total;
the hosted and local test populations are reconciled with every skip named and
reasoned; a rejected artifact stops the step.

**Done when** the evidence set is anchored to an exact commit and an exact run.

---

## Step 7 · R-CLOSE

Assemble the release parent, then close over it. Option C throughout: untagged
release parent, separate closing commit carrying the record, annotated tag over
the closing commit, immediate audit child carrying the closing-tree export
measurement and its delta.

Select the version by DR51 from R15's executable comparison. Derive the release
identity from all five authorities rather than asserting it. Record the governed
export measurement at the release parent and the cycle-ending audit at the
closing tree in the immediate child.

Correct forward, in this cycle's records, the three figures F2, F5, and F6
identify: the cycle-relativity of the retention lever, the raw-byte form of the
pair figure, and the retired exclusion's status. All corrections are dated and
none edits a closed record.

**Acceptance criteria.** The release identity derives from every executable
authority with no hardcoded expectation; the export measurement at the release
parent and the audit at the closing tree are both recorded, with the audit's
delta attributed; the governed attention row carries exactly one dated
disposition in one substantive form, and the row leads with ceiling runway; the
retained cycle-document set is under its boundary or carries its own dated
disposition; the checklist reconciles with every box resolving to a commit; no
tag is created before the pre-tag gate has passed at that tree; the closing
record's release parent is the immediate parent of the closing commit.

**Done when** the cycle is closed, tagged locally, and audited, with publication
state exactly what Step 5 established.

---

## Cycle closing record

- **Cycle closed:** 2026-08-10
- **Release disposition:** release (as of 2026-08-10)
- **Release:** `v0.17.11`
- **Release commit:** `b16d09fb29c63b5d5b91c867f778dad2bea8754c`
- **Evidence candidate:** `6ec0b150d02de5c6e6e04856b2f350876aff4844`
- **Candidate hosted run:** `31396694517` attempt 1
- **Disposition reason:** DR51 selects patch v0.17.11. The cycle retires
  obsolete review inputs and changes lifecycle controls, capacity accounting,
  release authorities, and governing records only. R15 derives **0 differences
  across 6 routes / 31 status-media variants / 112 field occurrences**; no
  production runtime behavior, dependency, publisher configuration, protected
  byte, entitlement/licensing outcome, public route, response field/type, or
  serialized `/v1/*` value-domain value moved. Neither minor clause fires.
- **Release identity:** `version-check` derives 0.17.11 from all five executable
  authorities and reports **3** offline pins, **22** offline-floor restatements,
  **2** net-floor restatements, and **3** release restatements across **598**
  tracked files. The untagged release parent is this closing record's immediate
  parent. This tree contains no tag-object field.
- **Anchored evidence:** exact candidate `6ec0b150d…` and hosted run 31396694517
  pass **9/9** blocking identities and persist **9 receipts / 9 Sigstore
  bundles**, accepted **9 / rejected 0** by the release-grade verifier. The
  later version-only release parent passes **22/22** local identities; Python
  3.11.4 and 3.12.13 each pass **404/404**, registered self-test passes **18/18
  rules / 130 controls**, and embedded plus standalone golden pass **11/11**.
  Both hosted population comparisons derive equivalent **404** tests from local
  **404/404** and hosted **403 passed + 1** named, reasoned, `on_site` skip.
- **Pre-tag gate verdict:** PASS at the assembled closing worktree. Direct local
  v0.17.11 resolution returned absent; `cycle-check` reported
  `local-tag-reconciliation=pre-tag`,
  `tag-independent-assertions=verified`, and exact release parent
  `b16d09fb29c63b5d5b91c867f778dad2bea8754c` before any tag existed.
- **Post-tag gate verdict at this tree:** not applicable. Direct local tag
  resolution is absent at the assembled worktree, so this record claims no
  post-tag PASS and carries no tag-object value.
- **Governed export:** exact release parent
  `b16d09fb29c63b5d5b91c867f778dad2bea8754c` produces **158 derived / 158
  exported / 2,834,973 bytes / 2 retained cycles**, retaining v0.43–v0.44 and
  excluding the complete derived raw-wire and structural-archive classes.
  Ceiling runway is **165,027 bytes / 5.50% / 0.77 high-water cycles** below
  the unchanged 3,000,000-byte ceiling. The export stands **265,585 bytes
  above** the 2,569,388-byte attention boundary and misses the 2.5-cycle runway
  target by **373,238 bytes**.
- **Recovery attribution:** Grant E was not issued and leaves **84,896 raw
  bytes** unrecovered. Cycle-relative Grant H was not issued and leaves the
  v0.43 pair's **101,642 raw bytes** unrecovered. Grant J was not issued and
  leaves **70,541 raw bytes** unrecovered. All three would yield **2,577,894
  bytes**, still **8,506 bytes above** attention, while leaving **422,106 bytes
  / 14.07% / 1.96 cycles** below the ceiling. None executed.
- **Forward corrections:** F2 now states that Grant H drops the immediately
  prior v0.43 pair at this cycle, not whichever pair a prior record measured.
  F5 distinguishes v0.42's **88,665-byte Repomix-content / 88,667-byte raw**
  pair and uses raw bytes for retained-set governance. F6 is a dated completion:
  the amendment-input exclusion is retired, absent from the active ledger, and
  guarded by R18. No closed record was edited.
- **Artifact boundaries:** assembled State is **280,679 / 453,741 bytes**. The
  protected manifest is **200,440 / 1,048,576 bytes**; the latest timed pair
  matches **3/3 artifacts / 339 pins** in **0.13 s / 0.09 s real**. Neither
  artifact boundary nor timing trigger fires.
- **Cycle-document boundary:** the retained active-plus-prior set measures
  **176,287 raw bytes / 4 paths** against **197,953 bytes**, leaving **21,666
  bytes**. The v0.44 closing runbook/progress pair is **74,645 raw bytes**
  against v0.43's **101,642-byte
  raw** pair. The assembled-tree disposition is recorded in Architecture and
  the canonical ledger.
- **Deferral disposition:** all **34/34** canonical rows carry their latest
  dated v0.44 close observations. Attention uses one substantive
  `kind=unheld-lever` record. The retired amendment-exclusion subject exists
  only as a dated runbook completion; no live subject or trigger was reworded.
- **Divergence disposition:** publication of v0.17.8 reset the current epoch to
  **0** at `993813c…`. The release parent is published main's **65-commit**
  first-parent descendant and changes lifecycle/checker controls, governing
  records, and release authorities only. R15 reports zero public differences;
  no measured runtime-behavior difference starts or continues a count.
- **Scope reconciliation:** release authority changes only `Cargo.lock`,
  `apps/cored/Cargo.toml`, both shell version literals, `CHANGELOG.md`,
  `README.md`, and the State version header/body. Active State, runbook,
  progress, Architecture, and canonical ledger carry the close. No dependency
  graph, protected byte, fixture, observation, closed-cycle document, publisher
  request, workflow, or unauthorized remote ref moved during R-CLOSE.
- **Publication boundary:** fresh executed readback keeps remote
  `main=993813c755e9f759a4ee165954c7a1df984f6b10`, resolves the authorized v0.44
  evidence ref to `6ec0b150d…`, leaves published tags exact, and keeps v0.17.6,
  v0.17.9, v0.17.10, and v0.17.11 absent. No release publication, main
  movement, force operation, deletion, or remote tag movement occurred.
- **Checklist reconciliation:** the assembled worktree reports **348 checked /
  3 retracted / 339 matched / 339 commits resolved / 9 exemptions**; v0.44 is
  nonempty at **8 checked / 8 matched / 8 resolved**.
- **Golden reconciliation:** the first release-parent full-matrix attempt could
  not bind a loopback wire test inside the filesystem sandbox and established
  no result. The permission-capable exact release-parent rerun and the
  standalone run pass **11/11** with delta **0**.
- **Decision and control handoff:** DR46 keeps the fixed ceiling; DR47 derives
  the capacity arithmetic; DR48 requires tree-local lever constructions; DR49
  makes dormant archives grant-only; DR50 keeps publication grant-only; DR51
  selects patch and the unpublished-local close. C38–C50 complete with their
  recorded falsifiers; none trips a decision gate.
- **Grant outcomes:** Grants E, G, H, and J were not granted. E leaves **84,896
  bytes**, H leaves **101,642 bytes**, and J leaves **70,541 bytes** unrecovered;
  G leaves published main at v0.17.8. The standing evidence authority created
  only `refs/heads/codex/v0.44-evidence-6ec0b15` and did not authorize
  publication.
- **v0.45 findings:** attention remains fired even after all three measured
  levers by **8,506 bytes**; the retained cycle-document set is approaching its
  independent boundary; published history trails three local release closes by
  **65 first-parent commits** at the v0.17.11 release parent; Rust-floor
  classification registries remain hand-maintained; and declared-scope
  sufficiency remains a recorded risk even though it did not fire in v0.44.

---

## Governed artifact byte-boundary authority

- governed artifact byte boundary: path=`STATE.md`; bytes=`453741`
- governed artifact byte boundary: path=`config/protected-artifacts.json`; bytes=`1048576`

**Carried forward byte-identically.** A change to either figure is an
architectural change requiring its own justification and operator authorization.
The 3,000,000-byte export ceiling remains separately governed and, per DR46, is
not moved. This cycle adds no boundary and moves none.

---

## Deferred ledger authority

The canonical population, its unchanged subject and trigger cells, current v0.44
observations, and active actions live only in `docs/DEFERRED.md`. This runbook
does not reproduce that table.

- **Ledger migration result:** `completed`
- **Retention-depth disposition:** `not-granted`
- **Retention depth:** `2` cycles

Step 2b replaces both retention fields from the measured grant outcome. The
authored values are the absent-grant default, not a prediction.

---

## Standing prohibitions

- Ledger consolidation relocates; it never drops, merges, or rewords a subject or
  trigger. A subject leaves only by dated completion.
- `docs/state-archive/**` and `config/protected-artifacts.json` are touched only
  by Step 4 and only under Grant E or Grant J.
- No archived record edited in transit. Moving a dated measurement is permitted;
  changing one is not.
- No closed-cycle document, observation, fixture, or immutable local record
  edited; corrections are forward and dated.
- No push beyond Grant G's exact refs and the standing evidence-ref authority. No
  force-push, ref deletion, or tag movement anywhere, ever.
- The `v0.17.6` tag, its object, and its target are never moved, deleted,
  re-pointed, or published.
- No tag created before the pre-tag gate has passed at that tree.
- No wire request of any kind. No control adopted that requires network access to
  succeed.
- No lever quantity, boundary input, or population figure copied from a prior
  cycle where a construction at this tree can produce it.
- No expectation, anchor, or figure copied from a checker's own output where the
  construction can produce it independently.
- No acceptance criterion discharged by inspection where a registered
  self-testing rule with an executable `fail_before` can exist.
- No hardcoded scope list where the scope can be derived.
- No acceptance discharged by an executable whose witness set is empty.
- No step that newly tracks a file is accepted until every gate that classifies
  tracked files has been run at the tracked state.
- No change that reduces the reach of an existing control, or widens a trigger,
  to make a failure disappear. The retired amendment exclusion is not
  reintroduced under any name, and the export ceiling is not moved.
- No retraction added without quoting the bar and obtaining an operator decision.

---

## Cycle checklist

- [x] ACTIVATE
- [x] E0
- [x] RETIRE
- [x] CAPACITY
- [x] ARCHIVE
- [x] PUBLISH
- [x] RE-MEASURE
- [x] R-CLOSE

*Box ids match the `PROGRESS-v0.44.md` entry ids exactly.*

---

## Handoff

One report: each DR executed and whether any measurement refuted its basis; each
C-determination with its reasoning and falsifier; every stop condition triggered
or an explicit none; all four grant outcomes, executed or not-granted with the
quantity or gap named; the entering, post-activation, and closing exports with
ceiling runway at each in bytes and in high-water cycles; the closing
cycle-document pair against its boundary; every governed row whose inherited
lever figure was corrected under DR48, with the old and new values; and the v0.45
findings list — findings, not proposed acceptance criteria.

Then the capacity position as arithmetic rather than as a recommendation: the
ceiling runway after this cycle's levers, what remains unspent, this cycle's own
measured growth against the allowance Step 3 derived, and what the next cycle's
growth would have to be to breach the ceiling. The operator decides what follows.

---

## Provenance

Authored by Claude from the v0.43 delivered export and the v0.43 Codex report.
Everything here is a read of that export or arithmetic over it; no repository
command was executed at authoring time.

Measured by the reviewer at authoring: the delivered export's byte count and file
population; the four retained cycle-document raw sizes and the resulting pair
figures; the 668-byte difference against v0.43's recorded closing export and its
attribution to the audit child's two records; the `CHANGELOG.md` region sizes at
five candidate split points; the ledger row count; the decomposition of v0.43's
growth into cycle-document and non-cycle terms; and every derived figure in §6.

Read but not verified: every commit, tag, and remote-ref identity; all gate
counts; and the hosted evidence result. These are Codex's report, carried as
hypotheses for E0 to settle.

Corrected during authoring: the reviewer's first arithmetic pass carried the
prior cycle's Grant H figure into this cycle and concluded that no lever
combination could clear attention. The activation retention shift makes that
double-counting. F8 records the error; F2 and DR48 record its general form; §6 is
the corrected arithmetic. The conclusion reversed as a result.

Not measured: whether the delivered export corresponds to the audit child rather
than some later tree. The 668-byte reconciliation is consistent with the audit
child and with nothing else the reviewer can see, which is evidence, not proof.
