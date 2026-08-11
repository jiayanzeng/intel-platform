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

### 2026-08-11 · CAPACITY — directional basis and trajectories

- owner: Codex
- runbook: `TASKS-v0.48-EXECUTION.md`
- commit: 1c879fe104d8035bf53d899c305941f9e80886d3
- binding acceptance: PASS. At exact entering audit child `abdaf808…`,
  no-lever export fires in **v0.50** before State in **v0.51**; spending the
  entering reservoir moves export fire to **v0.49**. With E+H+J, State binds
  in **v0.53-v0.54** before export in **v0.57-v0.58**. No range is collapsed.
- C61 acceptance: PASS. A rolling three-observation directional envelope over
  four exact terms yields export **29,223-31,332** and State
  **27,719-29,049**. The oldest term retires as the newest enters. Above the
  upper endpoint is unsafe and blocks close pending recomputation; below the
  lower endpoint is a safe-late update and cannot invalidate the conservative
  stop.
- denominator acceptance: PASS. The governed series re-derives maximum
  positive adjacent growth **215,306** at v0.34 -> v0.35; no later pair
  exceeds it, so attention remains **2,569,388**.
- C62 acceptance: PASS. Reservoir is bound once per stage: entering
  **39,180** from retained **158,773 / 197,953**, and activation **73,362**
  from **124,591 / 197,953**. Spending each independently moves its stage's
  export stop to **v0.49**.
- C63 acceptance: PASS. Four declining residues **5,102 -> 2,283 -> 2,002 ->
  1,504** do not support a positive floor. A provisional 1,504 floor requires
  six total same-kind observations with each of the next two at least 1,504;
  any lower term refutes it and restarts the count.
- C65 acceptance: PASS. The report leads with the entering peak and binding
  decision, then names activation as the operating allowance base. Entering
  export is **2,927,530 / 72,470 runway / 0.34 cycles**; activation is
  **2,893,076 / 106,924 / 0.50**. Their **-34,454-byte** retention transform
  is explicitly one-time, not recurring relief or a slope change.
- lever acceptance: PASS. Raw entering and activation constructions reproduce
  E **84,896**, H **76,919**, and J **70,541**, totaling **232,356**. All
  remain unissued; Grant K supplies no invented recurring quantity.
- attribution acceptance: PASS without residue. Net v0.47 export growth
  **34,016 = 4,793 pair transform +29,223 non-cycle**. Non-cycle attribution
  is Architecture **-322**, Changelog **+1,349**, README **+29**, State
  **+27,719**, and Deferred **+448**; components sum exactly.
- allowance acceptance: PASS. Initial activation may add **106,923 bytes**
  and remain strictly below the ceiling. E+H+J still needs **125,787** further
  bytes removed below attention at entering, or **91,333** at activation.
- governed review-export measurement: tree=`1c879fe104d8035bf53d899c305941f9e80886d3`; bytes=`2917400`
- executable acceptance: PASS. `cycle-check`, version consistency, and exact
  project-root `export-check` pass; implementation State is **382,017 /
  453,741** and export is **2,917,400 / 3,000,000**. Golden passes **11/11**.
- discrepancy acceptance: PASS. The inherited **30,425-byte** term differed
  from realized **29,223** by **1,202 / 3.95%** and was corrected forward.
  No other §6 or governed construction disagrees.
- stop conditions: none. Five capacity cycles have measured the pressure and
  executed no lever.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · ARCHIVE — dormant-grant dispositions

- owner: Codex
- runbook: `TASKS-v0.48-EXECUTION.md`
- commit: 42db81b7fd84227a8e3b77bab34e266970f0aa51
- Grant E acceptance: PASS, `not-granted`. The exact **84,896-byte** State
  region remains unspent and **0 bytes** move.
- Grant J acceptance: PASS, `not-granted`. The exact **70,541-byte** Changelog
  region remains unspent and **0 bytes** move.
- Grant K acceptance: PASS, `not-granted`. It creates no standing authority,
  archive depth, selection, or recurring offset and moves **0 bytes**. The
  latest **27,719-byte** State-growth term remains a proxy only, not a selected
  archive quantity.
