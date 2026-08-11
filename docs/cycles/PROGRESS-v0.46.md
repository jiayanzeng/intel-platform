# PROGRESS-v0.46.md — append-only execution record

This file records v0.46 task and gate events after their implementation
commits exist. Each entry names the measured result, every applicable
acceptance criterion, the golden delta, and the real implementation commit.
Entries are append-only; corrections are new dated entries.

### 2026-08-11 · ACTIVATE — v0.46 cycle activation

- owner: Codex
- runbook: `TASKS-v0.46-EXECUTION.md`
- commit: b5f4de5bb05a5bbd3124bbdf966c88481d64b375
- declaration acceptance: PASS. The first post-activation `cycle-check`
  resolves v0.46 from `AGENTS.md` alone, reports `state=open`, verifies every
  older runbook closed, and binds the exact activation anchor. Direct origin
  readback agrees with the recorded local/remote topology.
- governed-row acceptance: PASS. All **34/34** canonical-ledger observation
  cells and all **5/5** trigger-bearing Architecture rows carry executed
  2026-08-11 v0.46 observations. No observation template remains.
- retention acceptance: PASS. The unchanged depth of two derives exactly
  v0.45-v0.46; the exact activation export reports **158 derived / 158
  exported paths / 2 retained cycles**. Their four raw files total **119,214
  bytes** against the **197,953-byte** boundary, leaving **78,739 bytes**.
- governed review-export measurement: tree=`b5f4de5bb05a5bbd3124bbdf966c88481d64b375`; bytes=`2832624`
- boundary acceptance: PASS. Runway-first reporting leaves **167,376 bytes /
  5.58% / 0.78 high-water cycles** below the ceiling; the export remains
  **263,236 bytes above** attention. Activation reduced the entering export by
  **23,388 bytes**.
- artifact acceptance: PASS. Exact activation State is **315,077 / 453,741
  bytes**. The protected manifest remains **200,440 / 1,048,576 bytes**, with
  **3/3 artifacts / 339 pins** matching in two timed **0.12 s / 0.11 s real**
  checks. Neither artifact trigger fires.
- executable acceptance: PASS. R15 derives no difference across **6 routes /
  31 status-media variants / 112 field occurrences**; the complete registered
  self-test passes **18/18 rules / 130 controls**. Clean constrained Python
  3.11.4 and 3.12.13 populations each pass **404/404** with the accepted
  Starlette warning non-fatal. Standalone golden passes **11/11**.
- control-correction acceptance: PASS. R12 now binds its governed visible
  export figure to the progress authority, and R18's planted retention anchor
  advances through v0.44 with the active retention exclusion. Focused R12
  self-test passes **1/1 rule / 67 controls** before the complete suite passes.
- grant acceptance: PASS. Grants E, G, H, J, and K were not issued. No dormant
  archive, retention-depth, publication, or compaction path executed.
- scope acceptance: PASS. No dependency, runtime source, public response
  surface, protected byte, fixture, observation, publisher wire, tag, branch,
  or remote ref moved. Exact post-commit worktree status is empty.
- stop conditions: none. An initial sandbox-confined Python attempt could not
  exercise process/socket controls and was rejected as evidence; both clean
  permission-capable lanes passed. The pre-progress `ci-local` passed every
  substantive lane and failed only its intentional append-only-progress check
  because this first entry did not yet exist.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · E0 — entering-state reconstruction

- owner: Codex
- runbook: `TASKS-v0.46-EXECUTION.md`
- commit: 13e2ec135253beaad3840837459f95324f483561
- hypothesis acceptance: PASS. H1-H11 are confirmed by execution; H12 is
  refuted only in its ledger-cardinality field. The canonical table has **34**
  rows, not 35; its **18 rules / 130 controls / 9 exemptions / 3 retractions**
  and checklist figures are confirmed.
- topology acceptance: PASS. Object reads prove annotated object `eb372265…`
  -> closing commit `1d7ca3a…` -> release parent `f1d2e67…`, with entering
  audit child `34be4a9…` immediate. Direct origin readback keeps the stated
  present/absent tags exact and measures **82** first-parent commits beyond
  remote main. An exact detached v0.17.12 checkout passes `cycle-check` and was
  removed. No ref moved.
