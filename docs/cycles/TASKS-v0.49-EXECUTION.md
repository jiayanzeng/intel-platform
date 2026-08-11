# TASKS-v0.49-EXECUTION.md — the kind of a term is part of the term

## Runbook amendments

None at authoring. Codex appends `Step N — <what changed> — <ISO date>` here
before committing any change to a step's **Objective**, **Acceptance criteria**,
or **Done when** text. Nothing else in this file requires disclosure.

---

## Reviewer error recorded first

C61 was authored one section above a standing prohibition reading "No comparison
whose terms are measured at different stages." C61's own falsifier reaches
direction symmetry and early-stop reporting; it does not reach measurement stage,
and no acceptance criterion required the envelope's terms to share one.

So a prohibition governed a determination and nothing connected them. Codex
entered a release-parent term into a window built from audit-child terms — what
C61 as written permits — and every gate passed. F1 and F2 are the consequence.
The defect is the reviewer's: a determination whose falsifier stops short of a
failure mode its own document already names is an incomplete rule, and an
incomplete rule is an authoring error, not an execution one. DR78 and DR79 correct
it; Step 4 makes the prohibition executable rather than restating it a third time.


## 0. Why this cycle exists

Entering runway is **45,446 bytes**, **1.51%**, **0.21 high-water cycles**. The
series is **0.76 → 0.68 → 0.67 → 0.49 → 0.34 → 0.21**: a third consecutive
record low, and the first reading under a quarter cycle.

| | export ceiling | `STATE.md` boundary |
|---|---|---|
| stop fires, no lever | **v0.50** | **v0.51** |
| stop fires, reservoir spent | **v0.49** | — |
| stop fires, one-time grants | **v0.58** | **v0.53–v0.54** |

Two things follow, neither a recommendation. **v0.49 is the last cycle in which
issuing a grant changes the v0.50 outcome**: a grant issued in v0.50 arrives after
the export stop it would have prevented. And the three byte levers together still
leave the export **151,346 bytes above** attention, so none clears it and none ever
has. This runbook corrects the basis, re-derives every quantity, builds the control
that would have caught F1, and executes no lever.


## 1. Findings carried in

Priority is blast radius, not effort.

| # | Priority | Finding |
|---|---|---|
| F1 | **blocking-risk** | C61's first application mixed measurement stages. Its four prior terms are audit-child→audit-child; the v0.48 term entered into both windows is audit-child→release-parent. Same-kind, the v0.48 terms are export **30,760** and State **28,861**, not **25,647** and **23,748**. The whole **5,113** gap is `STATE.md`: **4,576** at the closing commit plus **537** at the audit child. Both windows are wrong at both endpoints, and both **upper** endpoints are understated — **30,425** against **30,760**, **28,423** against **28,861**. C61 names the upper endpoint as the one carrying safety content, so the error runs in C61's own unsafe direction. |
| F2 | **blocking-risk** | Nothing executes against F1. `check_governed_export_margin_kind` binds the governed *margin* series to one kind and states why in its own error text: closing and delivered exports have no common in-repository measurement authority. The C61 envelope has no counterpart. A cross-kind term passed **22/22** local jobs, **404/404** on both Python populations, **18/18 rules / 130 controls**, and `cycle-check`, and reached the governed row. A claimed property nothing executes is not a property. |
| F3 | **blocking-risk** | Runway is **45,446 bytes / 0.21 high-water cycles**, and the reservoir-spent stop is **v0.49** — this cycle, not a future one. No-lever export fires **v0.50**. Six cycles have measured this pressure and executed no lever. The only term this cycle's own discipline controls is its cycle-document pair. |
| F4 | **major** | Grant H is cycle-relative and its figure does not carry. **76,919** is the v0.47 pair — correct for v0.48, wrong for v0.49. H's v0.49 construction is the v0.48 pair, **54,369 + 24,014 = 78,383**. Carrying the prior figure is the exact shape of the v0.44 F8 error. E at **84,896** and J at **70,541** reproduce for a fifth cycle, both regions historical and stage-stable. The corrected set is **233,820**. |
| F5 | **major** | The audit-child reconciliation fails to close for the first time in six cycles. The delivered export exceeds the recorded closing tree by **654** bytes; the two paths the template names account for **669** — `STATE.md` **537** plus the closing progress record **132**. **15 bytes** are unattributed. One of the closing figures, the closing export, or the two-path assumption is wrong by fifteen, and the export alone cannot say which. |
| F6 | **major** | C63's floor candidate survives its first test. Same-kind residues are **5,102 → 2,283 → 2,002 → 1,504 → 1,899**: the monotone decline breaks with a term at or above the candidate. Because the whole cross-kind gap is `STATE.md`, the residue is the one quantity F1 does not touch — **1,899** at both stages. One further observation at or above **1,504** completes C63's condition. |
| F7 | **major** | This runbook is the largest export term the cycle controls. v0.48 was authored at **47,340** bytes and closed at **54,369**, a **7,029-byte / 14.8%** rise; v0.47 was authored at **45,197**. At **0.21** high-water cycles the authored figure is a capacity decision, and ACTIVATE measures it. |
| F8 | minor | Seven grant-eligible tags stand behind the publication gate, `v0.17.9` through `v0.17.15`, with `v0.17.6` separately and permanently withheld. The v0.48 release parent is **136** first-parent commits beyond published `main` and the audit child **138**, up from 118 and 120: one tag and ~18 commits per closed cycle, steady for a third cycle. |


