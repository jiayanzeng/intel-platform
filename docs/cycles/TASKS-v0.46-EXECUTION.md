# TASKS-v0.46-EXECUTION.md — two boundaries, one term

## Runbook amendments

None at authoring. Codex appends `Step N — <what changed> — <ISO date>` here
before committing any change to a step's **Objective**, **Acceptance criteria**,
or **Done when** text. Nothing else in this file requires disclosure.

---

## Reviewer error recorded first

The v0.45 runbook stated the retained-pair transform as an assumption the
projection could set to zero, and stated the growth band as though a second
disciplined cycle would tighten it. Both were reviewer constructions and both
were wrong in the same direction: they treated a transient as a rate. The
correction is §0 and F1, and it is recorded here rather than in provenance
because it is the first thing a reader of this cycle should see. No Codex
execution error is implicated.

---

## 0. Why this cycle exists

v0.45 produced the smallest net export change in the governed series:
**+1,816 bytes**. That number is not a slope change and must not be read as one.
It is the sum of a **+31,332-byte** non-cycle term and a **−29,516-byte**
retained-pair transform, and the transform is a one-off consequence of a large
old pair rotating out against a small new one. Pair sizes are converging;
when they converge the transform goes to zero and the net change returns to the
non-cycle term.

The non-cycle term did not move. It was **31,420** at v0.44 and **31,332** at
v0.45 — a **0.28%** change across a cycle that tried hard. What moved was its
composition. Everything that is not `STATE.md` fell from **5,102** to **2,283**,
a **55%** reduction. `STATE.md` rose from **26,318** to **29,049**. State is now
**92.7%** of non-cycle growth, up from **83.8%**.

That has a consequence worth stating plainly: **driving all non-State non-cycle
growth to exactly zero would not move the projected breach cycle.** State alone,
at its measured rate, reaches the ceiling from here in **v0.51** — the same
cycle the full term reaches it. There is no remaining discipline dividend.

And the export ceiling is no longer the only boundary in play. `STATE.md` stands
at **310,265** against its own governed **453,741-byte** artifact boundary, with
**143,476 bytes** of headroom against a **29,049-byte** per-cycle term. That
boundary is reached in **v0.51** as well. Two independent governed boundaries,
one driving term, one cycle.

This is what makes the one-time levers weaker than they have been reported. All
three together move the export ceiling from v0.51 to v0.58, but only Grant E
touches State, moving its boundary from v0.51 to v0.54. **The binding constraint
flips.** The full one-time set is worth eight cycles, not twelve.

This runbook therefore corrects a falsified projection basis, reports capacity
against every boundary the measured term drives rather than against the export
ceiling alone, and puts Grant K in front of the operator a second time as the
only instrument that touches the term rather than the level.

---

## 1. Findings carried in

Priority is blast radius, not effort.

| # | Priority | Finding |
|---|---|---|
| F1 | **blocking-risk** | The governed projection basis is falsified by its own falsifier. v0.45's measured non-cycle growth is **31,332 bytes**, **88 bytes below** the stated **31,420–92,211** band, and the row says a later non-cycle measurement outside the band falsifies the affected endpoint. The row's second assumption — an equal-sized future retained replacement pair — is falsified harder: v0.45's actual transform was **−29,516**, not zero. The row must be recomputed from construction, not carried. |
| F2 | **blocking-risk** | Two governed boundaries converge on **v0.51**. The export ceiling is reached from **2,856,012** with **143,988** headroom at **31,332** per cycle; the `STATE.md` artifact boundary is reached from **310,265** with **143,476** headroom at **29,049** per cycle. They converge because one term drives both. Capacity has been reported against the ceiling alone for six cycles; the State boundary has never carried a trajectory. |
| F3 | **blocking-risk** | Discipline outside State has reached its floor. The non-State non-cycle residue fell **5,102 → 2,283**, and setting it to **0** leaves the projected export breach at **v0.51** unchanged. No further reduction in cycle-document size, runbook size, or ancillary document churn changes the projected cycle. Only State does. |
| F4 | **major** | The one-time lever set is worth **8** cycles, not **12**. Grants E, H, and J move the export ceiling to **v0.58**, but only Grant E touches State, moving its boundary to **v0.54**; the binding constraint flips from the ceiling to the artifact boundary. A report that names v0.58 without naming v0.54 overstates the relief by four cycles. |
| F5 | **major** | The retained-pair transform is a transient, not a rate. The pair series is **88,667 → 101,642 → 74,777 → 72,126**; the transform series is **−13,890 → −29,516**. As pair sizes converge the transform tends to zero and net export change tends to the non-cycle term. Any projection that carries **−29,516** forward as a recurring credit is wrong in the opposite direction from the one v0.45 was wrong in. |
| F6 | **major** | Lever anti-correlation holds a third cycle. The set measures **257,079 → 230,214 → 227,563** with nothing spent, because Grant H tracks the immediately prior pair and pairs keep shrinking. The full set now leaves the export **59,061 bytes above** attention; this is the third consecutive cycle in which no lever combination clears attention. |
| F7 | **minor** | v0.45's closing record states a **2,783-byte** decrease for its document pair, comparing its own closing pair against v0.44's audit-child pair. The like-for-like figure at either stage is **2,651**. This is the DR56 class exactly — a stage mismatch, not a cycle mismatch — and it is small, dated, and corrected forward rather than edited. |
| F8 | **major** | Four release tags now stand behind the publication gate — `v0.17.9`, `v0.17.10`, `v0.17.11`, `v0.17.12` — with `v0.17.6` separately and permanently withheld, and remote `main` trails the entering audit child by **84** first-parent commits, up from **67**. The original 82 figure measured the release parent and omitted its closing and audit children; Step 5 corrected the endpoint conflation. Each closed cycle adds one tag and roughly seventeen commits to the gate. |
| F9 | informational | The audit-child reconciliation holds a third consecutive time with an identical split: the delivered export exceeds the recorded closing tree by **669 bytes**, being **537** bytes of `STATE.md` audit paragraph and **132** bytes of audit line in the closing cycle's progress record. Both figures are correct at their own commits. |

