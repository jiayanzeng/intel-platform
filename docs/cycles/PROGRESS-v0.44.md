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
