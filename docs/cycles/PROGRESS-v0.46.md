# PROGRESS-v0.46.md — append-only execution record

This file records v0.46 task and gate events after their implementation
commits exist. Each entry names the measured result, every applicable
acceptance criterion, the golden delta, and the real implementation commit.
Entries are append-only; corrections are new dated entries.

### 2026-08-11 · ACTIVATE — v0.46 cycle activation

- owner: Codex
- runbook: `TASKS-v0.46-EXECUTION.md`
- commit: b5f4de5bb05a5bbd3124bbdf966c88481d64b375
- declaration acceptance: PASS. The first post-activation `cycle-check`
  resolves v0.46 from `AGENTS.md` alone, reports `state=open`, verifies every
  older runbook closed, and binds the exact activation anchor. Direct origin
  readback agrees with the recorded local/remote topology.
- governed-row acceptance: PASS. All **34/34** canonical-ledger observation
  cells and all **5/5** trigger-bearing Architecture rows carry executed
  2026-08-11 v0.46 observations. No observation template remains.
- retention acceptance: PASS. The unchanged depth of two derives exactly
  v0.45-v0.46; the exact activation export reports **158 derived / 158
  exported paths / 2 retained cycles**. Their four raw files total **119,214
  bytes** against the **197,953-byte** boundary, leaving **78,739 bytes**.
- governed review-export measurement: tree=`b5f4de5bb05a5bbd3124bbdf966c88481d64b375`; bytes=`2832624`
- boundary acceptance: PASS. Runway-first reporting leaves **167,376 bytes /
  5.58% / 0.78 high-water cycles** below the ceiling; the export remains
  **263,236 bytes above** attention. Activation reduced the entering export by
  **23,388 bytes**.
- artifact acceptance: PASS. Exact activation State is **315,077 / 453,741
  bytes**. The protected manifest remains **200,440 / 1,048,576 bytes**, with
  **3/3 artifacts / 339 pins** matching in two timed **0.12 s / 0.11 s real**
  checks. Neither artifact trigger fires.
- executable acceptance: PASS. R15 derives no difference across **6 routes /
  31 status-media variants / 112 field occurrences**; the complete registered
  self-test passes **18/18 rules / 130 controls**. Clean constrained Python
  3.11.4 and 3.12.13 populations each pass **404/404** with the accepted
  Starlette warning non-fatal. Standalone golden passes **11/11**.
- control-correction acceptance: PASS. R12 now binds its governed visible
  export figure to the progress authority, and R18's planted retention anchor
  advances through v0.44 with the active retention exclusion. Focused R12
  self-test passes **1/1 rule / 67 controls** before the complete suite passes.
- grant acceptance: PASS. Grants E, G, H, J, and K were not issued. No dormant
  archive, retention-depth, publication, or compaction path executed.
- scope acceptance: PASS. No dependency, runtime source, public response
  surface, protected byte, fixture, observation, publisher wire, tag, branch,
  or remote ref moved. Exact post-commit worktree status is empty.
- stop conditions: none. An initial sandbox-confined Python attempt could not
  exercise process/socket controls and was rejected as evidence; both clean
  permission-capable lanes passed. The pre-progress `ci-local` passed every
  substantive lane and failed only its intentional append-only-progress check
  because this first entry did not yet exist.
- golden-E2E delta: **0** at **11/11**.
