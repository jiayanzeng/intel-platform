# PROGRESS-v0.50.md — append-only execution record

This file records v0.50 task and gate events after their implementation
commits exist. Each entry names the measured result, every applicable
acceptance criterion, the golden delta, and the real implementation commit.
Entries are append-only; corrections are new dated entries.

### 2026-08-12 · ACTIVATE — v0.50 cycle activation

- owner: Codex
- runbook: `TASKS-v0.50-EXECUTION.md`
- commit: 20a4725c54588cee012c6bd21c0a2d81f9ad3a68
- declaration acceptance: PASS. Activation commit
  `87f38b72a99eb2186dd1d3b9de754237996d9d94` moved the declaration to v0.50,
  tracked the supplied runbook and progress skeleton, and advanced the derived
  depth-two exclusion through v0.48. The first post-activation `cycle-check`
  resolves v0.50 from `AGENTS.md`, reports `state=open`, validates declared
  scope, and derives the exact v0.49-v0.50 retained set.
- governed-row acceptance: PASS. Before declaration movement, all **34/34**
  canonical-ledger observation cells were freshly measured for v0.50 without
  changing a subject or trigger. All **5/5** trigger-bearing Architecture rows
  carry dated v0.50 measurements.
- hard-stop acceptance: PASS after one binding stop. Exact entering audit child
  `a03db20a5f9b6d39d30e8bbf78d5cdbdd46c082b` exports **2,986,972 bytes**.
  Adding the untracked supplied runbook measured **3,027,620 bytes**, so the
  ceiling fired and no implementation work proceeded. The permitted activation
  transform then produced **2,950,002 bytes / 49,998 headroom / 0.23 high-water
  cycles** through exact terms **−78,383 + 40,891 + 522 = −36,970 bytes**.
- governed review-export measurement: tree=`20a4725c54588cee012c6bd21c0a2d81f9ad3a68`; bytes=`2953508`
- boundary acceptance: PASS. The final ACTIVATE implementation tree exports
  **2,953,508 bytes**, leaving **46,492 bytes / 0.22 high-water cycles**. The
  accepted **3,000,000-byte** ceiling and two-cycle depth are unchanged.
- retention acceptance: PASS. Unissued Grant H leaves depth two. The activation
  retained set is exact v0.49-v0.50 at **114,765 raw bytes / 4 paths** against
  the **197,953-byte** boundary, leaving **83,188 bytes**.
- artifact acceptance: PASS. Entering and initial-activation State are each
  **424,248 / 453,741 bytes**. The implementation State is **428,476 / 453,741
  bytes**, leaving **25,265**. The protected manifest remains **200,440 /
  1,048,576 bytes**, with **3 artifacts / 339 pins** and two consecutive
  complete checks below one second. Neither artifact boundary fired.
- directional-series acceptance: PASS with both standing windows refuted and
  retired. Same-kind v0.49 audit-child growth is export **35,463 > 30,495** and
  State **28,980 > 28,861**. The precise export term is retained-cycle transform
  **−3,045** plus non-cycle growth **35,463**; the non-cycle term is State
  **28,980 / 81.72%**, registry/scanner **7,327**, and other-record residue
  **−844**. The Architecture and ledger cells record the failure without
  rolling either window forward.
- projection acceptance: PASS with no safe discretionary budget. Authored
  runbook **40,559** plus the prior **3,809** runbook-growth term projects
  **44,368 bytes** at close. A loose **62,188-byte** pair budget allocates
  **41,604 runbook / 20,584 progress** and misses the projected pair by
  **2,764**; a tight **55,948-byte** budget allocates **37,429 / 18,519** and
  misses by **6,939**. Full unissued E **84,896**, H **73,874**, and J **70,541**
  total **229,311** and would put the activation export **33,190 bytes** above
  its ceiling.
- control acceptance: PASS after an executed stale-anchor finding. Advancing
  retention exposed R18's reconstructible fail-before anchor at the v0.49
  pattern. Its find, replacement, and expected evidence were advanced to the
  v0.50 derived pattern; focused planting and the full self-test pass at
  **19/19 rules / 131 controls** without reducing reach.
- executable acceptance: PASS. Permission-capable `./run ci-local` passes all
  **21/21 substantive jobs** and awaited only this post-implementation progress
  entry. Clean constrained Python 3.11.4 and independently rebuilt Python
  3.12.13 each pass **405/405** with the same single accepted Starlette warning.
  Standalone golden passes **11/11** with zero delta. Cycle, version, artifact,
  fingerprint, Rust workspace/net/MSRV, clippy, formatting, and shell gates pass.
- grant acceptance: PASS. Grants E, G, H, J, and K are `not-granted`; no
  dormant archive, retention-depth, publication, compaction, or replacement
  hosted-evidence path executed.
- scope acceptance: PASS. No dependency, production source, public response
  value domain, protected byte, observation, fixture, publisher wire, release
  tag, branch, or remote ref moved. The untracked set is empty.
