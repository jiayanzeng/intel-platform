# PROGRESS-v0.45.md — append-only execution record

This file records v0.45 task and gate events after their implementation
commits exist. Each entry names the measured result, every applicable
acceptance criterion, the golden delta, and the real implementation commit.
Entries are append-only; corrections are new dated entries.

### 2026-08-11 · ACTIVATE — v0.45 cycle activation

- owner: Codex
- runbook: `TASKS-v0.45-EXECUTION.md`
- commit: 82e8407e645c517a507e6fcd2a55679226ce3aca
- declaration acceptance: PASS. The first post-activation `cycle-check`
  resolves v0.45 from `AGENTS.md` alone, reports `state=open`, verifies every
  older runbook closed, and binds the exact activation anchor. The direct
  remote readback agrees with the recorded local/remote topology.
- governed-row acceptance: PASS. All **34/34** canonical-ledger observation
  cells and all **5/5** trigger-bearing Architecture rows carry executed
  2026-08-11 v0.45 observations. No observation template remains.
- retention acceptance: PASS. The unchanged depth of two derives exactly
  v0.44-v0.45; exact activation export reports **158 derived / 158 exported
  paths / 2 retained cycles**. Their four raw files total **114,955 bytes**
  against the **197,953-byte** boundary, leaving **82,998 bytes**.
- governed review-export measurement: tree=`82e8407e645c517a507e6fcd2a55679226ce3aca`; bytes=`2796950`
- boundary acceptance: PASS. Runway-first reporting leaves **203,050 bytes /
  6.77% / 0.94 high-water cycles** below the ceiling; the export remains
  **227,562 bytes above** attention. Activation reduced the entering export by
  **57,246 bytes**.
- artifact acceptance: PASS. Exact activation State is **285,329 / 453,741
  bytes**. The protected manifest remains **200,440 / 1,048,576 bytes**, with
  **3/3 artifacts / 339 pins** matching in two timed **0.15 s / 0.11 s real**
  checks. Neither artifact trigger fires.
- executable acceptance: PASS. R15 derives no difference across **6 routes /
  31 status-media variants / 112 field occurrences**; the complete registered
  self-test passes **18/18 rules / 130 controls**. Clean constrained Python
  3.11.4 and 3.12.13 populations each pass **404/404** with the accepted
  Starlette warning non-fatal. Standalone golden passes **11/11**.
- control-correction acceptance: PASS. The activation-specific R18 mutation
  anchor now derives through v0.43, and R12's planted attention construction
  binds the one governed visible export figure. Focused self-test passes **2/2
  rules / 69 controls** before the complete suite passes.
- grant acceptance: PASS. Grants E, G, H, J, and K were not issued. No dormant
  archive, retention-depth, publication, or compaction path executed.
- scope acceptance: PASS. No dependency, runtime source, public response
  surface, protected byte, fixture, observation, publisher wire, tag, branch,
  or remote ref moved. Exact post-commit worktree status is empty.
- stop conditions: none. A direct Python invocation without `PYTHONPATH=shell`
  was rejected as non-evidence and rerun correctly. The pre-progress
  `ci-local` passed every substantive lane and failed only its intentional
  append-only-progress check because this first entry did not yet exist.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · E0 — entering-state reconstruction

- owner: Codex
- runbook: `TASKS-v0.45-EXECUTION.md`
- commit: fba64a123674572d4cc857552b04e962934ad90a
- hypothesis acceptance: PASS. All **11/11** hypotheses carry executed dated
  verdicts: H1-H8 and H10-H11 are confirmed; H9 is refuted by the exact raw
  closing blob rather than corrected silently.
- topology acceptance: PASS. Object reads prove annotated object `dd7c29e…`
  -> closing commit `26d137d…` -> release parent `b16d09f…`, with entering
  audit child `06e2c7f…` immediate. Direct origin readback keeps the stated
  present/absent tags exact and measures **65** first-parent commits beyond
  remote main. A real detached v0.17.11 checkout passes `cycle-check` and was
  removed. No ref moved.
- export acceptance: PASS. Exact entering tree exports **2,854,196 bytes / 158
  tracked entries / 2 retained cycles**, **284,808 bytes above** attention and
  with **145,804 bytes / 0.68 high-water cycles** of ceiling runway.
