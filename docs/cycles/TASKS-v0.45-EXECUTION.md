# TASKS-v0.45-EXECUTION.md — the levers are a bridge; the recurring term is the problem

## Runbook amendments

None at authoring. Codex appends `Step N — <what changed> — <ISO date>` here
before committing any change to a step's **Objective**, **Acceptance criteria**,
or **Done when** text. Nothing else in this file requires disclosure.

---

## 0. Why this cycle exists

v0.44 did everything right. It retired a bounded history, measured every lever
as a construction, forward-corrected two inherited figures, needed no amendment,
and shrank its own document pair by **26,997 bytes** against v0.43's. The export
still ended **higher** than it started, and this cycle enters at **0.68**
high-water cycles of ceiling runway against v0.44's **0.76**.

That is the finding. Discipline in cycle documents was never the binding term.
The binding term is **31,420 bytes** of non-cycle growth per cycle, of which
`STATE.md` alone is **26,318** — eighty-four percent. Cycle documents rotate out;
State does not.

Three archival levers remain unissued and they now total **230,214 bytes**, down
from **257,079** last cycle, because the retention lever tracks the immediately
prior pair and v0.44's pair was smaller. The lever set shrinks as the project
behaves better. Issued in full at this cycle they move the ceiling breach from
roughly v0.50 to roughly v0.57. They are a bridge of four to seven cycles, not a
fix, because a one-time recovery cannot offset a recurring term.

This runbook therefore does two things: it measures the trajectory rather than
the position, and it puts a standing archival authorization in front of the
operator as Grant K. Everything else is carried forward.

---

## 1. Findings carried in

Priority is blast radius, not effort.

| # | Priority | Finding |
|---|---|---|
| F1 | **blocking-risk** | The entering export leaves **145,804 bytes / 0.68 high-water cycles** below the 3,000,000-byte ceiling, worse than v0.44's entering **0.76** despite v0.44 shrinking its document pair by **26,997**. Projected forward at v0.44's own growth and no lever, the ceiling is breached around **v0.50**; at v0.43-scale growth, around **v0.47**. |
| F2 | **blocking-risk** | Non-cycle growth is **31,420** bytes per cycle and `STATE.md` is **26,318** of it. Grants E, H, and J are one-time or shrinking recoveries against a recurring term. Issuing all three moves the projected breach to roughly **v0.57** and changes nothing about the slope. |
| F3 | **major** | The retention lever is anti-correlated with discipline. Grant H recovered **101,642** at v0.44 and recovers **74,777** here, because it tracks the immediately prior pair and v0.44's pair was smaller. A cycle that writes less makes the next cycle's lever worth less. The lever set fell from **257,079** to **230,214** with no lever spent. |
| F4 | **major** | Four release tags are now unpublished — `v0.17.6` withheld by standing decision, plus `v0.17.9`, `v0.17.10`, and `v0.17.11` — and remote `main` trails the entering audit child by **65** first-parent commits. Each closed cycle adds one tag to the gate. |
| F5 | **major** | Even with all three levers issued, the exact post-activation position leaves only **2,651 bytes** of strict allowance before attention; **2,652** reaches it. The RETENTION audit tree has already added **15,143 bytes**, so attention cannot clear this cycle under the measured lever combination. Reporting it as an open question again would be the fourth consecutive deferral of a settled measurement. |
| F6 | **minor** | A runbook's authored size is not its closing size. v0.44's was authored at **39,254** and closed at **48,500** — the closing record and a completions table added **9,246**. The authored hypothesis omitted the raw file's terminal newline. Any pair-budget projection made at authoring time understates by about that much. Stage matters as much as cycle, per DR48's general form. |
| F7 | **minor** | `docs/DEFERRED.md` carries prose written for a runbook: it announces that per DR40 it is the last runbook to reproduce the table, while being the canonical table. The sentence contradicts its own location and will mislead a reader who arrives at the ledger first. |
| F8 | informational | The delivered export measures **2,854,196 bytes** against v0.44's recorded closing **2,853,527**. The **669-byte** difference reconciles exactly to the audit child: **537** bytes of `STATE.md` audit paragraph plus a **132**-byte audit line in the prior progress record. The same reconciliation held last cycle. Both figures are correct at their own commits. |

---

## 2. Grants — exact required content, all five dormant

None is assumed, implied, or partially in force. Each is in force only when the
operator has issued it with at least the content below; Codex records the grant
text verbatim before the gated step runs. Any one may be issued alone, and any
subset may be issued in a single message.

Each grant states **what it removes**, not a byte figure. Step 3 measures every
quantity at the entering tree, per DR48.

### Grant E — second `STATE.md` archival

> Authorize a second structural archival of `STATE.md`: move the closed-cycle
> records through v0.38 into a new append-only file under `docs/state-archive/`,
> pin it at `structural` grade in the protected manifest, and leave the status
> header and the v0.39-forward records in place. No other byte moves.

