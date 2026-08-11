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

### 2026-08-12 · E0 — entering-state reconstruction

- owner: Codex
- runbook: `TASKS-v0.49-EXECUTION.md`
- commit: a9dcd65a921465170eda09dabd2148dd91d6dce5
- hypothesis acceptance: PASS with dated verdicts. H1-H4, H6, and H9-H11
  are confirmed; H5 and H7 are refuted; H8 and H12 are partially confirmed
  with their quantities refuted. No hypothesis is unmeasurable and every
  verdict is backed by a named tree or executed entry point.
- topology acceptance: PASS. Object reads prove annotated v0.17.15 object
  `972fa5f0…` -> closing commit `70524811…` -> release parent `1b01cb3f…`,
  with entering audit child `d944834a…` immediate. Fresh origin readback
  confirms `main=993813c…`, the complete present/absent tag set, and the exact
  **138-commit** first-parent distance. Detached exact-tag v0.17.15
  `cycle-check` passes before the temporary worktree is removed.
- governed review-export measurement: tree=`a9dcd65a921465170eda09dabd2148dd91d6dce5`; bytes=`2936007`
- export acceptance: PASS. Exact entering export is **2,954,554 bytes / 158
  tracked entries / 2 retained cycles**, leaving **45,446 bytes / 0.21
  high-water cycles** below the ceiling. The exact E0 implementation commit
  exports **2,936,007 bytes**, leaving **63,993 bytes**.
- byte-attribution acceptance: PASS without residue. Closing-to-audit-child
  growth is **+654 = State +537 + v0.48 progress +132 + Deferred −15**. The
  same-kind v0.48 non-cycle term is **30,495**, not 30,760, and the
  release-parent-to-audit-child gap is not entirely State. The corrected path
  decomposition is recorded in State.
- retained-set acceptance: PASS. Exact entering v0.47-v0.48 cycle documents
  are **155,302 / 197,953 bytes**, leaving **42,651**. Initial activation's
  exact **−76,919 +45,967 −1,916 = −32,868-byte** transform confirms H10 and
  is recorded as one-time credit, not slope.
- lever acceptance: PASS. Entering raw-byte constructions are E **84,896**,
  active-cycle-relative H **78,383**, and J **70,541**, totaling **233,820**;
  every grant remains unissued.
- population acceptance: PASS with H12 refuted. Clean constrained Python
  3.11.4 and 3.12.13 each pass **404/404** with the same single accepted
  warning. The v0.48 closing checklist reconciles at **380 checked / 3
  retracted / 371 matched / 371 resolved / 9 exemptions**, and the registry
  derives **18 rules / 130 controls / 9 exemptions / 3 retractions / 34 ledger
  rows**, not the hypothesized 35.
- executable acceptance: PASS. Permission-capable activation gates pass all
  **21/21 substantive jobs** before the required audit append, the separately
  executed registered self-test passes **18/18 rules / 130 controls**, exact
  v0.17.15 and active-cycle `cycle-check` pass, and standalone golden passes
  **11/11**.
- scope acceptance: PASS. The untracked set is empty outside the bounded
  activation window. No dependency, runtime source, public response surface,
  protected byte, fixture, observation, publisher wire, release tag, branch,
  or remote ref moved.
- stop conditions: none in E0. The earlier activation hard stop remains recorded
  under ACTIVATE and was already cleared.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-12 · RETENTION — depth-two disposition

- owner: Codex
- runbook: `TASKS-v0.49-EXECUTION.md`
- commit: 234f77877edd26d1958c4c6b87ef20881a03c3d9
- grant acceptance: PASS. No operator message contains Grant H's exact block,
  so the executed disposition is `not-granted`, not `not-applicable`; recovery
  is **0 bytes**. The active-cycle-first construction identifies the v0.48
  pair at entering as **78,383 bytes**; v0.47's pair is not substituted.
- derivation acceptance: PASS. The single `CYCLE_RETENTION_DEPTH` authority
  remains **2**; `cycle-check` derives exactly v0.48-v0.49 ending at the active
  cycle, and Repomix excludes through v0.47. No configuration change is needed.
