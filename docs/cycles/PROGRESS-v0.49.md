# PROGRESS-v0.49.md — append-only execution record

This file records v0.49 task and gate events after their implementation
commits exist. Each entry names the measured result, every applicable
acceptance criterion, the golden delta, and the real implementation commit.
Entries are append-only; corrections are new dated entries.

### 2026-08-12 · ACTIVATE — v0.49 cycle activation

- owner: Codex
- runbook: `TASKS-v0.49-EXECUTION.md`
- commit: 01775b814ae9972dbb9e1a91ac3c59273a7d6791
- declaration acceptance: PASS. The first post-activation `cycle-check`
  resolves v0.49 from `AGENTS.md` alone, reports `state=open`, validates the
  declared scope, and derives the exact depth-two v0.48-v0.49 retained set.
- governed-row acceptance: PASS. Before the declaration moved, all **34/34**
  canonical-ledger observation cells were freshly measured for v0.49 without
  changing any subject or trigger; all **5/5** trigger-bearing Architecture
  rows carry dated v0.49 measurements.
- DR78 acceptance: PASS with two authoring hypotheses refuted. The live
  capacity row names **25,647 bytes** as the superseded v0.48
  release-parent-stage term and records the same-kind audit-child term of
  **30,495 bytes**. The **4,848-byte** gap is Architecture **−569**, State
  **+5,113**, and Deferred **+304**, not entirely State. The corrected export
  and State windows stay inside the standing envelopes, so the v0.48 close
  stands.
- retention acceptance: PASS. Unissued Grant H leaves depth two. Initial
  activation commit `8758fdee267369f473958d12e8e54617cd1b412c`
  retains v0.48-v0.49 at **124,350 raw bytes / 4 paths** against the unchanged
  **197,953-byte** boundary, leaving **73,603 bytes**. The derived exclusion
  advances through v0.47.
- governed review-export measurement: tree=`01775b814ae9972dbb9e1a91ac3c59273a7d6791`; bytes=`2926594`
- boundary acceptance: PASS. Exact entering export is **2,954,554 bytes**,
  leaving **45,446 bytes / 0.21 high-water cycles**. Initial activation exports
  **2,921,686 bytes**, leaving **78,314 bytes / 0.36 cycles**. The exact
  **−32,868-byte** one-time transform is **−76,919 +45,967 −1,916** and is not
  treated as recurring slope. The final ACTIVATE implementation commit exports
  **2,926,594 bytes**, below the hard ceiling with **73,406 bytes** of runway.
- artifact acceptance: PASS. Exact entering and initial-activation State are
  each **395,268 / 453,741 bytes**. The ACTIVATE implementation State is
  **400,849 / 453,741 bytes**, leaving **52,892**. The protected manifest
  remains **200,440 / 1,048,576 bytes**, with **3 artifacts / 339 pins** and
  consecutive complete checks below one second. Neither artifact boundary
  fired.
- authored-blob acceptance: PASS with F7 refuted. The supplied runbook entered
  at **45,635 bytes**, **1,705 below** v0.48's **47,340-byte** authored blob and
  **438 above** v0.47's **45,197-byte** blob; it is not the largest controlled
  export term asserted by F7.
- reconstruction acceptance: PASS with findings. Closing-to-audit-child growth
  is **+654 = State +537 + v0.48 progress +132 + Deferred −15**, so F5/H5's
  proposed 15-byte residue is refuted. The same-kind non-cycle term is
  **30,495**, of which State is **28,861 / 94.64%**, with **1,634** residue;
  C63 remains one of two. H12's predicted **35** ledger rows is refuted by the
  canonical **34-row** population.
- control acceptance: PASS after one executed finding. Advancing the retention
  pattern exposed R18's fail-before mutation still anchored to the prior
  pattern. Its three reconstructible anchor references were advanced to the
  derived v0.49 pattern; focused planting and the full self-test then pass at
  **18/18 rules / 130 controls** without reducing reach.
- executable acceptance: PASS. Permission-capable `./run ci-local` passes all
  **21/21 substantive jobs** and awaited only this post-implementation progress
  record. Clean constrained Python 3.11.4 and independently rebuilt Python
  3.12.13 each pass **404/404** with the same single accepted Starlette warning.
  Standalone golden passes **11/11** with zero delta; cycle, version, artifact,
  fingerprint, Rust workspace/net/MSRV, clippy, formatting, and shell gates pass.
- grant acceptance: PASS. Grants E, G, H, J, and K were not issued. Entering
  E **84,896**, H **78,383**, and J **70,541** total **233,820**; no dormant
  archive, retention-depth, publication, or compaction path executed.
- scope acceptance: PASS. No dependency, production source, public response
  surface, protected byte, observation, fixture, publisher wire, release tag,
  branch, or remote ref moved. The untracked set is empty.
- stop conditions: one fired and cleared before implementation. The supplied
  runbook's untracked entering export was **3,000,278 bytes**, so the hard stop
  held and nothing committed until the tracked depth-two activation produced
  **2,921,686 bytes**. No other activation stop condition fired.
- golden-E2E delta: **0** at **11/11**.