Removes the region between the first v0.38 record and the permanent-tail marker.

### Grant G — publish `main` and the withheld release tags

> Authorize publishing, once, non-force and atomically: `origin` `main`
> fast-forward to the exact v0.44 audit child, and annotated tags `v0.17.9`,
> `v0.17.10`, and `v0.17.11`, each at its verified local object. No other ref
> moves, and `v0.17.6` stays withheld.

Repairs F4. Ref identities are hypotheses at authoring time; Codex re-measures
every object immediately before any push, and a grant does not transfer to
different objects. A pre-existing remote ref is a finding, not a detail.

### Grant H — review retention depth of one cycle

> Authorize reducing the accepted review-export retention depth from two cycles
> to one, retaining only the active cycle's documents. The 3,000,000-byte ceiling
> is unchanged.

Removes the immediately prior cycle's runbook and progress record. Recurring, but
per F3 its value tracks the prior pair and falls as cycle documents shrink.

### Grant J — `CHANGELOG.md` structural archival

> Authorize a structural archival of `CHANGELOG.md`: move the release entries
> from `v0.17.0` backward into a new append-only file under
> `docs/state-archive/`, pin it at `structural` grade in the protected manifest,
> and leave the document header, the Unreleased section, and the v0.17.1-forward
> entries in place. No other byte moves.

`changelog_version()` reads only the first `## vX.Y.Z` heading, so release
authority survives the move; the archive directory is already excluded through
the manifest-derived structural class.

### Grant K — standing `STATE.md` archival authorization

> Authorize, as a standing rule rather than a single act, that at each cycle's
> R-CLOSE `STATE.md` records for cycles closed more than six cycles before the
> active cycle are moved into an append-only file under `docs/state-archive/`
> and pinned at `structural` grade, with the status header and the permanent
> tail untouched. This standing authorization covers only that rule; every
> other structural-archive write remains ask-first, and the 3,000,000-byte
> ceiling is unchanged.

This is the only grant that addresses F2. It converts the recurring **26,318**
bytes per cycle of State growth into a recurring offset of roughly the same size,
which flattens the slope rather than lowering the level once. It is also the only
grant that moves an ask-first boundary, and it does so by the operator's own act
rather than by a cycle deciding to widen its own authority — which no cycle may
do. The six-cycle depth is the reviewer's proposal, not a measurement; C46
settles it.

### Issuing more than one

One message carrying several of the blocks above issues each of them. Codex
records which blocks appeared and treats every absent block as not-granted,
never as implied.

---

## 3. Decisions taken — do not re-litigate

If a measurement refutes a stated basis, record the refutation, stop that step,
continue with the rest, and surface it at handoff.

### DR53 — the reported capacity figure is the trajectory, not the position

Three cycles have reported a position against attention and a position against
the ceiling, and each looked survivable in isolation while the slope did not
change. From this cycle the governed capacity report leads with the projected
cycle at which the ceiling is breached under the measured growth terms, and
carries the position beneath it. A projection is stated with its inputs and its
falsifier, never as a forecast whose basis is unstated.

### DR54 — the 3,000,000-byte ceiling does not move in this cycle

Unchanged from DR46. Raising the ceiling because the export grew is the
prohibited shape. Grant K is the opposite move: it changes what the project
writes, not what the control accepts.

### DR55 — attention is recorded as settled, not deferred again

Per F5 no lever combination clears attention at this cycle, and Step 3 measures
that rather than assuming it. The governed row carries one dated disposition in
one substantive form: `unheld-lever` while any named lever remains unissued and
recoverable, `measured-change` once issued levers have executed and the baseline
and current figures differ. What the row must not do again is describe the
shortfall as pending an unissued lever without stating that the full lever set is
insufficient. Exactly one disposition prefix and one matching form appear in the
cell.

### DR56 — lever quantities are re-derived every cycle and every stage

DR48 carried forward, widened by F6. No lever figure, pair figure, or document
size enters a governed row, a grant, or an acceptance criterion by being copied
from a prior cycle **or from an earlier stage of this cycle**. An authored size
is not a closing size, and a projection that mixes the two is an error of the
same class as mixing cycles.

### DR57 — the version disposition rule, carried unchanged

Patch unless the cycle ships a new route or an observable public surface. R15's
public response-domain comparison is the executable authority; prose
adjudication does not select a version.

### DR58 — the close defaults to unpublished-local

Absent Grant G the cycle closes as a tagged local release with no push, as v0.42,
v0.43, and v0.44 did. The default is not a failure state and requires no operator
contact. Codex records the tag count now standing behind the gate.

---

## 4. Retained gate and stop conditions

The full local gate, both Python populations, golden, the registered invariant
self-test, `checklist-audit`, `version-check`, `export-check`, and `cycle-check`
all run as before. None is relaxed for this cycle.

Stop the affected step, record, and continue elsewhere when any of these hold:

- Any lever or growth term, when measured at the entering tree, differs from §6's
  projection by more than 1%. The measurement governs and this document is
  corrected.
