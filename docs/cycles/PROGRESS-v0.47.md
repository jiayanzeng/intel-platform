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

### 2026-08-11 · CAPACITY — one-stage stop-fire projection

- owner: Codex
- runbook: `TASKS-v0.47-EXECUTION.md`
- commit: f5b444149dc60bb75bd0134d4e572314fece6af4
- denominator acceptance: PASS. Executed governed-series derivation selects
  v0.34 **2,527,180 ->** v0.35 **2,742,486 = +215,306 bytes** as the
  maximum positive adjacent increase; no later pair exceeds it. Attention
  remains **2,569,388**.
- exact-tree acceptance: PASS. Fresh exact audit-child exports are v0.43
  **2,836,666**, v0.44 **2,854,196**, v0.45 **2,856,012**, and v0.46
  **2,893,514**. Their net changes and pair transforms derive non-cycle terms
  **31,420 / 31,332 / 30,425**. Exact State sizes **254,898 / 281,216 /
  310,265 / 338,688** derive **26,318 / 29,049 / 28,423**.
- growth-rule acceptance: PASS. C57 applies the same rolling
  three-observation min-max rule to both boundaries: export **30,425-31,420**
  and State **26,318-29,049**. Window retirement is an update rule, not a
  falsifier; a future realized term outside the current band forces
  recomputation.
- lever acceptance: PASS. At entering tree `40bfae62…`, raw constructions
  measure E **84,896**, H **81,854**, and J **70,541**, totaling **237,291
  bytes**. Grant K is unissued and has no invented recurring quantity. No
  lever executes.
- attribution acceptance: PASS without residue. v0.46's **30,425-byte**
  non-cycle term is State **+28,423**, Architecture **+372**, Changelog
  **+1,318**, README **+12**, and Deferred **+300**; all other changed exported
  paths and generated export metadata contribute **0**. The declining
  non-State series **5,102 -> 2,283 -> 2,002** does not establish a floor.
- C55/C56 acceptance: PASS. The governed report leads with stop-fire cycles
  and labels entering-tree-over one cycle later. The depth-two reservoir is a
  once-only **43,973-byte** bound subtracted from no-lever headroom, not a
  rate. Reusing it after hypothetical Grant H would mix retention policies and
  is explicitly excluded pending a post-H measurement.
- trajectory acceptance: PASS. No-lever export stops in **v0.50**, or
  **v0.48-v0.49** with the bounded reservoir spent; no-lever State stops in
  **v0.50-v0.51**. Under the unissued E+H+J counterfactual, State binds in
  **v0.53-v0.54** and export follows in **v0.57-v0.58**. Every base,
  headroom, and lever level is measured at the exact entering tree.
- allowance acceptance: PASS. Exact activation allows at most **131,312
  additional bytes** while ending strictly below the ceiling. After E+H+J,
  the entering export is still **86,835 bytes above** attention and requires
  **86,836** more removed to end strictly below it; the full lever set is
  insufficient.
- correction acceptance: PASS. The common three-term construction replaces
  §6's export upper **31,332** with **31,420**, its State lower **28,423**
  with **26,318**, and widens the affected stop ranges. Strict-below corrects
  the attention removal by one byte. H10's **115,590-byte** mixed-stage value
  remains superseded by **119,753**. All other lever and delta terms reproduce.
- gate acceptance: PASS. Exact implementation export is **2,888,885 bytes /
  158 tracked entries / 2 retained cycles**, leaving **111,115 bytes** below
  the hard ceiling. State is **352,855 / 453,741 bytes** and the retained set
  is **135,613 / 197,953 bytes**. No boundary fires.
- scope acceptance: PASS. No lever, dependency, production source, protected
  byte, fixture, observation, publisher request, archive, tag, branch, or
  remote ref moved.
- stop conditions: none. The C57 band differences are a recorded construction
  choice over already-executed terms, not a newly measured term disagreeing
  with §6; no lever or measured term differs from its raw construction.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · ARCHIVE — dormant grant dispositions