## 2. Grants — exact required content, all five dormant

None is assumed, implied, or partially in force. Each is in force only when the
operator has issued it with at least the content below; Codex records the text
verbatim before the gated step runs. Any one may be issued alone, any subset in a
single message; every absent block is not-granted, never implied. Each grant states
**what it removes**, not a byte figure; quantities are measured at execution per DR81.

### Grant E — second `STATE.md` archival

> Authorize a second structural archival of `STATE.md`: move the closed-cycle
> records through v0.38 into a new append-only file under `docs/state-archive/`,
> pin it at `structural` grade in the protected manifest, and leave the status
> header and the v0.39-forward records in place. No other byte moves.

Removes the region between the first v0.38 record and the permanent-tail marker. The
only one-time grant touching both governed boundaries, so the only one changing which
binds. Its region is marker-delimited and has measured the same size for five cycles:
it does not grow with the problem.

### Grant G — publish `main` and the withheld release tags

> Authorize publishing, once, non-force and atomically: `origin` `main`
> fast-forward to the exact v0.48 audit child, and annotated tags `v0.17.9`,
> `v0.17.10`, `v0.17.11`, `v0.17.12`, `v0.17.13`, `v0.17.14`, and `v0.17.15`,
> each at its verified local object. No other ref moves, and `v0.17.6` stays
> withheld.

Repairs F8; the only grant removing nothing from the export. Ref identities here are
authoring-time hypotheses; Codex re-measures every object immediately before any push,
and a grant does not transfer to different objects.

### Grant H — review retention depth of one cycle

> Authorize reducing the accepted review-export retention depth from two cycles
> to one, retaining only the active cycle's documents. The 3,000,000-byte ceiling
> and the 197,953-byte cycle-document boundary are both unchanged.

Removes the immediately prior cycle's pair — here v0.48, not v0.47, which activation
retires regardless. The boundary clause is explicit because **197,953** was derived
under a depth-2 set; per DR80 it does not move if the depth changes, only slackens.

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
> close the closed-cycle records older than a stated depth move into the
> append-only `docs/state-archive/` set and are re-pinned at `structural` grade.
> The depth is stated once and does not change without a new authorization.

The only recurring grant, and so the only one whose quantity enters a slope rather than
a base. Absent it, no archive depth, recurring offset, standing selection, or proxy
quantity exists and none is invented; C71 governs the depth only if it is issued.


## 3. Decisions taken — do not re-litigate

If a measurement refutes a stated basis, record the refutation, stop that step,
continue with the rest, and surface it at handoff.

### DR78 — a term's measurement stage is part of the term

Per F1. Any series, band, envelope, or window whose members are compared to each other
admits only members measured at the same stage. A term measured elsewhere is not a
smaller term, a larger term, or a term needing a label; it is not a member. Where a
term is not yet measurable at the series' stage, the series waits for the tree that
produces it, exactly as DR72 established for the governed row.

### DR79 — a determination's falsifier reaches every prohibition that governs it

The general form of the reviewer error. Where a standing prohibition constrains a
determination, the determination's falsifier states that constraint in terms the
determination can be tested against. A prohibition holding in a document and in no
acceptance criterion is a statement of intent. Discharged by an executable control
wherever one can exist, by explicit falsifier text wherever one cannot.

### DR80 — no accepted boundary or ceiling moves in this cycle

DR74 unchanged. The 3,000,000-byte export ceiling, the 453,741-byte `STATE.md`
boundary, the 1,048,576-byte manifest boundary, and the 197,953-byte
cycle-document boundary each stand. Raising a boundary because the thing it
bounds grew is the prohibited shape at every one, and the shape a cycle at 0.21
high-water cycles is most tempted by.

### DR81 — lever quantities are re-derived every cycle, every stage, and against the active cycle

DR75, sharpened by F4. No lever figure, pair figure, growth term, or document size
enters a governed row, a grant, or an acceptance criterion by being copied from a prior
cycle or an earlier stage of this one. Where a lever is defined by its relation to the
active cycle rather than by fixed markers, the relation is re-evaluated before the
quantity is: the prior cycle's correct figure is this cycle's wrong one.

### DR82 — the version disposition rule, carried unchanged

Patch unless the cycle ships a new route or an observable public surface. R15's
public response-domain comparison is the executable authority.

### DR83 — the close defaults to unpublished-local

Absent Grant G the cycle closes as a tagged local release with no push, as v0.42
through v0.48 did. The default is not a failure state and requires no operator
contact. Codex records the tag count and commit distance standing behind the gate.


## 4. Retained gate and stop conditions

The full local gate, both Python populations, golden, the registered invariant
self-test, `checklist-audit`, `version-check`, `export-check`, and `cycle-check`
all run as before. None is relaxed.