- `export-check` reports the export at or above 3,000,000 bytes at any point.
  This is a hard stop for the cycle, not for the step: nothing else commits until
  the export is back under the ceiling.
- The retained cycle-document set reaches its governed boundary before Step 7.
- `STATE.md` reaches its governed artifact byte boundary.
- A remote ref named by Grant G already exists, or resolves to an object other
  than the one measured immediately beforehand.
- `git status --porcelain` reports any untracked path outside the activation
  window described in E0.
- Any protected byte, closed-cycle record, observation, or fixture differs from
  its pinned or committed state.

---

## 5. Codex-owned determinations

Each is decided and recorded by Codex with its basis and the observation that
would have changed it. None is routed to the operator.

### C44 — how the trajectory is expressed so it cannot go stale

DR53 requires a projected breach cycle in a governed row. Codex determines
whether that row states the projection with its inputs inline, or states the
inputs and a construction that recomputes the projection at read time. Falsifier:
any form under which a later cycle can carry the projection forward unchanged
while its inputs have moved.

### C45 — which growth term the projection uses

v0.43's reconstructed non-cycle growth was **92,211** and v0.44's was
**31,420**. The authored **92,209** figure was refuted in Step 3 by the exact
export delta less the exact retained-pair delta. Codex
determines whether the projection uses the latest cycle, a high-water figure
consistent with the denominator's own ratchet discipline, or a stated band.
Falsifier: a single-cycle basis that a second disciplined cycle would immediately
falsify, or a high-water basis that no adjacent pair supports.

### C46 — the archival depth in Grant K, if issued

Six cycles is the reviewer's proposal. Codex determines the depth that leaves
`STATE.md` approximately steady at the measured per-cycle growth while keeping
every section reference resolvable and the permanent tail intact. Falsifier: a
depth at which the first application moves a record a live reference still needs,
or at which State continues to grow across three consecutive cycles.

### C47 — whether the ledger's relocated prose is a completion or a correction

Per F7 the canonical ledger carries a sentence written for a runbook. Codex
determines whether removing it is a dated completion against an existing subject,
a correction recorded in this cycle's records, or a new architectural decision.
Falsifier: any treatment that changes a subject or trigger cell without one of
the two mechanisms the ledger's own rule permits.

### C48 — anything E0 surfaces

A refuted entering hypothesis is a finding with a determination attached, not an
obstacle to route around.

---

## 6. The arithmetic, stated once

Ceiling **3,000,000**. Denominator **215,306**. Attention boundary **2,569,388**.
The 2.5-cycle runway target is **2,461,735**. Entering export **2,854,196**, of
which **176,419** is the retained cycle-document set.

**Entering position.** Runway **145,804 bytes / 0.68 high-water cycles**;
**284,808 above** attention; **392,461** above the 2.5-cycle target.

**What v0.44 actually did.** Net export change **+17,530**, decomposing as the
v0.42 pair leaving at **−88,667**, the v0.44 pair entering at **+74,777**, and
non-cycle growth at **+31,420**. Of that non-cycle term, `STATE.md` is
**+26,318** and is the largest contributor. The other seven changed file bodies
sum to **+5,141**: `ARCHITECTURE.md` **+87**, `CHANGELOG.md` **+1,387**,
`README.md` **+154**, `config/invariant-rules.json` **+2,311**,
`docs/DEFERRED.md` **−27**, `repomix.config.json` **−47**, and
`tools/invariant_scan.py` **+1,276**. Generated export metadata contributes
**−39**, leaving the exact **+31,420** term with zero residue.

**The activation transform.** Advancing to v0.45 at depth 2 changes the retained
set from the v0.43 and v0.44 pairs to the v0.44 and v0.45 pairs. The v0.43 pair
leaves with no grant.

| Term | Bytes |
|---|---|
| entering export | 2,854,196 |
| v0.43 pair leaves at activation | −101,642 |
| initial v0.45 pair enters | +40,178 |
| other activation export change | +4,218 |
| exact post-activation base, before any grant or later growth | 2,796,950 |

**The levers, as constructions.** Reviewer projections from the delivered export.
Step 3 measures all of them.

| Grant | Removes | Projected |
|---|---|---|
| E | `STATE.md` first-v0.38-record to permanent-tail region | ≈84,896 |
| H | the v0.44 runbook and progress record | ≈74,777 |
| J | `CHANGELOG.md` from its first `## v0.17.0` heading to end of file | ≈70,541 |
| E + H + J | | ≈230,214 |
| K | recurring, ≈one cycle of `STATE.md` records per cycle | ≈26,300 per cycle |

**Why the first three are a bridge.** From the exact post-activation base,
clearing attention needs **227,562 bytes**. All three supply **230,214**,
producing **2,566,736 bytes** and leaving a strict **2,651-byte** allowance;
**2,652** reaches attention. The RETENTION audit tree is **2,812,093 bytes**,
**15,143** above activation; the same three constructions would produce
**2,581,879**, still **12,491 bytes above** attention. Attention does not clear.
With no lever, the strict post-activation allowance below the ceiling is
**203,049 bytes**; **203,050** reaches the ceiling.