---

## 2. Grants — exact required content, all five dormant

None is assumed, implied, or partially in force. Each is in force only when the
operator has issued it with at least the content below; Codex records the grant
text verbatim before the gated step runs. Any one may be issued alone, and any
subset may be issued in a single message.

Each grant states **what it removes**, not a byte figure. Step 3 measures every
quantity at the entering tree, per DR62.

### Grant E — second `STATE.md` archival

> Authorize a second structural archival of `STATE.md`: move the closed-cycle
> records through v0.38 into a new append-only file under `docs/state-archive/`,
> pin it at `structural` grade in the protected manifest, and leave the status
> header and the v0.39-forward records in place. No other byte moves.

Removes the region between the first v0.38 record and the permanent-tail marker.
The only one-time grant that touches the term named in F2 and F3.

### Grant G — publish `main` and the withheld release tags

> Authorize publishing, once, non-force and atomically: `origin` `main`
> fast-forward to the exact v0.45 audit child, and annotated tags `v0.17.9`,
> `v0.17.10`, `v0.17.11`, and `v0.17.12`, each at its verified local object. No
> other ref moves, and `v0.17.6` stays withheld.

Repairs F8. Ref identities are hypotheses at authoring time; Codex re-measures
every object immediately before any push, and a grant does not transfer to
different objects. A pre-existing remote ref is a finding, not a detail.

### Grant H — review retention depth of one cycle

> Authorize reducing the accepted review-export retention depth from two cycles
> to one, retaining only the active cycle's documents. The 3,000,000-byte ceiling
> is unchanged.

Removes the immediately prior cycle's runbook and progress record. Recurring, but
per F6 its value tracks the prior pair and falls as cycle documents shrink.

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

This is the only grant that addresses F2 and F3. It converts the recurring State
term into a recurring offset of approximately the same size once its window is
populated, so steady-state State growth tends to zero and non-cycle export growth
tends to the non-State residue. It is also the only grant that moves an ask-first
boundary, and it does so by the operator's own act rather than by a cycle
deciding to widen its own authority — which no cycle may do. The six-cycle depth
is the reviewer's proposal, not a measurement; C52 settles it.

### Issuing more than one

One message carrying several of the blocks above issues each of them. Codex
records which blocks appeared and treats every absent block as not-granted,
never as implied.

---

## 3. Decisions taken — do not re-litigate

If a measurement refutes a stated basis, record the refutation, stop that step,
continue with the rest, and surface it at handoff.

### DR59 — a falsified basis is replaced by construction, never carried

Per F1 the governed growth band and its zero-pair-transform assumption are both
falsified by v0.45's own measurements. A falsifier that fires and is then
ignored is worse than no falsifier, because it converts a stated hypothesis into
an unstated one. The row is recomputed at this cycle from constructions at the
entering tree. A basis that survives is re-derived and re-stated, not quoted.

### DR60 — capacity is reported against every boundary the measured term drives

Per F2 the export ceiling is not the only boundary the growth term reaches, and
reporting one while the other is equally close understates the position. From
this cycle the governed capacity report names, for each boundary the measured
term drives, the projected cycle at which it is reached, and identifies which of
them binds first. A relief claim that names a later boundary without naming the
earlier one it does not move is incomplete, per F4.

### DR61 — no accepted boundary or ceiling moves in this cycle

DR54 carried forward and widened. The 3,000,000-byte export ceiling, the
453,741-byte `STATE.md` artifact boundary, the 1,048,576-byte manifest boundary,
and the 197,953-byte cycle-document boundary are each unchanged. Raising a
boundary because the thing it bounds grew is the prohibited shape at every one of
them. Grant E lowers the level and Grant K lowers the slope; neither moves a
boundary.

### DR62 — lever quantities are re-derived every cycle and every stage

DR56 carried forward unchanged. No lever figure, pair figure, growth term, or
document size enters a governed row, a grant, or an acceptance criterion by being
copied from a prior cycle **or from an earlier stage of this cycle**. F7 is an
instance: a closing figure and an audit-child figure are different kinds and
their difference is not a change.

### DR63 — the version disposition rule, carried unchanged

Patch unless the cycle ships a new route or an observable public surface. R15's
public response-domain comparison is the executable authority; prose adjudication
does not select a version.

### DR64 — the close defaults to unpublished-local