Stop the affected step, record, and continue elsewhere when any of these hold:

- Any lever or growth term, measured at the entering tree, differs from §6 by more
  than 1%. The measurement governs and this document is corrected.
- `export-check` reports the export at or above 3,000,000 bytes at any point. A hard
  stop for the cycle, not the step: nothing else commits until the export is back
  under the ceiling. It runs and is recorded at every implementation commit, not
  only where a step names it.
- `STATE.md` reaches its governed artifact byte boundary.
- The retained cycle-document set reaches its governed boundary before Step 8.
- A remote ref named by Grant G already exists, or resolves to an object other than
  the one measured immediately beforehand.
- `git status --porcelain` reports any untracked path outside the activation window
  described in E0.
- Any protected byte, closed-cycle record, observation, or fixture differs from its
  pinned or committed state.


## 5. Codex-owned determinations

Each is decided and recorded by Codex with its basis and the observation that
would have changed it. None is routed to the operator.

### C67 — the executable witness for measurement kind

Per F2 and DR79. Codex determines a registered rule with a non-empty `fail_before`
control that fails when a member of a governed growth series is measured at a stage
differing from its siblings. Where the stage is not derivable from the tree, the
determination is what the series must carry to make it derivable; a stage token beside
each term is sufficient and is not the only option. Scope, rule text, and control site
are Codex's to set. Falsifier: a control whose witness set is empty at the commit that
registers it, a control that cannot fail on the exact v0.48 cross-kind term, or a rule
discharged by inspection where a registered executable could exist.

### C68 — the corrected envelope, re-derived rather than accepted

Codex re-derives both v0.48 same-kind terms from the entering tree and the v0.47 audit
child before comparing them to §6, and determines the resulting windows under C61's
existing retirement rule; where they differ, the measurement governs. Codex also
determines whether the corrected terms change C61's classification of v0.48 — both are
expected inside the standing envelopes rather than below them, which would mean the
close-blocking clause never had cause to fire and v0.48's close stands uncorrected.
Falsifier: a corrected window whose endpoints are not both produced by members of one
series, or a correction applied backward to a closed record rather than forward.

### C69 — the reservoir at each stage of a set that turns over

C62 unchanged in rule, void in figure. The bound is **42,651** at this entering tree,
not v0.48's 39,180 or 55,726. Codex re-derives it at every stage it reports and
subtracts it once per stage, never carrying one stage's figure to another. Falsifier:
a reservoir figure carried across stages, or a treatment under which spending it in
full does not move the projected cycle.

### C70 — whether the fifth residue observation completes C63's condition

Per F6. C63 required two further same-kind observations at or above **1,504** with the
same included-path population; one now exists at **1,899**. Codex determines whether
the population matches, whether the count stands at one of two or two of two, and what
the next observation must show. Falsifier: a floor admitted to a projection before its
condition completes, or a count advanced by an observation whose included-path
population differs.

### C71 — the archival depth in Grant K, if issued

Six cycles is the reviewer's proposal. Codex determines the depth leaving `STATE.md`
approximately steady at measured growth while keeping every section reference
resolvable and the permanent tail intact. Falsifier: a depth at which the first
application moves a record a live reference still needs, or at which State continues
to grow across three consecutive cycles.

### C72 — anything E0 surfaces, including the fifteen bytes

Per F5. A refuted entering hypothesis is a finding with a determination attached, not
an obstacle to route around. The reconciliation residue is settled by diffing the two
commits and attributing every byte, never by adjusting the template until it closes.


## 6. The arithmetic, stated once

Ceiling **3,000,000**. Denominator **215,306**. Attention boundary **2,569,388**.
Entering export **2,954,554**, of which **155,302** is the retained cycle-document
set. Runway **45,446 bytes / 1.51% / 0.21 high-water cycles**; **385,166 above**
attention, which therefore continues to fire. Entering `STATE.md` is **395,268 /
453,741**, headroom **58,473**. Retained set **155,302 / 197,953**, reservoir
**42,651**.

**Corrected same-kind terms.** Measured audit child to audit child, v0.47's to
v0.48's:

| path | term |
|---|---:|
| `ARCHITECTURE.md` | **+904** |
| `CHANGELOG.md` | **+1,314** |
| `README.md` | **−47** |
| `STATE.md` | **+28,861** |
| `docs/DEFERRED.md` | **−272** |
| non-cycle total | **+30,760** |

`STATE.md` supplies **93.8%**; the residue is **1,899**.

**Corrected windows**, three observations, oldest retiring:

| series | terms | window | as recorded in v0.48 |
|---|---|---|---|
| export | 30,425 → 29,223 → **30,760** | **29,223–30,760** | 25,647–30,425 |
| `STATE.md` | 28,423 → 27,719 → **28,861** | **27,719–28,861** | 23,748–28,423 |

Both corrected terms fall **inside** the standing envelopes **29,223–31,332** and
**27,719–29,049**, so C61's unsafe branch did not fire at v0.48 and its close
stands. The correction is forward, per DR78 and DR72 before it.

**Levers at the entering tree**, each by construction:

| grant | construction | bytes |
|---|---|---:|
| E | `STATE.md` first v0.38 record at offset **266,408** to permanent-tail marker at **351,304** | **84,896** |
| H | the v0.48 pair, **54,369 + 24,014** | **78,383** |
| J | `CHANGELOG.md` first `## v0.17.0` heading at offset **21,131** to EOF at **91,672** | **70,541** |
| | total | **233,820** |

**Trajectories**, base cycle v0.49, every endpoint retained per DR71:

| policy | export base / headroom | fires | over | `STATE.md` base / headroom | fires | over |
|---|---:|---|---|---:|---|---|
| no lever | 2,954,554 / 45,446 | **v0.50** | v0.51 | 395,268 / 58,473 | **v0.51** | v0.52 |
| reservoir spent once | 2,997,205 / 2,795 | **v0.49** | v0.50 | — | — | — |
| E+H+J once | 2,720,734 / 279,266 | **v0.58** | v0.59 | E only: 310,372 / 143,369 | **v0.53–v0.54** | v0.54–v0.55 |

The E+H+J export base stands **151,346 above** attention; **151,347** further
bytes must leave to finish strictly below it. Under the uncorrected windows the
Grant E State row read **v0.54–v0.55**; the correction moves it one cycle earlier,
which is the whole practical content of F1.

Every figure here is a reviewer's authoring-time construction over one delivered
export. Step 1 settles each by execution, and where the two disagree the
measurement governs.


## 7. Dependency gates

No dependency, toolchain floor, or workflow file is in scope. Rust floors remain
offline **1.78** and net **1.86** with the paired 1.85 declared-MSRV refusal; Python
populations remain **3.11** and **3.12**. Step 4 adds a registered rule and its
control, not a package. A C67 control requiring a new dependency or network access is
a stop condition on Step 4, and the determination is remade inside the existing
toolchain.


## Declared scope

The standing always-allowed set remains `STATE.md`, this runbook, and
`docs/cycles/PROGRESS-v0.49.md`. Release-authority precedence applies only at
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
`config/protected-artifacts.json` are touched only by Step 5 under Grant E, J, or K.
`CHANGELOG.md` is reachable at R-CLOSE by release-authority precedence and at Step 5
under Grant J. This runbook and `PROGRESS-v0.49.md` reach the worktree through the
standing status set, consulted before forbid.

---

## ACTIVATE

Ordered. The first action is not the declaration.

1. Fill every observation cell in `docs/DEFERRED.md` from measurement, in the
   worktree, before the activation commit, and advance
   `- **Ledger observation cycle:**` to `v0.49` with the update date. Per the
   registered stale-cycle mutation an unchanged carry-forward is rejected; discharge
   it by measuring, never by relaxing the check.
2. Correct the Review-export capacity row per DR78 in the same pass: a dated v0.49
   observation naming the superseded release-parent terms, the stage that produced
   them, and the same-kind results. Subject and trigger cells do not move; the row's
   C61 windows are replaced, not annotated.
3. Move the `AGENTS.md` active-cycle declaration to v0.49, keeping every
   cycle-specific path above the `## 0.` boundary; create
   `docs/cycles/PROGRESS-v0.49.md`; commit this runbook.
4. Advance the review retention pattern through the derived value for the currently
   accepted depth. Grant H changes the depth only at Step 2, never here. A
   disagreement between the derived value and `repomix.config.json` is the finding —
   record it before changing either side.
5. Measure the export immediately after the activation commit, recording the retention
   shift as an observed transform rather than an expected one, and the post-activation
   runway beside the entering one in bytes and high-water cycles.
6. Measure `STATE.md` against its artifact boundary at the same commit, so both
   boundaries have an activation-stage reading rather than one.
7. Measure this runbook's authored blob against v0.48's **47,340** and v0.47's
   **45,197**, per F7. It is the one export term this cycle's own discipline sets, and
   at **0.21** high-water cycles a rise is a finding.

**Acceptance criteria.** `cycle-check` resolves v0.49 from the declaration alone
and passes on its first post-activation run; the retention set derives to the
accepted depth ending at the active cycle; runway and attention state are reported
from an executed export, runway first; the post-activation runway is written beside
the entering one with the transform separating them; `STATE.md` is measured against
its artifact boundary at the same commit; the DR78 correction names each superseded
figure with the stage that produced it; no ledger observation cell remains a
template, each carrying a real date and the active cycle name.

**Done when** the cycle is declared, every governed table is populated from
derivation, and the cross-kind terms are replaced in the live row.


## Step 1 · E0 — entering-state reconstruction

Hypotheses from reading a source export. No repository command produced any of
them. A refuted hypothesis is a finding, not an error to route around.