**The trajectory.** C45 selects the stated **31,420–92,211-byte** band formed
by the two exact adjacent non-cycle measurements rather than a single-cycle
forecast. The construction assumes an equal-sized retained replacement pair
and computes `v0.45 + ceil((3,000,000 - base) / growth)`. A later non-cycle
measurement outside the band, or a nonzero retained-pair transform, falsifies
the affected endpoint and requires recomputation.

| Policy | Exact base | Headroom | Growth input | Projected breach |
|---|---:|---:|---:|---:|
| no lever | 2,854,196 | 145,804 | 92,211 | **v0.47** |
| no lever | 2,854,196 | 145,804 | 31,420 | **v0.50** |
| E + H + J | 2,623,982 | 376,018 | 92,211 | **v0.50** |
| E + H + J | 2,623,982 | 376,018 | 31,420 | **v0.57** |

Grant K was not issued, so Step 3 measured no selected recurring archive region
and makes no K-adjusted trajectory claim. The latest **26,318-byte** State
contribution remains an observed component of v0.44 growth, not an authorized
offset.

Retained cycle documents: boundary **197,953**, v0.44 pair **74,777**, so the
v0.45 pair may reach about **123,200** — no longer the tight constraint it was.
Per F6 that budget is measured against closing sizes; v0.44's measured
authored-to-closing difference was **9,246 bytes**.

Every figure here is a hypothesis for E0 and Step 3 to confirm or refute against
the entering tree. None is established by appearing in this document.

---

## 7. Dependency gates

- Step 3 measures the levers and the trajectory; it does not execute any lever.
  Steps 4 and 5 execute under their grants.
- Grant H is applied at Step 2 and only there, because the retention depth
  governs what Step 7's export measures.
- Grants E, J, and K write structural-archive bytes at Step 4 and only there.
  Grant K's standing rule, if issued, applies from this cycle's R-CLOSE forward
  and its first application is recorded as a first application, not as routine.
- Step 6 runs only if Step 7 will produce a release parent requiring hosted
  evidence.
- No step that newly tracks a file is accepted until every gate classifying
  tracked files has been run at the tracked state.

---

## Declared scope

The standing always-allowed set remains `STATE.md`, this runbook, and
`docs/cycles/PROGRESS-v0.45.md`. Release-authority precedence applies only at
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
Step 4 and only under Grant E, J, or K. `CHANGELOG.md` is reachable at R-CLOSE by
release-authority precedence and at Step 4 only under Grant J. This runbook and
`PROGRESS-v0.45.md` reach the worktree through the standing status set, consulted
before forbid.

---

## ACTIVATE

Ordered. The first action is not the declaration.

1. Fill every observation cell in `docs/DEFERRED.md` from measurement, in the
   worktree, before the activation commit. Advance
   `- **Ledger observation cycle:**` to `v0.45` and the update date. Per the
   registered stale-cycle mutation, an unchanged carry-forward is rejected;
   discharge it by measuring, never by relaxing the check.
2. Move the `AGENTS.md` active-cycle declaration to v0.45, keeping every
   cycle-specific path above the `## 0.` boundary; create
   `docs/cycles/PROGRESS-v0.45.md`; commit this runbook.
3. Advance the review retention pattern through the derived value for the depth
   currently accepted. Grant H changes the depth only at Step 2, never here. A
   disagreement between the derived value and `repomix.config.json` is the
   finding — record it before changing either side.
4. Measure the export immediately after the activation commit and record the
   retention shift as an observed transform rather than an expected one.

**Acceptance criteria.** `cycle-check` resolves v0.45 from the declaration alone
and passes on its first post-activation run; the retention set derives to the
accepted depth ending at the active cycle; the ceiling runway and the attention
state are both reported from an executed export rather than asserted, runway
first; no ledger observation cell remains a template, and each carries a real
date and the active cycle name.

**Done when** the cycle is declared and every governed table is populated from
derivation.

---

## Step 1 · E0 — entering-state reconstruction

Hypotheses from reading a source export. No repository command produced any of
them. A refuted hypothesis is a finding, not an error to route around.