Absent Grant G the cycle closes as a tagged local release with no push, as v0.42
through v0.45 did. The default is not a failure state and requires no operator
contact. Codex records the tag count and commit distance now standing behind the
gate.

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
- `STATE.md` reaches its governed artifact byte boundary.
- The retained cycle-document set reaches its governed boundary before Step 7.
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

### C49 — what replaces the falsified growth basis

The band's low endpoint is refuted by measurement and its high endpoint
**92,211** is now supported by one increasingly distant cycle against two
adjacent cycles measuring **31,420** and **31,332**. Codex determines the
replacement basis: the two adjacent recent measurements, a high-water figure
under the denominator's own ratchet discipline, or a narrowed band with a stated
retirement rule for stale endpoints. Falsifier: a basis a single later cycle
would immediately refute, or a high endpoint no adjacent pair within the
retention horizon supports.

**Determination — 2026-08-11.** Use the rolling two-adjacent-cycle band,
currently **31,332–31,420 bytes**, derived from v0.45 and v0.44. At each cycle
the newest measured non-cycle term enters and the oldest leaves; a new term
outside the band replaces the affected endpoint rather than being treated as an
exception. This retires the stale 92,211-byte endpoint.

### C50 — how the retained-pair transform enters the projection

Per F5 the transform is neither zero nor recurring. Codex determines whether the
projection carries it as a decaying term with a stated floor, as zero with the
convergence assumption stated and dated, or as a separately reported component
outside the growth term. Falsifier: any treatment under which a pair series that
has stopped shrinking still produces a nonzero recurring credit, or under which
one that is still shrinking produces none.

**Determination — 2026-08-11.** Report the measured pair transform separately
from the recurring growth term and exclude it from forward projection. The
latest **−29,516-byte** transform remains a truthful historical component, not
a recurring credit. A projection that subtracts any pair credit after pair
sizes stop shrinking falsifies this treatment.

### C51 — how the two-boundary report is expressed so neither can go stale

DR60 requires a projected cycle for each boundary the term drives and an explicit
statement of which binds. Codex determines whether the governed rows state each
projection with its inputs inline, or state inputs and a construction that
recomputes at read time, and where the binding-constraint statement lives so a
reader of either row finds it. Falsifier: any form under which one boundary's
projection can be carried forward unchanged while the other's inputs have moved,
or under which the binding constraint is derivable only by reading both rows.

**Determination — 2026-08-11.** State every base, headroom, growth input,
projected cycle, and the binding result inline in the governed review-export
row and repeat the complete result in `STATE.md`. One construction therefore
moves both boundaries together and cannot leave one projection stale.

### C52 — the archival depth in Grant K, if issued

Six cycles is the reviewer's proposal. Codex determines the depth that leaves
`STATE.md` approximately steady at the measured per-cycle growth while keeping
every section reference resolvable and the permanent tail intact. Falsifier: a
depth at which the first application moves a record a live reference still needs,
or at which State continues to grow across three consecutive cycles.

**Determination — 2026-08-11.** Grant K was not issued, so no depth or selected
archive region is inferred. C52 remains dormant rather than projecting an
unauthorized recurring offset.

### C53 — attribution of the non-State residue

Per F3 the residue is **2,283 bytes** and the reviewer could not attribute it by
path from a single export. Codex determines the attribution from the two trees
and whether the residue has a floor below which it cannot fall. Falsifier: an
attribution whose components do not sum to the measured term, or a claimed floor
no measurement supports.

**Determination — 2026-08-11.** The exact path attribution is State **+29,049**,
Architecture **+534**, Changelog **+1,276**, README **−38**, invariant registry
**−12**, and canonical ledger **+523**. The non-State paths sum to **+2,283**
without residue, with Changelog largest. Two cycles do not establish a floor,
so none is claimed.

### C54 — anything E0 surfaces

A refuted entering hypothesis is a finding with a determination attached, not an
obstacle to route around.

---

## 6. The arithmetic, stated once

Ceiling **3,000,000**. Denominator **215,306**. Attention boundary **2,569,388**.
The 2.5-cycle runway target is **2,461,735**. Entering export **2,856,012**, of
which **146,903** is the retained cycle-document set.

**Entering position.** Runway **143,988 bytes / 4.80% / 0.67 high-water cycles**;
**286,624 above** attention; **394,277** above the 2.5-cycle target. The
high-water runway series is **0.76 → 0.68 → 0.67**. `STATE.md` is **310,265 /
453,741**, leaving **143,476**. The retained set leaves **51,050** against its
**197,953** boundary.

**What v0.45 actually did.** Audit-child to audit-child, the convention under
which v0.44's recorded terms reproduce exactly.

| Term | v0.44 | v0.45 |
|---|---:|---:|
| net export change | +17,530 | **+1,816** |
| retained-pair transform | −13,890 | **−29,516** |
| non-cycle growth | +31,420 | **+31,332** |
| — of which `STATE.md` | +26,318 | **+29,049** |
| — of which everything else | +5,102 | **+2,283** |
| `STATE.md` share of non-cycle | 83.8% | **92.7%** |

The v0.45 transform decomposes as the v0.43 pair leaving at **−101,642** and the
v0.45 pair entering at **+72,126**. The non-State residue is a reviewer
subtraction, not a path-level attribution; C53 settles it.