- export acceptance: PASS. Exact entering tree exports **2,856,012 bytes / 158
  tracked entries / 2 retained cycles**, **286,624 bytes above** attention and
  with **143,988 bytes / 0.67 high-water cycles** of ceiling runway. Exact E0
  implementation commit exports **2,839,727 bytes**.
- byte-attribution acceptance: PASS without residue. The **669-byte**
  audit-child increase is exactly State **+537** plus v0.45 progress **+132**.
  v0.45's **+1,816** net export change equals the **-29,516** retained-pair
  transform plus **+31,332** non-cycle growth.
- recurring-growth acceptance: PASS without residue. State contributes
  **+29,049** (**92.7%**) of the non-cycle term; Architecture **+534**,
  Changelog **+1,276**, README **-38**, the invariant registry **-12**, and the
  canonical ledger **+523** total the remaining **+2,283**. Changelog is the
  largest non-State contributor.
- retained-set acceptance: PASS. The entering raw set is **146,903 bytes / 4
  paths**, comprising v0.44 **74,777** plus v0.45 **72,126**, with **51,050
  bytes** of boundary headroom. Like-for-like pairs decreased **2,651**, while
  the prior **2,783** statement compared closing and audit-child stages.
- lever acceptance: PASS. Exact raw entering constructions are Grant E
  **84,896**, Grant H **72,126**, and Grant J **70,541**, totaling **227,563
  bytes**. No grant executed.
- classifier acceptance: PASS. Exact entering checklist reconciliation is
  **356 checked / 347 matched / 347 commits resolved / 9 exemptions**; the
  registry remains **18 rules / 130 controls**, and the ledger has **34**
  subjects. Entering and committed untracked populations are empty.
- executable acceptance: PASS. The permission-capable full matrix passes
  **22/22 jobs**, including Python 3.11.4 **404/404** and embedded golden
  **11/11**. Independent Python 3.12.13 passes **404/404**; standalone
  registered self-test passes **18/18 rules / 130 controls**, and standalone
  golden passes **11/11**.
- scope acceptance: PASS. Exact E0 State is **319,160 / 453,741 bytes**. No
  dependency, runtime source, protected byte, fixture, observation, publisher
  wire, tag, branch, or remote ref moved.
- stop conditions: none. The first post-edit export attempt was rejected as
  non-evidence after sandboxed DNS prevented Repomix resolution; the identical
  permission-capable project-root command passed and supplies the recorded
  figure.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · RETENTION — depth disposition

- owner: Codex
- runbook: `TASKS-v0.46-EXECUTION.md`
- commit: b5cfd069e547a40dbbc9c6f22ad8f7c1c77e2456
- retention acceptance: PASS. Grant H was not issued, so Step 2 records the
  measured disposition `not-granted` and leaves the single accepted depth at
  **2** cycles. Grant H recovers **0 bytes** and its entering **72,126-byte**
  construction remains unspent.
- derivation acceptance: PASS. `expected_retained_cycle_paths` derives exactly
  v0.45-v0.46, and `cycle-check` independently verifies the matching Repomix
  exclusion through v0.44. No omitted, optional, skipped-cycle, restated, or
  cross-family retained set appeared.
- boundary acceptance: PASS. The exact committed four-path retained set is
  **125,593 raw bytes** against the **197,953-byte** boundary, leaving **72,360
  bytes**. Exact implementation commit export passes at **2,844,772 bytes / 158
  tracked entries / 2 retained cycles**.
- ledger acceptance: PASS. Both retention-bearing observations are refreshed
  from the Step 2 measurement without changing any of the **34/34** subject or
  trigger cells. The focused permission-capable deferral audit passes **48/48**.
- executable acceptance: PASS. The permission-capable full matrix passes
  **22/22 jobs**, including Python 3.11.4 **404/404** and embedded golden
  **11/11**. Independent Python 3.12.13 passes **404/404**; standalone
  registered self-test passes **18/18 rules / 130 controls**, and standalone
  golden passes **11/11**.