- byte-attribution acceptance: PASS without residue. The **669-byte** increase
  over v0.44's closing export is exactly State **+537** plus v0.44 progress
  **+132**. The retained raw set is **176,419 bytes / 4 paths**, with v0.43 at
  **101,642** and v0.44 at **74,777**, against the **197,953-byte** boundary.
- recurring-growth acceptance: PASS without residue. Entering exports moved
  **+17,530** while the retained-pair transform is **-13,890**, deriving exact
  non-cycle growth **+31,420**. File bodies contribute **+31,459**, including
  State **+26,318** and all other changed bodies **+5,141**; generated export
  metadata contributes **-39**.
- lever acceptance: PASS. Exact raw entering constructions are Grant E
  **84,896**, Grant H **74,777**, and Grant J **70,541**, totaling **230,214
  bytes**. No grant executed.
- refutation acceptance: PASS. The v0.44 runbook is **39,254 bytes** at
  activation and **48,500 bytes** at close, so growth is **9,246 bytes**. H9's
  48,499/9,245 figures omitted one terminal-newline byte.
- classifier acceptance: PASS. The registry is **18 rules / 130 controls**;
  the ledger has **34 subjects**; exemptions/retractions are **9/3**; and the
  pre-v0.45 closed checklist reconciles **348 checked / 339 matched / 339
  resolved / 9 exemptions**, with v0.44 itself at **8/8**.
- executable acceptance: PASS. The complete permission-capable local matrix
  passes **22/22 jobs**, including Python 3.11.4 **404/404** and embedded golden
  **11/11**. Separately rebuilt constrained Python 3.11.4 and 3.12.13
  environments each pass **404/404**; standalone registered self-test passes
  **18/18 rules / 130 controls** and standalone golden passes **11/11**.
- scope acceptance: PASS. Entering untracked population is empty and exact
  entering State is **281,216 / 453,741 bytes**. No dependency, production
  source, protected byte, fixture, observation, publisher wire, tag, branch,
  or remote ref moved.
- stop conditions: none.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · RETENTION — depth disposition and ledger framing

- owner: Codex
- runbook: `TASKS-v0.45-EXECUTION.md`
- commit: 728ee139cf58b89bcf69ade7f6efe89a2a5cc7da
- retention acceptance: PASS. Grant H was not issued, so the measured
  disposition is `not-granted` and the one authority remains depth **2**.
  `cycle-check` derives exactly v0.44-v0.45 and verifies the matching exclusion
  through v0.43; the retained set is **120,924 raw bytes / 4 paths** against the
  **197,953-byte** boundary, leaving **77,029 bytes**.
- C47 acceptance: PASS. The inherited runbook-relative sentence was framing
  prose, not a governed cell, so a dated correction in this cycle's State and
  progress records is the narrow mechanism. The canonical ledger now describes
  itself as the table's only live home without adding or completing a subject.
- identity acceptance: PASS. The complete first-two-column ledger population
  hashes to SHA-256
  `5e5f2cade0bf4ae807a62245afaecd0d9cd20b071d286a2f272d76416a6fec71`
  before and after the correction; all **34/34** subject and trigger cells are
  byte-identical.
- post-commit acceptance: PASS. Exact implementation commit `cycle-check`
  reports depth **2**, `retention_change=not-granted`, **34 subjects**, and the
  derived raw set; the focused deferral audit passes **48/48**. Exact commit
  export passes at **2,810,018 bytes / 158 tracked entries / 2 retained
  cycles**.
- executable acceptance: PASS. The permission-capable full matrix passes
  **22/22 jobs**, including **18/18 rules / 130 controls**, Python 3.11.4
  **404/404**, and embedded golden **11/11**. Independent Python 3.12.13 passes
  **404/404**. `version-check` and `checklist-audit` also pass.
- grant acceptance: PASS. Grant H recovers **0 bytes** and leaves its measured
  **74,777-byte** v0.44 pair unspent. No authority was inferred.
- scope acceptance: PASS. No dependency, production source, protected byte,
  fixture, observation, publisher wire, tag, branch, or remote ref moved.
- stop conditions: none.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · CAPACITY — measured review-export trajectory