**The activation transform.** Advancing to v0.46 at depth 2 changes the retained
set from the v0.44 and v0.45 pairs to the v0.45 and v0.46 pairs. The v0.44 pair
leaves with no grant.

| Term | Bytes |
|---|---|
| entering export | 2,856,012 |
| v0.44 pair leaves at activation | −74,777 |
| this runbook's authored blob enters | +46,756 |
| initial `PROGRESS-v0.46.md` enters | measured at ACTIVATE |
| other activation export change | measured at ACTIVATE |

Per DR62 the last two terms are not carried from v0.45's measured values. The
authored runbook figure is the reviewer's own file and is exact at authoring; per
the prior cycle's F6 it is not a closing figure.

This runbook is authored larger than v0.45's **39,846-byte** blob, and per F3
that does not move either projected cycle: the entire non-State residue is
**2,283 bytes** and setting it to zero leaves both boundaries at **v0.51**.
Recording the increase is still required, because a document that argues the
discipline dividend is exhausted must not quietly spend what remains of it.

**The levers, as constructions.** Re-derived at the entering tree, not carried.
Grants E and J reproduce their prior figures because their regions are historical;
Grant H does not, because it tracks the prior pair.

| Grant | Removes | Measured |
|---|---|---|
| E | `STATE.md` first-v0.38-record to permanent-tail marker | 84,896 |
| H | the v0.45 runbook and progress record | 72,126 |
| J | `CHANGELOG.md` from its first `## v0.17.0` heading to end of file | 70,541 |
| E + H + J | | 227,563 |
| K | recurring, ≈ one cycle of `STATE.md` records | ≈29,049 per cycle |

The set measures **257,079 → 230,214 → 227,563** across three cycles with nothing
spent. Applied in full at the entering tree the export becomes **2,628,449**,
still **59,061 bytes above** attention. Attention does not clear this cycle under
any lever combination, for the third consecutive cycle.

**The trajectory, per boundary.** Construction
`v0.46 + ceil((boundary − base) / growth)`, with the pair transform separately
reported and excluded per C50. Export growth is the rolling adjacent-cycle
**31,332–31,420-byte** construction selected by C49; State growth is the exact
v0.45 **29,049-byte** contribution.

| Boundary | Policy | Base | Headroom | Growth | Projected |
|---|---|---:|---:|---:|---:|
| export ceiling | no lever | 2,856,012 | 143,988 | 31,332–31,420 | **v0.51** |
| export ceiling | E + H + J | 2,628,449 | 371,551 | 31,332–31,420 | **v0.58** |
| `STATE.md` boundary | no lever | 310,265 | 143,476 | 29,049 | **v0.51** |
| `STATE.md` boundary | Grant E | 225,369 | 228,372 | 29,049 | **v0.54** |

**Binding constraint: v0.51 with no lever, v0.54 with all three one-time grants.**
The one-time set is worth eight cycles, not twelve.

**Activation-stage allowance.** Exact activation export **2,832,624** less the
three **227,563-byte** constructions is **2,605,061**, already **35,673 bytes
above** attention; there is no positive attention allowance, and **35,674
bytes** must instead be removed to end strictly below it. With no lever,
**167,375 added bytes** remain strictly below the ceiling and **167,376** reach
it.

**Two counterfactuals that state the case.** Setting the non-State residue to
**0** leaves the export ceiling at **v0.51**, because **143,988 / 29,049** still
rounds to five cycles. Setting State's steady-state growth to **0**, which is
what Grant K's rule does once its window is populated, leaves non-cycle growth at
the **2,283-byte** residue and puts the export ceiling **63 cycles** out while the
`STATE.md` boundary is never approached. The first counterfactual is the ceiling
on discipline; the second is the value of the only grant that changes the term.

E0 and Step 3 executed these constructions against the entering tree on
2026-08-11. Their command-backed State and progress records, not appearance in
this section, establish the measured results.

---

## 7. Dependency gates

- Step 3 measures the levers and the trajectories; it does not execute any lever.
  Steps 4 and 5 execute under their grants.
- Grant H is applied at Step 2 and only there, because the retention depth
  governs what Step 7's export measures.
- Grants E, J, and K write structural-archive bytes at Step 4 and only there.
  Grant K's standing rule, if issued, applies from this cycle's R-CLOSE forward
  and its first application is recorded as a first application, not as routine.
- Grant E changes both governed bases in §6's trajectory table, so its outcome is
  settled before the closing capacity report is assembled.
- Step 6 runs only if Step 7 will produce a release parent requiring hosted
  evidence.
- No step that newly tracks a file is accepted until every gate classifying
  tracked files has been run at the tracked state.

---

## Declared scope

The standing always-allowed set remains `STATE.md`, this runbook, and
`docs/cycles/PROGRESS-v0.46.md`. Release-authority precedence applies only at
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
`PROGRESS-v0.46.md` reach the worktree through the standing status set, consulted
before forbid.

---

## ACTIVATE

Ordered. The first action is not the declaration.