| # | Hypothesis | How to settle |
|---|---|---|
| H1 | Release parent `b16d09fb29c63b5d5b91c867f778dad2bea8754c` → closing commit `26d137d45e2183cd90b126a0a58b96623f4bef2f` ← annotated object `dd7c29e4bee413291740fb3bb24e044a0886e7f5`; audit child `06e2c7f118347d08984be66b409176d3799a6a1a` is its immediate child and entering HEAD | `rev-parse`, `cat-file`, first-parent walk |
| H2 | Remote `main` is `993813c755e9f759a4ee165954c7a1df984f6b10`; `v0.17.7` and `v0.17.8` present; `v0.17.6`, `v0.17.9`, `v0.17.10`, and `v0.17.11` absent; the unpublished distance is 65 first-parent commits | executed readback, captured rather than restated |
| H3 | A detached checkout of `v0.17.11` still passes `cycle-check` | detached checkout, run it, remove the worktree |
| H4 | The entering export is **2,854,196 bytes / 158 tracked entries / 2 retained cycles**, with **145,804 bytes / 0.68 high-water cycles** of ceiling runway and **284,808 above** attention | export at the entering tree; run `export-check` from the project root |
| H5 | F8 holds: the entering export exceeds v0.44's recorded closing figure by exactly 669 bytes, and that difference is the audit child's two records and nothing else | diff the audit child against the closing commit; attribute every byte |
| H6 | Retained cycle documents total **176,419** raw bytes across 4 paths against the **197,953** boundary; the v0.43 pair is **101,642** and the v0.44 pair **74,777** | measure the tree; run the boundary control |
| H7 | F2 holds: v0.44's non-cycle growth was **31,420** bytes and `STATE.md` was **26,318** of it | measure both trees; decompose the delta by path |
| H8 | F3 holds: Grant H at this cycle removes the v0.44 pair, a smaller quantity than the v0.43 pair it removed last cycle, and the three-lever total has fallen to **230,214** | derive the retained set at the active cycle; measure each lever region |
| H9 | F6 holds: v0.44's runbook was authored at **39,254** bytes and closed at **48,499** | compare the activation commit's blob against the closing tree's |
| H10 | The untracked population is empty and stays empty outside the activation window; `STATE.md` is **281,216** against its **453,741** boundary | `git status --porcelain`; measure State |
| H11 | Registry 18 rules / 130 controls; exemptions 9; retractions 3; ledger 34 rows; the v0.44 closing checklist reconciles at 348/339 | run the tools; derive rather than copy |

**Expected untracked set.** Empty at every point except between creating this
runbook and the activation commit that tracks it, when it is exactly this runbook
and `PROGRESS-v0.45.md`. Any other untracked path at any point is a stop
condition.

Plus the standing entering measurements: full `./run ci-local`,
`invariant-scan --self-test`, both complete Python populations, and golden —
counts, not adjectives.

**Acceptance criteria.** Every hypothesis carries a dated verdict: confirmed,
refuted, or unmeasurable with a stated reason. H2 and H3 are settled by executing
rather than by citing prior records. H5 attributes every byte of the difference
or records the residue explicitly. H7, H8, and H9 are settled by construction at
the entering tree, not by reading this document. No figure here is treated as
established by appearing here.

**Done when** the entering state is reconstructed from execution alone.

---

## Step 2 · RETENTION — set the depth and settle the ledger's own prose

**2a — retention depth.** This step runs whether or not Grant H is present. If
Grant H is issued, change `CYCLE_RETENTION_DEPTH`, re-derive the retention
pattern from it, and record `applied`. If Grant H is absent once this step
completes, record `not-granted` — not `not-applicable`, which would claim the
step could not have executed.

**2b — the ledger's relocated prose.** Settle F7 per C47. The sentence announcing
that this is the last runbook to reproduce the table was true of the runbook it
was written in and is false of the canonical ledger it now sits in. Whichever
mechanism C47 selects, the subject and trigger cells move only through a dated
completion or a recorded architectural decision, and the resulting text must read
correctly to someone who opens the ledger without having read any runbook.

**Acceptance criteria.** The retention pattern derives from the accepted depth
rather than being restated; the depth disposition is recorded in the form Step 2b
of the authority section requires; the ledger's own prose describes the ledger
rather than a runbook; no subject or trigger cell moves except by a mechanism the
ledger's rule permits, with its date; `cycle-check` and the deferral audit both
pass at the post-commit state.

**Done when** the retention depth is set from the grant outcome and the canonical
ledger reads correctly on its own terms.

---

## Step 3 · CAPACITY — measure the trajectory, not the position

No lever executes here. This step establishes what is true so Steps 4 and 7 and
the operator all work from one measurement.

1. Re-derive the denominator from the governed series rather than copying it, and
   record whether any later adjacent increase exceeds it.
2. Measure each lever by its construction at the entering tree, in raw repository
   bytes: the `STATE.md` region between its first v0.38 record and the
   permanent-tail marker; the immediately prior cycle's runbook and progress
   pair; the `CHANGELOG.md` region from its first `## v0.17.0` heading to end of
   file. If Grant K is issued, also measure the region its rule selects.
3. Decompose v0.44's export delta into the pair that left, the pair that entered,
   and non-cycle growth, and attribute the non-cycle term by path.
4. Under C45's selected growth basis, project the cycle at which the ceiling is
   breached with no lever, with all three, and — if Grant K is issued — with the
   recurring offset applied. Record inputs and falsifier with each projection.
5. Derive the allowance: how much this cycle may add after activation while still
   ending below attention with all levers issued, and while still ending below
   the ceiling with none issued.
