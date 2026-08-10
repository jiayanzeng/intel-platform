# PROGRESS-v0.44.md — append-only execution record

This file records v0.44 task and gate events after their implementation
commits exist. Each entry names the measured result, every applicable
acceptance criterion, the golden delta, and the real implementation commit.
Entries are append-only; corrections are new dated entries.

### 2026-08-10 · ACTIVATE — v0.44 cycle activation

- owner: Codex
- runbook: `TASKS-v0.44-EXECUTION.md`
- commit: 3705d14249ed5543beb070da61c5a7c2b5f4d907
- declaration acceptance: PASS. The first post-activation `cycle-check`
  resolves v0.44 from `AGENTS.md` alone and reports `state=open`, verified
  local tag references, bound artifact and State regions, all prior cycles
  closed, and the exact activation anchor.
- governed-row acceptance: PASS. All **35/35** canonical ledger observations
  and all **5/5** trigger-bearing Architecture rows carry executed 2026-08-10
  v0.44 observations; the runbook's carried count of four was corrected from
  the live table rather than copied forward. No template remains.
- retention acceptance: PASS. The unchanged depth of two derives exactly
  v0.43–v0.44 and the exact activation commit exports **158 derived / 158
  exported paths / 2 retained cycles**.
- governed review-export measurement: tree=`3705d14249ed5543beb070da61c5a7c2b5f4d907`; bytes=`2790798`
- boundary acceptance: PASS. The executed export is **221,410 bytes above**
  the 2,569,388-byte attention boundary and leaves **209,202 bytes / 6.97% /
  0.97 high-water cycles** below the unchanged ceiling. Activation reduced
  the entering export by **45,868 bytes**. The retained set is **141,228 raw
  bytes / 4 paths** against its **197,953-byte** boundary, leaving **56,725
  bytes**.
- artifact acceptance: PASS. Exact activation State is **258,492 / 453,741
  bytes**. The protected manifest remains **200,440 / 1,048,576 bytes**, with
  **3/3 artifacts / 339 pins** matching in two timed **0.11 s / 0.11 s real**
  checks. Neither artifact trigger fires.
- executable acceptance: PASS. R15 reports no difference across **6 routes /
  112 field occurrences**; the net floor succeeds at its declared toolchain
  and the immediately lower toolchain refuses the locked ICU-bearing graph;
  the registered suite passes **17/17 rules / 128 controls**. Permission-
  capable Python 3.11.4 and 3.12.13 each pass **403/403** with the accepted
  warning non-fatal.
- remote acceptance: PASS. Executed R17 readback keeps remote
  `main=993813c755e9f759a4ee165954c7a1df984f6b10`; v0.17.7/v0.17.8 are present,
  v0.17.6/v0.17.9/v0.17.10 are absent, and every recorded evidence ref agrees.
  No ref moved.
- grant acceptance: PASS. Grants E, G, H, and J were not issued. No dormant
  archive, retention-depth change, or publication path executed.
- protected-input acceptance: PASS. Exactly the three declared historical
  amendment inputs remain untouched and untracked. No dependency, production
  source, protected byte, observation, fixture, publisher wire, local tag,
  branch, or remote ref moved.
- stop conditions: none. The pre-activation `ci-local`, checklist, sandbox
  Python, and unstaged-control results were disclosed non-measurements; each
  relevant permission-capable or first-committed entry point passed.
- golden-E2E delta: **0**. The permission-capable run passed **11/11**.

### 2026-08-10 · E0 — entering-state reconstruction

- owner: Codex
- runbook: `TASKS-v0.44-EXECUTION.md`
- commit: 3d66b7716fdd3c1ae932d80d960f4566ff97912d
- hypothesis acceptance: PASS. All **10/10** hypotheses carry executed dated
  verdicts: H1–H8 and H10 are confirmed; H9 is refuted because two immutable
  historical runbooks contain four dated-history name references even though
  the live untracked population is exactly the declared three paths.
- topology acceptance: PASS. Object reads prove annotated object `ae49b49f…`
  → closing commit `e2c45459…` → release parent `41417973…`, with entering
  audit child `d1af2757…` immediate. R17 measures remote main exact, the stated
  present/absent tags exact, and **46** unpublished first-parent commits. A real
  detached v0.17.10 checkout passes `cycle-check` and was removed. No ref moved.
- export acceptance: PASS. Exact entering tree exports **2,836,666 bytes / 158
  tracked entries / 2 retained cycles**, **267,278 above** attention and with
  **163,334 bytes / 0.76 high-water cycles** of ceiling runway.