| # | Hypothesis | How to settle |
|---|---|---|
| H1 | Release parent `1b01cb3f…` → closing commit `70524811…` ← annotated object `972fa5f0…`; audit child `d944834a…` is its immediate child and entering HEAD | `rev-parse`, `cat-file`, first-parent walk |
| H2 | Remote `main` is `993813c7…`; `v0.17.7` and `v0.17.8` present; `v0.17.6` and `v0.17.9`–`v0.17.15` absent; the entering audit child is **138** first-parent commits beyond `main` | executed readback |
| H3 | A detached checkout of `v0.17.15` still passes `cycle-check` | detached checkout, run, remove |
| H4 | The entering export is **2,954,554 bytes / 158 tracked entries / 2 retained cycles**, runway **45,446 / 0.21 high-water cycles**, **385,166 above** attention | `export-check`, project root |
| H5 | F5 holds and the residue is real: the entering export exceeds v0.48's recorded closing tree by **654** bytes while `STATE.md` **+537** and `PROGRESS-v0.48.md` **+132** account for **669**, leaving **15** unattributed | diff the two commits; attribute every byte or name the residue |
| H6 | Retained cycle documents total **155,302** bytes across 4 paths against the **197,953** boundary; the v0.47 pair is **76,919**, the v0.48 pair **78,383** | measure the tree; boundary control |
| H7 | F1 holds: v0.48's same-kind non-cycle term is **30,760**, not the **25,647** the governed row carries, and the **5,113** difference is entirely `STATE.md` — **4,576** closing, **537** audit child | measure both audit children; decompose by path |
| H8 | `STATE.md` is **395,268 / 453,741** and grew **28,861** same-kind, **93.8%** of the non-cycle term, leaving **1,899** | measure State at both audit children |
| H9 | F4 holds: H removes the v0.48 pair at **78,383**, not v0.47's; E is **84,896** from `STATE.md` byte 266,408 to the marker at 351,304; J is **70,541** from `CHANGELOG.md` byte 21,131 to EOF; total **233,820** | derive the set; measure each region |
| H10 | Activation removes the **76,919-byte** v0.47 pair and adds this runbook plus the progress skeleton, so the post-activation export sits below the entering tree. The margin is derived at the commit, not from this table, with this runbook's own contribution separate | measure at the activation commit |
| H11 | The untracked population is empty and stays empty outside the activation window | `git status --porcelain` |
| H12 | Registry 18 rules / 130 controls; exemptions 9; retractions 3; ledger 35 rows; the v0.48 closing checklist reconciles at its own recorded population | run the tools; derive, never copy |

**Expected untracked set.** Empty at every point except between creating this
runbook and the activation commit that tracks it, when it is exactly this runbook
and `PROGRESS-v0.49.md`. Any other untracked path at any point is a stop condition.

Plus the standing entering measurements: full `./run ci-local`, `invariant-scan
--self-test`, both complete Python populations, and golden — counts, not adjectives.

**Acceptance criteria.** Every hypothesis carries a dated verdict: confirmed,
refuted, or unmeasurable with a stated reason; H2 and H3 are settled by executing
rather than citing prior records; H5 attributes every byte or names the residue and
what produced it; H7 through H10 are each settled by construction at a named tree
rather than by reading this document; no figure here is established by appearing
here.

**Done when** the entering state is reconstructed from execution alone.


## Step 2 · RETENTION — set the depth

Runs whether or not Grant H is present. If issued, change `CYCLE_RETENTION_DEPTH`,
re-derive the retention pattern from it, and record `applied`. If absent once this
step completes, record `not-granted` — not `not-applicable`, which would claim the
step could not have executed.

Per F4, Grant H's quantity is derived against the active cycle before it is
measured. Under depth 2 the v0.47 pair leaves at activation regardless; what H
removes is the v0.48 pair. A disposition citing the v0.47 pair's size is a DR81
defect even if that size is correctly measured.

If Grant H is issued the **197,953-byte** cycle-document boundary does not move,
per DR80 and the grant's own text. Record what the boundary then bounds and what
its headroom becomes; do not re-derive the figure from a depth-1 assumption.

**Acceptance criteria.** The retention pattern derives from the accepted depth
rather than being restated; the depth disposition is written in the form the
deferred-ledger authority section requires; the retained set derives to that depth
ending at the active cycle; the grant's construction is evaluated against the
active cycle before any figure is attached to it; the cycle-document boundary
figure is unchanged and its post-change headroom stated; `cycle-check` and the
deferral audit pass at the post-commit state.

**Done when** the retention depth is set from the grant outcome and the derived
pattern agrees with it.


## Step 3 · CAPACITY — one basis, one stage per series

No lever executes here. This step establishes what is true so Steps 4, 5, 8 and
the operator all work from one measurement.

1. Re-derive the denominator from the governed series rather than copying it, and
   record whether any later adjacent increase exceeds **215,306**.
2. Measure each lever by its construction at the entering tree, in raw repository
   bytes: the `STATE.md` region between its first v0.38 record and the
   permanent-tail marker; the pair the accepted retention depth would drop under
   Grant H, identified against the active cycle first; the `CHANGELOG.md` region
   from its first `## v0.17.0` heading to end of file. If Grant K is issued, also
   measure the region its rule selects.
3. Decompose v0.48's export delta audit child to audit child into the pair that
   left, the pair that entered, and non-cycle growth, and attribute the non-cycle
   term by path.
4. Settle C68, C69, C70, and C72, and record each determination with the figure it
   turns on and the observation that would have changed it.