6. Record whether any figure in §6 or in any governed row disagrees with its
   construction, and by how much. Per DR56 the construction wins and the document
   is corrected.

**Acceptance criteria.** Each lever and each growth term carries a figure produced
by a command at the entering tree rather than carried from §6 or from a governed
row; the non-cycle term is attributed by path with the largest contributor named;
each projection states its inputs and what would falsify it; the allowances in
item 5 are derived and stated in bytes; the report leads with the projected
breach cycle, per DR53.

**Done when** the trajectory is measured, attributed, and falsifiable, and no
governed row still carries an uncorrected inherited quantity.

---

## Step 4 · ARCHIVE — dormant, Grants E, J, and K

Runs only under Grant E, Grant J, Grant K, or any combination. Absent all three,
record `not granted` against each, name the unspent quantity, and continue.

For each issued one-time grant: move the named region into a new append-only file
under `docs/state-archive/`, leave the source document's header and retained
region in place, pin the archive at `structural` grade, and re-pin the source
document. Grant E's region is bounded by the first v0.38 record and the
permanent-tail marker. Grant J's is bounded by the first `## v0.17.0` heading and
end of file; `changelog_version()` must still resolve from the retained head
afterward.

If Grant K is issued, record its text verbatim, settle the depth per C46, apply
the rule once at this cycle, and record the application as the rule's first
exercise together with what the rule will select next cycle. A standing
authorization is recorded where a later reader will find it without reading this
runbook.

**Acceptance criteria.** Each issued grant's text is recorded verbatim before its
move; no archived byte is edited in transit; every section reference into a moved
region still resolves; `version-check` derives the same release identity before
and after; the manifest verifies with every pin matching; the archive directory
is excluded through the manifest-derived structural class rather than a new
pattern; Grant K's rule is recorded with its depth, its basis, and its next
selection; each unissued grant records its unspent quantity.

**Done when** every issued grant has executed and every unissued one is recorded
as not granted with its lever named.

---

## Step 5 · PUBLISH — dormant, Grant G

Runs only under Grant G. Absent it, record `not granted`, confirm by executed
readback that nothing moved, record how many release tags now stand behind the
gate, and continue to a local close.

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
evidence candidate, run the hosted workflow, and verify the receipt and bundle set
at release grade under the exact pinned CLI version.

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

Select the version by DR57 from R15's executable comparison. Derive the release
identity from all five authorities rather than asserting it. Record the governed
export measurement at the release parent and the cycle-ending audit at the closing
tree in the immediate child.

Record the closing pair against its boundary in closing bytes, per F6, and state
the authored-to-closing difference for this runbook so the next cycle's budget is
built on the right stage.

**Acceptance criteria.** The release identity derives from every executable
authority with no hardcoded expectation; the export measurement at the release
parent and the audit at the closing tree are both recorded, with the audit's delta
attributed; the governed capacity row leads with the projected breach cycle and
carries the position beneath it; the attention row carries exactly one dated
disposition in one substantive form and states whether the full lever set would
suffice; the retained cycle-document set is measured in closing bytes against its
boundary; the checklist reconciles with every box resolving to a commit; no tag is
created before the pre-tag gate has passed at that tree; the closing record's
release parent is the immediate parent of the closing commit.

**Done when** the cycle is closed, tagged locally, and audited, with publication
state exactly what Step 5 established.

---

## Cycle closing record

- **Cycle closed:** 2026-08-11
- **Release disposition:** release (as of 2026-08-11)
- **Release:** `v0.17.12`
- **Release commit:** `f1d2e674114b360ce1e1820619c939d7da603b1c`
- **Evidence candidate:** `b92e4d09ccc6fb417e82fdddc78536a6f2178491`
- **Candidate hosted run:** `31427624849` attempt 1
- **Disposition reason:** DR57 selects patch v0.17.12. The cycle corrects
  canonical-ledger framing, measures review-export trajectory and dormant
  levers, authenticates exact hosted evidence, and changes governing records
  and release authorities only. R15 derives **0 differences across 6 routes /
  31 status-media variants / 112 field occurrences**; no production runtime
  behavior, dependency, publisher configuration, protected byte,
  entitlement/licensing outcome, public route, response field/type, or
  serialized `/v1/*` value-domain value moved. Neither minor clause fires.
- **Release identity:** `version-check` derives 0.17.12 from all five executable
  authorities and reports **3** offline pins, **22** offline-floor
  restatements, **2** net-floor restatements, and **3** release restatements
  across **600** tracked files. The untagged release parent is this closing
  record's immediate parent. This tree contains no tag-object field.