- governed review-export measurement: tree=`234f77877edd26d1958c4c6b87ef20881a03c3d9`; bytes=`2940684`
- boundary acceptance: PASS. The exact implementation tree retains **132,246
  raw bytes / 4 paths** against the unchanged **197,953-byte** boundary,
  leaving **65,707 bytes**. Its project-root export is **2,940,684 bytes**,
  leaving **59,316 bytes** below the unchanged ceiling.
- control acceptance: PASS. Exact post-commit `cycle-check` reports depth **2**,
  `retention_change=not-granted`, the matching retained population, and the
  derived exclusion. A permission-capable structural `audit-deferred` on the
  exact clean commit passes with **6 deferred / 1 previously promoted / 0
  implemented deferred subsystems** and protected artifacts match before and
  after. Its synthetic all-seven control separately exits nonzero after
  promoting all seven with `CONTROL FIRED`.
- executable acceptance: PASS. Project-root `export-check` and `cycle-check`
  pass at the exact implementation commit; standalone golden passes **11/11**.
- scope acceptance: PASS. No dependency, production source, protected byte,
  fixture, observation, publisher wire, entitlement or licensing outcome,
  release tag, branch, or remote ref moved.
- stop conditions: none.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-12 · CAPACITY — same-kind basis and trajectories

- owner: Codex
- runbook: `TASKS-v0.49-EXECUTION.md`
- commit: c8a4800aa661762dce8dbc92434fa1e22a298117
- binding acceptance: PASS. At entering audit child `d944834a…`, no-lever
  export fires in **v0.50** before State in **v0.51**; spending the entering
  reservoir makes export fire in **v0.49**. With E+H+J, State binds in
  **v0.53-v0.54** before export in **v0.58**. No range is collapsed.
- denominator acceptance: PASS. The governed series re-derives maximum
  positive adjacent growth **215,306** at v0.34 -> v0.35; no later pair
  exceeds it, so attention remains **2,569,388**.
- C68 acceptance: PASS. Same-kind audit-child terms derive export window
  **29,223-30,495** and State window **27,719-28,861**. Both corrected v0.48
  terms remain within the prior standing envelopes, so the unsafe branch did
  not fire and v0.48's close stands.
- C69 acceptance: PASS. Reservoirs are independently re-derived and charged
  once: entering **42,651**, activation **73,603**, and pre-CAPACITY audit
  stage **63,705**. At that last stage export headroom is **57,314**, so full
  reservoir use would exceed the ceiling by **6,391**; no stage's figure is
  carried to another.
- C70 acceptance: PASS. Corrected same-population residue **1,634** is one of
  two additional observations at or above the provisional **1,504** floor.
  The floor remains absent pending one further qualifying observation.
- C72 acceptance: PASS. The proposed unexplained 15 bytes are exactly the
  omitted `docs/DEFERRED.md` **−15** contraction; closing-to-audit growth is
  fully attributed at **+654** with zero residue.
- lever acceptance: PASS. Raw entering constructions reproduce E **84,896**,
  active-cycle-relative H **78,383**, and J **70,541**, totaling **233,820**.
  Every individual and combined export trajectory is recorded; State with E
  fires in **v0.53-v0.54**. Grant K contributes no invented quantity.
- attribution acceptance: PASS. The v0.48 audit-child delta is **+27,024 =
  −3,471 retained-pair transform +30,495 non-cycle**, and every non-cycle path
  is named and sums exactly.
- governed review-export measurement: tree=`c8a4800aa661762dce8dbc92434fa1e22a298117`; bytes=`2947786`
- boundary acceptance: PASS. Exact implementation export is **2,947,786**,
  leaving **52,214 bytes**; State is **412,143 / 453,741**, leaving **41,598**;
  retained cycle documents remain **134,248 / 197,953**. All accepted
  boundaries remain unchanged.
- executable acceptance: PASS. Project-root `export-check` and `cycle-check`
  pass; standalone golden passes **11/11**.
