# PROGRESS-v0.48.md — append-only execution record

This file records v0.48 task and gate events after their implementation
commits exist. Each entry names the measured result, every applicable
acceptance criterion, the golden delta, and the real implementation commit.
Entries are append-only; corrections are new dated entries.

### 2026-08-11 · ACTIVATE — v0.48 cycle activation

- owner: Codex
- runbook: `TASKS-v0.48-EXECUTION.md`
- commit: 673a02deedc0393389c5ba32642aebe6a1069e02
- declaration acceptance: PASS. The first post-activation `cycle-check`
  resolves v0.48 from `AGENTS.md` alone, reports `state=open`, validates the
  declared scope, and derives the exact depth-two v0.47-v0.48 retained set.
- governed-row acceptance: PASS. Before the declaration moved, all **34/34**
  canonical-ledger observation cells were freshly measured for v0.48 without
  changing any subject or trigger; all **5/5** trigger-bearing Architecture
  rows carry dated v0.48 measurements.
- DR72 acceptance: PASS. The live capacity row names **30,425 bytes** as the
  superseded v0.46 audit-child-stage non-cycle term and records the same-kind
  realized v0.47 term of **29,223 bytes**.
- retention acceptance: PASS. Unissued Grant H leaves depth two. Initial
  activation commit `13a5c0b1daa1be0c793e6bf92ddc650173ab2c79`
  retains v0.47-v0.48 at **124,591 raw bytes / 4 paths** against the unchanged
  **197,953-byte** boundary, leaving **73,362 bytes**. The derived exclusion
  advances through v0.46.
- governed review-export measurement: tree=`673a02deedc0393389c5ba32642aebe6a1069e02`; bytes=`2897144`
- boundary acceptance: PASS. Exact entering export is **2,927,530 bytes**,
  leaving **72,470 bytes / 0.34 high-water cycles**. Initial activation exports
  **2,893,076 bytes**, leaving **106,924 bytes / 0.50 cycles**. The exact
  **-34,454-byte** one-time transform is **-81,854 + 47,672 - 272** and is not
  treated as recurring slope. The final ACTIVATE implementation commit exports
  **2,897,144 bytes**, below the hard ceiling with **102,856 bytes** of runway.
- artifact acceptance: PASS. Exact entering and initial-activation State are
  each **366,407 / 453,741 bytes**. The protected manifest remains **200,440 /
  1,048,576 bytes**, with **3 artifacts / 339 pins** and two complete verifies
  at **0.11 s / 0.09 s real**. Neither artifact boundary fired.
- authored-blob acceptance: PASS. This runbook entered at **47,340 bytes**,
  **2,143 above** v0.47's **45,197-byte** authored blob.
- control acceptance: PASS after one executed finding. Advancing the retention
  pattern exposed R18's fail-before mutation still anchored to the prior
  pattern. Its three reconstructible anchor references were advanced to the
  derived v0.48 pattern; focused planting and the full self-test then pass at
  **18/18 rules / 130 controls** without reducing reach.
- executable acceptance: PASS. Permission-capable `./run ci-local` passes all
  **21/21 substantive jobs** and awaits only this post-implementation progress
  record. Python 3.11 and independent Python 3.12 each pass **404/404** with
  the same single accepted Starlette warning. Standalone golden passes
  **11/11** with zero delta; cycle, version, artifact, fingerprint, Rust
  workspace/net/MSRV, clippy, formatting, and shell gates pass.
- grant acceptance: PASS. Grants E, G, H, J, and K were not issued. No dormant
  archive, retention-depth, publication, or compaction path executed.
- scope acceptance: PASS. No dependency, production source, public response
  surface, protected byte, observation, fixture, publisher wire, release tag,
  branch, or remote ref moved. The untracked set is empty.
- stop conditions: none. Sandbox-confined socket/process diagnostics were
  rejected as evidence and rerun permission-capable; the stale R18 planted
  anchor was corrected rather than bypassed.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · E0 — entering-state reconstruction

- owner: Codex
- runbook: `TASKS-v0.48-EXECUTION.md`
- commit: 39236a9c672af8411ff00d03d5e3f2009dcc0773
- hypothesis acceptance: PASS. H1-H12 are all confirmed by executed
  constructions at named trees; none is refuted or unmeasurable.