- governed review-export measurement: tree=`42db81b7fd84227a8e3b77bab34e266970f0aa51`; bytes=`2922011`
- manifest acceptance: PASS. No archive file or protected byte moves. The
  manifest remains **200,440 / 1,048,576 bytes** at **3 artifacts / 339 pins**
  and `verify-artifacts` reports every pin and all **3/3** databases matching.
- identity acceptance: PASS. `version-check` derives v0.17.14 from all five
  authorities; no section reference or version authority moves.
- executable acceptance: PASS. `cycle-check`, exact project-root
  `export-check`, and version consistency pass. Exact implementation export is
  **2,922,011 / 3,000,000 bytes** and State is **383,280 / 453,741**. Golden
  passes **11/11**.
- scope acceptance: PASS. No dependency, production source, archive,
  protected byte, fixture, observation, publisher wire, entitlement/licensing
  outcome, release tag, branch, or remote ref moved.
- stop conditions: none.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · PUBLISH — no-grant remote disposition

- owner: Codex
- runbook: `TASKS-v0.48-EXECUTION.md`
- commit: 1c9e800dec2eec437879c59eb725add00f4f7c53
- grant acceptance: PASS, `not-granted`. No operator message contains Grant
  G's exact block, so no push was attempted and the cycle proceeds to a local
  close.
- readback acceptance: PASS. Fresh complete `git ls-remote origin` keeps
  `HEAD` and `main` at `993813c755e9f759a4ee165954c7a1df984f6b10`,
  v0.17.7 and v0.17.8 at their exact annotated objects and targets, and
  v0.17.6 plus v0.17.9-v0.17.14 remote-absent.
- local-tag acceptance: PASS. All six grant-eligible local tags remain
  annotated: v0.17.9 object `a7852c55…`, v0.17.10 `ae49b49f…`, v0.17.11
  `dd7c29e4…`, v0.17.12 `eb372265…`, v0.17.13 `60be8627…`, and v0.17.14
  `3690a279…`; every independently peeled target matches its recorded closing
  commit.
- distance acceptance: PASS. Exact pre-disposition audit commit `4275227…`
  is **131 first-parent commits** beyond published main; the resulting PUBLISH
  implementation commit is **132** beyond it. Six release tags stand behind
  the gate, with v0.17.6 separately permanently withheld.
- governed review-export measurement: tree=`1c9e800dec2eec437879c59eb725add00f4f7c53`; bytes=`2925479`
- executable acceptance: PASS. Network-capable `cycle-check` reports a
  measured **45-ref** remote witness agreeing with main. Version consistency
  and exact project-root `export-check` pass; implementation export is
  **2,925,479 / 3,000,000 bytes** and State is **385,011 / 453,741**. Golden
  passes **11/11**.
- scope acceptance: PASS. No dependency, runtime source, protected byte,
  fixture, observation, publisher wire, entitlement/licensing outcome, local
  tag, branch, publication ref, or any other remote ref moved.
- stop conditions: none.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · RE-MEASURE — authenticated hosted candidate

- owner: Codex
- runbook: `TASKS-v0.48-EXECUTION.md`
- commit: 99a88e4ff06b343f7dd4b2c12d9db7c5fca11821
- candidate acceptance: PASS. Exact clean PUBLISH audit child
  `46b5e1961591b476f767554b0289301996a33f93` was pinned before dispatch and
  is **133 first-parent commits** beyond published main.
- preflight acceptance: PASS. Required and observed GitHub CLI **2.96.0**
  accepts immutable historical run `30726156221` at **7/7** under every strict
  flag and rejects the wrong-signer negative control.
- hosted acceptance: PASS. Explicit `publish_evidence=true` run
  **31487022672**, attempt **1**, executes the exact candidate through **9/9**
  blocking identities. Dependency drift is report-only and excluded from the
  blocking denominator.