- byte-attribution acceptance: PASS without residue. The **668-byte** increase
  over the v0.43 closing export is exactly State **+537** plus v0.43 progress
  **+131**. The four retained raw files total **190,309 bytes**; each exceeds
  its Repomix body by one terminal newline. Depth-two activation drops v0.42's
  **88,667-byte** pair and identifies v0.43's **101,642-byte** pair as Grant H.
- executable acceptance: PASS. A clean full `./run ci-local` passes **22/22**
  jobs, including **17/17 rules / 128 controls**, clean default, net, MSRV,
  clippy, and format lanes. Fresh constrained Python 3.11.4 and 3.12.13
  environments each pass **403/403** with the accepted warning. An initial
  concurrent nested-venv rebuild produced no Python 3.12 result; the required
  sequential clean rebuilds passed.
- checklist acceptance: PASS at **341 checked / 3 retracted / 332 matched /
  332 resolved / 9 exemptions**; v0.43 reconciles **8/8** and the ledger has
  **35** subjects.
- protected-input acceptance: PASS. The three declared inputs remain untouched
  and untracked. No dependency, production source, protected byte, fixture,
  observation, publisher wire, tag, branch, or remote ref moved.
- stop conditions: none.
- golden-E2E delta: **0**. The full matrix and standalone post-record run each
  pass **11/11**.

### 2026-08-10 · RETIRE — amendment-input family retired

- owner: Codex
- runbook: `TASKS-v0.44-EXECUTION.md`
- commit: 687450dd74474736b708597c4fc5f2754b698b51
- atomic-retirement acceptance: PASS. The one implementation commit carries
  the vacated Repomix exclusion, corrected README claim, canonical-ledger dated
  completion, retention disposition, and executable successor control. The
  three inputs were untracked and are absent from the boundary worktree; exact
  post-commit `git status --porcelain` is empty.
- C38/C39 acceptance: PASS. C38 selects completion because no current tracked
  file depends on the retired form; only dated State and versioned cycle records
  retain it. C39 places that disposition in the retirement commit because its
  falsifier is observable only after removal. Every tracked-file classifier is
  rerun at the committed state or the immediately following audit worktree.
- successor-control acceptance: PASS. R18 rejects both planted constructions:
  a retired basename in README and the vacated family form in Repomix config.
  R12 independently rejects untracked export entries. The complete registered
  self-test passes **18/18 rules / 130 controls**.
- retention acceptance: PASS. Grant H was not issued, so the disposition is
  `not-granted`; `cycle-check` derives unchanged depth **2** as exactly
  v0.43–v0.44 with no omitted or non-derived caller.
- export acceptance: PASS. Exact implementation commit exports **2,805,739
  bytes / 158 tracked entries / 2 retained cycles**, **236,351 bytes above**
  attention and with **194,261 bytes / 6.48% / 0.90 high-water cycles** of
  ceiling runway. Its untracked export population is zero.
- version and scope acceptance: PASS. `version-check` preserves all five
  v0.17.10 authorities and derives **3** offline pins, **2** net pins, **24**
  current floor restatements, and **3** release restatements across **598**
  tracked files. No dependency, production source, protected byte, fixture,
  observation, publisher wire, tag, branch, or remote ref moved.
- stop conditions: none.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-10 · RETIRE — corrective mutation-anchor binding

- owner: Codex
- runbook: `TASKS-v0.44-EXECUTION.md`
- commit: d7e9822477ff2a4a4cfc02d67f6852e4f22b975a
- corrective acceptance: PASS. CAPACITY's first full local gate found that
  both R18 `expected_anchor` values were substrings of their replacement text;
  the shell meta-test rejected that vacuous binding. The failed population was
  **403 passed / 1 failed of 404** and is retained as a finding, not evidence.
- control acceptance: PASS. Each corrected anchor spans unchanged neighboring
  text plus the planted line, so neither exists solely in its replacement.
  The registered meta-test and both focused R18 mutations pass, and the complete
  post-fix registry passes **18/18 rules / 130 controls**.
- shell acceptance: PASS. Permission-capable Python 3.11.4 and Python 3.12.13
  each produce `collected=404`, `passed=404`, `failed=0`, and the single named
  on-site test with no skips. The accepted Starlette warning remains non-fatal.