- stop conditions: the entering untracked export ceiling fired and was cleared
  only by the authorized activation transform. No other ACTIVATE stop fired.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-12 · E0 — entering-state reconstruction

- owner: Codex
- runbook: `TASKS-v0.50-EXECUTION.md`
- commit: 212d3075471a41917850437af4f8db4afcd4341e
- hypothesis acceptance: PASS. H1-H10 are confirmed by named-tree execution;
  none is refuted or unmeasurable. C78 therefore adds no downstream correction.
- topology acceptance: PASS. Object reads establish annotated object
  `cb69afe…` -> closing `fe99d7d…` -> release parent `7380b25…`, with entering
  audit child `a03db20…` immediate. Fresh origin readback confirms exact
  `main=993813c…`, the hypothesized present/absent tags, and **158** first-parent
  commits. Detached `v0.17.16` `cycle-check` passes before worktree removal.
- governed review-export measurement: tree=`212d3075471a41917850437af4f8db4afcd4341e`; bytes=`2962623`
- opening acceptance: PASS. Entering export **2,986,972 / 13,028 runway / 0.06
  high-water cycles**, State **424,248 / 29,493 headroom**, retained set
  **152,257 / 45,696 reservoir**, and **417,584** attention excess reproduce.
  Spending the reservoir would produce **3,032,668**, over by **32,668**.
- stage acceptance: PASS. Closing-to-audit export **+729** is exactly State
  **+537**, Deferred **+60**, progress **+132**. Closing pair **73,742** versus
  audit pair **73,874** differs by that **132-byte** progress append only.
- same-kind acceptance: PASS. Audit-child non-cycle **35,463** exceeds the old
  export endpoint by **4,968**; State **28,980** exceeds its endpoint by **119**.
  The derived 15-path population fully attributes the term: Architecture
  **−632**, Changelog **+1,295**, README **−11**, State **+28,980**, registry
  **+1,957**, Deferred **−1,496**, scanner **+5,370**; zero-byte authorities
  remain population members. The **6,483-byte** residue is not five-record.
- lever/activation acceptance: PASS. Delimited entering levers are E **84,896**,
  active-cycle H **73,874**, J **70,541**, total **229,311**. Activation exact
  **−78,383 +40,891 +522 = −36,970** gives export **2,950,002**; runbook
  **40,559** remains separate from progress skeleton **332**.
- population acceptance: PASS. Entering registry **19 rules / 131 controls**,
  exemptions **9**, retractions **3**, ledger **34**; immutable v0.49 checklist
  reconciles **9/9**. Current `ci-local` passes **22/22** jobs. Python 3.11 and
  independently rebuilt 3.12 each pass **405/405** with one accepted warning;
  scanner self-test passes **19/19 / 131**, golden **11/11**.
- scope/stop acceptance: PASS. E0 untracked set is empty. No scoped runtime or
  remote state moved; only the already-cleared ACTIVATE ceiling stop fired.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-12 · RETENTION — depth-two disposition

- owner: Codex
- runbook: `TASKS-v0.50-EXECUTION.md`
- commit: d7aaeb198aeb0bfbe8c7d48716ee40b2688733b8
- grant acceptance: PASS. Grant H is absent, so its disposition is
  `not-granted`, recovery **0**, not `not-applicable`. Active-cycle-first
  construction identifies the prior retained v0.49 pair **49,444 +24,430 =
  73,874 bytes**; the retired v0.48 pair is not substituted.
- derivation acceptance: PASS. `CYCLE_RETENTION_DEPTH` remains **2**;
  `cycle-check` derives v0.49-v0.50 ending active and Repomix exclusion through
  v0.48. No configuration or retained-path change is needed.
- governed review-export measurement: tree=`d7aaeb198aeb0bfbe8c7d48716ee40b2688733b8`; bytes=`2966872`
- boundary acceptance: PASS. The implementation tree retains **122,162 raw
  bytes / 4 paths** against **197,953**, leaving **75,791**. Export is
  **2,966,872**, leaving **33,128** below the unchanged ceiling.
- deferral acceptance: PASS. A clean structural audit reports **6 deferred / 1
  promoted / 0 implemented** and verifies protected artifacts before/after.
  Synthetic `all-seven` promotes seven and exits **1** with `CONTROL FIRED`.
- scope/stop acceptance: PASS. No runtime, protected, retained, release, or
  remote ref changed; no RETENTION stop fired.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-12 · CAPACITY — measured population and terms

- owner: Codex
- runbook: `TASKS-v0.50-EXECUTION.md`
- commit: 0e74078206fc7c6b423e4c10a9da44738a9da0ff
- basis acceptance: PASS. Re-parsing final governed fields v0.30-v0.49 selects
  maximum positive adjacent **215,306** at v0.34->v0.35; no later pair exceeds.