1. Fill every observation cell in `docs/DEFERRED.md` from measurement, in the
   worktree, before the activation commit. Advance
   `- **Ledger observation cycle:**` to `v0.46` and the update date. Per the
   registered stale-cycle mutation, an unchanged carry-forward is rejected;
   discharge it by measuring, never by relaxing the check.
2. Move the `AGENTS.md` active-cycle declaration to v0.46, keeping every
   cycle-specific path above the `## 0.` boundary; create
   `docs/cycles/PROGRESS-v0.46.md`; commit this runbook.
3. Advance the review retention pattern through the derived value for the depth
   currently accepted. Grant H changes the depth only at Step 2, never here. A
   disagreement between the derived value and `repomix.config.json` is the
   finding — record it before changing either side.
4. Measure the export immediately after the activation commit and record the
   retention shift as an observed transform rather than an expected one.
5. Measure `STATE.md` against its artifact boundary at the same commit, so both
   boundaries in §6 have an activation-stage reading rather than one.

**Acceptance criteria.** `cycle-check` resolves v0.46 from the declaration alone
and passes on its first post-activation run; the retention set derives to the
accepted depth ending at the active cycle; the ceiling runway and the attention
state are both reported from an executed export rather than asserted, runway
first; the `STATE.md` artifact-boundary position is reported from an executed
measurement at the same commit; no ledger observation cell remains a template,
and each carries a real date and the active cycle name.

**Done when** the cycle is declared and every governed table is populated from
derivation.

---

## Step 1 · E0 — entering-state reconstruction

Hypotheses from reading a source export. No repository command produced any of
them. A refuted hypothesis is a finding, not an error to route around.

| # | Hypothesis | How to settle |
|---|---|---|
| H1 | Release parent `f1d2e674114b360ce1e1820619c939d7da603b1c` → closing commit `1d7ca3ab7cf36d32a8cf46024de11eccaf62235b` ← annotated object `eb37226509abf3832fa3d29828c23fc9687d64e6`; audit child `34be4a91025e42c0aa1380621dd955ecad92cbc5` is its immediate child and entering HEAD | `rev-parse`, `cat-file`, first-parent walk |
| H2 | Remote `main` is `993813c755e9f759a4ee165954c7a1df984f6b10`; `v0.17.7` and `v0.17.8` present; `v0.17.6`, `v0.17.9`, `v0.17.10`, `v0.17.11`, and `v0.17.12` absent; the unpublished distance is 82 first-parent commits | executed readback, captured rather than restated |
| H3 | A detached checkout of `v0.17.12` still passes `cycle-check` | detached checkout, run it, remove the worktree |
| H4 | The entering export is **2,856,012 bytes / 158 tracked entries / 2 retained cycles**, with **143,988 bytes / 0.67 high-water cycles** of ceiling runway and **286,624 above** attention | export at the entering tree; run `export-check` from the project root |
| H5 | F9 holds: the entering export exceeds v0.45's recorded closing tree by exactly 669 bytes, being 537 of `STATE.md` and 132 of `PROGRESS-v0.45.md`, and nothing else | diff the audit child against the closing commit; attribute every byte |
| H6 | Retained cycle documents total **146,903** raw bytes across 4 paths against the **197,953** boundary; the v0.44 pair is **74,777** and the v0.45 pair **72,126** | measure the tree; run the boundary control |
| H7 | F1 holds: v0.45's non-cycle growth was **31,332** bytes, outside the governed **31,420–92,211** band, and its retained-pair transform was **−29,516**, not zero | measure both trees; decompose the delta; compare against the row's stated falsifier |
| H8 | F2 holds: `STATE.md` is **310,265 / 453,741** and grew **29,049** across v0.45, which is **92.7%** of the non-cycle term | measure State at both trees; derive the share |
| H9 | F6 holds: Grant H at this cycle removes the v0.45 pair at **72,126**, and the three-lever total has fallen to **227,563** with E at **84,896** and J at **70,541** | derive the retained set at the active cycle; measure each lever region |
| H10 | F7 holds: the like-for-like pair decrease across v0.45 is **2,651**, and the recorded **2,783** compares two stages | measure the pair at matching stages in both cycles |
| H11 | The untracked population is empty and stays empty outside the activation window | `git status --porcelain` |
| H12 | Registry 18 rules / 130 controls; exemptions 9; retractions 3; ledger 35 rows; the v0.45 closing checklist reconciles at 356 checked / 347 matched | run the tools; derive rather than copy |

**Expected untracked set.** Empty at every point except between creating this
runbook and the activation commit that tracks it, when it is exactly this runbook
and `PROGRESS-v0.46.md`. Any other untracked path at any point is a stop
condition.

Plus the standing entering measurements: full `./run ci-local`,
`invariant-scan --self-test`, both complete Python populations, and golden —
counts, not adjectives.

**Acceptance criteria.** Every hypothesis carries a dated verdict: confirmed,
refuted, or unmeasurable with a stated reason; H2 and H3 are settled by executing
rather than by citing prior records; H5 attributes every byte of the difference or
records the residue explicitly; H7, H8, H9, and H10 are each settled by
construction at the entering tree rather than by reading this document; no figure
here is treated as established by appearing here.

**Done when** the entering state is reconstructed from execution alone.

---

## Step 2 · RETENTION — set the depth