5. Project both boundaries under no lever, reservoir spent once, and each grant
   combination, reporting the range each band produces and naming the tree every
   input was measured at.

**Acceptance criteria.** Every quantity is a construction at a named tree and none
is copied from this document or a handoff; each series admits only members sharing
one stage, and any term not yet measurable at that stage is absent rather than
substituted; both corrected windows are derived before being compared to §6, and a
disagreement resolves toward the measurement; each projection carries its inputs,
its band, its falsifier, and the event its cycle names; each reported cycle is the
range its band produces, written as a single value only where the endpoints agree;
the reservoir is subtracted once at each stage it appears and carried to none.

**Done when** one basis, measured at one stage per series, supports every
projection in the cycle.


## Step 4 · KIND — make the prohibition executable

The cycle's one build. Per F2, C67, and DR79.

1. Determine the governed growth series in scope and what identifies the stage of
   each member.
2. Register the rule and at least one `fail_before` control that fails on a
   cross-kind member and passes on a same-kind one. The v0.48 pairing —
   **25,647** at a release parent against siblings at audit children — is the
   worked case the control must reject.
3. Run the registered self-test and the focused tests at the tracked state, then
   the full gate.

A control that passes because its witness set is empty is a defect, not a
discharge. If no executable rule can reach the property, that is itself the
determination: record why, state the falsifier text that stands in its place, and
say what would have to change for a control to become possible.

**Objective.** A cross-kind term entering a governed growth series fails a
registered rule rather than passing every gate.

**Acceptance criteria.** The rule is registered with a non-empty witness set at the
commit that registers it; its control fails before the rule exists and passes after,
demonstrated in both directions rather than asserted; the exact v0.48 cross-kind
pairing is rejected by the control; the registered self-test passes at its new
population; no existing rule's reach is reduced and no trigger widened to
accommodate the new one; if the determination is that no executable control can
exist, the reason and the substitute falsifier text are both recorded.

**Done when** the same-stage prohibition is enforced by something that runs.


## Step 5 · ARCHIVE — dormant, Grants E, J, and K

Runs whether or not any grant is present. Each disposition is recorded separately:
`applied` with the region moved and bytes recovered, or `not-granted` with the
construction measured and left in place. `not-applicable` is never correct here.
Absent Grant K, no archive depth, recurring offset, standing selection, or proxy
quantity is created, and no growth term is admitted to a projection as though one were.

**Acceptance criteria.** Each of the three grants carries its own dated disposition;
each unissued grant's region is measured at the entering tree and recorded as unspent;
no file enters `docs/state-archive/` and no protected byte moves except under an issued
grant; the manifest is measured against its boundary whether or not it changed;
`version-check` continues to derive the release version from all five authorities; no
section reference, dependency, production source, fixture, observation, publisher wire,
entitlement or licensing outcome, tag, branch, or remote ref moves.

**Done when** every archive grant has an executed disposition and the tree reflects
exactly the ones issued.


## Step 6 · PUBLISH — dormant, Grant G

Absent Grant G, record `not-granted`, take a fresh complete `git ls-remote origin`
readback, and record what stands behind the gate: the tag count, each tag's local
object, and the first-parent distance from published `main` to both the release parent
and the audit child. Per DR83 this is the default close, not a failure. If Grant G is
issued, re-measure every named object immediately before any push, confirm by
`ls-remote` that no target ref exists, push non-force and atomically, and read back. A
pre-existing or differing ref is a stop condition, not a detail.

**Acceptance criteria.** The disposition is dated and executed; the remote readback is
fresh at this step rather than cited from an earlier one; every ref the grant would name
is resolved locally and remotely before any push; the gate population is derived from
the repository rather than carried; absent a grant, no ref moves beyond the standing
evidence-ref authority.

**Done when** the remote state is either unchanged and recorded, or changed exactly as
the grant states and read back.


## Step 7 · RE-MEASURE — hosted, conditional

The standing hosted evidence path. Authenticate the exact candidate against its hosted
run: blocking identities, receipts, release-grade attestations, and the population
comparison between local and hosted test sets. Fixtures prove the state machine, not
the wire; this step states what it cannot establish.

**Acceptance criteria.** The candidate commit and hosted run are exact and named; every
blocking identity is resolved with its verdict; receipt and attestation acceptance is
reported with its rejection figure alongside; local and hosted populations are compared
by derivation with every skip named and reasoned; any identity that cannot be settled
is recorded as unmeasurable with the reason rather than omitted.

**Done when** the candidate is authenticated at release grade or the failure is recorded
with what it blocks.


## Step 8 · R-CLOSE

Select the version by DR82 from R15's executable comparison. Assemble the release
parent, run the pre-tag gate, close per DR83 unless Grant G is in force, and record the
closing export, `STATE.md`, cycle-document pair, and manifest, each against its boundary.

**Acceptance criteria.** The version derives from all five executable authorities and
R15's comparison, not from the disposition intent; the pre-tag gate passes at the
assembled worktree before any tag exists; the closing tree's export and both boundary
readings are executed at that tree; the closing runbook and progress sizes are reported
against the authored blob; the tag, if created, peels to the closing commit and no ref
moves beyond what DR83 or an issued Grant G permits; the immediate audit child records
the closing export as a measured delta rather than a newer governed figure.