- owner: Codex
- runbook: `TASKS-v0.45-EXECUTION.md`
- commit: 7a1ddcbe2d161af969475104102b531eb94b5ea4
- projection acceptance: PASS. C45 selects the exact measured
  **31,420–92,211-byte** non-cycle band. From exact entering base
  **2,854,196** with **145,804** headroom, no lever projects breach at
  **v0.47–v0.50**. From all-three base **2,623,982** with **376,018**
  headroom, Grants E, H, and J project breach at **v0.50–v0.57**. C44 records
  `v0.45 + ceil((3,000,000 - base) / growth)` and its inputs inline; a later
  non-cycle measurement outside the band or nonzero retained-pair transform
  falsifies the affected endpoint.
- denominator acceptance: PASS. A version-sorted reconstruction using each
  cycle's last governed measurement derives v0.34 **2,527,180 →** v0.35
  **2,742,486 = +215,306** as the maximum positive adjacent delta. No later
  increase exceeds it, so attention remains **2,569,388**.
- lever acceptance: PASS. Independent entering-tree raw constructions measure
  Grant E **84,896**, Grant H **74,777**, and Grant J **70,541**, totaling
  **230,214 bytes**. Grant K was not issued; no selected recurring region or
  K-adjusted projection was claimed.
- attribution acceptance: PASS without residue. v0.44's **+17,530** export
  delta equals the **−13,890** retained-pair transform plus **+31,420**
  non-cycle growth. State contributes the largest path at **+26,318**; seven
  other bodies total **+5,141** and generated metadata is **−39**. The v0.43
  reconstruction measures **104,232** total less a **12,021** pair transform,
  correcting inherited non-cycle growth **92,209 → 92,211**.
- allowance acceptance: PASS. Exact activation base **2,796,950** less all
  three constructions is **2,566,736**: **2,651** added bytes remain strictly
  below attention and **2,652** reaches it. With no lever, **203,049** added
  bytes remain strictly below the ceiling and **203,050** reaches it. The
  RETENTION audit tree had already added **15,143**, leaving the all-three
  construction **12,491 above** attention.
- correction acceptance: PASS. §1, C45, §6, the governed Architecture row,
  State, and the canonical ledger now use the measured constructions. The
  v0.43 term changes by **+2 bytes**; v0.44 closing size/delta change by **+1
  byte** each; the approximate activation and allowance figures are replaced
  by exact values; the false under-1,000 remainder and unissued-K trajectory
  are removed.
- governed review-export measurement: tree=`7a1ddcbe2d161af969475104102b531eb94b5ea4`; bytes=`2818396`
- executable acceptance: PASS. Exact implementation export is **2,818,396
  bytes / 158 tracked entries / 2 retained cycles**. The permission-capable
  full matrix passes **22/22**, including Python 3.11.4 **404/404** and embedded
  golden **11/11**; standalone invariant self-test passes **18/18 rules / 130
  controls**, and permission-capable Python 3.12.13 passes **404/404**. Its
  rejected restricted-sandbox diagnostic was **396 passed / 8 permission
  failures**, all blocked `ps` or loopback binds, before the clean rerun.
- scope acceptance: PASS. No lever executed; no dependency, production source,
  protected byte, fixture, observation, publisher wire, tag, branch, or remote
  ref moved.
- stop conditions: none.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · ARCHIVE — unissued archive-grant dispositions

- owner: Codex
- runbook: `TASKS-v0.45-EXECUTION.md`
- commit: e6bdffdba66f0020bf9c321e363e70671f6a1b54
- grant acceptance: PASS. Grants E, J, and K were not issued and each is
  recorded `not-granted`. E leaves its measured **84,896-byte** State region
  unspent, J leaves its measured **70,541-byte** Changelog region unspent, and
  K leaves the latest observed **26,318 bytes per cycle** of State growth
  unoffset. The one-time constructions total **155,437 bytes**.
- archive acceptance: PASS. C46 was not invoked, no K depth or selected region
  was inferred, and **0 bytes** were authorized or moved. No
  `docs/state-archive/` byte, source region, structural manifest pin, Repomix
  exclusion, or section reference changed.
- identity acceptance: PASS. `version-check` continues to derive **0.17.11**
  from all five authorities; `verify-artifacts` reports schema **2**, **3/3
  artifacts**, and **339/339 pins**.