- scope acceptance: PASS. No lever executes and no dependency, production
  source, protected byte, fixture, observation, publisher wire, release tag,
  branch, or remote ref moves.
- stop conditions: none.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-12 · KIND — executable same-stage prohibition

- owner: Codex
- runbook: `TASKS-v0.49-EXECUTION.md`
- commit: e7c5dd6d794d0ec3d7e722efb1efd0fa2ae11198
- scope acceptance: PASS. R19 derives exactly two nonempty three-member
  v0.46-v0.48 series from the governed review-export row. Every member names
  cycle, stage, and value; export and State share the same
  audit-child-to-audit-child population, and both windows are member-derived.
- before/after acceptance: PASS. A detached exact pre-rule `763452c…`
  worktree carrying the mixed-stage **25,647-byte** v0.48 export member passes
  the old **18/18-rule / 130-control** entry point. The registered R19
  `fail_before` plants the identical member and fails at
  `ARCHITECTURE.md:607`; the unmutated same-stage population passes.
- control acceptance: PASS. Focused R19 tests pass **1/1** and the complete
  registered self-test passes **19/19 rules / 131 controls**. The witness
  population is nonempty at this implementation commit.
- reach acceptance: PASS after one executed correction. An initial full gate
  rejected R19's hardcoded historical `(v0.28)` row suffix. The selector was
  made cycle-neutral without broadening beyond the governed review-export row.
  No existing rule changed and no trigger, ceiling, or boundary widened.
- executable acceptance: PASS. Permission-capable `./run ci-local` passes all
  **22/22** jobs, Python 3.11.4 passes **405/405**, Rust warnings remain zero,
  clippy/format/MSRV lanes pass, protected artifacts are unchanged, and
  `cycle-check` passes on the assembled task worktree.
- governed review-export measurement: tree=`e7c5dd6d794d0ec3d7e722efb1efd0fa2ae11198`; bytes=`2959904`
- boundary acceptance: PASS. Exact implementation export is **2,959,904**,
  leaving **40,096** below the ceiling; State is **413,646 / 453,741** and
  retained cycle documents are **137,135 / 197,953**. No boundary moved.
- change acceptance: PASS. No dependency, production source, public response
  surface, protected byte, fixture, observation, publisher wire, release tag,
  branch, or remote ref moved.
- stop conditions: none.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-12 · ARCHIVE — dormant-grant dispositions

- owner: Codex
- runbook: `TASKS-v0.49-EXECUTION.md`
- commit: 64c1193e1cd17f70fc459881aa6880d6feaa71f4
- grant acceptance: PASS. Grant E is `not-granted`; exact entering State
  offsets **266,408-351,304** leave **84,896 bytes** unspent. Grant J is
  `not-granted`; Changelog offsets **21,131-91,672** leave **70,541 bytes**
  unspent. Grant K is `not-granted` and creates no depth, selection, recurring
  offset, standing authorization, or proxy. Every branch moves **0 bytes**.
- manifest acceptance: PASS. No archive or protected byte moves; fresh
  verification matches **3 artifacts / 339 pins**, and the manifest remains
  **200,440 / 1,048,576 bytes**.
- identity acceptance: PASS. `version-check` derives **0.17.15** from all five
  authorities and three current restatements.
- governed review-export measurement: tree=`64c1193e1cd17f70fc459881aa6880d6feaa71f4`; bytes=`2963010`
- executable acceptance: PASS. Exact export is **2,963,010 / 3,000,000**,
  State is **414,604 / 453,741**, and `cycle-check` passes.
- scope acceptance: PASS. No section reference, dependency, production source,
  archive, fixture, observation, publisher wire, entitlement/licensing outcome,
  protected byte, tag, branch, or remote ref moved.
- stop conditions: none.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-12 · PUBLISH — no-grant remote disposition

- owner: Codex
- runbook: `TASKS-v0.49-EXECUTION.md`
- commit: f69bce4d163c5731c75af52976135a68f29a968e
- grant acceptance: PASS, `not-granted`. Grant G's required block was not
  issued; no push was attempted.