- scope acceptance: PASS. Exact committed State is **320,732 / 453,741 bytes**.
  No dependency, runtime source, protected byte, fixture, observation,
  publisher wire, tag, branch, remote ref, retention configuration, or accepted
  boundary moved.
- stop conditions: none. The sandbox-confined focused audit could not inspect
  process topology and was rejected as evidence; its identical
  permission-capable rerun passed **48/48**.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · CAPACITY — two-boundary trajectory

- owner: Codex
- runbook: `TASKS-v0.46-EXECUTION.md`
- commit: 5e4188b6c27ff01ab83449ec5514fa28b72053ce
- binding acceptance: PASS. The report leads with **v0.51** under no lever and
  **v0.54** under all three one-time grants, when State binds before the
  **v0.58** export ceiling.
- basis acceptance: PASS. C49 replaces the fired inherited band with the
  rolling adjacent-cycle **31,332–31,420-byte** construction from v0.45 and
  v0.44. Each next term enters and the oldest leaves; an outside term replaces
  the affected endpoint. C50 reports the measured **−29,516-byte** pair
  transform separately and excludes it from recurring projection.
- denominator acceptance: PASS. The complete governed series independently
  re-derives v0.34 **2,527,180 ->** v0.35 **2,742,486 = +215,306** as the
  maximum positive adjacent delta. No later increase exceeds it, so attention
  remains **2,569,388**.
- lever acceptance: PASS. Entering-tree byte constructions derive Grant E
  **84,896**, Grant H **72,126**, and Grant J **70,541**, totaling **227,563
  bytes**. Grant K was not issued; no archival depth or recurring offset was
  inferred.
- attribution acceptance: PASS without residue. v0.45's **+1,816** net export
  delta is **−29,516** pair transform plus **+31,332** non-cycle growth. State
  contributes **+29,049**; Architecture **+534**, Changelog **+1,276**, README
  **−38**, invariant registry **−12**, and canonical ledger **+523** total the
  remaining **+2,283**. Changelog is the largest non-State path, and no floor
  is claimed from two observations.
- trajectory acceptance: PASS. Export bases/headrooms **2,856,012 / 143,988**
  and **2,628,449 / 371,551** reach **v0.51 / v0.58** at the rolling band.
  State base/headroom/growth **310,265 / 143,476 / 29,049** reaches **v0.51**;
  Grant E changes base/headroom to **225,369 / 228,372** and reaches **v0.54**.
- allowance acceptance: PASS. Activation **2,832,624 − 227,563 = 2,605,061**,
  already **35,673 above** attention, so **35,674 bytes** must be removed to
  finish strictly below it. Without levers **167,375** added bytes remain
  strictly below the ceiling and **167,376** reach it.
- governed review-export measurement: tree=`5e4188b6c27ff01ab83449ec5514fa28b72053ce`; bytes=`2853430`
- executable acceptance: PASS. Exact implementation export is **2,853,430
  bytes / 158 tracked entries / 2 retained cycles**, with **146,570 bytes /
  4.89% / 0.68 high-water cycles** of ceiling runway. The corrected full matrix
  passes **22/22**, both Python 3.11.4 and 3.12.13 pass **404/404**, standalone
  invariant self-test passes **18/18 rules / 130 controls**, and standalone
  golden passes **11/11**.
- control acceptance: PASS. An earlier matrix rejected a premature
  current-worktree value in the governed-series field before its progress
  authority existed. The corrected Architecture margin remains bound to the
  latest governed v0.45 release-parent measurement; this new worktree value is
  recorded here under the open-cycle latest-at-close exemption.
- scope acceptance: PASS. Exact committed State is **324,244 / 453,741 bytes**.
  No lever, accepted boundary, dependency, runtime source, protected byte,
  fixture, observation, publisher wire, tag, branch, or remote ref moved.
- stop conditions: none.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · ARCHIVE — grant disposition