This step runs whether or not Grant H is present. If Grant H is issued, change
`CYCLE_RETENTION_DEPTH`, re-derive the retention pattern from it, and record
`applied`. If Grant H is absent once this step completes, record `not-granted` —
not `not-applicable`, which would claim the step could not have executed.

Record the depth disposition in the form the deferred-ledger authority section
below requires, and re-derive the exclusion pattern from the accepted depth
rather than restating it.

**Acceptance criteria.** The retention pattern derives from the accepted depth
rather than being restated; the depth disposition is written in the form the
authority section requires; the retained set after the change derives to the
accepted depth ending at the active cycle; `cycle-check` and the deferral audit
both pass at the post-commit state.

**Done when** the retention depth is set from the grant outcome and the derived
pattern agrees with it.

---

## Step 3 · CAPACITY — measure both boundaries and replace the falsified basis

No lever executes here. This step establishes what is true so Steps 4 and 7 and
the operator all work from one measurement.

1. Re-derive the denominator from the governed series rather than copying it, and
   record whether any later adjacent increase exceeds it.
2. Measure each lever by its construction at the entering tree, in raw repository
   bytes: the `STATE.md` region between its first v0.38 record and the
   permanent-tail marker; the immediately prior cycle's runbook and progress
   pair; the `CHANGELOG.md` region from its first `## v0.17.0` heading to end of
   file. If Grant K is issued, also measure the region its rule selects.
3. Decompose v0.45's export delta into the pair that left, the pair that entered,
   and non-cycle growth, and attribute the non-cycle term by path per C53.
   Confirm or refute that the result falls outside the governed band, and record
   the falsifier as fired or not fired.
4. Replace the growth basis per C49 and settle the pair transform's treatment per
   C50. The replacement is a construction at this tree; the prior band is not
   carried, quoted, or defaulted to.
5. Project, per C51, the cycle at which each boundary the term drives is reached:
   the export ceiling and the `STATE.md` artifact boundary, with no lever, with
   all three one-time grants, and — if Grant K is issued — with the recurring
   offset applied. Name which boundary binds under each policy.
6. Derive the allowance: how much this cycle may add after activation while still
   ending below attention with all levers issued, and while still ending below
   the ceiling with none issued.
7. Record whether any figure in §6 or in any governed row disagrees with its
   construction, and by how much. Per DR62 the construction wins and the document
   is corrected.

**Acceptance criteria.** Each lever and each growth term carries a figure produced
by a command at the entering tree rather than carried from §6 or from a governed
row; the non-cycle term is attributed by path with the largest contributor named
and the components summing to the measured term; the falsified band is replaced by
a construction and the replacement carries its own falsifier; each boundary the
term drives carries a projected cycle with its inputs stated; the binding
constraint is named explicitly under each policy; the allowances in item 6 are
derived and stated in bytes; the capacity report leads with the binding projected
cycle, per DR60.

**Done when** both trajectories are measured, attributed, and falsifiable, and no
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

If Grant K is issued, record its text verbatim, settle the depth per C52, apply
the rule once at this cycle, and record the application as the rule's first
exercise together with what the rule will select next cycle. A standing
authorization is recorded where a later reader will find it without reading this
runbook.

If Grant E executes, re-measure both governed bases afterward, because per F4 it
is the only one-time grant that moves the `STATE.md` boundary as well as the
export ceiling.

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
readback that nothing moved, record how many release tags and how many
first-parent commits now stand behind the gate, and continue to a local close.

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

Select the version by DR63 from R15's executable comparison. Derive the release
identity from all five authorities rather than asserting it. Record the governed
export measurement at the release parent and the cycle-ending audit at the closing
tree in the immediate child.

Record the closing pair against its boundary in closing bytes, and state this
runbook's authored-to-closing difference so the next cycle's budget is built on
the right stage. Record `STATE.md` against its artifact boundary at the same
tree, so the closing report carries both positions the way the activation report
did.

**Acceptance criteria.** The release identity derives from every executable
authority with no hardcoded expectation; the export measurement at the release
parent and the audit at the closing tree are both recorded, with the audit's delta
attributed; the governed capacity report leads with the binding projected cycle
and names each boundary's projection beneath it; the attention row carries exactly
one dated disposition in one substantive form and states whether the full lever
set would suffice; the retained cycle-document set is measured in closing bytes
against its boundary; the `STATE.md` artifact-boundary position is recorded at the
closing tree; the checklist reconciles with every box resolving to a commit; no
tag is created before the pre-tag gate has passed at that tree; the release parent
named in the closing record is the immediate parent of the closing commit.

**Done when** the cycle is closed, tagged locally, and audited, with publication
state exactly what Step 5 established.

---

## Cycle closing record

- **Cycle closed:** 2026-08-11
- **Release disposition:** release (as of 2026-08-11)
- **Release:** `v0.17.13`
- **Release commit:** `505b285d031cd07be6acd06c673d60a3de473813`
- **Evidence candidate:** `9fe9715f5cec6d23474184a93c0126458403c0eb`
- **Candidate hosted run:** `31453296027` attempt 1
- **Disposition reason:** DR63 selects patch v0.17.13. The cycle replaces a
  falsified capacity basis, reports two driven boundaries, measures every
  dormant grant, authenticates exact hosted evidence, and changes governing
  records and release authorities only. R15 derives **0 differences across 6
  routes / 31 status-media variants / 112 field occurrences**; no production
  runtime behavior, dependency, publisher configuration, protected byte,
  entitlement/licensing outcome, public route, response field/type, or
  serialized `/v1/*` value-domain value moved. Neither minor clause fires.