- post-commit acceptance: PASS. Exact implementation commit `cycle-check`
  passes with the State boundary disposition and retention depth **2** intact;
  exact project-root export passes at **2,823,546 bytes / 158 tracked entries /
  2 retained cycles**.
- executable acceptance: PASS. The complete pre-checkbox local matrix passes
  **22/22 jobs**, including **18/18 rules / 130 controls**, Python 3.11.4
  **404/404**, and embedded golden **11/11**. Independent Python 3.12.13 passes
  **404/404**. The earlier prematurely checked-box run stopped only at the
  required absent progress entry and is excluded from acceptance evidence.
- scope acceptance: PASS. No dependency, production source, protected byte,
  fixture, observation, publisher wire, release tag, branch, or remote ref
  moved.
- stop conditions: none.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · PUBLISH — Grant G not granted

- owner: Codex
- runbook: `TASKS-v0.45-EXECUTION.md`
- commit: cb944169b592c3c9d01559a83d3a09f6fb1e18fa
- grant acceptance: PASS. No operator message through Step 5 contains Grant
  G's exact block, so publication is `not-granted`; no earlier, partial, or
  inferred authority was reused.
- remote-readback acceptance: PASS. Fresh complete `git ls-remote --refs
  origin` keeps `main=993813c755e9f759a4ee165954c7a1df984f6b10`,
  **67 first-parent commits** behind exact v0.44 audit child
  `06e2c7f118347d08984be66b409176d3799a6a1a`. Remote v0.17.7 object
  `2287b41558e69bb86490df71b6907a2f0eb73310` and v0.17.8 object
  `4a477722df218059097ff648a07379ec5683dd08` remain present; v0.17.6,
  v0.17.9, v0.17.10, and v0.17.11 remain absent.
- local-identity acceptance: PASS. The **three** grant-eligible local tags
  v0.17.9, v0.17.10, and v0.17.11 retain annotated objects
  `a7852c55deba9b509c0235dfba38e2a0426c2501`,
  `ae49b49fb1160c15a3c83729d2cf6f2236511ff4`, and
  `dd7c29e4bee413291740fb3bb24e044a0886e7f5`, peeling respectively to
  `0382622bbfaeaf7092830460d6432a2eb777b031`,
  `e2c454592e2f76155894f5133a01a191eb92667c`, and
  `26d137d45e2183cd90b126a0a58b96623f4bef2f`. Permanently withheld v0.17.6
  remains a separate fourth remote-absent local tag and outside the
  publishable set. No ref moved.
- export acceptance: PASS. Exact implementation commit exports **2,827,590
  bytes / 158 tracked entries / 2 retained cycles**, **258,202 bytes above**
  attention and with **172,410 bytes / 5.75% / 0.80 high-water cycles** of
  ceiling runway. Its retained cycle documents are **129,294 raw bytes / 4
  paths**, leaving **68,659 bytes** to their boundary.
- executable acceptance: PASS. The complete permission-capable local matrix
  passes **22/22 jobs**, including **18/18 rules / 130 controls**, Python 3.11.4
  **404/404**, and embedded golden **11/11**. A separately captured Python
  3.12.13 run passes **404/404**, and standalone golden passes **11/11**.
- scope acceptance: PASS. No release authority, dependency, production source,
  public response surface, protected byte, observation, fixture, publisher
  wire, local tag, branch, or remote ref moved.
- stop conditions: none; the cycle continues to a local close.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · RE-MEASURE — release-grade hosted evidence

- owner: Codex
- runbook: `TASKS-v0.45-EXECUTION.md`
- commit: a98f6e1bc4643d699a661cef52181c93c58cca36
- candidate acceptance: PASS. Exact clean evidence candidate
  `b92e4d09ccc6fb417e82fdddc78536a6f2178491` was pinned before dispatch and
  published non-force only at the standing-authorized source ref
  `refs/heads/codex/v0.45-evidence-b92e4d0`.
- attestation-preflight acceptance: PASS. Required and observed GitHub CLI are
  **2.96.0**; immutable historical run `30726156221` verifies **7/7** with
  every strict flag, and the wrong-signer negative control rejects it.