- scope acceptance: PASS. The corrective commit changes only R18 control
  anchors and the State population count. No dependency, runtime source,
  public response surface, protected byte, fixture, observation, publisher
  wire, tag, branch, or remote ref moved.
- stop conditions: none after correction.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-10 · CAPACITY — exact lever constructions and runway

- owner: Codex
- runbook: `TASKS-v0.44-EXECUTION.md`
- commit: 5b40185a7c6edccaf7bdd1ffe938eee2fa62eb63
- C41 acceptance: PASS. Executed series derivation selects the maximum positive
  adjacent governed pair, v0.34 **2,527,180 →** v0.35 **2,742,486**, for the
  unchanged **215,306-byte** denominator and **2,569,388-byte** attention
  boundary; no later adjacent increase is larger.
- construction acceptance: PASS. Raw bytes at exact entering tree `d1af2757…`
  are Grant E **84,896**, Grant H **61,395 + 40,247 = 101,642**, and Grant J
  **70,541**, totaling **257,079**. The authored J and combined projections
  were each one terminal-newline byte low and were forward-corrected per DR48.
- runway-first acceptance: PASS. From entering export **2,836,666**, runway is
  none **163,334 / 0.76 cycles**; E **248,230 / 1.15**; H **264,976 / 1.23**;
  J **233,875 / 1.09**; E+H **349,872 / 1.63**; E+J **318,771 / 1.48**; H+J
  **335,517 / 1.56**; and all three **420,413 / 1.95**. The all-three result is
  **2,579,587**, still **10,199 bytes above** attention.
- allowance acceptance: PASS. Exact activation base **2,790,798** minus all
  raw levers gives **2,533,719**; at most **35,668 bytes** may be added while
  staying strictly below attention, and **35,669** reaches it. With no lever,
  at most **209,201 bytes** may be added while staying strictly below the
  ceiling, and **209,202** reaches it.
- C42 acceptance: PASS. Each live governed figure carries its dated v0.44
  construction; the registered stale-cycle mutation rejects unchanged
  carry-forward. No additional control is needed. Grants E, H, and J remain
  unissued and no lever executes.
- retained-boundary acceptance: PASS. Corrective-RETIRE audit tree `52364ce…`
  is **150,617 raw bytes / 4 paths** with **47,336 bytes** of headroom. Exact
  implementation commit is **151,813 / 4** with **46,140 bytes** of headroom.
- export acceptance: PASS. Exact implementation commit exports **2,814,372
  bytes / 158 tracked entries / 2 retained cycles**, **244,984 bytes above**
  attention and with **185,628 bytes / 6.19% / 0.86 high-water cycles** of
  ceiling runway.
- executable acceptance: PASS. The post-correction complete local matrix passes
  **22/22 jobs**, including **18/18 rules / 130 controls**, Python 3.11.4
  **404/404**, clean default/net/MSRV/lint lanes, protected artifacts, and
  embedded golden **11/11**. Separately executed Python 3.12.13 passes
  **404/404**. Standalone post-checklist golden passes **11/11**.
- scope acceptance: PASS. No dependency, runtime source, public response
  surface, protected byte, fixture, observation, publisher wire, tag, branch,
  or remote ref moved.
- stop conditions: none.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-10 · ARCHIVE — Grants E and J not granted

- owner: Codex
- runbook: `TASKS-v0.44-EXECUTION.md`
- commit: a229ccb1be85baa8e55b500e33f861fc16949342
- grant acceptance: PASS. No operator message through Step 4 contains either
  exact grant block. Grant E is `not-granted` with **84,896 bytes** unspent;
  Grant J is `not-granted` with **70,541 bytes** unspent. Both execute **0
  recovered bytes** and no partial authority is inferred.
- archive acceptance: PASS. `git ls-files docs/state-archive` remains exactly
  the same **4 paths**. No archive byte moved, no new archive was created, and
  no existing archive was edited.
- manifest acceptance: PASS. `config/protected-artifacts.json` remains
  **200,440 bytes / 3 artifacts / 339 pins** at SHA-256
  `f59d4520cfaa0190954442856b6bb1ab5576049f16d5b8b816f00f64495fefae`;
  executed `verify-artifacts` reports every pin and protected database matching.
- export acceptance: PASS. The pre-disposition CAPACITY audit tree exports
  **2,817,196 bytes**. Exact implementation commit exports **2,818,564 bytes /
  158 tracked entries / 2 retained cycles**, **249,176 bytes above** attention
  and with **181,436 bytes / 6.05% / 0.84 high-water cycles** of ceiling runway.
  Its retained cycle documents remain **154,637 raw bytes / 4 paths**, leaving
  **43,316 bytes** to their boundary.