- owner: Codex
- runbook: `TASKS-v0.47-EXECUTION.md`
- commit: 04155bc91f690d453dba8604a6217a8c991814c6
- grant acceptance: PASS. Grants E, J, and K were not issued, so all three
  executed branches record `not-granted`. Grant E leaves **84,896 bytes**
  unspent; Grant J leaves **70,541 bytes** unspent; their one-time total is
  **155,437 bytes**. Grant K moves **0 bytes** and creates no standing rule,
  depth, recurring basis, first exercise, or next selection; C58 does not run.
- immutability acceptance: PASS. `git diff --exit-code` confirms no path under
  `docs/state-archive/` and no `config/protected-artifacts.json` byte changed.
  No archived record, protected byte, observation, or fixture moved.
- manifest acceptance: PASS. Consecutive complete **0.12 s / 0.11 s real**
  verifications match schema **2**, **3/3 artifacts**, and **339/339 pins**.
  The manifest remains **200,440 / 1,048,576 bytes** and the structural export
  exclusion remains manifest-derived.
- version acceptance: PASS. `version-check` derives **0.17.13** from all five
  authorities before and after the dormant branch, with **3 offline pins / 22
  restatements**, **2 net pins / 2 restatements**, **3 release restatements**,
  and no new classification decision.
- boundary acceptance: PASS. Exact implementation export is **2,894,072 bytes
  / 158 tracked entries / 2 retained cycles**, leaving **105,928 bytes** below
  the hard ceiling. State is **354,110 / 453,741 bytes** and the manifest stays
  below its boundary.
- scope acceptance: PASS. No archive, pin, dependency, production source,
  public surface, fixture, observation, publisher request, entitlement or
  licensing outcome, tag, branch, or remote ref moved.
- stop conditions: none. No grant was partially inferred and no protected or
  structural byte changed.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · PUBLISH — no-grant origin disposition

- owner: Codex
- runbook: `TASKS-v0.47-EXECUTION.md`
- commit: 8fa364e1ccd9cae694e764c038cf0a00e05598a5
- grant acceptance: PASS. Grant G's exact block was not issued, so Step 5
  records `not-granted`; no push, force operation, deletion, or ref mutation
  was attempted.
- remote acceptance: PASS. Fresh complete `ls-remote --refs` readback keeps
  `main=993813c755e9f759a4ee165954c7a1df984f6b10`, v0.17.7 and v0.17.8
  present, and v0.17.6 plus v0.17.9-v0.17.13 absent. Post-commit
  `cycle-check` independently measures the same remote witness.
- identity acceptance: PASS. Fresh local reads bind annotated objects/targets:
  v0.17.9 `a7852c55…` -> `0382622b…`; v0.17.10 `ae49b49f…` ->
  `e2c45459…`; v0.17.11 `dd7c29e4…` -> `26d137d4…`; v0.17.12
  `eb372265…` -> `1d7ca3ab…`; v0.17.13 `60be8627…` -> `ad92ba30…`.
  Withheld v0.17.6 remains `66ee2cbb…` -> `7c9305f0…`.
- backlog acceptance: PASS. At the executed pre-implementation readback, five
  release tags and **113 first-parent commits** stood behind the gate. Exact
  implementation commit is **114 first-parent commits** beyond remote main;
  the five-tag count is unchanged.
- public-surface acceptance: PASS. Dependency-free, installed, and installed
  runtime R15 entry points pass at **6 routes / 31 status-media variants / 112
  field occurrences**. No runtime behavior or public response domain moved;
  the publication-epoch divergence count remains **0**.
- boundary acceptance: PASS. Exact implementation export is **2,897,732 bytes
  / 158 tracked entries / 2 retained cycles**, leaving **102,268 bytes** below
  the hard ceiling. State is **355,655 / 453,741 bytes**.