**Done when** the cycle is closed, tagged locally, and every governed row carries a
closing measurement.


## Cycle closing record

- **Cycle closed:** 2026-08-12
- **Release disposition:** release (as of 2026-08-12)
- **Release:** `v0.17.16`
- **Release commit:** `7380b25c9a5c32cbfcba9fee14c6ec11394aa8e8`
- **Evidence candidate:** `1ba96f97d67a854c828783bc82c587c8b4a55c94`
- **Candidate hosted run:** `31523049691` attempt 1
- **Disposition reason:** DR82 selects patch v0.17.16. R15 derives **0
  differences across 6 routes / 31 status-media variants / 112 fields**; the
  cycle changes governing records, measurement-kind enforcement, lifecycle
  accounting, and release evidence without moving production runtime behavior,
  dependencies, publisher configuration, protected bytes, entitlements,
  licensing outcomes, or any public route, field/type, or value-domain value.
- **Release identity:** all five executable authorities and three current
  restatements derive 0.17.16 across **608** tracked files. The untagged release
  parent is this record's immediate parent. This tree has no tag-object field.
- **Anchored evidence:** candidate `1ba96f97…` and hosted run 31523049691 pass
  **9/9** blocking identities; **9 receipts / 9 Sigstore bundles** are accepted
  and **0** rejected. The release parent passes **22/22**, both local Python
  lanes **405/405**, invariant self-test **19/19 rules / 131 controls**, and
  golden **11/11**. Both hosted population comparisons derive **405** equivalent
  tests from hosted **404 passed + 1** named, reasoned, `on_site` skip.
- **Pre-tag gate verdict:** PASS. Direct v0.17.16 resolution is absent;
  `cycle-check` reports `local-tag-reconciliation=pre-tag`,
  `tag-independent-assertions=verified`, and exact release parent
  `7380b25c9a5c32cbfcba9fee14c6ec11394aa8e8` before any tag exists.
- **Post-tag control at assembled worktree:** not applicable; the pre-tag tree
  makes no claim about the later local tag object.
- **Governed export:** release parent exports **2,975,404 bytes / 158 tracked
  entries / 2 retained cycles**, leaving **24,596 bytes / 0.11 high-water
  cycles**. Reservoir-spent export crosses in v0.49; otherwise export binds in
  **v0.50** before State in **v0.51**. With E+H+J, State binds in **v0.54**
  before export in **v0.58**. The same-kind slope did not change.
- **Recovery attribution:** unissued E/H/J are **84,896 / 78,383 / 70,541 =
  233,820 bytes**; applying all produces **2,741,584**, still **172,196 above**
  attention. Grant K contributes no quantity and no grant executed.
- **Artifact boundaries:** assembled State is **423,711 /
  453,741**. Manifest remains **200,440 / 1,048,576**; two full checks match
  **3 artifacts / 339 pins** in **0.10 s / 0.09 s real**.
- **Cycle documents:** retained set is **152,125 / 197,953
  bytes / 4 paths**. v0.49 contributes **73,742** against
  v0.48's **78,383**; the runbook grows **3,809 bytes** from its
  **45,635-byte** authored blob.
- **Publication:** complete origin readback keeps main exact, puts the release
  parent **156 first-parent commits** beyond it, and finds remote
  v0.17.9-v0.17.16 absent. Grant G is `not-granted`; no publication ref moved.
- **Checklist:** PASS at **389 checked / 3 retracted / 380 matched / 380 commits
  resolved / 9 exemptions**; v0.49 is **9/9 checked and resolved**.
- **Scope:** only declared release authorities and active closing records move;
  no dependency graph, protected byte, fixture, observation, publisher request,
  workflow, closed-cycle record, or unauthorized ref moves.
- **Stop conditions:** none.
- **v0.50 findings:** no-lever export binds next cycle; State follows in v0.51;
  E+H+J remains **172,196 bytes above** attention; all five grants remain
  unissued; eight release tags stand behind the publication gate after close;
  the release parent is **156** first-parent commits beyond published main.


## Governed artifact byte-boundary authority

- governed artifact byte boundary: path=`STATE.md`; bytes=`453741`
- governed artifact byte boundary: path=`config/protected-artifacts.json`; bytes=`1048576`

**Carried forward byte-identically.** A change to either figure is an architectural
change requiring its own justification and operator authorization. The
3,000,000-byte export ceiling and the 197,953-byte cycle-document boundary remain
separately governed and, per DR80, are not moved. Per F1 the *terms* beneath both
projections are corrected this cycle; that is a term correction, not a boundary
change.


## Deferred ledger authority

The canonical population, its unchanged subject and trigger cells, current v0.49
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
  Step 5 and only under Grant E, J, or K.
- No archived record edited in transit. Moving a dated measurement is permitted;
  changing one is not.
- No closed-cycle document, observation, fixture, or immutable local record edited;
  corrections are forward and dated.