- topology acceptance: PASS. Object reads prove annotated v0.17.14 object
  `3690a279…` -> closing commit `fa024c69…` -> release parent `357feb5b…`,
  with entering audit child `abdaf808…` immediate. Fresh origin readback
  confirms `main=993813c…`, the complete present/absent tag set, and the exact
  **120-commit** first-parent distance. Detached v0.17.14 `cycle-check` passes.
- governed review-export measurement: tree=`39236a9c672af8411ff00d03d5e3f2009dcc0773`; bytes=`2904779`
- export acceptance: PASS. Exact entering export is **2,927,530 bytes / 158
  tracked entries / 2 retained cycles**, leaving **72,470 bytes / 0.34
  high-water cycles** below the ceiling. The exact E0 implementation commit
  exports **2,904,779 bytes**, leaving **95,221 bytes**.
- byte-attribution acceptance: PASS without residue. Closing-to-audit-child
  growth is **+669 = State +537 + v0.47 progress +132**. The v0.47
  audit-child term is **+34,016 = +4,793 pair transform +29,223 non-cycle**;
  State contributes **27,719 / 94.9%** and the remaining **1,504 bytes** are
  fully attributed.
- retained-set acceptance: PASS. Exact entering v0.46-v0.47 cycle documents
  are **158,773 / 197,953 bytes**, leaving **39,180**. Initial activation's
  exact **-81,854 +47,672 -272 = -34,454-byte** transform confirms H10 and is
  recorded as one-time credit, not a slope change.
- lever acceptance: PASS. Entering raw-byte constructions are E **84,896**,
  H **76,919**, and J **70,541**, totaling **232,356**; every grant remains
  unissued.
- population acceptance: PASS. Clean constrained Python **3.11.4** and
  **3.12.13** each resolve **21 packages** and pass **404/404** with the same
  single accepted warning. The v0.47 closing checklist reconciles **372 /
  363 / 363 / 9 / 3**, and the registry derives **18 rules / 130 controls / 9
  exemptions / 3 retractions / 34 ledger rows**.
- executable acceptance: PASS. Permission-capable `./run ci-local` passes
  **22/22**. The separately executed registered self-test passes **18/18
  rules / 130 controls**, and standalone golden passes **11/11**.
- scope acceptance: PASS. The untracked set is empty outside the bounded
  activation window. No dependency, runtime source, public response surface,
  protected byte, fixture, observation, publisher wire, release tag, branch,
  or remote ref moved.
- stop conditions: none.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · RETENTION — depth-two disposition

- owner: Codex
- runbook: `TASKS-v0.48-EXECUTION.md`
- commit: 1fc35e2a2c88989f2f2ce7c915bc03f6575122ec
- grant acceptance: PASS. No operator message contains Grant H's exact block,
  so the executed disposition is `not-granted`, not `not-applicable`; recovery
  is **0 bytes** and the entering **76,919-byte** construction remains unspent.
- derivation acceptance: PASS. The single `CYCLE_RETENTION_DEPTH` authority
  remains **2**; `expected_retained_cycle_paths` derives exactly v0.47-v0.48,
  ending at the active cycle, and Repomix excludes through v0.46.
- governed review-export measurement: tree=`1fc35e2a2c88989f2f2ce7c915bc03f6575122ec`; bytes=`2908764`
- boundary acceptance: PASS. The exact implementation tree retains **130,872
  raw bytes / 4 paths** against the unchanged **197,953-byte** boundary,
  leaving **67,081 bytes**. Neither the cycle-document boundary nor the
  **3,000,000-byte** export ceiling moves.
- control acceptance: PASS. `cycle-check` independently reports depth **2**,
  `retention_change=not-granted`, the exact retained population, and the
  matching exclusion. Focused retention/carry-forward tests pass **6/6**.
- executable acceptance: PASS. Version consistency and project-root
  `export-check` pass; exact implementation export is **2,908,764 bytes**,
  leaving **91,236 bytes**. Golden passes **11/11**.
- scope acceptance: PASS. No dependency, production source, protected byte,
  fixture, observation, publisher wire, entitlement or licensing outcome,
  release tag, branch, or remote ref moved.
- stop conditions: none.
- golden-E2E delta: **0** at **11/11**.
