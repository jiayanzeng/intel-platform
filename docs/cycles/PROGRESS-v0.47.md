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