- owner: Codex
- runbook: `TASKS-v0.46-EXECUTION.md`
- commit: 60a70010be6b9764211433791afe7fe19a613db3
- grant acceptance: PASS. Grants E, J, and K were all `not-granted`. Grant E
  leaves its **84,896-byte** State construction unspent, Grant J leaves its
  **70,541-byte** Changelog construction unspent, and K selects neither an
  archive depth nor a region. The two one-time constructions total **155,437
  bytes**; the latest observed **29,049-byte** State growth component remains
  unoffset. Exactly **0 bytes** were authorized or moved.
- artifact acceptance: PASS. No `docs/state-archive/` byte, source region,
  structural manifest pin, Repomix exclusion, section reference, or accepted
  boundary changed. Schema validation passes at **schema 2 / 3 artifacts / 339
  pins**, and complete verification matches **3/3 artifacts / 339/339 pins**.
- boundary acceptance: PASS. Exact implementation State is **325,963 /
  453,741 bytes**. Exact implementation export is **2,858,677 bytes / 158
  tracked entries / 2 retained cycles**; the fired export-attention clause is
  recorded as an unheld Grant E lever while the State boundary remains bound.
- executable acceptance: PASS. `version-check` derives **0.17.12** from all
  five authorities. The permission-capable full matrix passes **22/22 jobs**,
  including Python 3.11.4 **404/404**, registered self-test **18/18 rules / 130
  controls**, and embedded golden **11/11**. Independent Python 3.12.13 passes
  **404/404**; standalone golden passes **11/11**.
- evidence acceptance: PASS. A mistyped unsupported manifest-verifier flag
  failed and was rejected as non-evidence. The actual schema-validation and
  complete-verification entry points then passed and supply the recorded
  results.
- scope acceptance: PASS. No dependency, runtime source, protected byte,
  fixture, observation, publisher wire, release tag, branch, remote ref,
  archive file, or structural manifest changed.
- stop conditions: none.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · PUBLISH — Grant G not granted

- owner: Codex
- runbook: `TASKS-v0.46-EXECUTION.md`
- commit: f87aa0822346241af84eeedf99961abcd7dd37b5
- grant acceptance: PASS. No operator message through Step 5 contained Grant
  G's exact publication block, so the disposition is `not-granted`; no earlier
  or partial authority was reused and no push was attempted.
- readback acceptance: PASS. Fresh complete `git ls-remote --refs origin`
  keeps remote `main=993813c755e9f759a4ee165954c7a1df984f6b10`, keeps v0.17.7
  and v0.17.8 present at their exact annotated objects, and keeps v0.17.6 plus
  v0.17.9-v0.17.12 absent. Local annotated objects and peeled targets for all
  five remote-absent tags were independently measured.
- gate acceptance: PASS. Exactly **four** grant-eligible release tags,
  v0.17.9-v0.17.12, remain behind the publication gate. v0.17.6 remains a
  fifth remote-absent local tag but is separately permanently withheld and
  outside the publishable set.
- distance acceptance: PASS after correction. Exact first-parent counts from
  remote main are **82** to release parent `f1d2e674…`, **83** to closing
  commit `1d7ca3a…`, and **84** to entering audit child `34be4a9…`. The first
  PUBLISH implementation commit `2c1d18f4baeb04153532380fb9b3b70b50415136`
  repeated F8's 82 against the audit-child endpoint and was rejected as
  evidence; this implementation commit corrects State, the live ledger, and
  the active runbook before this audit record.
- divergence acceptance: PASS. Executed R15 remains exact across **6 routes /
  31 status-media variants / 112 field occurrences**. No runtime-behavior or
  public-surface difference entered the unpublished distance, so the current
  publication-epoch count remains **0**.
- executable acceptance: PASS. The permission-capable full matrix passes
  **22/22 jobs**, including registered self-test **18/18 rules / 130 controls**,
  Python 3.11.4 **404/404**, and embedded golden **11/11**. Independent Python
  3.12.13 passes **404/404**; standalone golden passes **11/11** after one
  sandbox-confined loopback-bind attempt was rejected as non-evidence.