- dispatch correction: the first run `31427057934` attempt **1** passed nine
  jobs but inherited `publish_evidence=false`, producing **9 receipts / 0
  bundles**. It was not presented to the release verifier and is excluded from
  acceptance. Corrected run `31427624849` attempt **1** explicitly used
  `publish_evidence=true` on the exact candidate ref.
- hosted acceptance: PASS. The corrected run passes **9/9** blocking
  identities. Release-grade verification binds repository, workflow, candidate
  digest, and source ref, accepts **9/9 receipts** and **9/9 Sigstore
  attestations**, rejects **0**, and derives one complete run matrix. The
  report-only dependency-drift job is not counted as blocking.
- population acceptance: PASS. Candidate-local Python 3.11.4 and 3.12.13 each
  pass **404/404** with no skips. Hosted 3.11 and 3.12 each collect **404**, pass
  **403**, and skip only
  `tests/test_deferred_audit.py::test_on_site_production_measurements_match_committed_receipt`,
  marked `on_site`/`skipif` with reason `on-site production audit requires
  protected corpora and built cored`. The repository comparator derives
  `equivalent=true` and `equivalent_passed=404` for both versions.
- deferred-audit acceptance: PASS. The release-grade seven-trigger run
  completes at **5 deferred / 2 promoted / 0 deferred subsystems implemented**;
  CI-runner evidence promotes on the authenticated matrix.
- remote-readback acceptance: PASS. Complete origin enumeration moved from
  **65** to **66** refs; the sole new ref is the exact authorized evidence
  branch. Remote `main`, every published tag, and absent v0.17.9-v0.17.11 stay
  exact. No publication ref moved and Grant G remains unissued.
- export acceptance: PASS. Exact implementation commit exports **2,834,114
  bytes / 158 tracked entries / 2 retained cycles**, leaving **165,886 bytes /
  5.53% / 0.77 high-water cycles** of ceiling runway while remaining **264,726
  bytes above** attention.
- executable acceptance: PASS. The assembled pre-checkbox local matrix passes
  **22/22**, including Python 3.11.4 **404/404** and embedded golden **11/11**;
  independent Python 3.12.13 passes **404/404**. Standalone golden passes
  **11/11**, standalone invariant self-test passes **18/18 rules / 130
  controls**, and version, checklist, lifecycle, and project-root export gates
  pass.
- scope acceptance: PASS. No dependency, production source, public response
  domain, protected byte, fixture, observation, publisher wire, release tag,
  or publication ref moved. The one new evidence branch is within standing
  authority and names only the pinned candidate.
- stop conditions: none. No artifact was rejected; the unsigned first dispatch
  was excluded before verification rather than misclassified as evidence.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · R-CLOSE — v0.17.12 unpublished-local tagged close

- owner: Codex
- runbook: `TASKS-v0.45-EXECUTION.md`
- commit: f1d2e674114b360ce1e1820619c939d7da603b1c
- result: PASS at the assembled release-parent boundary. DR57 selects patch
  **v0.17.12** because the cycle changes governing records, release
  authorities, canonical-ledger framing, capacity measurements, and evidence
  authentication but no production runtime behavior, dependency, publisher
  configuration, protected byte, entitlement/licensing outcome, route,
  response field/type, or serialized `/v1/*` value-domain value.
- domain acceptance: PASS. Dependency-free and installed R15 checks report
  **0 differences across 6 routes / 31 status-media variants / 112 field
  occurrences**. Neither minor-version clause fires.
- version acceptance: PASS. `version-check` derives **0.17.12** from all five
  executable authorities, with **3** offline pins, **22** offline-floor
  restatements, **2** net-floor restatements, and **3** release restatements
  across **600** tracked files.
- evidence acceptance: PASS. Exact pre-version candidate
  `b92e4d09ccc6fb417e82fdddc78536a6f2178491` and hosted run **31427624849**,
  attempt 1, pass **9/9** blocking identities and persist **9 receipts / 9
  Sigstore bundles**, accepted **9 / rejected 0** by the release-grade verifier
  under GitHub CLI **2.96.0**. Exact release parent
  `f1d2e674114b360ce1e1820619c939d7da603b1c` passes the full local gate
  **22/22**; Python 3.11.4 and 3.12.13 each pass **404/404**. Both hosted
  comparisons derive equivalent **404**-test populations from hosted **403
  passed + 1** named, reasoned, `on_site` skip. Run 31427057934 is excluded
  because it produced no bundles.
