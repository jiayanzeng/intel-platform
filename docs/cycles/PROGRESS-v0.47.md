# PROGRESS-v0.47.md — append-only execution record

This file records v0.47 task and gate events after their implementation
commits exist. Each entry names the measured result, every applicable
acceptance criterion, the golden delta, and the real implementation commit.
Entries are append-only; corrections are new dated entries.

### 2026-08-11 · ACTIVATE — v0.47 cycle activation

- owner: Codex
- runbook: `TASKS-v0.47-EXECUTION.md`
- commit: 909f89db7eefdbda8791c79898d22a44ad3df254
- declaration acceptance: PASS. The first post-activation `cycle-check`
  resolves v0.47 from `AGENTS.md` alone, reports `state=open`, validates the
  declared scope, and derives the exact v0.46-v0.47 retained set. Direct
  origin readback agrees with the recorded local/remote topology.
- governed-row acceptance: PASS. All **34/34** canonical-ledger observation
  cells and all **5/5** trigger-bearing Architecture rows carry executed
  2026-08-11 v0.47 observations. No observation template remains.
- DR65 correction acceptance: PASS. Execution refutes H10's **115,590-byte**
  release-parent State headroom: exact release parent
  `505b285d031cd07be6acd06c673d60a3de473813` has State **333,988 /
  453,741 bytes**, leaving **119,753**. The rejected figure paired closing-tree
  State **338,151** with the release-parent export. Under the stop-fire event
  convention the inherited same-stage pair names export **v0.49** and State
  **v0.50**; Step 3 replaces the projection.
- retention acceptance: PASS. Unissued Grant H leaves depth two. Exact
  activation commit `bd43a2371fb7df3ddc1f2b8df4bca0f2f1a68d43`
  exports **158/158 tracked paths / 2 retained cycles**. The v0.46-v0.47 four
  raw cycle files total **127,383 bytes** against the **197,953-byte**
  boundary, leaving **70,570 bytes**.
- governed review-export measurement: tree=`909f89db7eefdbda8791c79898d22a44ad3df254`; bytes=`2869094`
- boundary acceptance: PASS. The exact activation commit exports **2,868,687
  bytes**, leaving **131,313 bytes / 4.38% / 0.61 high-water cycles** of
  runway and standing **299,299 bytes above** attention; activation reduced
  the entering export by **24,827 bytes**. The final ACTIVATE implementation
  commit exports **2,869,094 bytes**, still below the hard ceiling.
- artifact acceptance: PASS. At the same exact activation commit State is
  **341,687 / 453,741 bytes**. The protected manifest remains **200,440 /
  1,048,576 bytes**, with **3/3 artifacts / 339 pins** matching in two timed
  **0.11 s / 0.10 s real** checks. Neither artifact boundary fires.
- executable acceptance: PASS. The complete registered self-test passes
  **18/18 rules / 130 controls**. Permission-capable constrained Python 3.11
  and 3.12 populations each pass **404/404** with the accepted single
  Starlette warning non-fatal. The Rust workspace, net, declared MSRV,
  clippy, formatting, version, lifecycle, artifact, and fingerprint gates
  pass. Standalone golden passes **11/11**.
- grant acceptance: PASS. Grants E, G, H, J, and K were not issued. No dormant
  archive, retention-depth, publication, or compaction path executed.
- scope acceptance: PASS. No dependency, runtime source, public response
  surface, protected byte, fixture, observation, publisher wire, tag, branch,
  or remote ref moved. Exact post-commit worktree status was empty.
- stop conditions: none. Sandbox-confined socket/process attempts were rejected
  as evidence and rerun permission-capable. Pre-progress `ci-local` passed all
  **21/21 substantive jobs** and failed only the intentional append-only
  progress check because this entry did not yet exist.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · E0 — entering-state reconstruction

- owner: Codex
- runbook: `TASKS-v0.47-EXECUTION.md`
- commit: d27caf60aa34eddcd4941df4f79ef38479e12bb2
- hypothesis acceptance: PASS with one recorded partial refutation. H1-H9,
  H11, and H12 are confirmed by executed constructions. H10's claimed
  **115,590-byte** release-parent State headroom is refuted; the exact
  same-stage value is **119,753**. Its stop-fire labels v0.50 without a lever
  and v0.53 with Grant E remain independently confirmed under C55.