- executable acceptance: PASS. The complete permission-capable local matrix
  passes **22/22 jobs**, including **18/18 rules / 130 controls**, Python 3.11.4
  **404/404**, embedded golden **11/11**, and all pins matching. Separately
  executed Python 3.12.13 passes **404/404**. Standalone post-checklist golden
  passes **11/11**.
- scope acceptance: PASS. No manifest pin, Repomix exclusion, section
  reference, release authority, dependency, runtime source, protected byte,
  tag, branch, or remote ref moved.
- stop conditions: none.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-10 · PUBLISH — Grant G not granted

- owner: Codex
- runbook: `TASKS-v0.44-EXECUTION.md`
- commit: e3fd4f104f803aed31f866c8601e11a772980f48
- grant acceptance: PASS. No operator message through Step 5 contains Grant
  G's exact block, so publication is `not-granted`; no earlier, partial, or
  inferred authority was reused.
- remote-readback acceptance: PASS. Fresh `git ls-remote --refs origin` holds
  `main=993813c755e9f759a4ee165954c7a1df984f6b10`, still **46 first-parent
  commits** behind exact v0.43 audit child
  `d1af27577a5c77e051df80a3461e8674c87d95e3`. Remote v0.17.7 object
  `2287b41558e69bb86490df71b6907a2f0eb73310` and v0.17.8 object
  `4a477722df218059097ff648a07379ec5683dd08` remain present; v0.17.6,
  v0.17.9, and v0.17.10 remain absent.
- local-identity acceptance: PASS. Local v0.17.9 object
  `a7852c55deba9b509c0235dfba38e2a0426c2501` peels to
  `0382622bbfaeaf7092830460d6432a2eb777b031`; local v0.17.10 object
  `ae49b49fb1160c15a3c83729d2cf6f2236511ff4` peels to
  `e2c454592e2f76155894f5133a01a191eb92667c`. No push, force operation,
  ref deletion, tag creation, tag movement, branch movement, or remote mutation
  occurred.
- export acceptance: PASS. Exact implementation commit exports **2,822,014
  bytes / 158 tracked entries / 2 retained cycles**, **252,626 bytes above**
  attention and with **177,986 bytes / 5.93% / 0.83 high-water cycles** of
  ceiling runway. Its retained cycle documents are **156,566 raw bytes / 4
  paths**, leaving **41,387 bytes** to their boundary.
- executable acceptance: PASS. The complete permission-capable local matrix
  passes **22/22 jobs**, including **18/18 rules / 130 controls**, Python 3.11.4
  **404/404**, embedded golden **11/11**, and all Rust, MSRV, lint, protected
  artifact, lifecycle, and documentation lanes. Separately executed Python
  3.12.13 passes **404/404**. Standalone post-checklist golden passes **11/11**.
- scope acceptance: PASS. No release authority, dependency, production source,
  public response surface, protected byte, observation, fixture, publisher wire,
  local tag, branch, or remote ref moved.
- stop conditions: none; the cycle continues to a local close.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-10 · RE-MEASURE — authenticated hosted candidate

- owner: Codex
- runbook: `TASKS-v0.44-EXECUTION.md`
- commit: 4c28f5768f13ec3d6d11c9ec57f2f898343bbf54
- condition/result: PASS. Step 7 will create a release parent, so hosted
  evidence was mandatory against exact audited candidate
  `6ec0b150d02de5c6e6e04856b2f350876aff4844`.
- preflight acceptance: PASS. Before ref creation, required and observed GitHub
  CLI **2.96.0** authenticated the immutable historical **7/7** population
  under every strict flag; the deliberately wrong signer was rejected.
  Structured `cycle-check` read origin and proved the candidate evidence ref
  absent while main remained exact.
- candidate/ref acceptance: PASS. One non-force push created exactly
  `refs/heads/codex/v0.44-evidence-6ec0b15` at the candidate. It was not reused,
  forced, or retried, and no publication ref moved.
- hosted-job acceptance: PASS. Workflow-dispatch run **31396694517**, attempt
  **1**, targeted the exact ref and SHA and concluded `success`. All **9/9**
  blocking identities passed: core, golden, lint, offline MSRV, net MSRV 1.85
  refusal, net MSRV 1.86 success, net, shell Python 3.11, and shell Python 3.12.
  Dependency drift was the sole report-only skip; the run was dispatched once.