- governed review-export measurement: tree=`f1d2e674114b360ce1e1820619c939d7da603b1c`; bytes=`2840248`
- governed-export acceptance: PASS. The permission-capable project-root entry
  point produces **158 derived / 158 exported / 2,840,248 bytes / 2 retained
  cycles**, retaining v0.44-v0.45. Projected breach leads: from the exact
  release-parent base the **31,420–92,211-byte** band reaches the ceiling in
  **v0.47–v0.51**, or **v0.50–v0.58** from the all-three base. Current ceiling
  runway is **159,752 bytes / 5.33% / 0.74 high-water cycles** and attention
  distance is **+270,860 bytes**.
- recovery attribution: PASS. Grants E, H, and J were not issued. Their exact
  raw levers are **84,896**, cycle-relative **74,777**, and **70,541 bytes**,
  totaling **230,214**. Together they produce **2,610,034 bytes**, still
  **40,646 bytes above** attention while leaving **389,966 bytes / 13.00% /
  1.81 cycles** below the ceiling. None executed.
- artifact-boundary acceptance: PASS. Assembled State is **309,728 / 453,741
  bytes**. The manifest remains **200,440 / 1,048,576 bytes**; the latest timed
  pair matches **3/3 artifacts / 339 pins** in **0.09 s / 0.09 s real**.
- cycle-document acceptance: PASS. The retained set is **146,771 raw bytes / 4
  paths** against **197,953 bytes**, leaving **51,182 bytes**. The closing
  v0.45 pair is **71,994 raw bytes**, a **2,783-byte decrease** from v0.44's
  **74,777-byte raw** pair. The runbook grows **7,134 bytes** from its
  **39,846-byte** activation blob.
- pre-tag control acceptance: PASS at the assembled worktree. Direct local
  v0.17.12 resolution returned absent; `cycle-check` reported
  `local-tag-reconciliation=pre-tag`,
  `tag-independent-assertions=verified`, and exact release parent
  `f1d2e674114b360ce1e1820619c939d7da603b1c` before any tag existed.
- post-tag control at the assembled worktree: not applicable. Local v0.17.12
  resolution is absent at this pre-tag boundary, so no post-tag PASS or tag
  object is claimed in the closing tree.
- deferral acceptance: PASS. All **34/34** canonical ledger rows carry their
  latest dated v0.45 close observations. Attention and retained-set
  dispositions are recorded against executable measurements; no live subject
  or trigger moved.
- invariant acceptance: PASS. The exact release-parent gate passes **22/22**,
  registered suite passes **18/18 rules / 130 controls**, both Rust floor pairs
  behave as specified, and all protected bytes match.
- divergence acceptance: PASS. Published v0.17.8 reset the epoch at exact
  remote main. The release parent is its **82-first-parent-commit descendant**
  and carries no measured runtime-behavior or public-surface difference, so no
  count starts and neither trigger fires.
- publication acceptance: PASS at the pre-tag boundary. Executed readback keeps
  `main=993813c755e9f759a4ee165954c7a1df984f6b10`, the v0.45 evidence ref exact,
  published tags exact, and v0.17.6 plus v0.17.9-v0.17.12 absent. No
  publication, main movement, tag movement, deletion, or force operation
  occurred.
- checklist acceptance: PASS at the assembled worktree: **356 checked / 3
  retracted / 347 matched / 347 commits resolved / 9 exemptions**; v0.45 is
  nonempty at **8 checked / 8 matched / 8 resolved**.
- scope acceptance: PASS. Only declared release authorities and active
  State/runbook/progress/Architecture/canonical-ledger records move at R-CLOSE.
  No dependency graph, protected byte, fixture, observation, closed-cycle
  document, publisher request, workflow, or unauthorized remote ref moves.
- stop conditions: none. The unsigned first dispatch is disclosed and excluded;
  all accepted local, hosted, artifact, capacity, lifecycle, and scope gates
  pass.
- golden-E2E delta: **0**. Embedded and standalone exact release-parent golden
  each pass **11/11**.

- cycle-ending review-export audit: closing_tree=`1d7ca3ab7cf36d32a8cf46024de11eccaf62235b`; bytes=`2855343`; audit_delta=`+15095`