- boundary acceptance: PASS. Exact corrected implementation State is **328,483
  / 453,741 bytes**. Exact implementation export is **2,863,731 bytes / 158
  tracked entries / 2 retained cycles** and carries the substantive unheld
  archive-lever disposition for the fired attention predicate.
- scope acceptance: PASS. No dependency, runtime source, protected byte,
  fixture, observation, publisher wire, annotated tag, branch, remote ref, or
  publication target moved.
- stop conditions: none.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · RE-MEASURE — release-grade hosted evidence

- owner: Codex
- runbook: `TASKS-v0.46-EXECUTION.md`
- commit: bee4767fdbd57c17580d3201c37307d10968b853
- candidate acceptance: PASS. Exact clean evidence candidate
  `9fe9715f5cec6d23474184a93c0126458403c0eb` was pinned before dispatch and
  published non-force only at the standing-authorized source ref
  `refs/heads/codex/v0.46-evidence-9fe9715`.
- attestation-preflight acceptance: PASS. Required and observed GitHub CLI are
  **2.96.0**; immutable historical run `30726156221` verifies **7/7** with
  every strict flag, and the wrong-signer negative control rejects it.
- hosted acceptance: PASS. Explicit `publish_evidence=true` run `31453296027`
  attempt **1** passes **9/9** blocking identities. Release-grade verification
  binds repository, workflow, candidate digest, and source ref, accepts **9/9
  receipts** and **9/9 Sigstore attestations**, rejects **0**, and derives one
  complete run matrix. The report-only dependency-drift job is not counted as
  blocking.
- verifier control: PASS. An initial invocation at the nested artifact-download
  root measured **0 receipts** and is excluded as non-evidence because the
  loader contract requires a flat directory. The flattened disposable download
  supplies all **9 receipts / 9 bundles** to the strict accepted invocation.
- population acceptance: PASS. Candidate-local Python 3.11.4 and 3.12.13 each
  pass **404/404** with no skips. Hosted 3.11 and 3.12 each collect **404**, pass
  **403**, and skip only
  `tests/test_deferred_audit.py::test_on_site_production_measurements_match_committed_receipt`,
  marked `on_site`/`skipif` with reason `on-site production audit requires
  protected corpora and built cored`. The repository comparator derives
  `equivalent=true` and `equivalent_passed=404` for both versions.
- deferred-audit acceptance: PASS. The release-grade seven-trigger run
  completes at **5 deferred / 2 promoted / 0 deferred subsystems implemented**;
  corrected pgvector evidence is p95 **7.110291 ms** against the protected
  **16.264 ms** anchor.
- remote-readback acceptance: PASS. Complete origin enumeration moves from
  **66** to **67** refs; the sole new ref is the exact authorized evidence
  branch. Remote `main`, every published tag, and absent v0.17.9-v0.17.12 stay
  exact. No publication ref moved and Grant G remains unissued.
- export acceptance: PASS. Exact implementation commit exports **2,870,378
  bytes / 158 tracked entries / 2 retained cycles**, leaving **129,622 bytes /
  4.32% / 0.60 high-water cycles** of ceiling runway while remaining **300,990
  bytes above** attention. Exact implementation State is **332,448 / 453,741
  bytes**.
- executable acceptance: PASS. The exact candidate local matrix passes
  **22/22**, including Python 3.11.4 **404/404** and embedded golden **11/11**;
  independent Python 3.12.13 passes **404/404**. Standalone golden passes
  **11/11**, standalone invariant self-test passes **18/18 rules / 130
  controls**, and version, lifecycle, and project-root export gates pass.
- checklist control: PASS. The checked box without this progress entry was
  rejected before the audit append, proving the checklist cannot self-attest;
  the post-entry invocation is the acceptance result.
- scope acceptance: PASS. No dependency, production source, public response
  domain, protected byte, fixture, observation, publisher wire, release tag,
  or publication ref moved. The one new evidence branch is within standing
  authority and names only the pinned candidate.
- stop conditions: none. No artifact was rejected; the nested-root invocation
  was excluded before verification rather than misclassified as evidence.
- golden-E2E delta: **0** at **11/11**.