- authenticated-evidence acceptance: PASS. The run persisted **9 receipts / 9
  Sigstore bundles**. In a clean detached candidate with all **3/3** protected
  databases, the release-grade verifier accepted **9**, rejected **0**, derived
  one complete run matrix, and bound the exact repository, workflow, source
  digest, and source ref. Exact-cosine p95 remained below its request anchor at
  **7.103292 ms / 16.264 ms**. An exploratory parent-directory invocation
  examined zero receipts and disclosed the missing matrix; it is not evidence.
- population acceptance: PASS. The first detached Python 3.11 construction
  lacked a candidate-built `cored`, passed **403**, skipped the on-site test,
  and was correctly rejected by the comparator. After building the exact
  candidate, local Python 3.11.4 and 3.12.13 each passed **404/404**. Each hosted
  lane passed **403** and skipped only
  `tests/test_deferred_audit.py::test_on_site_production_measurements_match_committed_receipt`
  with the declared protected-corpora/built-core reason and `on_site` marker.
  Both executable comparisons derive `equivalent=true` and **404** equivalent
  passed tests.
- remote acceptance: PASS. Final full origin readback differs from the pre-push
  snapshot only by the evidence branch. Structured witness reports
  `verdict=measured`, **34** expected-or-absent refs, one published-audit
  expectation, exact main, and PASS. All release tags and their absence states
  remain unchanged.
- export acceptance: PASS. Exact implementation commit exports **2,828,432
  bytes / 158 tracked entries / 2 retained cycles**, **259,044 bytes above**
  attention and with **171,568 bytes / 5.72% / 0.80 high-water cycles** of
  ceiling runway. Its retained cycle documents are **158,793 raw bytes / 4
  paths**, leaving **39,160 bytes** to their boundary.
- executable acceptance: PASS. The recorded worktree passes the complete local
  matrix **22/22**, including **18/18 rules / 130 controls**, Python 3.11.4
  **404/404**, and embedded golden **11/11**. Separately executed Python 3.12.13
  passes **404/404**. Standalone post-checklist golden passes **11/11**.
- protected/scope acceptance: PASS. Every protected pin and all **3/3**
  databases remain exact. No publication ref, protected byte, dependency,
  production source, public response value domain, observation, fixture, or
  publisher wire moved.
- stop conditions: none after correcting the two disclosed constructions.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-10 · R-CLOSE — v0.17.11 unpublished-local tagged close

- owner: Codex
- runbook: `TASKS-v0.44-EXECUTION.md`
- commit: b16d09fb29c63b5d5b91c867f778dad2bea8754c
- result: PASS at the assembled release-parent boundary. DR51 selects patch
  **v0.17.11** because the cycle retires obsolete review inputs and changes
  lifecycle controls, capacity accounting, governing records, and release
  authorities but no production runtime behavior, dependency, publisher
  configuration, protected byte, entitlement/licensing outcome, route,
  response field/type, or serialized `/v1/*` value-domain value.
- domain acceptance: PASS. Dependency-free and installed R15 checks report
  **0 differences across 6 routes / 31 status-media variants / 112 field
  occurrences**. Neither minor-version clause fires.
- version acceptance: PASS. `version-check` derives **0.17.11** from all five
  executable authorities, with **3** offline pins, **22** offline-floor
  restatements, **2** net-floor restatements, and **3** release restatements
  across **598** tracked files.
- evidence acceptance: PASS. Exact pre-version candidate
  `6ec0b150d02de5c6e6e04856b2f350876aff4844` and hosted run **31396694517**,
  attempt 1, pass **9/9** blocking identities and persist **9 receipts / 9
  Sigstore bundles**, accepted **9 / rejected 0** by the release-grade verifier.
  Exact release parent `b16d09fb29c63b5d5b91c867f778dad2bea8754c`
  passes the full local gate **22/22**; Python 3.11.4 and 3.12.13 each pass
  **404/404** with the accepted warning non-fatal. Both hosted comparisons
  derive equivalent **404**-test populations from hosted **403 passed + 1**
  named, reasoned, `on_site` skip.