- **Anchored evidence:** exact candidate `b92e4d09c…` and hosted run 31427624849
  pass **9/9** blocking identities and persist **9 receipts / 9 Sigstore
  bundles**, accepted **9 / rejected 0** by the release-grade verifier under
  GitHub CLI **2.96.0**. The later version-only release parent passes **22/22**
  local identities; Python 3.11.4 and 3.12.13 each pass **404/404**, registered
  self-test passes **18/18 rules / 130 controls**, and embedded plus standalone
  golden pass **11/11**. Both hosted population comparisons derive equivalent
  **404** tests from local **404/404** and hosted **403 passed + 1** named,
  reasoned, `on_site` skip. Run 31427057934 is excluded because its false
  evidence input produced no bundles.
- **Pre-tag gate verdict:** PASS at the assembled closing worktree. Direct local
  v0.17.12 resolution returned absent; `cycle-check` reported
  `local-tag-reconciliation=pre-tag`,
  `tag-independent-assertions=verified`, and exact release parent
  `f1d2e674114b360ce1e1820619c939d7da603b1c` before any tag existed.
- **Post-tag control at the assembled worktree:** not applicable. Local
  v0.17.12 resolution is absent at this pre-tag boundary, so no post-tag PASS or
  tag object is claimed in the closing tree.
- **Governed review-export measurement:** exact release parent exports
  **2,840,248 bytes / 158 tracked entries / 2 retained cycles**, retaining
  v0.44-v0.45. Projected breach leads: the measured **31,420–92,211-byte**
  non-cycle band reaches the ceiling in **v0.47–v0.51 without a lever** and
  **v0.50–v0.58** from the all-three base. Current runway is **159,752 bytes /
  5.33% / 0.74 high-water cycles** and the export is **270,860 bytes above**
  attention.
- **Recovery attribution:** Grants E, H, and J were not issued. Their exact raw
  constructions are **84,896**, cycle-relative **74,777**, and **70,541
  bytes**, totaling **230,214**. Applying all three produces **2,610,034
  bytes**, still **40,646 bytes above** attention; none executed.
- **Artifact-boundary acceptance:** assembled State is **309,728 / 453,741
  bytes**. The manifest remains **200,440 / 1,048,576 bytes**; the latest timed
  pair matches **3/3 artifacts / 339 pins** in **0.09 s / 0.09 s real**.
- **Cycle-document acceptance:** the retained set is **146,771 raw bytes / 4
  paths** against **197,953 bytes**, leaving **51,182 bytes**. The closing
  v0.45 pair is **71,994 raw bytes**, a **2,783-byte decrease** from v0.44's
  **74,777-byte** raw pair. This runbook is **7,134 bytes** above its
  **39,846-byte** activation blob.
- **Deferral acceptance:** PASS. All **34/34** canonical ledger rows carry their
  latest dated v0.45 close observations. Attention and retained-set
  dispositions are bound to executable measurements; no live subject or
  trigger moved.
- **Divergence acceptance:** PASS. Published v0.17.8 reset the epoch at exact
  remote main. The release parent is its **82-first-parent-commit descendant**
  and carries no measured runtime-behavior or public-surface difference, so no
  count starts and neither trigger fires.
- **Publication acceptance:** PASS at the pre-tag boundary. Executed readback
  keeps `main=993813c755e9f759a4ee165954c7a1df984f6b10`, the v0.45 evidence ref
  exact, published tags exact, and v0.17.6 plus v0.17.9-v0.17.12 absent. Grant G
  was not issued; no publication, main movement, tag movement, deletion, or
  force operation occurred.
- **Checklist acceptance:** PASS at the assembled worktree: **356 checked / 3
  retracted / 347 matched / 347 commits resolved / 9 exemptions**; v0.45 is
  nonempty at **8 checked / 8 matched / 8 resolved**.
- **Scope acceptance:** PASS. Only declared release authorities and active
  State/runbook/progress/Architecture/canonical-ledger records move at R-CLOSE.
  No dependency graph, protected byte, fixture, observation, closed-cycle
  document, publisher request, workflow, or unauthorized remote ref moves.
- **Stop conditions:** none. The unsigned first dispatch is disclosed and
  excluded; every accepted local, hosted, artifact, capacity, lifecycle, and
  scope gate passes.
- **Golden-E2E delta:** **0**. Embedded and standalone exact release-parent
  golden each pass **11/11**.
- **v0.46 findings:** the no-lever ceiling trajectory is v0.47-v0.51 and the
  all-three trajectory v0.50-v0.58; the full E/H/J set still misses attention
  by **40,646 bytes**; all five grants remain unissued; four grant-eligible
  local releases stand behind the publication gate after this close, with
  v0.17.6 separately permanently withheld; the release parent is **82 commits**
  beyond published main; Rust-floor registries, declared-scope sufficiency,
  retained-set capacity, and the fixed review-export ceiling remain live
  findings rather than proposed criteria.

---

## Governed artifact byte-boundary authority

- governed artifact byte boundary: path=`STATE.md`; bytes=`453741`
- governed artifact byte boundary: path=`config/protected-artifacts.json`; bytes=`1048576`