- **Release identity:** `version-check` derives 0.17.13 from all five executable
  authorities and reports **3** offline pins, **22** offline-floor
  restatements, **2** net-floor restatements, and **3** release restatements
  across **602** tracked files. The untagged release parent is this closing
  record's immediate parent. This tree contains no tag-object field.
- **Anchored evidence:** exact candidate `9fe9715f…` and hosted run 31453296027
  pass **9/9** blocking identities and persist **9 receipts / 9 Sigstore
  bundles**, accepted **9 / rejected 0** by the release-grade verifier under
  GitHub CLI **2.96.0**. The later version-only release parent passes **22/22**
  local identities; Python 3.11.4 and 3.12.13 each pass **404/404**, registered
  self-test passes **18/18 rules / 130 controls**, and embedded plus standalone
  golden pass **11/11**. Both hosted population comparisons derive equivalent
  **404** tests from local **404/404** and hosted **403 passed + 1** named,
  reasoned, `on_site` skip. The nested artifact-root verifier invocation is
  excluded because its empty witness set measured no receipts.
- **Pre-tag gate verdict:** PASS at the assembled closing worktree. Direct local
  v0.17.13 resolution returned absent; `cycle-check` reported
  `local-tag-reconciliation=pre-tag`,
  `tag-independent-assertions=verified`, and exact release parent
  `505b285d031cd07be6acd06c673d60a3de473813` before any tag existed.
- **Post-tag control at the assembled worktree:** not applicable. Local
  v0.17.13 resolution is absent at this pre-tag boundary, so no post-tag PASS or
  tag object is claimed in the closing tree.
- **Governed review-export measurement:** exact release parent exports
  **2,877,009 bytes / 158 tracked entries / 2 retained cycles**, retaining
  v0.45-v0.46. Binding projection leads: without a lever the export ceiling
  reaches **v0.50** before State reaches **v0.51**; from the all-three base State
  reaches **v0.54** before the export ceiling reaches **v0.58**. Current runway
  is **122,991 bytes / 4.10% / 0.57 high-water cycles** and the export is
  **307,621 bytes above** attention.
- **Recovery attribution:** Grants E, H, and J were not issued. Their exact raw
  constructions are **84,896**, cycle-relative **72,126**, and **70,541
  bytes**, totaling **227,563**. Applying all three produces **2,649,446
  bytes**, still **80,058 bytes above** attention; none executed. Release-parent
  growth from activation is **44,385 bytes** against the **167,375-byte** strict
  allowance. The slope did not change.
- **Artifact-boundary acceptance:** assembled State is **338,151 /
  453,741 bytes**. The manifest remains **200,440 / 1,048,576 bytes**; the
  latest timed pair matches **3/3 artifacts / 339 pins** in **0.10 s / 0.10 s
  real**.
- **Cycle-document acceptance:** the retained set is **153,848 raw
  bytes / 4 paths** against **197,953 bytes**, leaving **44,105
  bytes**. The closing v0.46 pair is **81,722 raw bytes** against the
  retained v0.45 pair's **72,126 raw bytes**. This runbook is
  **8,727 bytes** above its **46,756-byte** authored blob.
- **Deferral acceptance:** PASS. All **34/34** canonical ledger rows carry their
  latest dated v0.46 close observations. Attention and retained-set
  dispositions are bound to executable measurements; no live subject or
  trigger moved.
- **Divergence acceptance:** PASS. Published v0.17.8 reset the epoch at exact
  remote main. The release parent is its **100-first-parent-commit descendant**
  and carries no measured runtime-behavior or public-surface difference, so no
  count starts and neither trigger fires.
- **Publication acceptance:** PASS at the pre-tag boundary. Executed readback
  keeps `main=993813c755e9f759a4ee165954c7a1df984f6b10`, the v0.46 evidence ref
  exact, published tags exact, and v0.17.6 plus v0.17.9-v0.17.13 absent. Grant G
  was not issued; no publication, main movement, tag movement, deletion, or
  force operation occurred.
- **Checklist acceptance:** PASS at the assembled worktree: **364 checked / 3
  retracted / 355 matched / 355 commits resolved / 9 exemptions**; v0.46 is
  **8/8 checked / 8 matched / 8 commits resolved**.
- **Scope acceptance:** PASS. Only declared release authorities and active
  State/runbook/progress/Architecture/canonical-ledger records move at R-CLOSE.
  No dependency graph, protected byte, fixture, observation, closed-cycle
  document, publisher request, workflow, or unauthorized remote ref moves.
- **Stop conditions:** none. Every accepted local, hosted, artifact, capacity,
  lifecycle, and scope gate passes.
- **Golden-E2E delta:** **0**. Embedded and standalone exact release-parent
  golden each pass **11/11**.