- governed review-export measurement: tree=`b16d09fb29c63b5d5b91c867f778dad2bea8754c`; bytes=`2834973`
- governed-export acceptance: PASS. The permission-capable project-root entry
  point produces **158 derived / 158 exported / 2,834,973 bytes / 2 retained
  cycles**, retaining v0.43–v0.44. Ceiling runway is **165,027 bytes / 5.50% /
  0.77 high-water cycles**; the export stands **265,585 bytes above** attention
  and misses the 2.5-cycle runway target by **373,238 bytes**. The sandboxed
  first export invocation could not resolve the package registry and established
  no result; the permission-capable pinned Repomix run is the measurement.
- recovery attribution: PASS. Grants E, H, and J were not issued. Their exact
  raw levers are **84,896**, cycle-relative **101,642**, and **70,541 bytes**.
  Together they would produce **2,577,894 bytes**, still **8,506 bytes above**
  attention, while leaving **422,106 bytes / 14.07% / 1.96 cycles** below the
  ceiling. None executed.
- correction acceptance: PASS. F2 binds Grant H to the immediately prior v0.43
  pair at this cycle. F5 records v0.42 as **88,665 Repomix-content / 88,667 raw
  bytes** and uses raw bytes for retained-set governance. F6 is a dated
  completion: the retired exclusion is absent from the live ledger and R18
  rejects both successor constructions. No closed record was edited.
- artifact-boundary acceptance: PASS. Assembled State is **280,679 / 453,741
  bytes**. The protected manifest remains **200,440 / 1,048,576 bytes**; the
  latest timed pair matches **3/3 artifacts / 339 pins** in **0.13 s / 0.09 s
  real**. Neither trigger fires.
- cycle-document acceptance: PASS. The retained set is **176,287 raw bytes / 4
  paths** against **197,953 bytes**, leaving **21,666 bytes**. The closing
  v0.44 pair is **74,645 raw bytes**, compared with v0.43's **101,642-byte
  raw** pair, a **26,997-byte decrease**. Its assembled-tree
  disposition is recorded in Architecture and the canonical ledger.
- pre-tag control acceptance: PASS at the assembled worktree. Direct local
  v0.17.11 resolution returned absent; `cycle-check` reported
  `local-tag-reconciliation=pre-tag`,
  `tag-independent-assertions=verified`, and exact release parent
  `b16d09fb29c63b5d5b91c867f778dad2bea8754c` before any tag existed.
- post-tag control at the assembled worktree: not applicable. Local v0.17.11
  resolution is absent at this pre-tag boundary, so no post-tag PASS or tag
  object is claimed in the closing tree.
- deferral acceptance: PASS. All **34/34** canonical ledger rows carry their
  latest dated v0.44 close observations. Attention and retained-set
  dispositions are recorded against executable measurements; no live subject
  or trigger moved.
- invariant acceptance: PASS. The permission-capable exact release-parent gate
  passes **22/22**, registered suite passes **18/18 rules / 130 controls**, both
  Rust floor pairs behave as specified, and all protected bytes match. The
  first sandboxed full-matrix attempt failed only when its loopback wire bind
  was forbidden and established no full-gate result.
- divergence acceptance: PASS. Published v0.17.8 reset the epoch at exact
  remote main. The release parent is its **65-first-parent-commit descendant**
  and carries no measured runtime-behavior or public-surface difference, so no
  count starts and neither trigger fires.
- publication acceptance: PASS at the pre-tag boundary. Executed readback keeps
  `main=993813c755e9f759a4ee165954c7a1df984f6b10`, the v0.44 evidence ref exact,
  published tags exact, and v0.17.6, v0.17.9, v0.17.10, and v0.17.11 absent.
  No publication, main movement, tag movement, deletion, or force operation
  occurred.
- checklist acceptance: PASS at the assembled worktree: **348 checked / 3
  retracted / 339 matched / 339 commits resolved / 9 exemptions**; v0.44 is
  nonempty at **8 checked / 8 matched / 8 resolved**.
- scope acceptance: PASS. Only declared release authorities and active
  State/runbook/progress/Architecture/canonical-ledger records move at R-CLOSE.
  No dependency graph, protected byte, fixture, observation, closed-cycle
  document, publisher request, workflow, or unauthorized remote ref moves.
- stop conditions: none. The sandboxed net bind and export registry attempts
  are disclosed non-measurements; their permission-capable reruns pass.
- golden-E2E delta: **0**. Embedded and standalone exact release-parent golden
  each pass **11/11**.

- cycle-ending review-export audit: closing_tree=`26d137d45e2183cd90b126a0a58b96623f4bef2f`; bytes=`2853527`; audit_delta=`+18554`