- attestation acceptance: PASS. The nonempty flat witness set contains **9
  runner receipts / 9 Sigstore bundles**. Release-grade verification binds
  `jiayanzeng/intel-platform`, `.github/workflows/ci.yml`, the exact candidate,
  and `refs/heads/codex/v0.48-evidence-46b5e19`; it accepts **9/9 receipts**
  and **9/9 attestations** and rejects **0**. No empty witness invocation was
  admitted as evidence.
- deferred-audit acceptance: PASS. The strict run derives **5 deferred / 2
  promoted / 0 implemented**; exact cosine over the largest evidenced
  **2,600-document** corpus measures p95 **6.769459 ms** below the protected
  **16.264 ms** anchor.
- population acceptance: PASS. Candidate-local Python 3.11.4 and independent
  Python 3.12.13 each pass **404/404**. Hosted Python 3.11 and 3.12 each collect
  **404**, pass **403**, and skip the one named `on_site` node for the recorded
  protected-corpora/built-core reason. Both executable comparators derive
  `equivalent=true` and `equivalent_passed=404`.
- governed review-export measurement: tree=`99a88e4ff06b343f7dd4b2c12d9db7c5fca11821`; bytes=`2931111`
- executable acceptance: PASS. The exact candidate passes the permission-
  capable local matrix **22/22**, invariant self-test **18/18 rules / 130
  controls**, Python 3.11 and 3.12 **404/404**, and standalone golden **11/11**.
  Version and network-capable cycle consistency pass; the implementation
  export is **2,931,111 / 3,000,000 bytes** and State is **388,713 / 453,741**.
- scope acceptance: PASS. The standing evidence authority creates only
  `refs/heads/codex/v0.48-evidence-46b5e19` at the candidate. Fresh complete
  origin readback measures **69 refs**, keeps published main exact, and keeps
  all publication-tag dispositions unchanged. No dependency, runtime source,
  protected byte, fixture, observation, publisher wire, entitlement/licensing
  outcome, local tag, or publication ref moved.
- stop conditions: none.
- golden-E2E delta: **0** at **11/11**.

### 2026-08-11 · R-CLOSE — v0.17.15 unpublished-local tagged close

- owner: Codex
- runbook: `TASKS-v0.48-EXECUTION.md`
- commit: 1b01cb3fc7de6c61758a8bfb75eae4bd89e1ebef
- result: PASS at the assembled release-parent boundary. DR76 selects patch
  **v0.17.15** because the cycle changes governing records, release
  authorities, directional capacity conventions, and evidence authentication
  but no production runtime behavior, dependency, publisher configuration,
  protected byte, entitlement/licensing outcome, route, response field/type,
  or serialized `/v1/*` value-domain value.
- domain acceptance: PASS. Dependency-free and installed R15 checks report
  **0 differences across 6 routes / 31 status-media variants / 112 field
  occurrences**. Neither minor-version clause fires.
- version acceptance: PASS. `version-check` derives **0.17.15** from all five
  executable authorities, with **3** offline pins, **22** offline-floor
  restatements, **2** net-floor restatements, and **3** release restatements
  across **606** tracked files.
- evidence acceptance: PASS. Exact pre-version candidate
  `46b5e1961591b476f767554b0289301996a33f93` and hosted run **31487022672**,
  attempt 1, pass **9/9** blocking identities and persist **9 receipts / 9
  Sigstore bundles**, accepted **9 / rejected 0** by the release-grade verifier
  under GitHub CLI **2.96.0**. Exact release parent
  `1b01cb3fc7de6c61758a8bfb75eae4bd89e1ebef` passes the full local gate
  **22/22**; Python 3.11.4 and 3.12.13 each pass **404/404**. Both hosted
  comparisons derive equivalent **404**-test populations from hosted **403
  passed + 1** named, reasoned, `on_site` skip.
- governed review-export measurement: tree=`1b01cb3fc7de6c61758a8bfb75eae4bd89e1ebef`; bytes=`2936631`
- governed-export acceptance: PASS. The project-root entry point produces
  **158 derived / 158 exported / 2,936,631 bytes / 2 retained cycles**.
  **Binding stop-fire cycles first:** with the release-parent reservoir spent,
  no-lever export fires in **v0.49**; without that draw export and State both
  fire in **v0.51**. Under E+H+J, State binds in **v0.54-v0.55** before export
  in **v0.58-v0.60**. Current ceiling runway is **63,369 bytes / 2.11% / 0.29
  high-water cycles** and attention distance is **+367,243 bytes**.