- readback acceptance: PASS. Fresh complete `git ls-remote origin` keeps
  `HEAD`/`main=993813c755e9f759a4ee165954c7a1df984f6b10`, keeps v0.17.7
  and v0.17.8 exact, and finds all grant-named v0.17.9-v0.17.15 refs absent.
- population acceptance: PASS. Repository comparison derives **7**
  grant-eligible annotated tags. Every local object and peeled closing target
  is recorded in State; none was carried from the runbook.
- distance acceptance: PASS. Published main is **136 first-parent commits**
  behind v0.48 release parent `1b01cb3f…` and **138** behind audit child
  `d944834a…`; v0.17.6 remains separately permanently withheld.
- governed review-export measurement: tree=`f69bce4d163c5731c75af52976135a68f29a968e`; bytes=`2965861`
- executable acceptance: PASS. Remote-aware `cycle-check`, `version-check`,
  and project-root export pass; exact export is **2,965,861 / 3,000,000** and
  State is **416,046 / 453,741**.
- scope acceptance: PASS. No dependency, runtime source, protected byte,
  fixture, observation, publisher wire, entitlement/licensing outcome, local
  tag, branch, evidence ref, publication ref, or any other remote ref moved.
- stop conditions: none.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-12 · RE-MEASURE — exact release-grade candidate

- owner: Codex
- runbook: `TASKS-v0.49-EXECUTION.md`
- commit: 58ceab2bfd3e2cc1b5bffd4949c32ce49b0baf94
- candidate acceptance: PASS. Exact clean candidate `1ba96f97d67a854c828783bc82c587c8b4a55c94`
  is authenticated by hosted run `31523049691`, attempt **1**, on exact branch
  `codex/v0.49-evidence-1ba96f9`.
- blocking-identity acceptance: PASS. All **9/9** identities succeed: `core`,
  `golden`, `lint`, `msrv`, `net`, `net-msrv-1-85`, `net-msrv-1-86`, and
  `shell` at Python 3.11 and 3.12. No identity is omitted or unmeasurable.
- evidence acceptance: PASS. Attestation preflight accepted historical run
  `30726156221` at **7/7** under every strict flag and rejected a wrong signer.
  The release-grade audit accepts **9/9 receipts** and **9/9 Sigstore bundles**,
  rejects **0**, and binds the exact repository, workflow, source digest,
  source ref, job/matrix identities, run attempt, and required/observed GitHub
  CLI **2.96.0**.
- population acceptance: PASS. Both repository comparator runs derive **405
  collected / 405 equivalent**: local **405 passed / 0 skipped**, hosted **404
  passed + 1** named `on_site` skip. The skip is
  `tests/test_deferred_audit.py::test_on_site_production_measurements_match_committed_receipt`,
  reason `on-site production audit requires protected corpora and built cored`.
- local acceptance: PASS. Permission-capable `ci-local` passes **22/22**,
  Python 3.11 and independently rebuilt Python 3.12.13 pass **405/405**, the
  registered self-test passes **19/19 rules / 131 controls**, and golden passes
  **11/11**. The first sandboxed log capture measured **397 passed / 8 failed**
  in both lanes solely because loopback binds were denied; the permitted rerun
  supplies the comparator inputs.
- audit acceptance: PASS. Executable audit reports **5 deferred / 2 promoted /
  0 deferred subsystems implemented**; largest exact-cosine p95 is **7.02775
  ms / 2,600 documents**, below the **16.264 ms** request anchor.
- remote acceptance: PASS. The authorized, previously absent evidence ref was
  created non-force at the exact candidate. Fresh complete readback keeps
  `main=993813c755e9f759a4ee165954c7a1df984f6b10`, observes that exact evidence
  ref, finds no v0.49 tag, and measures the candidate **153 first-parent
  commits** beyond main. No tag or publication ref moved.