- **v0.47 findings:** the no-lever binding export boundary is v0.50; the
  all-three binding State boundary is v0.54; the full E/H/J set still misses
  attention by **80,058 bytes**; all five grants remain unissued; five
  grant-eligible local releases stand behind the publication gate after this
  close, with v0.17.6 separately permanently withheld; the release parent is
  **100 commits** beyond published main; Rust-floor registries, declared-scope
  sufficiency, retained-set capacity, both converging boundaries, and the fixed
  review-export ceiling remain findings rather than proposed criteria.

---

## Governed artifact byte-boundary authority

- governed artifact byte boundary: path=`STATE.md`; bytes=`453741`
- governed artifact byte boundary: path=`config/protected-artifacts.json`; bytes=`1048576`

**Carried forward byte-identically.** A change to either figure is an
architectural change requiring its own justification and operator authorization.
The 3,000,000-byte export ceiling remains separately governed and, per DR61, is
not moved. Per F2 the `STATE.md` boundary is no longer a distant constraint and
now carries a trajectory of its own; that is a reporting change under DR60, not a
boundary change. Grant E lowers the level beneath it and Grant K lowers the slope
toward it; neither moves it. This cycle adds no boundary and moves none.

---

## Deferred ledger authority

The canonical population, its unchanged subject and trigger cells, current v0.46
observations, and active actions live only in `docs/DEFERRED.md`. This runbook
does not reproduce that table.

- **Ledger migration result:** `completed`
- **Retention-depth disposition:** `not-granted`
- **Retention depth:** `2` cycles

Step 2 measured Grant H absent on 2026-08-11 and replaced both retention fields
from that outcome. The recorded disposition is `not-granted` and the accepted
depth remains `2` cycles.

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
- No basis retained after its own stated falsifier has fired. A fired falsifier is
  discharged by replacement, never by restatement.
- No expectation, anchor, or figure copied from a checker's own output where the
  construction can produce it independently.
- No projection recorded without its inputs and its falsifier.
- No relief claim that names a later boundary without naming an earlier one it
  does not move.
- No acceptance criterion discharged by inspection where a registered
  self-testing rule with an executable `fail_before` can exist.
- No hardcoded scope list where the scope can be derived.
- No acceptance discharged by an executable whose witness set is empty.
- No step that newly tracks a file is accepted until every gate that classifies
  tracked files has been run at the tracked state.
- No change that reduces the reach of an existing control, or widens a trigger, to
  make a failure disappear. The retired amendment exclusion is not reintroduced
  under any name, and neither the export ceiling nor any artifact boundary is
  moved.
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

*Box ids match the `PROGRESS-v0.46.md` entry ids exactly.*

---

## Handoff

One report: each DR executed and whether any measurement refuted its basis; each
C-determination with its reasoning and falsifier; every stop condition triggered
or an explicit none; all five grant outcomes, executed or not-granted with the
quantity or gap named; the entering, post-activation, and closing exports with
ceiling runway at each in bytes and in high-water cycles; `STATE.md` against its
artifact boundary at the same three points; the measured non-cycle growth term
attributed by path; the replacement growth basis with what it replaced and why;
the projected cycle for each boundary under each policy with its inputs, and which
one binds; the closing cycle-document pair measured in closing bytes against its
boundary; this runbook's authored-to-closing difference; the number of release
tags and first-parent commits standing behind the publication gate; and the v0.47
findings list — findings, not proposed acceptance criteria.

Then the capacity position as arithmetic rather than as a recommendation: the
binding projected cycle with and without each lever, what remains unspent, this
cycle's own measured growth against the allowance Step 3 derived, and whether the
slope changed. If the slope did not change, say so in those words. The operator
decides what follows.

---

## Provenance

Authored by Claude from the v0.45 delivered export and the v0.45 Codex report.
Everything here is a read of that export or arithmetic over it; no repository
command was executed at authoring time.

Measured by the reviewer at authoring: the delivered export's byte count and file
population; the four retained cycle-document raw sizes and both pair figures; the
669-byte difference against v0.45's recorded closing tree and its 537/132
attribution; the `STATE.md` and `CHANGELOG.md` lever regions; `STATE.md` against
its artifact boundary; the v0.45 growth decomposition and its State share; the
group totals by export directory; and every derived figure and projection in §6.

Validated by reconstruction: the audit-child-to-audit-child decomposition
convention reproduces v0.44's four recorded terms exactly — net **+17,530**,
transform **−13,890**, non-cycle **+31,420**, State **+26,318** — which is why
the v0.45 terms derived the same way are treated as same-kind rather than as a
new convention.

Read but not verified: every commit, tag, and remote-ref identity; all gate
counts; the hosted evidence result; and the reported unpublished distance. These
are Codex's report, carried as hypotheses for E0 to settle. Step 5 later made
the endpoint explicit: **82** to the release parent, **83** to the closing
commit, and **84** to the entering audit child.

Assumed, not measured: that the non-State residue has no floor materially above
zero, and that pair sizes continue converging. The first affects the second
counterfactual in §6; the second is exactly what C50 must settle. The residue
could not be attributed by path from a single export, which is why C53 exists.

Not measured: whether the delivered export corresponds to the audit child rather
than some later tree. The 669-byte reconciliation is consistent with the audit
child and with nothing else the reviewer can see, which is evidence, not proof.