- No standing authorization assumed, widened, or extended beyond the exact rule its
  grant states. A cycle never widens its own authority.
- No push beyond Grant G's exact refs and the standing evidence-ref authority. No
  force-push, ref deletion, or tag movement anywhere, ever.
- The `v0.17.6` tag, its object, and its target are never moved, deleted,
  re-pointed, or published.
- No tag created before the pre-tag gate has passed at that tree.
- No wire request of any kind, and no control adopted that requires network access
  to succeed.
- No lever quantity, boundary input, population figure, or document size copied from
  a prior cycle, an earlier stage, or a handoff report where a construction at this
  tree can produce it.
- No comparison whose terms are measured at different stages, and no such comparison
  repaired by relabelling rather than recomputing. A series admits only members
  sharing one stage; a member measured elsewhere is absent, not adjusted.
- No cycle-relative quantity carried across cycles. The relation is re-evaluated
  before the figure is.
- No projected cycle reported as a single value where the basis produces a range.
- No refutation test recorded without the direction that makes it one, and none
  recorded whose falsifier stops short of a prohibition governing it.
- No basis retained after its own stated falsifier has fired; a fired falsifier is
  discharged by replacement, never restatement.
- No term dropped from a projection because it is not recurring. A bounded term
  enters with its bound; only a measured zero enters as zero.
- No projection recorded without its inputs, its falsifier, and the event its
  reported cycle names.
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
  make a failure disappear. The retired amendment exclusion is not reintroduced
  under any name, and neither the export ceiling nor any artifact boundary is moved.
- No retraction added without quoting the bar and obtaining an operator decision.


## Cycle checklist

- [x] ACTIVATE
- [x] E0
- [x] RETENTION
- [x] CAPACITY
- [x] KIND
- [x] ARCHIVE
- [x] PUBLISH
- [x] RE-MEASURE
- [x] R-CLOSE

*Box ids match the `PROGRESS-v0.49.md` entry ids exactly.*

---

## Handoff

One report: each DR executed and whether any measurement refuted its basis; each
C-determination with its reasoning and falsifier; every stop condition triggered or an
explicit none; all five grant outcomes, executed or not-granted with the quantity or gap
named; the entering, post-activation, and closing exports with runway at each in bytes
and high-water cycles; `STATE.md` against its artifact boundary at the same three
points; the corrected same-kind terms with the tree each was measured at and the path
attribution beneath them; the fifteen-byte residue, resolved or named; the C67 control
with the direction it fails in and the witness set it fails against; the pair transform
and what remains of the reservoir at each stage; the projected cycle for each boundary
under each policy, as the range the basis produces, with which binds; the closing pair
against its boundary; this runbook's authored-to-closing difference against v0.48's
**7,029**; the tags and first-parent commits behind the publication gate; and the v0.50
findings list — findings, not proposed acceptance criteria.

Then the capacity position as arithmetic rather than recommendation: the binding cycle
with and without each lever, what remains unspent, this cycle's growth against the
allowance Step 3 derived, and whether the slope changed. If it did not, say so in those
words. State the closing runway in high-water cycles against this cycle's entering
**0.21** and its post-activation reading. Six cycles have measured this and executed
nothing, and the no-lever export stop is now the next cycle; state the count and the
cycle. The operator decides what follows.


## Provenance

Authored by Claude from the v0.48 delivered export and the v0.48 Codex report.
Everything here is a read of that export or arithmetic over it; no repository command
was executed at authoring time.

Measured at authoring: the export's byte count and file population; the four retained
cycle-document sizes and both pair figures; the 654-byte difference against v0.48's
recorded closing tree against the 669 its two named paths require; the `STATE.md`
permanent-tail offset via the registered `STATE_ARCHIVE_PERMANENT_TAIL` literal and the
first-v0.38-record offset; the `CHANGELOG.md` lever offset at its first `## v0.17.0`
heading; `STATE.md` against its artifact boundary; the same-kind v0.48 growth
decomposition with its State share and residue; both depth-2 and depth-1 retention
patterns for v0.49, derived by executing the checker's own pattern function against the
tracked configuration; and every derived figure in §6.

Validated by reconstruction: entering `STATE.md` at 366,407 is confirmed twice
independently — from the v0.48 record, and from the permanent-tail marker moving
266,408→351,304 against 237,547→322,443, the same 28,861 the path decomposition
produces. The `CHANGELOG.md` term is confirmed by Grant J's shifted start offset landing
exactly on the `## v0.17.0` heading. Neither depends on F5's fifteen unattributed bytes,
so F1 stands whatever F5 resolves to. The projection convention was validated by
reproducing all five of v0.48's recorded release-parent stop-fire cycles from their
recorded bases, headrooms, and bands before being applied here.

Derived rather than observed, and marked as such: the entering sizes of
`ARCHITECTURE.md`, `README.md`, and `docs/DEFERRED.md`, obtained by subtracting v0.48's
recorded release-parent deltas from the delivered tree. This assumes those three paths
did not change between the release parent and the audit child — which the closing
template asserts and Step 1 settles. If any did, H7's attribution changes and the
non-cycle total moves with it.