- scope acceptance: PASS. No local or remote ref, tag object, target, branch,
  protected byte, dependency, production source, fixture, observation,
  entitlement or licensing outcome, or publisher wire moved.
- stop conditions: none. Every grant-named remote ref remains absent or exact
  as required; the cycle proceeds to an unpublished local close under DR70.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · RE-MEASURE — authenticated hosted evidence

- owner: Codex
- runbook: `TASKS-v0.47-EXECUTION.md`
- commit: 9c81de53d856c6a100ed62473f5ca4e4749fb5c5
- candidate acceptance: PASS. Before dispatch, exact clean PUBLISH audit child
  `eee9dd42263938dfb914002a00672cb12f00842d` was pinned and pushed
  non-force only to standing-authorized evidence ref
  `refs/heads/codex/v0.47-evidence-eee9dd4`. Complete origin enumeration moved
  from **67 to 68 refs**, with that evidence ref the sole addition; remote
  `main` and every release-tag presence/absence outcome stayed exact.
- preflight acceptance: PASS. Required and observed GitHub CLI are both
  **2.96.0**. Immutable run `30726156221` verifies **7/7** with all strict
  flags, and the wrong-signer negative control rejects the bundle set.
- hosted acceptance: PASS. Workflow-dispatch run **31466716729**, attempt
  **1**, is bound to the exact candidate/ref and passes **9/9 blocking
  identities**. Every blocking identity emitted one receipt and one Sigstore
  bundle; dependency drift remained report-only and was skipped.
- artifact acceptance: PASS. Strict release-grade verification accepts **9/9
  receipts** and **9/9 attestations**, rejects **0**, observes one complete
  run matrix, and binds exact repository, workflow, source digest, and source
  ref. A mistyped zero-receipt invocation was rejected as vacuous and excluded
  before acceptance.
- deferred-audit acceptance: PASS. The exact-candidate seven-trigger audit
  derives **5 deferred / 2 promoted / 0 deferred subsystems implemented**.
  Exact-cosine p95 at the largest evidenced **2,600-document** corpus is
  **8.597917 ms**, below the protected **16.264 ms** anchor.
- population acceptance: PASS. Permission-capable local Python 3.11 and 3.12
  each pass **404/404** with no skips. For each version, the repository
  comparator derives hosted **403 passed + 1** named, reasoned, `on_site` skip
  as equivalent to local **404**, with collected and equivalent-passed
  populations both **404**. The sandbox-confined 3.12 attempt was `not
  measured`; its permission-capable rerun is the accepted result.
- local acceptance: PASS. Exact-candidate `ci-local` passes **22/22 jobs**;
  invariant self-test passes **18/18 rules / 130 controls**; dependency-free
  and installed R15 checks pass at **6 routes / 31 status-media variants / 112
  field occurrences**; the known Starlette warning remains non-fatal.
- boundary acceptance: PASS. Exact implementation commit exports **2,904,129
  bytes / 158 tracked entries / 2 retained cycles**, leaving **95,871 bytes**
  below the hard ceiling. State is **359,455 / 453,741 bytes**, leaving
  **94,286**; the retained set is **143,478 / 197,953 raw bytes**, leaving
  **54,475**. No boundary fires.
- lifecycle acceptance: PASS. Exact implementation `cycle-check` passes with
  a measured remote witness and the new evidence-ref expectation. The cycle
  remains open for R-CLOSE and Grant G remains `not-granted`.
- scope acceptance: PASS. The standing-authorized evidence ref is the sole
  remote movement. No publication ref, local tag, dependency, production
  source, public response domain, protected byte, fixture, observation,
  publisher wire, entitlement, or licensing outcome moved.
- stop conditions: none. No receipt or attestation was rejected; empty-witness
  and permission-denied invocations were explicitly excluded as evidence.
- golden-E2E delta: **0** at **11/11**.