- topology acceptance: PASS. Object reads prove annotated v0.17.13 object
  `60be8627…` -> closing commit `ad92ba30…` -> release parent `505b285d…`,
  with entering audit child `40bfae62…` immediate. Fresh origin readback
  confirms `main=993813c…`, the complete present/absent tag set, and the exact
  **102-commit** first-parent distance. Detached v0.17.13 `cycle-check` passes
  and its temporary worktree was removed.
- export acceptance: PASS. Exact entering export is **2,893,514 bytes / 158
  tracked entries / 2 retained cycles**, leaving **106,486 bytes / 3.55% /
  0.49 high-water cycles** below the ceiling and standing **324,126 bytes
  above** attention. Exact E0 implementation commit exports **2,876,884
  bytes**, below the hard ceiling.
- byte-attribution acceptance: PASS without residue. Closing-to-audit-child
  export growth is exactly **+669 = State +537 + v0.46 progress +132**.
  v0.46's exact net export change is **+37,502 = +7,077 retained transform +
  30,425 non-cycle growth**; State supplies **28,423 / 93.4%**, leaving
  **2,002 bytes**.
- retained-set acceptance: PASS. The entering v0.45-v0.46 pair is **153,980
  raw bytes / 4 paths** against **197,953**, leaving **43,973**; its components
  are **72,126** and **81,854**.
- lever-construction acceptance: PASS. Entering raw constructions measure
  Grants E/H/J at **84,896 / 81,854 / 70,541 bytes**, totaling **237,291**.
  None was inferred from the authored table and no lever executed.
- control acceptance: PASS. Executed controls derive **18 rules / 130
  controls / 9 exemptions / 3 retractions / 34 ledger rows** and the entering
  checklist at **364 checked / 355 matched / 355 resolved / 9 exemptions / 3
  retractions**. `version-check`, deferred-evidence re-derivation,
  `cycle-check`, and protected schema validation all pass.
- population acceptance: PASS. Clean constrained Python **3.11.4** and
  **3.12.13** rebuilds each resolve **21 packages** and independently pass
  **404/404**, with no skips or failures and one identical accepted warning.
  The full local matrix passes all substantive lanes; its only pre-progress
  failure was this then-absent append-only entry.
- scope acceptance: PASS. No unexpected untracked file, protected byte,
  production source, dependency, fixture, observation, publisher request,
  local tag, branch, or remote ref moved.
- stop conditions: none. H10 is a C60 finding and forward correction, not a
  gate bypass; no lever or growth construction differs by more than 1%.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · RETENTION — depth disposition

- owner: Codex
- runbook: `TASKS-v0.47-EXECUTION.md`
- commit: c168c5178a786779533674464a9b8127d665e61b
- retention acceptance: PASS. Grant H's exact authorization was not issued,
  so Step 2 records `not-granted`, not `not-applicable`, and leaves the single
  accepted `CYCLE_RETENTION_DEPTH` authority at **2**. No byte was removed;
  the entering **81,854-byte** Grant H construction remains unspent.
- derivation acceptance: PASS. `expected_retained_cycle_paths` derives exactly
  v0.46-v0.47, and `cycle-check` independently verifies the matching Repomix
  exclusion through v0.45. No omitted, optional, skipped-cycle, restated, or
  cross-family retained set appears.
- boundary acceptance: PASS. The unchanged boundary remains **197,953 bytes**.
  The exact committed four-path retained set is **133,749 raw bytes**, leaving
  **64,204 bytes**. Exact implementation export is **2,881,402 bytes / 158
  tracked entries / 2 retained cycles**, below the hard ceiling.
- ledger acceptance: PASS. Both retention-bearing observations are refreshed
  from Step 2 without moving any of the **34/34** subject or trigger cells.
  The canonical deferred-evidence re-derivation passes **7 rows / 5 source
  dispositions / 7 triggers**; focused retention/deferral tests pass **8/8**.
- lifecycle acceptance: PASS. `cycle-check` reports
  `retention_change=not-granted`, depth **2**, exact boundary arithmetic, and a
  clean declared-scope diff.
- scope acceptance: PASS. No dependency, production source, public surface,
  protected byte, fixture, observation, publisher request, archive, tag,
  branch, or remote ref moved.
- stop conditions: none. The retained set remains **64,204 bytes** below its
  boundary and the export remains **118,598 bytes** below its hard ceiling.
- golden-E2E delta: **0** at **11/11**.