- governed review-export measurement: tree=`58ceab2bfd3e2cc1b5bffd4949c32ce49b0baf94`; bytes=`2969335`
- boundary acceptance: PASS. Exact implementation export is **2,969,335 /
  3,000,000**, leaving **30,665**; State is **418,023 / 453,741**, retained
  cycle documents are **142,164 / 197,953**, and the protected manifest is
  **200,440 / 1,048,576**. No boundary moved.
- wire qualification: PASS. Hosted and fixture results authenticate the state
  machine and matrix; they establish no new publisher-wire or live-runtime
  result.
- stop conditions: none.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-12 · R-CLOSE — v0.17.16 unpublished-local tagged close

- owner: Codex
- runbook: `TASKS-v0.49-EXECUTION.md`
- commit: 7380b25c9a5c32cbfcba9fee14c6ec11394aa8e8
- result: PASS at the assembled release-parent boundary. DR82 selects patch
  **v0.17.16**; R15 reports **0 differences across 6 routes / 31 status-media
  variants / 112 fields**, and no production or public value-domain change
  fires either minor clause.
- version acceptance: PASS. All five authorities and three restatements derive
  0.17.16 across **608** tracked files; Cargo changes only cored's package
  version in the lockfile.
- gate acceptance: PASS. Exact release parent passes local **22/22**, Python
  3.11.4 and 3.12.13 **405/405**, invariant self-test **19/19 rules / 131
  controls**, golden **11/11**, both Rust floors, lint, and protected artifacts.
- evidence acceptance: PASS. Candidate `1ba96f97…` and hosted run
  `31523049691` attempt 1 pass **9/9** identities; **9 receipts / 9 bundles**
  are accepted and **0** rejected. Both comparators derive **405** equivalent
  tests from hosted **404 passed + 1** named, reasoned, `on_site` skip.
- governed review-export measurement: tree=`7380b25c9a5c32cbfcba9fee14c6ec11394aa8e8`; bytes=`2975404`
- capacity acceptance: PASS. Exact release-parent export is **2,975,404 /
  3,000,000**, leaving **24,596 / 0.11 high-water cycles**. Reservoir-spent
  export crosses in v0.49; without it export binds in **v0.50** before State in
  **v0.51**. E+H+J makes State bind in **v0.54** before export in **v0.58**.
  Same-kind bands remain export **29,223-30,495** and State **27,719-28,861**;
  no v0.49 audit child exists yet, so the slope did not change.
- recovery acceptance: PASS. E/H/J are **84,896 / 78,383 / 70,541 = 233,820
  bytes**, all unissued. Applying all yields **2,741,584**, still **172,196
  above** attention. Grant K supplies no quantity. Six cycles measured and
  executed no lever; the next-cycle no-lever export stop is explicit.
- artifact acceptance: PASS. Assembled State is **423,711 /
  453,741**; manifest is **200,440 / 1,048,576**, and consecutive complete
  checks match **3 artifacts / 339 pins** in **0.10 s / 0.09 s real**.
- cycle-document acceptance: PASS. Closing retained set is
  **152,125 / 197,953 bytes / 4 paths**; v0.49 contributes
  **73,742** against v0.48's **78,383**. The runbook grows
  **3,809 bytes** from its **45,635-byte** authored blob.
- pre-tag control acceptance: PASS. Direct v0.17.16 resolution is absent;
  `cycle-check` reports `local-tag-reconciliation=pre-tag`,
  `tag-independent-assertions=verified`, and exact release parent
  `7380b25c9a5c32cbfcba9fee14c6ec11394aa8e8` before any tag exists.
- publication acceptance: PASS. Complete readback keeps main exact, measures
  release parent **156 first-parent commits** beyond it, and finds remote
  v0.17.9-v0.17.16 absent. Grant G is `not-granted`; no publication ref moves.
- checklist acceptance: PASS: **389 checked / 3 retracted / 380 matched / 380
  commits resolved / 9 exemptions**; v0.49 is **9/9 checked and resolved**.
- stop conditions: none.
- golden-E2E delta: **0** at **11/11**.

- cycle-ending review-export audit: closing_tree=`fe99d7da1be5c240783ebd20ac463c1f41e79a09`; bytes=`2986243`; audit_delta=`+10839`