**Carried forward byte-identically.** A change to either figure is an
architectural change requiring its own justification and operator authorization.
The 3,000,000-byte export ceiling remains separately governed and, per DR54, is
not moved. Grant K, if issued, changes how fast `STATE.md` approaches its
boundary; it does not move the boundary. This cycle adds no boundary and moves
none.

---

## Deferred ledger authority

The canonical population, its unchanged subject and trigger cells, current v0.45
observations, and active actions live only in `docs/DEFERRED.md`. This runbook
does not reproduce that table.

- **Ledger migration result:** `completed`
- **Retention-depth disposition:** `not-granted`
- **Retention depth:** `2` cycles

Step 2a replaces both retention fields from the measured grant outcome. The
authored values are the absent-grant default, not a prediction.

---

## Standing prohibitions

- Ledger consolidation relocates; it never drops, merges, or rewords a subject or
  trigger. A subject leaves only by dated completion.
- `docs/state-archive/**` and `config/protected-artifacts.json` are touched only
  by Step 4 and only under Grant E, J, or K.
- No archived record edited in transit. Moving a dated measurement is permitted;
  changing one is not.
- No closed-cycle document, observation, fixture, or immutable local record
  edited; corrections are forward and dated.
- No standing authorization assumed, widened, or extended beyond the exact rule
  its grant states. A cycle never widens its own authority.
- No push beyond Grant G's exact refs and the standing evidence-ref authority. No
  force-push, ref deletion, or tag movement anywhere, ever.
- The `v0.17.6` tag, its object, and its target are never moved, deleted,
  re-pointed, or published.
- No tag created before the pre-tag gate has passed at that tree.
- No wire request of any kind. No control adopted that requires network access to
  succeed.
- No lever quantity, boundary input, population figure, or document size copied
  from a prior cycle or an earlier stage where a construction at this tree can
  produce it.
- No expectation, anchor, or figure copied from a checker's own output where the
  construction can produce it independently.
- No projection recorded without its inputs and its falsifier.
- No acceptance criterion discharged by inspection where a registered
  self-testing rule with an executable `fail_before` can exist.
- No hardcoded scope list where the scope can be derived.
- No acceptance discharged by an executable whose witness set is empty.
- No step that newly tracks a file is accepted until every gate that classifies
  tracked files has been run at the tracked state.
- No change that reduces the reach of an existing control, or widens a trigger, to
  make a failure disappear. The retired amendment exclusion is not reintroduced
  under any name, and the export ceiling is not moved.
- No retraction added without quoting the bar and obtaining an operator decision.

---

## Cycle checklist

- [x] ACTIVATE
- [x] E0
- [x] RETENTION
- [x] CAPACITY
- [x] ARCHIVE
- [x] PUBLISH
- [x] RE-MEASURE
- [x] R-CLOSE

*Box ids match the `PROGRESS-v0.45.md` entry ids exactly.*

---

## Handoff

One report: each DR executed and whether any measurement refuted its basis; each
C-determination with its reasoning and falsifier; every stop condition triggered
or an explicit none; all five grant outcomes, executed or not-granted with the
quantity or gap named; the entering, post-activation, and closing exports with
ceiling runway at each in bytes and in high-water cycles; the measured non-cycle
growth term attributed by path; the projected breach cycle under each policy with
its inputs; the closing cycle-document pair measured in closing bytes against its
boundary; this runbook's authored-to-closing difference; the number of release
tags standing behind the publication gate; and the v0.46 findings list — findings,
not proposed acceptance criteria.

Then the capacity position as arithmetic rather than as a recommendation: the
projected breach cycle with and without each lever, what remains unspent, this
cycle's own measured growth against the allowance Step 3 derived, and whether the
slope changed. The operator decides what follows.

---

## Provenance

Authored by Claude from the v0.44 delivered export and the v0.44 Codex report.
Everything here is a read of that export or arithmetic over it; no repository
command was executed at authoring time.

Measured by the reviewer at authoring: the delivered export's byte count and file
population; the four retained cycle-document raw sizes and both pair figures; the
669-byte difference against v0.44's recorded closing export and its attribution;
the per-path decomposition of v0.44's non-cycle growth; the `CHANGELOG.md` and
`STATE.md` lever regions; v0.44's authored-versus-closing runbook sizes; the
ledger row count and the steps its action cells name; and every derived figure and
projection in §6.

Read but not verified: every commit, tag, and remote-ref identity; all gate
counts; the hosted evidence result; and the 65-commit unpublished distance. These
are Codex's report, carried as hypotheses for E0 to settle.

Assumed, not measured: that v0.45's document pair and non-cycle growth resemble
v0.44's. Every trajectory row in §6 depends on that assumption, which is why C45
selects the basis and each projection carries a falsifier. A second disciplined
cycle would tighten the band; a single undisciplined one would collapse it.

Not measured: whether the delivered export corresponds to the audit child rather
than some later tree. The 669-byte reconciliation is consistent with the audit
child and with nothing else the reviewer can see, which is evidence, not proof.