- lever acceptance: PASS. Entering E/H/J are **84,896 / 73,874 / 70,541**;
  pairs E+H/E+J/H+J are **158,770 / 155,437 / 144,415**, all **229,311**.
  Exact bases/headrooms and falsifiable empirical event-cycle scenarios are in
  State; observed ranges are explicitly not rolled forward as bounds.
- population acceptance: PASS. C74 derives 15 changed paths, classifies each
  record or code/control, and attributes non-cycle **28,136 +7,327 = 35,463**
  with zero residue. C75 selects `population-different`; registry/scanner and
  authority paths refute C63's five-record floor rather than complete it.
- reservoir acceptance: PASS. Independently: entering **45,696 vs 13,028**
  headroom -> **32,668 over**; activation **83,188 vs 49,998** -> **33,190
  over**; pre-task audit **74,434 vs 31,771** -> **42,663 over**. Spending is
  unavailable at every population.
- governed review-export measurement: tree=`0e74078206fc7c6b423e4c10a9da44738a9da0ff`; bytes=`2971114`
- boundary/scope acceptance: PASS. Implementation export **2,971,114** leaves
  **28,886**; State **437,328 / 453,741** leaves **16,413**. No lever or scoped
  runtime/remote change executed; no CAPACITY stop fired.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-12 · BASIS — executable C73 successor

- owner: Codex
- runbook: `TASKS-v0.50-EXECUTION.md`
- commit: c40be151b49069f7b8b7b03fab9d4128ff482b68
- C73 acceptance: PASS. Latest-plus-maximum-positive-difference over the exact
  v0.47-v0.49 same-stage terms derives export cap **40,431** and State cap
  **30,122**. `above-cap` refutes; refutation selects measured-only
  zero-positive-allowance, never widening. On identical inputs, first-ceiling
  projections are never later than the descriptive min-max results.
- control acceptance: PASS. R20 has two nonempty three-member witnesses and a
  site-specific mutation. Planting cap **35,463** fails at
  `ARCHITECTURE.md:607` with derived **40,431**. Focused **1/1 rule / 1 control**
  and full **20/20 rules / 132 controls** pass; R1-R19 retain reach.
- C76 acceptance: PASS. Ceiling-stop/no-tag is selected before ARCHIVE. The
  favorable authoring projection was **3,002,764**; required BASIS footprint is
  **8,627** more. Its pre-State tree is **2,981,294**, and implementation tree
  **2,984,163**. Smaller-scope cannot omit Steps 5-8; append-only records cannot
  be reduced. Falsifier is an assembled closing export below the ceiling.
- governed review-export measurement: tree=`c40be151b49069f7b8b7b03fab9d4128ff482b68`; bytes=`2984163`
- boundary/scope acceptance: PASS. Export leaves **15,837**; State **440,197 /
  453,741** leaves **13,544**. No dependency, network, runtime, or ref change;
  no BASIS stop fired. Golden remains **11/11**, delta **0**.

### 2026-08-12 · ARCHIVE — dormant-grant dispositions

- owner: Codex
- runbook: `TASKS-v0.50-EXECUTION.md`
- commit: 5cb45b5c81df8b4984dcef3b9591a31c4f3ce90f
- grant acceptance: PASS. E `not-granted`, current delimited **84,896**; J
  `not-granted`, current delimited **70,541**; K `not-granted`, actual **0**
  and counterfactual undefined because no depth is authorized. C77 remains
  unset; no depth is invented. Combined E+J eligible bytes are **155,437**.
- route acceptance: PASS. Required favorable projected relief is **11,391**;
  issued relief is **0**, leaving the full gap. C76 ceiling-stop/no-tag remains.
- governed review-export measurement: tree=`5cb45b5c81df8b4984dcef3b9591a31c4f3ce90f`; bytes=`2986792`
- boundary/scope acceptance: PASS. Export leaves **13,208**; State **441,298 /
  453,741** leaves **12,443**. Archive paths and manifest are untouched; no
  ARCHIVE stop fired. Golden **11/11**, delta **0**.

### 2026-08-12 · PUBLISH — Grant G disposition

- owner: Codex
- runbook: `TASKS-v0.50-EXECUTION.md`
- commit: 4f2ef693f1ec56ece390d9f7a82cc7cfa164b49d
- grant acceptance: PASS. G is `not-granted`; **0 refs** moved. Fresh origin
  keeps main `993813c…`, v0.17.7/v0.17.8 present, proposed v0.17.9-v0.17.16
  absent, and v0.17.6 absent/untouched.
- topology acceptance: PASS. Pre-step tree has **38 local annotated tags** and
  is **171 first-parent commits** beyond main; complete witness has **51 refs**.
- governed review-export measurement: tree=`4f2ef693f1ec56ece390d9f7a82cc7cfa164b49d`; bytes=`2988471`
- boundary/scope acceptance: PASS. Export leaves **11,529**; State **442,042 /
  453,741** leaves **11,699**. C76 ceiling-stop/no-tag remains; no PUBLISH stop.
  Golden **11/11**, delta **0**.