- recovery attribution: PASS. Grants E, H, and J were not issued. Exact
  release-parent constructions measure **84,896**, cycle-relative **76,919**,
  and **70,541 bytes**, totaling **232,356**. Together they produce
  **2,704,275 bytes**, still **134,887 bytes above** attention while leaving
  **295,725 bytes / 9.86% / 1.37 high-water cycles** below the ceiling. None
  executed. Release-parent State is **390,155 / 453,741**; Grant E produces
  **305,259 / 148,482 headroom**. The release-parent retained set is **142,227
  / 197,953 bytes**, leaving a **55,726-byte** bounded reservoir. Exact
  non-cycle attribution is Architecture **+904**, Changelog **+1,314**, README
  **-47**, State **+23,748**, and the deferred ledger **-272**, totaling
  **25,647**. Release-parent growth from activation is **43,555 bytes** against
  the **106,923-byte** strict allowance. The new directional observations are
  safe-late: the rolling export slope range changes to **25,647-30,425** and
  State to **23,748-28,423**, with no earlier upper endpoint.
- artifact-boundary acceptance: PASS. Assembled State is **394,731 /
  453,741 bytes**. The manifest remains **200,440 / 1,048,576 bytes**; the
  latest timed pair matches **3/3 artifacts / 339 pins** in **0.11 s / 0.09 s
  real**.
- cycle-document acceptance: PASS. The retained set is **155,170
  raw bytes / 4 paths** against **197,953 bytes**, leaving
  **42,783 bytes**. The closing v0.48 pair is **78,251 raw
  bytes** against v0.47's **76,919 bytes**. The runbook grows
  **7,029 bytes** from its **47,340-byte** authored blob. The exact
  entering-to-release-parent retained-pair transform is **-16,546 bytes** and
  is not recurring relief.
- pre-tag control acceptance: PASS at the assembled worktree. Direct local
  v0.17.15 resolution returned absent; `cycle-check` reported
  `local-tag-reconciliation=pre-tag`,
  `tag-independent-assertions=verified`, and exact release parent
  `1b01cb3fc7de6c61758a8bfb75eae4bd89e1ebef` before any tag existed.
- post-tag control at the assembled worktree: not applicable. Local v0.17.15
  resolution is absent at this pre-tag boundary, so no post-tag PASS or tag
  object is claimed in the closing tree.
- deferral acceptance: PASS. All **34/34** canonical ledger rows carry their
  latest dated v0.48 close observations; attention and retained-set
  dispositions are bound to executable measurements.
- divergence acceptance: PASS. The release parent is an exact
  **136-first-parent-commit descendant** of published main and carries no
  measured runtime-behavior or public-surface difference; the publication
  epoch remains at count **0**.
- publication acceptance: PASS. Complete origin readback measures **69 refs**,
  keeps published main and tags exact, keeps v0.17.6 plus v0.17.9-v0.17.15
  absent, and keeps the v0.48 evidence ref exact. Grant G is `not-granted`; no
  publication ref moved.
- checklist acceptance: PASS at the assembled worktree: **380 checked / 3
  retracted / 371 matched / 371 commits resolved / 9 exemptions**; v0.48 is
  **8/8 checked / 8 matched / 8 commits resolved**.
- scope acceptance: PASS. Only declared release authorities and the active
  State/runbook/progress/Architecture/canonical-ledger records move. No
  dependency, production source, public response domain, protected byte,
  fixture, observation, publisher wire, workflow, release tag, publication
  ref, entitlement, or licensing outcome moved before the pre-tag gate.
- stop conditions: none. Every accepted local, hosted, artifact, capacity,
  lifecycle, and scope gate passes.
- golden-E2E delta: **0** at **11/11**.

- cycle-ending review-export audit: closing_tree=`70524811bbddc68041f1ba6155c43c4bff00f21e`; bytes=`2953900`; audit_delta=`+17269`
