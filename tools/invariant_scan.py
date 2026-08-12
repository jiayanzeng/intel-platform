#!/usr/bin/env python3
"""Execute registered static repository invariants.

The scanner reads source, config, and Git worktree text only. It never loads a
built binary, opens an archive, or touches the network.

R1 enumerates the five production store callers that rematerialize canonical
identity and rejects every other production call to that helper. Boundary and
differential tests may name alternate numeric distances, so test-only Rust is
excluded. Rust files under a ``tests`` directory, text after the conventional
``#[cfg(test)] mod tests`` boundary, and individually ``#[cfg(test)]``-gated
items are classified as test-only.
"""

from __future__ import annotations

import argparse
import ast
import contextlib
import importlib.util
import inspect
import io
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import tomllib
from dataclasses import dataclass
from itertools import product
from pathlib import Path
from typing import Callable


ROOT = Path(__file__).resolve().parents[1]
RULES_FILE = Path("config/invariant-rules.json")
STORE = Path("crates/store/src/sqlite.rs")
EXTRACT = Path("crates/extract/src/lib.rs")
VIEW = Path("crates/view/src/lib.rs")
CORE_MAIN = Path("apps/cored/src/main.rs")
AUTHORITY_FILES = (
    Path("AGENTS.md"),
    Path("docs/intel-platform-OPERATIONS.md"),
)
AUTHORITY_MARKER = re.compile(
    r"(?m)^<!-- (?P<name>[A-Z][A-Z0-9_]*_AUTHORITY):"
    r"(?P<edge>START|END) -->$"
)
TEST_MODULE = re.compile(r"(?m)^#\[cfg\(test\)\]\s*\nmod\s+tests\s*\{")
TCP_BIND = re.compile(r"\b(?:tokio::net::)?TcpListener::bind\s*\(")
CRAWLER_IDENTITY_CONSTRUCTION = re.compile(r"\bbuild_robots_cache\s*\(")
ROBOTS_CACHE_BINDING = re.compile(r"(?m)^[ \t]*let[ \t]+robots_cache[ \t]*=")
TOML_TABLE = re.compile(r"^[ \t]*\[([^\]]+)\][ \t]*(?:#.*)?$")
TEST_SUPPORT = re.compile(r"(?<![A-Za-z0-9_-])test-support(?![A-Za-z0-9_-])")
TEST_SUPPORT_FEATURE_DEFINITION = re.compile(
    r"^[ \t]*[\"']?test-support[\"']?[ \t]*="
)
RUST_FUNCTION = re.compile(
    r"(?m)^[ \t]*(?:pub(?:\([^)]*\))?[ \t]+)?"
    r"(?:async[ \t]+)?fn[ \t]+(?P<name>[A-Za-z_][A-Za-z0-9_]*)[ \t]*(?:<|\()"
)
LLM_MARKERS = (
    (
        "LLM client import",
        re.compile(
            r"(?mi)^\s*use\s+[^\n;]*(?:openai|anthropic|llm)[^\n;]*;"
        ),
    ),
    (
        "LLM/provider base-URL constant",
        re.compile(
            r"(?mi)^\s*(?:pub(?:\([^)]*\))?\s+)?(?:const|static)\s+"
            r"[A-Z0-9_]*(?:LLM|OPENAI|ANTHROPIC)[A-Z0-9_]*"
        ),
    ),
    (
        "LLM provider call",
        re.compile(
            r"(?i)api\.openai\.com|/v1/(?:chat/)?completions|"
            r"/v1/responses|\.chat_completions\s*\(|\.responses\s*\("
        ),
    ),
)
THRESHOLD_DECL = re.compile(
    r"(?m)^\s*(?:pub(?:\([^)]*\))?\s+)?const\s+"
    r"([A-Z0-9_]*(?:DEDUP|CANONICAL)[A-Z0-9_]*"
    r"(?:DISTANCE|THRESHOLD)[A-Z0-9_]*)\s*:\s*u32\s*=\s*(\d+)"
)
CANONICAL_DISTANCE_CALL = re.compile(
    r"\b(?P<name>assign_canonical_ids(?:_tx)?|"
    r"rematerialize_canonical_ids_with_distance)\s*\("
)
VIEW_DEFAULT_DISTANCE = re.compile(
    r"(?ms)impl\s+Default\s+for\s+ViewParams\s*\{.*?"
    r"dedup_max_distance:\s*(\d+)\s*,"
)
DEDUP_FEATURE_FLOOR_DECL = re.compile(
    r"(?m)^\s*(?:pub(?:\([^)]*\))?\s+)?const\s+"
    r"(DEDUP_MIN_FEATURES)\s*:\s*usize\s*=\s*(\d+)"
)
DEDUP_ELIGIBILITY_BODY = re.compile(
    r"(?ms)pub\s+fn\s+dedup_eligible\s*\("
    r"\s*left_features:\s*usize,\s*right_features:\s*usize\s*\)"
    r"\s*->\s*bool\s*\{\s*"
    r"left_features\s*>=\s*DEDUP_MIN_FEATURES\s*&&\s*"
    r"right_features\s*>=\s*DEDUP_MIN_FEATURES\s*\}"
)
DEDUP_ELIGIBILITY_CALL = re.compile(
    r"\b(?P<qualified>intel_extract::)?dedup_eligible\s*\("
)
DEDUP_IDENTITY_CALL = re.compile(
    r"\b(?P<qualified>intel_extract::)?assign_dedup_identity\s*\("
)
CANONICAL_IDENTITY_CALLERS = {
    "append_new",
    "update_document",
    "delete_document",
    "rematerialize_canonical_ids",
    "commit_harvest_page",
}
DOCUMENT_ID_HYDRATION_CALL = re.compile(
    r"(?:\.|::)\s*(?P<name>documents_by_ids(?:_in_sectors)?)\s*\("
)
PUBLIC_UNSCOPED_HYDRATION = re.compile(
    r"(?m)^[ \t]*pub(?:\([^)]*\))?[ \t]+fn[ \t]+documents_by_ids[ \t]*\("
)
PRIVATE_KEY_HEADER = re.compile(
    r"-----BEGIN (?:RSA |EC |DSA |OPENSSH )?PRIVATE KEY-----"
)
PROVIDER_KEY = re.compile(
    r"\b(?:"
    r"sk-(?:proj-|ant-)?[A-Za-z0-9_-]{20,}|"
    r"AKIA[0-9A-Z]{16}|"
    r"gh[opsu]_[A-Za-z0-9]{20,}|"
    r"xox[baprs]-[A-Za-z0-9-]{10,}|"
    r"AIza[0-9A-Za-z_-]{35}"
    r")\b"
)
AUTHORIZATION_VALUE = re.compile(
    r"(?i)\bAuthorization[\"']?\s*[:=]\s*[\"']?\s*"
    r"Bearer\s+([A-Za-z0-9._~+/\-=]{24,})"
)
RETIRED_AMENDMENT_BASENAMES = (
    "AMENDMENT-" + "r4-STEP5A-NET-FLOOR-TOOLCHAIN.md",
    "AMENDMENT-" + "v0.36-A1r2-AUTONOMY-LIFECYCLE.md",
    "AMENDMENT-" + "v0.36-A2-STEP7-AUDIT-ORDER.md",
)
RETIRED_AMENDMENT_FAMILY_PATTERN = (
    "docs/cycles/AMENDMENT-" + "{r4,v0" + ".36}-*.md"
)
DATED_CYCLE_RECORD = re.compile(
    r"^(?:TASKS|PROGRESS)-v[0-9]+(?:\.[0-9]+)*"
    r"(?:-EXECUTION)?\.md$"
)
GOVERNED_DIRECTIONAL_SERIES_PREFIX = "Governed directional series:"
GOVERNED_DIRECTIONAL_SERIES_RE = re.compile(
    r"Governed directional series: metric=`(?P<metric>[a-z]+)`; "
    r"members=`(?P<members>[^`]+)`; "
    r"window=`(?P<lower>[0-9]+)-(?P<upper>[0-9]+)`\."
)
GOVERNED_DIRECTIONAL_MEMBER_RE = re.compile(
    r"(?P<cycle>v[0-9]+(?:\.[0-9]+)*)@"
    r"(?P<stage>[a-z][a-z0-9-]*-to-[a-z][a-z0-9-]*)="
    r"(?P<value>[0-9]+)"
)
GOVERNED_ONE_STEP_CAP_PREFIX = "Governed one-step cap:"
GOVERNED_ONE_STEP_CAP_RE = re.compile(
    r"Governed one-step cap: metric=`(?P<metric>[a-z]+)`; "
    r"members=`(?P<members>[^`]+)`; "
    r"method=`(?P<method>[a-z-]+)`; "
    r"cap=`(?P<cap>[0-9]+)`; "
    r"refutes=`(?P<refutes>[a-z-]+)`; "
    r"on_refute=`(?P<on_refute>[a-z-]+)`\."
)
SECRET_ASSIGNMENT = re.compile(
    r"(?m)^\s*(?:export\s+)?"
    r"[A-Z][A-Z0-9_]*(?:API_KEY|TOKEN|SECRET|PASSWORD)"
    r"[ \t]*=[ \t]*([^\s#]+)"
)
RAW_SECRET_FIELD = re.compile(
    r"(?i)[\"'](?:api_key|access_token|refresh_token|client_secret|password)"
    r"[\"']\s*:\s*[\"']([^\"']{20,})[\"']"
)
SECRET_PLACEHOLDERS = {
    "...",
    "…",
    "change-me",
    "replace-me",
    "replace-with-your-key",
}


class ConfigError(ValueError):
    """The rule registry cannot support the claim it declares."""


@dataclass(frozen=True)
class FailBefore:
    file: str
    find: str
    replace_with: tuple[str, ...]
    expected_fail: str
    expected_file: str
    expected_anchor: str
    expected_anchor_line_offset: int


@dataclass(frozen=True)
class Rule:
    id: str
    claim: str
    source: str
    scope: str
    fail_before: tuple[FailBefore, ...]
    fail_before_note: str


@dataclass(frozen=True)
class WorkflowStep:
    job: str
    name: str
    line: int
    run_line: int | None
    run: str | None
    uses: str | None
    condition: str | None
    source: str


@dataclass(frozen=True)
class WorkflowJob:
    id: str
    line: int
    report_only: bool
    matrix: tuple[tuple[str, tuple[str, ...]], ...]
    steps: tuple[WorkflowStep, ...]


@dataclass(frozen=True)
class CheckSite:
    id: str
    file: str
    line: int
    label: str


@dataclass(frozen=True)
class CiLocalJob:
    label: str
    target: str
    line: int


@dataclass(frozen=True)
class ParityReport:
    findings: tuple[str, ...]
    local_jobs: int
    local_checks: int
    blocking_jobs: int
    hosted_checks: int
    exemptions: tuple[str, ...]
    exemption_bases: tuple[str, ...]


@dataclass(frozen=True)
class ExemptionDecision:
    basis: str
    reason: str


JOB_HEADER = re.compile(r"^  (?P<id>[A-Za-z0-9_-]+):\s*$")
STEP_HEADER = re.compile(
    r"^      - (?P<field>name|uses):\s*(?P<value>.+?)\s*$"
)
FUNCTION_HEADER = re.compile(
    r"(?m)^(?P<name>[A-Za-z_][A-Za-z0-9_]*)\(\)\s*\{\s*$"
)
CI_LOCAL_JOB_TABLE = re.compile(
    r"(?ms)^\s*cat <<'JOBS'\n(?P<body>.*?)^JOBS$"
)
CI_LOCAL_JOB_SPEC = re.compile(
    r"(?P<label>[^|\n]+)\|(?P<target>[A-Za-z_][A-Za-z0-9_]*)"
)
RUN_DISPATCH = re.compile(
    r"(?m)^\s{2}(?P<command>[a-z0-9][a-z0-9-]*)\)\s+"
    r"(?P<target>[A-Za-z_][A-Za-z0-9_]*)\b"
)
CARGO_INVOCATION = re.compile(
    r"\b(?:(?:rustup\s+run\s+(?P<rustup>[A-Za-z0-9._-]+)\s+)?"
    r"cargo(?:\s+\+(?P<plus>[A-Za-z0-9._-]+))?)\s+"
    r"(?P<verb>check|test|clippy|fmt|run)\s+"
    r"(?P<args>[^\n;&|]+)"
)
TOOLCHAIN_PROOF_CALL = re.compile(
    r"\bassert_rust_toolchain\s+[\"']?(?P<toolchain>[A-Za-z0-9._-]+)"
    r"[\"']?\s+[\"']?(?P<expected>[A-Za-z0-9._-]+)[\"']?"
)
RESIDUAL_LOCAL_CHECK_EXEMPTIONS = {
    "evidence-artifacts:verify": (
        "protected database bytes are operator-local evidence and are absent "
        "from hosted runners; hosted CI validates the manifest schema"
    ),
}
EXEMPTION_CRITERIA = {
    "report-only-job": (
        "the job declares job-level continue-on-error: true"
    ),
    "runner-setup-action": (
        "the step is an unconditional uses: action before the job's first "
        "command-bearing step"
    ),
    "constrained-python-install": (
        "the command installs the committed shell requirements under the "
        "committed constraints file"
    ),
    "receipt-attestation-persistence": (
        "the step belongs to the terminal contiguous always() block and "
        "references the canonical CI_RECEIPT_PATH"
    ),
}


def parse_ci_workflow(path: Path) -> tuple[WorkflowJob, ...]:
    """Parse the checked-in CI subset without adding a YAML dependency."""
    try:
        lines = path.read_text().splitlines()
    except OSError as error:
        raise ConfigError(f"{path}: cannot read workflow: {error}") from error
    try:
        jobs_line = next(
            index for index, line in enumerate(lines) if line == "jobs:"
        )
    except StopIteration as error:
        raise ConfigError(f"{path}: missing top-level jobs mapping") from error

    headers = [
        (index, match.group("id"))
        for index, line in enumerate(lines[jobs_line + 1 :], jobs_line + 1)
        if (match := JOB_HEADER.match(line)) is not None
    ]
    if not headers:
        raise ConfigError(f"{path}: jobs mapping contains no jobs")

    jobs: list[WorkflowJob] = []
    for position, (start, job_id) in enumerate(headers):
        end = headers[position + 1][0] if position + 1 < len(headers) else len(lines)
        block = lines[start:end]
        report_only = any(
            line == "    continue-on-error: true" for line in block
        )

        axes: list[tuple[str, tuple[str, ...]]] = []
        matrix_indent: int | None = None
        for line_number, line in enumerate(block, start=start + 1):
            if line == "      matrix:":
                matrix_indent = 6
                continue
            if matrix_indent is None:
                continue
            indent = len(line) - len(line.lstrip(" "))
            if line.strip() and indent <= matrix_indent:
                matrix_indent = None
                continue
            axis = re.match(
                r"^        (?P<name>[A-Za-z0-9_-]+):\s*(?P<values>\[.*\])\s*$",
                line,
            )
            if axis is None:
                continue
            try:
                values = json.loads(axis.group("values"))
            except json.JSONDecodeError as error:
                raise ConfigError(
                    f"{path}:{line_number}: matrix values must be a JSON-style "
                    f"inline array: {error}"
                ) from error
            if not isinstance(values, list) or not values or any(
                not isinstance(value, (str, int, float, bool))
                for value in values
            ):
                raise ConfigError(
                    f"{path}:{line_number}: matrix axis must be a non-empty "
                    "scalar array"
                )
            axes.append(
                (axis.group("name"), tuple(str(value) for value in values))
            )

        steps: list[WorkflowStep] = []
        step_starts = [
            (index, match.group("field"), match.group("value"))
            for index, line in enumerate(block)
            if (match := STEP_HEADER.match(line)) is not None
        ]
        for step_position, (relative_start, field, value) in enumerate(
            step_starts
        ):
            relative_end = (
                step_starts[step_position + 1][0]
                if step_position + 1 < len(step_starts)
                else len(block)
            )
            step_block = block[relative_start:relative_end]
            name = value if field == "name" else value
            uses = value if field == "uses" else None
            run_text: str | None = None
            run_line: int | None = None
            condition: str | None = None
            for offset, line in enumerate(step_block):
                condition_match = re.match(r"^        if:\s*(.+?)\s*$", line)
                if condition_match is not None:
                    condition = condition_match.group(1)
                scalar = re.match(r"^        run:\s*(.*?)\s*$", line)
                if scalar is None:
                    nested_uses = re.match(r"^        uses:\s*(.+?)\s*$", line)
                    if nested_uses is not None:
                        uses = nested_uses.group(1)
                    continue
                run_line = start + relative_start + offset + 1
                value_text = scalar.group(1)
                if value_text in {"|", ">"}:
                    body: list[str] = []
                    for body_line in step_block[offset + 1 :]:
                        if body_line.startswith("          "):
                            body.append(body_line[10:])
                    run_text = "\n".join(body)
                else:
                    run_text = value_text
                break
            steps.append(
                WorkflowStep(
                    job=job_id,
                    name=name,
                    line=start + relative_start + 1,
                    run_line=run_line,
                    run=run_text,
                    uses=uses,
                    condition=condition,
                    source="\n".join(step_block),
                )
            )
        jobs.append(
            WorkflowJob(
                id=job_id,
                line=start + 1,
                report_only=report_only,
                matrix=tuple(axes),
                steps=tuple(steps),
            )
        )
    return tuple(jobs)


def blocking_job_identities(
    path: Path,
) -> frozenset[tuple[str, str | None]]:
    """Derive receipt identities from non-report-only jobs and matrix values."""
    identities: set[tuple[str, str | None]] = set()
    for job in parse_ci_workflow(path):
        if job.report_only:
            continue
        if not job.matrix:
            identities.add((job.id, None))
            continue
        templates = [
            match.group("template")
            for step in job.steps
            if step.run is not None
            for match in re.finditer(
                r'"matrix"\s*:\s*"(?P<template>[^"]*\$\{\{'
                r'\s*matrix\.[^}]+\}\}[^"]*)"',
                step.run,
            )
        ]
        if len(templates) != 1:
            raise ConfigError(
                f"{path}:{job.line}: matrix job {job.id} must emit exactly "
                f"one receipt matrix template; found {len(templates)}"
            )
        names = [name for name, _values in job.matrix]
        value_sets = [values for _name, values in job.matrix]
        for combination in product(*value_sets):
            matrix = templates[0]
            for name, value in zip(names, combination):
                matrix = re.sub(
                    r"\$\{\{\s*matrix\." + re.escape(name) + r"\s*\}\}",
                    value,
                    matrix,
                )
            if "${{" in matrix:
                raise ConfigError(
                    f"{path}:{job.line}: matrix receipt template for {job.id} "
                    "contains an unresolved expression"
                )
            identities.add((job.id, matrix))
    return frozenset(identities)


def _bash_functions(text: str) -> dict[str, str]:
    lines = text.splitlines()
    functions: dict[str, str] = {}
    for match in FUNCTION_HEADER.finditer(text):
        start_line = text.count("\n", 0, match.end()) + 1
        end_line = next(
            (
                index
                for index in range(start_line, len(lines))
                if lines[index] == "}"
            ),
            None,
        )
        if end_line is None:
            raise ConfigError(f"run: unterminated function {match.group('name')}")
        functions[match.group("name")] = "\n".join(lines[start_line:end_line])
    return functions


def parse_ci_local_jobs(text: str) -> tuple[CiLocalJob, ...]:
    """Derive the executable local-CI matrix from run's sole job table."""
    functions = _bash_functions(text)
    body = functions.get("ci_local_jobs")
    if body is None:
        raise ConfigError("run: missing ci_local_jobs function")
    table = CI_LOCAL_JOB_TABLE.search(body)
    if table is None:
        raise ConfigError("run: ci_local_jobs has no parseable JOBS table")

    function_start = next(
        match.start()
        for match in FUNCTION_HEADER.finditer(text)
        if match.group("name") == "ci_local_jobs"
    )
    table_start = text.find(table.group("body"), function_start)
    jobs: list[CiLocalJob] = []
    seen_targets: set[str] = set()
    offset = table_start
    for raw_line in table.group("body").splitlines(keepends=True):
        line_text = raw_line.rstrip("\n")
        line = text.count("\n", 0, offset) + 1
        offset += len(raw_line)
        match = CI_LOCAL_JOB_SPEC.fullmatch(line_text)
        if match is None:
            raise ConfigError(f"run:{line}: malformed ci-local job specification")
        target = match.group("target")
        if target in seen_targets:
            raise ConfigError(f"run:{line}: duplicate ci-local target {target}")
        seen_targets.add(target)
        jobs.append(CiLocalJob(match.group("label"), target, line))
    if not jobs:
        raise ConfigError("run: ci_local_jobs table is empty")
    return tuple(jobs)


def _canonical_cargo_commands(text: str) -> set[str]:
    commands: set[str] = set()
    collapsed = re.sub(r"\\\n[ \t]*", " ", text)
    for match in CARGO_INVOCATION.finditer(collapsed):
        try:
            arguments = shlex.split(match.group("args"))
        except ValueError:
            continue
        retained: list[str] = []
        for token in arguments:
            if token in {"2>&1", "||", "&&"}:
                break
            if token.startswith(("$", '"$', "'$")):
                break
            retained.append(token)
        if "--example" in retained:
            example_index = retained.index("--example")
            if example_index + 1 < len(retained):
                commands.add(
                    "cargo-example:" + retained[example_index + 1]
                )
                continue
        toolchain = match.group("rustup") or match.group("plus") or "default"
        commands.add(
            "cargo:"
            + toolchain
            + ":"
            + match.group("verb")
            + ":"
            + " ".join(retained)
        )
    return commands


def _valid_toolchain_proof(body: str) -> bool:
    required = (
        'rustup run "$toolchain" cargo -V',
        'rustup run "$toolchain" rustc -vV',
        '[ "$rustc_release" != "$expected_release" ]',
        '"cargo $expected_release "*',
    )
    return all(fragment in body for fragment in required)


def _toolchain_proof_ids(text: str, proof_body: str | None = None) -> set[str]:
    body = text if proof_body is None else proof_body
    if not _valid_toolchain_proof(body):
        return set()
    return {
        "rust-toolchain-proof:"
        + match.group("toolchain")
        + "="
        + match.group("expected")
        for match in TOOLCHAIN_PROOF_CALL.finditer(text)
    }


def _direct_check_ids(text: str) -> set[str]:
    source = "\n".join(
        line for line in text.splitlines() if not line.lstrip().startswith("#")
    )
    checks = _canonical_cargo_commands(source)
    patterns = (
        ("version-check", r"tools/version_check\.py"),
        ("cycle-check", r"(?:tools\.cycle_check|tools/cycle_check\.py)"),
        ("checklist-audit", r"tools/checklist_audit\.py"),
        ("invariant-scan", r"tools/invariant_scan\.py"),
        ("deferred-audit", r"tools/audit_deferred\.py"),
        (
            "evidence-artifacts:validate",
            r"tools/evidence_artifacts\.py[^\n]*(?:validate)|"
            r"tools/evidence_artifacts\.py\s+\\\n[^\n]*validate",
        ),
        (
            "evidence-artifacts:verify",
            r"tools/evidence_artifacts\.py[^\n]*(?:\bverify\b)",
        ),
        ("python-constraints", r"tools/python_constraints\.py"),
        ("python-byte-compile", r"\bpy_compile\b"),
        ("shellcheck-presence", r"command\s+-v\s+shellcheck|shellcheck\s+--version"),
        ("shellcheck-run", r"shellcheck\s+(?:\./)?run\b"),
        ("shell-tests", r"-m\s+pytest\s+shell/tests(?:[/\s]|$)"),
        ("golden", r"tools/golden_e2e\.py"),
        ("progress-check", r"tools\.progress_check|tools/progress_check\.py"),
    )
    for check_id, pattern in patterns:
        if re.search(pattern, source):
            checks.add(check_id)
    return checks


def _function_check_ids(
    target: str,
    functions: dict[str, str],
    seen: set[str] | None = None,
) -> set[str]:
    visited = set() if seen is None else set(seen)
    if target in visited or target not in functions:
        return set()
    visited.add(target)
    body = functions[target]
    checks = _direct_check_ids(body)
    checks.update(
        _toolchain_proof_ids(body, functions.get("assert_rust_toolchain"))
    )
    for line in body.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        for candidate in functions:
            if re.search(r"\b" + re.escape(candidate) + r"\b", stripped):
                checks.update(
                    _function_check_ids(candidate, functions, visited)
                )
    return checks


def _workflow_step_check_ids(
    step: WorkflowStep,
    functions: dict[str, str],
    dispatch: dict[str, str],
) -> set[str]:
    if step.run is None:
        return set()
    checks = _direct_check_ids(step.run)
    checks.update(_toolchain_proof_ids(step.run))
    for command in re.findall(r"(?:^|\s)\./run\s+([a-z0-9-]+)", step.run):
        target = dispatch.get(command)
        if target is not None:
            checks.update(_function_check_ids(target, functions))
    return checks


def _cargo_toolchains(check_ids: set[str]) -> set[str]:
    return {
        check_id.split(":", 3)[1]
        for check_id in check_ids
        if check_id.startswith("cargo:")
    }


def _declared_job_toolchains(job: WorkflowJob) -> set[str]:
    return {
        match.group("toolchain")
        for step in job.steps
        for match in re.finditer(
            r"(?m)^\s*toolchain:\s*[\"']?(?P<toolchain>[A-Za-z0-9._-]+)",
            step.source,
        )
    }


def _normalized_toolchain(value: str) -> tuple[int, ...] | str:
    if re.fullmatch(r"\d+(?:\.\d+){1,2}", value):
        parts = [int(part) for part in value.split(".")]
        while len(parts) < 3:
            parts.append(0)
        return tuple(parts)
    return value


def _receipt_persistence_indices(job: WorkflowJob) -> frozenset[int]:
    indices: set[int] = set()
    for index in range(len(job.steps) - 1, -1, -1):
        step = job.steps[index]
        if (
            step.condition
            not in {
                "always()",
                "always() && inputs.publish_evidence == true",
            }
            or "CI_RECEIPT_PATH" not in step.source
        ):
            break
        indices.add(index)
    return frozenset(indices)


def _is_constrained_python_install(step: WorkflowStep) -> bool:
    if step.run is None:
        return False
    collapsed = " ".join(step.run.split())
    return bool(
        re.fullmatch(
            r"pip install -c shell/constraints\.txt "
            r"-r shell/requirements\.txt",
            collapsed,
        )
    )


def _hosted_step_exemption(
    job: WorkflowJob,
    index: int,
) -> ExemptionDecision | None:
    step = job.steps[index]
    receipt_indices = _receipt_persistence_indices(job)
    if index in receipt_indices:
        basis = "receipt-attestation-persistence"
    else:
        first_command = next(
            (
                position
                for position, candidate in enumerate(job.steps)
                if candidate.run is not None
            ),
            len(job.steps),
        )
        if (
            step.uses is not None
            and step.condition is None
            and index < first_command
        ):
            basis = "runner-setup-action"
        elif _is_constrained_python_install(step):
            basis = "constrained-python-install"
        else:
            return None
    return ExemptionDecision(basis, EXEMPTION_CRITERIA[basis])


def r10_report(root: Path) -> ParityReport:
    run_path = root / "run"
    workflow_path = root / ".github" / "workflows" / "ci.yml"
    try:
        run_text = run_path.read_text()
        functions = _bash_functions(run_text)
        workflow = parse_ci_workflow(workflow_path)
        toolchain_file = tomllib.loads((root / "rust-toolchain.toml").read_text())
        pinned_toolchain = str(toolchain_file["toolchain"]["channel"])
    except (OSError, ConfigError) as error:
        return ParityReport(
            findings=(f"run:1: cannot derive CI parity scope: {error}",),
            local_jobs=0,
            local_checks=0,
            blocking_jobs=0,
            hosted_checks=0,
            exemptions=(),
            exemption_bases=(),
        )
    dispatch = {
        match.group("command"): match.group("target")
        for match in RUN_DISPATCH.finditer(run_text)
    }

    findings: list[str] = []
    local_sites: list[CheckSite] = []
    try:
        local_jobs = parse_ci_local_jobs(run_text)
    except ConfigError as error:
        return ParityReport(
            findings=(f"run:1: cannot derive CI parity scope: {error}",),
            local_jobs=0,
            local_checks=0,
            blocking_jobs=0,
            hosted_checks=0,
            exemptions=(),
            exemption_bases=(),
        )
    for job in local_jobs:
        check_ids = _function_check_ids(job.target, functions)
        if not check_ids:
            findings.append(
                f"run:{job.line}: local ci-local check {job.label!r} target "
                f"{job.target} is unclassified"
            )
            continue
        for toolchain in sorted(_cargo_toolchains(check_ids) - {"default"}):
            proof_id = f"rust-toolchain-proof:{toolchain}={toolchain}"
            if proof_id not in check_ids:
                findings.append(
                    f"run:{job.line}: local floor lane {job.label!r} selects "
                    f"{toolchain} without an effective cargo/rustc version proof"
                )
        local_sites.extend(
            CheckSite(check_id, "run", job.line, job.label)
            for check_id in sorted(check_ids)
        )

    exemptions: list[str] = []
    exemption_bases: list[str] = []
    hosted_sites: list[CheckSite] = []
    blocking_jobs = 0
    for job in workflow:
        if job.report_only:
            basis = "report-only-job"
            exemptions.append(
                f".github/workflows/ci.yml:{job.line}: hosted job {job.id}: "
                f"{EXEMPTION_CRITERIA[basis]}"
            )
            exemption_bases.append(basis)
            continue
        blocking_jobs += 1
        job_checks = 0
        job_check_ids: set[str] = set()
        job_check_sites: list[CheckSite] = []
        for index, step in enumerate(job.steps):
            decision = _hosted_step_exemption(job, index)
            if decision is not None:
                exemptions.append(
                    f".github/workflows/ci.yml:{step.line}: hosted step "
                    f"{job.id}/{step.name}: {decision.reason}"
                )
                exemption_bases.append(decision.basis)
                continue
            check_ids = _workflow_step_check_ids(step, functions, dispatch)
            if not check_ids:
                findings.append(
                    f".github/workflows/ci.yml:{step.run_line or step.line}: "
                    f"blocking hosted step {job.id}/{step.name!r} is "
                    "unclassified and not exempt"
                )
                continue
            job_checks += len(check_ids)
            sites = [
                CheckSite(
                    check_id,
                    ".github/workflows/ci.yml",
                    step.run_line or step.line,
                    f"{job.id}/{step.name}",
                )
                for check_id in sorted(check_ids)
            ]
            job_check_ids.update(check_ids)
            job_check_sites.extend(sites)
            hosted_sites.extend(sites)
        declared_toolchains = _declared_job_toolchains(job)
        shadowing_inputs = sorted(
            toolchain
            for toolchain in declared_toolchains
            if _normalized_toolchain(toolchain)
            != _normalized_toolchain(pinned_toolchain)
        )
        if shadowing_inputs:
            for site in job_check_sites:
                if site.id.startswith("cargo:default:"):
                    findings.append(
                        f"{site.file}:{site.line}: hosted job {job.id} runs "
                        "unqualified cargo under shadowed toolchain input "
                        f"{', '.join(shadowing_inputs)}; rust-toolchain.toml "
                        f"selects {pinned_toolchain}"
                    )
        selected_toolchains = sorted(
            _cargo_toolchains(job_check_ids) - {"default"}
        )
        for toolchain in selected_toolchains:
            if toolchain not in declared_toolchains:
                installed = ", ".join(sorted(declared_toolchains)) or "<none>"
                findings.append(
                    f".github/workflows/ci.yml:{job.line}: blocking hosted "
                    f"floor lane {job.id!r} selects toolchain {toolchain} but "
                    f"action installs {installed}"
                )
            proof_id = f"rust-toolchain-proof:{toolchain}={toolchain}"
            if proof_id not in job_check_ids:
                findings.append(
                    f".github/workflows/ci.yml:{job.line}: blocking hosted "
                    f"floor lane {job.id!r} selects {toolchain} without an "
                    "effective cargo/rustc version proof"
                )
        if job_checks == 0:
            findings.append(
                f".github/workflows/ci.yml:{job.line}: blocking hosted job "
                f"{job.id} contains no parity-covered check"
            )

    local_by_id: dict[str, CheckSite] = {}
    for site in local_sites:
        local_by_id.setdefault(site.id, site)
    hosted_by_id: dict[str, CheckSite] = {}
    for site in hosted_sites:
        hosted_by_id.setdefault(site.id, site)

    for check_id in sorted(set(local_by_id) - set(hosted_by_id)):
        site = local_by_id[check_id]
        reason = RESIDUAL_LOCAL_CHECK_EXEMPTIONS.get(check_id)
        if reason is not None:
            exemptions.append(
                f"{site.file}:{site.line}: local check {site.label}: {reason}"
            )
            exemption_bases.append(f"named-local-check:{check_id}")
            continue
        findings.append(
            f"{site.file}:{site.line}: local check {site.label!r} "
            f"({check_id}) has no blocking hosted counterpart"
        )
    for check_id in sorted(set(hosted_by_id) - set(local_by_id)):
        site = hosted_by_id[check_id]
        findings.append(
            f"{site.file}:{site.line}: blocking hosted check {site.label!r} "
            f"({check_id}) has no local ci-local counterpart"
        )

    return ParityReport(
        findings=tuple(findings),
        local_jobs=len(local_jobs),
        local_checks=len(local_by_id),
        blocking_jobs=blocking_jobs,
        hosted_checks=len(hosted_by_id),
        exemptions=tuple(exemptions),
        exemption_bases=tuple(exemption_bases),
    )


def r10_findings(root: Path) -> list[str]:
    return list(r10_report(root).findings)


def production_text(path: Path, text: str) -> str:
    """Return the production portion covered by the Rust rules."""
    if "tests" in path.parts:
        return ""
    boundary = TEST_MODULE.search(text)
    return text if boundary is None else text[: boundary.start()]


def rust_files(root: Path, base: Path | None = None) -> list[Path]:
    search_root = root if base is None else root / base
    if not search_root.is_dir():
        return []
    return sorted(
        path
        for path in search_root.rglob("*.rs")
        if ".git" not in path.parts and "target" not in path.parts
    )


def location(root: Path, path: Path, text: str, offset: int) -> str:
    line = text.count("\n", 0, offset) + 1
    return f"{path.relative_to(root)}:{line}"


def tracked_texts(root: Path) -> list[tuple[Path, str]]:
    result = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z"],
        check=False,
        capture_output=True,
    )
    if result.returncode != 0:
        message = result.stderr.decode(errors="replace").strip()
        raise ConfigError(f"git ls-files failed for {root}: {message}")

    tracked: list[tuple[Path, str]] = []
    for raw_path in result.stdout.split(b"\0"):
        if not raw_path:
            continue
        relative = Path(raw_path.decode())
        path = root / relative
        try:
            payload = path.read_bytes()
        except OSError as error:
            raise ConfigError(f"{relative}: {error}") from error
        if b"\0" in payload:
            continue
        try:
            text = payload.decode()
        except UnicodeDecodeError:
            continue
        tracked.append((path, text))
    return tracked


def _enclosing_function(
    text: str,
    offset: int,
) -> re.Match[str] | None:
    declarations = list(RUST_FUNCTION.finditer(text, 0, offset))
    return declarations[-1] if declarations else None


def r1_findings(root: Path) -> list[str]:
    findings: list[str] = []
    expected = {
        (STORE, caller, "assign_canonical_ids_tx")
        for caller in CANONICAL_IDENTITY_CALLERS
    }
    seen = {site: 0 for site in expected}

    for path in rust_files(root):
        relative = path.relative_to(root)
        text = production_text(relative, path.read_text())
        for match, _token in _canonical_distance_calls(text):
            declaration = _enclosing_function(text, match.start())
            caller = (
                declaration.group("name")
                if declaration is not None
                else "<module>"
            )
            site = (relative, caller, match.group("name"))
            if site in expected and seen[site] == 0:
                seen[site] += 1
                continue
            findings.append(
                f"{location(root, path, text, match.start())}: canonical "
                "identity helper call is outside the production caller "
                f"allow-list; found {match.group('name')} in {caller}"
            )

    store_text = production_text(STORE, (root / STORE).read_text())
    store_declarations = {
        match.group("name"): match for match in RUST_FUNCTION.finditer(store_text)
    }
    for site, count in sorted(seen.items(), key=lambda item: item[0][1]):
        _path, caller, helper = site
        if count == 1:
            continue
        declaration = store_declarations.get(caller)
        if declaration is None:
            findings.append(
                f"{STORE}:1: expected production caller {caller} is absent"
            )
            continue
        findings.append(
            f"{location(root, root / STORE, store_text, declaration.start())}: "
            f"expected exactly one {helper} call in production caller {caller}; "
            f"found {count}"
        )
    return findings


def r2_findings(root: Path) -> list[str]:
    findings: list[str] = []
    matches: list[tuple[Path, str, re.Match[str]]] = []
    for path in rust_files(root):
        text = production_text(path.relative_to(root), path.read_text())
        matches.extend((path, text, match) for match in TCP_BIND.finditer(text))

    expected = (root / CORE_MAIN).resolve()
    for path, text, match in matches:
        allowed = (
            path.resolve() == expected
            and text.startswith(
                "tokio::net::TcpListener::bind(&bind_addresses[..])",
                match.start(),
            )
        )
        if not allowed:
            findings.append(
                f"{location(root, path, text, match.start())}: "
                "TcpListener bind outside the validated bind_addresses path"
            )

    main = (root / CORE_MAIN).read_text()
    production = production_text(CORE_MAIN, main)
    expected_call = "tokio::net::TcpListener::bind(&bind_addresses[..])"
    validation = "loopback_only(&bind)"
    if production.count(expected_call) != 1:
        findings.append(
            f"{CORE_MAIN}: expected exactly one validated TcpListener bind"
        )
    if production.count(validation) != 1:
        findings.append(
            f"{CORE_MAIN}: expected exactly one loopback_only validation"
        )
    if (
        expected_call in production
        and validation in production
        and production.index(validation) > production.index(expected_call)
    ):
        findings.append(f"{CORE_MAIN}: loopback validation occurs after bind")
    if len(matches) != 1:
        findings.append(
            f"production Rust contains {len(matches)} TcpListener binds; expected 1"
        )
    return findings


def r3_findings(root: Path) -> list[str]:
    findings: list[str] = []
    for path in rust_files(root, Path("crates")):
        text = production_text(path.relative_to(root), path.read_text())
        for label, pattern in LLM_MARKERS:
            for match in pattern.finditer(text):
                findings.append(
                    f"{location(root, path, text, match.start())}: {label}"
                )
    return findings


def r4_findings(root: Path) -> list[str]:
    findings: list[str] = []
    for path, text in tracked_texts(root):
        relative = path.relative_to(root)
        name = relative.name
        if name == ".env" or (
            name.startswith(".env.") and name != ".env.example"
        ):
            findings.append(f"{relative}: tracked secret-bearing environment file")

        patterns = (
            ("private-key header", PRIVATE_KEY_HEADER),
            ("provider-key-shaped value", PROVIDER_KEY),
            ("concrete Authorization bearer value", AUTHORIZATION_VALUE),
            ("raw secret-bearing response field", RAW_SECRET_FIELD),
        )
        for label, pattern in patterns:
            for match in pattern.finditer(text):
                findings.append(
                    f"{location(root, path, text, match.start())}: {label}"
                )

        for match in SECRET_ASSIGNMENT.finditer(text):
            value = match.group(1).strip("\"'")
            if (
                not value
                or value in SECRET_PLACEHOLDERS
                or "…" in value
                or "..." in value
                or value.startswith(("$", "<", "os.environ"))
            ):
                continue
            findings.append(
                f"{location(root, path, text, match.start())}: "
                "non-placeholder secret assignment"
            )
    return findings


def _matching_paren(text: str, open_offset: int) -> int | None:
    depth = 0
    quote: str | None = None
    escaped = False
    for offset in range(open_offset, len(text)):
        char = text[offset]
        if quote is not None:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == quote:
                quote = None
            continue
        if char in {'"', "'"}:
            quote = char
        elif char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
            if depth == 0:
                return offset
    return None


def _top_level_arguments(arguments: str) -> list[str]:
    parts: list[str] = []
    start = 0
    depths = {"(": 0, "[": 0, "{": 0}
    closing = {")": "(", "]": "[", "}": "{"}
    quote: str | None = None
    escaped = False
    for offset, char in enumerate(arguments):
        if quote is not None:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == quote:
                quote = None
            continue
        if char in {'"', "'"}:
            quote = char
        elif char in depths:
            depths[char] += 1
        elif char in closing:
            opener = closing[char]
            depths[opener] = max(0, depths[opener] - 1)
        elif char == "," and all(depth == 0 for depth in depths.values()):
            parts.append(arguments[start:offset].strip())
            start = offset + 1
    parts.append(arguments[start:].strip())
    return parts


def _cfg_test_item_ranges(text: str) -> list[tuple[int, int]]:
    ranges: list[tuple[int, int]] = []
    marker = re.compile(r"(?m)^[ \t]*#\[cfg\(test\)\][ \t]*\n")
    for match in marker.finditer(text):
        brace = text.find("{", match.end())
        if brace == -1:
            continue
        depth = 0
        for offset in range(brace, len(text)):
            if text[offset] == "{":
                depth += 1
            elif text[offset] == "}":
                depth -= 1
                if depth == 0:
                    ranges.append((match.start(), offset + 1))
                    break
    return ranges


def _inside_ranges(offset: int, ranges: list[tuple[int, int]]) -> bool:
    return any(start <= offset < end for start, end in ranges)


def _canonical_distance_calls(
    text: str,
) -> list[tuple[re.Match[str], str]]:
    calls: list[tuple[re.Match[str], str]] = []
    test_ranges = _cfg_test_item_ranges(text)
    for match in CANONICAL_DISTANCE_CALL.finditer(text):
        if _inside_ranges(match.start(), test_ranges):
            continue
        prefix = text[max(0, match.start() - 32) : match.start()]
        if re.search(r"\bfn\s*$", prefix):
            continue
        close = _matching_paren(text, match.end() - 1)
        if close is None:
            calls.append((match, "<unclosed call>"))
            continue
        arguments = _top_level_arguments(text[match.end() : close])
        distance_index = (
            1 if match.group("name") == "assign_canonical_ids_tx" else 0
        )
        token = (
            arguments[distance_index]
            if distance_index < len(arguments) and arguments[distance_index]
            else "<missing>"
        )
        calls.append((match, token))
    return calls


def r5_findings(root: Path) -> list[str]:
    findings: list[str] = []
    declarations: list[tuple[Path, str, re.Match[str]]] = []
    feature_floors: list[tuple[Path, str, re.Match[str]]] = []
    eligibility_calls: list[tuple[Path, str, re.Match[str], str]] = []
    for path in rust_files(root):
        text = production_text(path.relative_to(root), path.read_text())
        declarations.extend(
            (path, text, match) for match in THRESHOLD_DECL.finditer(text)
        )
        feature_floors.extend(
            (path, text, match)
            for match in DEDUP_FEATURE_FLOOR_DECL.finditer(text)
        )
        for match in DEDUP_ELIGIBILITY_CALL.finditer(text):
            prefix = text[max(0, match.start() - 32) : match.start()]
            if re.search(r"\bfn\s*$", prefix):
                continue
            declaration = _enclosing_function(text, match.start())
            caller = (
                declaration.group("name")
                if declaration is not None
                else "<module>"
            )
            eligibility_calls.append((path, text, match, caller))
        for match, token in _canonical_distance_calls(text):
            if token != "DEDUP_MAX_DISTANCE":
                findings.append(
                    f"{location(root, path, text, match.start())}: "
                    f"{match.group('name')} distance argument must be "
                    f"DEDUP_MAX_DISTANCE; found {token}"
                )

    expected = [
        item
        for item in declarations
        if item[0].resolve() == (root / STORE).resolve()
        and item[2].group(1) == "DEDUP_MAX_DISTANCE"
    ]
    if len(expected) != 1:
        findings.append(
            f"{STORE}: expected one private DEDUP_MAX_DISTANCE: u32 declaration"
        )
    for path, text, match in declarations:
        if (
            path.resolve() != (root / STORE).resolve()
            or match.group(1) != "DEDUP_MAX_DISTANCE"
        ):
            findings.append(
                f"{location(root, path, text, match.start())}: second "
                f"canonical-distance constant {match.group(1)}={match.group(2)}"
            )
    if len(declarations) != 1:
        findings.append(
            "production Rust contains "
            f"{len(declarations)} DEDUP/CANONICAL distance constants; expected 1"
        )
    view_path = root / VIEW
    view_text = production_text(VIEW, view_path.read_text())
    view_defaults = list(VIEW_DEFAULT_DISTANCE.finditer(view_text))
    if len(view_defaults) != 1:
        findings.append(
            f"{VIEW}: expected one ViewParams default dedup_max_distance"
        )
    if len(expected) == 1 and len(view_defaults) == 1:
        store_value = expected[0][2].group(2)
        view_value = view_defaults[0].group(1)
        if store_value != view_value:
            findings.append(
                f"{location(root, view_path, view_text, view_defaults[0].start(1))}: "
                f"view default dedup_max_distance={view_value} differs from "
                f"store DEDUP_MAX_DISTANCE={store_value}"
            )

    extract_path = root / EXTRACT
    extract_text = production_text(EXTRACT, extract_path.read_text())
    expected_floor = [
        item
        for item in feature_floors
        if item[0].resolve() == extract_path.resolve()
    ]
    if len(expected_floor) != 1:
        findings.append(
            f"{EXTRACT}:24: expected one public DEDUP_MIN_FEATURES: usize declaration"
        )
    for path, text, match in feature_floors:
        if path.resolve() != extract_path.resolve():
            findings.append(
                f"{location(root, path, text, match.start())}: second "
                f"DEDUP_MIN_FEATURES declaration={match.group(2)}"
            )
    if len(feature_floors) != 1:
        findings.append(
            f"{EXTRACT}:24: production Rust contains {len(feature_floors)} "
            "DEDUP_MIN_FEATURES declarations; expected 1"
        )
    if len(expected_floor) == 1 and expected_floor[0][2].group(2) != "26":
        path, text, match = expected_floor[0]
        findings.append(
            f"{location(root, path, text, match.start(2))}: "
            f"DEDUP_MIN_FEATURES={match.group(2)} differs from measured floor 26"
        )

    guard_bodies = list(DEDUP_ELIGIBILITY_BODY.finditer(extract_text))
    if len(guard_bodies) != 1:
        guard_definition = next(
            (
                declaration
                for declaration in RUST_FUNCTION.finditer(extract_text)
                if declaration.group("name") == "dedup_eligible"
            ),
            None,
        )
        guard_line = (
            location(root, extract_path, extract_text, guard_definition.start())
            if guard_definition is not None
            else f"{EXTRACT}:58"
        )
        findings.append(
            f"{guard_line}: dedup_eligible must compare both feature counts "
            "to DEDUP_MIN_FEATURES"
        )

    expected_eligibility_sites = {
        (EXTRACT, "assign_dedup_identity", False),
    }
    seen_eligibility_sites: set[tuple[Path, str, bool]] = set()
    for path, text, match, caller in eligibility_calls:
        site = (
            path.relative_to(root),
            caller,
            match.group("qualified") is not None,
        )
        if site not in expected_eligibility_sites:
            findings.append(
                f"{location(root, path, text, match.start())}: unexpected "
                f"dedup_eligible call in {caller}"
            )
        seen_eligibility_sites.add(site)
    for relative, caller, qualified in sorted(
        expected_eligibility_sites - seen_eligibility_sites,
        key=lambda item: (str(item[0]), item[1], item[2]),
    ):
        path = root / relative
        text = production_text(relative, path.read_text())
        declaration = next(
            (
                item
                for item in RUST_FUNCTION.finditer(text)
                if item.group("name") == caller
            ),
            None,
        )
        line = (
            location(root, path, text, declaration.start())
            if declaration is not None
            else f"{relative}:1"
        )
        qualification = "intel_extract::" if qualified else ""
        findings.append(
            f"{line}: {caller} must call {qualification}dedup_eligible"
        )
    return findings


def _authority_blocks(
    relative: Path, text: str, names: set[str]
) -> tuple[dict[str, str], list[str]]:
    blocks: dict[str, str] = {}
    findings: list[str] = []
    for name in sorted(names):
        start_marker = f"<!-- {name}:START -->"
        end_marker = f"<!-- {name}:END -->"
        start_count = text.count(start_marker)
        end_count = text.count(end_marker)
        if start_count != 1 or end_count != 1:
            marker_position = (
                text.find(start_marker)
                if start_count > 0
                else text.find(end_marker)
            )
            marker_line = (
                text.count("\n", 0, marker_position) + 1
                if marker_position >= 0
                else 1
            )
            findings.append(
                f"{relative}:{marker_line}: authority block {name} expected "
                f"exactly one START and END; found START={start_count} "
                f"END={end_count}"
            )
            continue
        start = text.index(start_marker)
        end_start = text.index(end_marker)
        if end_start <= start:
            findings.append(
                f"{relative}: authority block {name} END must follow START"
            )
            continue
        blocks[name] = text[start : end_start + len(end_marker)]
    return blocks, findings


def r6_findings(root: Path) -> list[str]:
    findings: list[str] = []
    texts: dict[Path, str] = {}
    for relative in AUTHORITY_FILES:
        try:
            texts[relative] = (root / relative).read_text()
        except OSError as error:
            findings.append(
                f"{relative}: cannot read marker-delimited authority blocks: "
                f"{error}"
            )
    if len(texts) != len(AUTHORITY_FILES):
        return findings

    names = {
        match.group("name")
        for text in texts.values()
        for match in AUTHORITY_MARKER.finditer(text)
    }
    if not names:
        return [
            "AGENTS.md and docs/intel-platform-OPERATIONS.md: expected at least "
            "one marker-delimited authority block"
        ]

    blocks_by_file: dict[Path, dict[str, str]] = {}
    for relative in AUTHORITY_FILES:
        blocks, errors = _authority_blocks(relative, texts[relative], names)
        blocks_by_file[relative] = blocks
        findings.extend(errors)

    reference_file = AUTHORITY_FILES[0]
    reference_blocks = blocks_by_file[reference_file]
    for name in sorted(names):
        if name not in reference_blocks:
            continue
        reference = reference_blocks[name]
        for relative in AUTHORITY_FILES[1:]:
            candidate = blocks_by_file[relative].get(name)
            if candidate is not None and candidate != reference:
                reference_lines = reference.splitlines()
                candidate_lines = candidate.splitlines()
                difference = next(
                    (
                        index
                        for index in range(
                            max(len(reference_lines), len(candidate_lines))
                        )
                        if (
                            index >= len(reference_lines)
                            or index >= len(candidate_lines)
                            or reference_lines[index] != candidate_lines[index]
                        )
                    ),
                    0,
                )
                start_marker = f"<!-- {name}:START -->"
                text = texts[relative]
                block_line = text.count("\n", 0, text.index(start_marker)) + 1
                findings.append(
                    f"{relative}:{block_line + difference}: authority block "
                    f"{name} differs from {reference_file}"
                )
    return findings


def r7_findings(root: Path) -> list[str]:
    findings: list[str] = []
    store = (root / STORE).resolve()
    for path in rust_files(root):
        if path.resolve() == store:
            continue
        text = production_text(path.relative_to(root), path.read_text())
        for match in DOCUMENT_ID_HYDRATION_CALL.finditer(text):
            if match.group("name") != "documents_by_ids_in_sectors":
                findings.append(
                    f"{location(root, path, text, match.start())}: "
                    "production document hydration must call "
                    "documents_by_ids_in_sectors; found "
                    f"{match.group('name')}"
                )

    store_text = (root / STORE).read_text()
    for match in PUBLIC_UNSCOPED_HYDRATION.finditer(store_text):
        findings.append(
            f"{location(root, root / STORE, store_text, match.start())}: "
            "documents_by_ids must not be public"
        )
    return findings


def r8_findings(root: Path) -> list[str]:
    path = root / CORE_MAIN
    text = production_text(CORE_MAIN, path.read_text())
    main_declarations = [
        match
        for match in RUST_FUNCTION.finditer(text)
        if match.group("name") == "main"
    ]
    if len(main_declarations) != 1:
        return [
            f"{CORE_MAIN}:1: expected exactly one production main function; "
            f"found {len(main_declarations)}"
        ]

    main_start = main_declarations[0].start()
    main_text = text[main_start:]
    identity_calls = list(CRAWLER_IDENTITY_CONSTRUCTION.finditer(main_text))
    bind_calls = list(TCP_BIND.finditer(main_text))
    findings: list[str] = []

    if len(identity_calls) != 1:
        if len(identity_calls) == 0:
            binding = ROBOTS_CACHE_BINDING.search(main_text)
            offset = binding.start() if binding is not None else 0
        else:
            offset = identity_calls[1].start()
        findings.append(
            f"{location(root, path, text, main_start + offset)}: expected "
            "exactly one build_robots_cache call in production main; "
            f"found {len(identity_calls)}"
        )

    if len(bind_calls) != 1:
        offset = bind_calls[0].start() if bind_calls else 0
        findings.append(
            f"{location(root, path, text, main_start + offset)}: production "
            f"main contains {len(bind_calls)} TcpListener::bind calls; "
            "expected exactly one"
        )

    if (
        identity_calls
        and bind_calls
        and bind_calls[0].start() < identity_calls[0].start()
    ):
        findings.append(
            f"{location(root, path, text, main_start + bind_calls[0].start())}: "
            "TcpListener::bind occurs before build_robots_cache"
        )
    return findings


def _workspace_manifests(root: Path) -> list[Path]:
    workspace_manifest = root / "Cargo.toml"
    try:
        workspace = tomllib.loads(workspace_manifest.read_text())
        members = workspace["workspace"]["members"]
    except (OSError, tomllib.TOMLDecodeError, KeyError, TypeError) as error:
        raise ConfigError(f"Cargo.toml: cannot enumerate workspace: {error}") from error
    if not isinstance(members, list) or any(
        not isinstance(member, str) for member in members
    ):
        raise ConfigError("Cargo.toml: workspace.members must be a string array")
    return [workspace_manifest, *(root / member / "Cargo.toml" for member in members)]


def r9_findings(root: Path) -> list[str]:
    findings: list[str] = []
    for path in _workspace_manifests(root):
        relative = path.relative_to(root)
        try:
            text = path.read_text()
            tomllib.loads(text)
        except (OSError, tomllib.TOMLDecodeError) as error:
            raise ConfigError(f"{relative}: cannot parse workspace manifest: {error}") from error

        section = ""
        for line_number, line in enumerate(text.splitlines(), start=1):
            table = TOML_TABLE.match(line)
            if table is not None:
                section = table.group(1).strip()
                continue
            if line.lstrip().startswith("#") or TEST_SUPPORT.search(line) is None:
                continue

            allowed_dev_edge = section == "dev-dependencies" or section.endswith(
                ".dev-dependencies"
            )
            feature_definition = TEST_SUPPORT_FEATURE_DEFINITION.match(line)
            allowed_feature_definition = (
                section == "features"
                and feature_definition is not None
                and TEST_SUPPORT.search(line[feature_definition.end() :]) is None
            )
            if allowed_dev_edge or allowed_feature_definition:
                continue
            findings.append(
                f"{relative}:{line_number}: test-support is enabled outside "
                f"[dev-dependencies]; found section [{section or '<root>'}]"
            )
    return findings


CORE_OWNED_CONFIG_REFERENCES = {
    "config/core.json",
    "config/entities.json",
    "CORE_CONFIG",
    "CORE_ENTITIES",
}
PYTHON_READ_METHODS = {"open", "read_bytes", "read_text"}


def _core_owned_config_reference(node: ast.AST | None) -> str | None:
    if node is None:
        return None
    for child in ast.walk(node):
        if (
            isinstance(child, ast.Constant)
            and isinstance(child.value, str)
            and child.value in CORE_OWNED_CONFIG_REFERENCES
        ):
            return child.value
    return None


def _assigned_names(node: ast.Assign | ast.AnnAssign | ast.NamedExpr) -> set[str]:
    if isinstance(node, ast.Assign):
        targets = node.targets
    else:
        targets = [node.target]
    return {
        target.id
        for target in targets
        if isinstance(target, ast.Name)
    }


def r11_findings(root: Path) -> list[str]:
    """Reject production shell filesystem reads sourced from core config."""
    findings: list[str] = []
    shell_root = root / "shell" / "intel_shell"
    for path in sorted(shell_root.glob("*.py")):
        relative = path.relative_to(root)
        try:
            text = path.read_text()
            tree = ast.parse(text, filename=str(relative))
        except (OSError, SyntaxError) as error:
            raise ConfigError(f"{relative}: cannot parse production shell: {error}") from error

        tainted: dict[str, str] = {}
        assignments = [
            node
            for node in ast.walk(tree)
            if isinstance(node, (ast.Assign, ast.AnnAssign, ast.NamedExpr))
        ]
        changed = True
        while changed:
            changed = False
            for assignment in assignments:
                value = assignment.value
                reference = _core_owned_config_reference(value)
                if reference is None and value is not None:
                    reference = next(
                        (
                            tainted[child.id]
                            for child in ast.walk(value)
                            if isinstance(child, ast.Name) and child.id in tainted
                        ),
                        None,
                    )
                if reference is None:
                    continue
                for name in _assigned_names(assignment):
                    if tainted.get(name) != reference:
                        tainted[name] = reference
                        changed = True

        for call in (node for node in ast.walk(tree) if isinstance(node, ast.Call)):
            if isinstance(call.func, ast.Name):
                is_read = call.func.id == "open"
            elif isinstance(call.func, ast.Attribute):
                is_read = call.func.attr in PYTHON_READ_METHODS
            else:
                is_read = False
            if not is_read:
                continue

            reference = _core_owned_config_reference(call)
            if reference is None:
                reference = next(
                    (
                        tainted[child.id]
                        for child in ast.walk(call)
                        if isinstance(child, ast.Name) and child.id in tainted
                    ),
                    None,
                )
            if reference is not None:
                findings.append(
                    f'{relative}:{call.lineno}: production shell reads core-owned '
                    f'configuration "{reference}" directly'
                )
    return findings


PUBLICATION_CONTROL_MARKERS = {
    "publication-state-file-admission": (
        "Invariant R12 control site: publication-family admission gate."
    ),
    "publication-header-admission": (
        "Invariant R12 control site: publication-family admission gate."
    ),
    "publication-header-shape-admission": (
        "Invariant R12 control site: publication-family admission gate."
    ),
    "publication-release-selection": (
        "Invariant R12 control site: newest closed release selection."
    ),
    "tagged-closing-protocol": (
        "Invariant R12 control site: tagged-closing protocol."
    ),
    "tag-type": (
        "Invariant R12 control site: annotated closing-tag type."
    ),
    "tagged-closing-parent": (
        "Invariant R12 control site: tagged-closing parent agreement."
    ),
    "tagged-closing-tree": (
        "Invariant R12 control site: tagged-closing tree agreement."
    ),
    "pre-tag-record": (
        "Invariant R12 control site: tagged-closing pre-tag record admission."
    ),
    "pre-tag-publication": (
        "Invariant R12 control site: tagged-closing pre-tag publication gate."
    ),
    "withheld-record": (
        "Invariant R12 control site: withheld-release record admission."
    ),
    "withheld-pending": (
        "Invariant R12 control site: withheld-pending contradiction."
    ),
    "withheld-hosted-record": (
        "Invariant R12 control site: hosted withheld-tag admission."
    ),
    "withheld-hosted-publication": (
        "Invariant R12 control site: hosted withheld publication admission."
    ),
    "origin-main": "Invariant R12 control site: origin-main prohibition.",
    "tag-ref-unavailable": (
        "Invariant R12 control site: unavailable annotated-tag ref."
    ),
    "tag-target-unavailable": (
        "Invariant R12 control site: unavailable annotated-tag target."
    ),
    "ancestry-unavailable": (
        "Invariant R12 control site: unavailable publication ancestry."
    ),
    "pending-publication": (
        "Invariant R12 control site: pending-publication prohibition."
    ),
    "tag-object-assertion": (
        "Invariant R12 control site: required and fresh immutable assertions."
    ),
    "tag-target-assertion": (
        "Invariant R12 control site: required and fresh immutable assertions."
    ),
    "release-commit-assertion": (
        "Invariant R12 control site: required and fresh immutable assertions."
    ),
    "post-push-record": (
        "Invariant R12 control site: required and fresh post-push record."
    ),
    "unpublished-local-close": (
        "Invariant R12 control site: unpublished local-close observation."
    ),
    "declared-scope": (
        "Invariant R12 control site: declared cycle scope."
    ),
    "review-export-retention": (
        "Invariant R12 control site: review-export retention configuration."
    ),
    "export-tracked": (
        "Invariant R12 control site: review export contains only Git-tracked "
        "bytes."
    ),
    "raw-wire-population": (
        "Invariant R12 control site: derived raw-wire exclusion population."
    ),
    "raw-wire-missing-exclusion": (
        "Invariant R12 control site: every derived raw-wire body is excluded."
    ),
    "raw-wire-extra-exclusion": (
        "Invariant R12 control site: every exact observation exclusion is raw "
        "wire."
    ),
    "review-manifest-population": (
        "Invariant R12 control site: derived review-manifest exclusion "
        "population."
    ),
    "review-manifest-missing-exclusion": (
        "Invariant R12 control site: every derived review manifest is excluded."
    ),
    "review-manifest-extra-exclusion": (
        "Invariant R12 control site: every exact review-manifest exclusion is "
        "derived."
    ),
    "review-projection-staleness": (
        "Invariant R12 control site: review-source projection staleness."
    ),
    "review-export-attention-boundary": (
        "Invariant R12 control site: review-export pre-failure attention "
        "boundary."
    ),
    "trigger-disposition-substance": (
        "Invariant R12 control site: governed trigger disposition substance."
    ),
    "declared-scope-population": (
        "Invariant R12 control site: declared scope pattern population."
    ),
    "trigger-boundary-order": (
        "Invariant R12 control site: trigger boundary relationship."
    ),
    "rust-floor-restatement": (
        "Invariant R12 control site: offline MSRV restatement binding."
    ),
    "net-floor-restatement": (
        "Invariant R12 control site: net MSRV ledger restatement binding."
    ),
    "rust-floor-partition": (
        "Invariant R12 control site: Rust-floor tracked-file partition."
    ),
    "rust-floor-context": (
        "Invariant R12 control site: Rust-floor contextual value closure."
    ),
    "release-version-restatement": (
        "Invariant R12 control site: release-version restatement binding."
    ),
    "governed-export-margin": (
        "Invariant R12 control site: governed review-export latest-at-close."
    ),
    "governed-export-margin-kind": (
        "Invariant R12 control site: governed review-export same-kind margin."
    ),
    "governed-export-margin-basis": (
        "Invariant R12 control site: governed review-export margin basis "
        "selection."
    ),
    "state-region-contract": (
        "Invariant R12 control site: State archival permanent-tail boundary."
    ),
    "governed-export-ceiling": (
        "Invariant R12 control site: governed written-figure export ceiling."
    ),
    "artifact-byte-boundary": (
        "Invariant R12 control site: governed artifact byte boundary."
    ),
    "artifact-trigger-predicate-registry": (
        "Invariant R12 control site: governed artifact trigger predicate "
        "registry."
    ),
    "artifact-trigger-predicate-evaluation": (
        "Invariant R12 control site: governed artifact trigger predicate "
        "evaluation."
    ),
    "cycle-document-boundary": (
        "Invariant R12 control site: retained cycle-document byte boundary."
    ),
    "cycle-ending-export-audit": (
        "Invariant R12 control site: cycle-ending review-export audit ordering."
    ),
    "trigger-freshness": (
        "Invariant R12 control site: trigger freshness."
    ),
    "deferred-ledger-cycle": (
        "Invariant R12 control site: deferred ledger active-cycle advancement."
    ),
    "trigger-carry-forward": (
        "Invariant R12 control site: deferred trigger carry-forward."
    ),
    "trigger-byte-fidelity": (
        "Invariant R12 control site: deferred trigger byte fidelity."
    ),
    "test-population": (
        "Invariant R12 control site: test-population equivalence."
    ),
    "coverage-detection": (
        "Invariant R12 control site: pre-insert per-source coverage detection."
    ),
}


_R12_PUBLICATION_ADMISSION_ENTRY_CACHE: dict[
    str, dict[str, tuple[int, str]]
] = {}


def _publication_admission_entry_outputs(root: Path, cycle_check):
    """Exercise cycle_check.run while caching unrelated R12 mutations.

    The R12 self-test invokes this checker once per registered mutation. Most
    mutations do not touch the admission gate, so the cache key is deliberately
    limited to that gate's source and the State baseline it examines.
    """
    cycle_source = (root / "tools" / "cycle_check.py").read_text()
    marker = "    # Invariant R12 control site: publication-family admission gate."
    start = cycle_source.index(marker)
    end = cycle_source.index("    # A mutable ref", start)
    selection_marker = (
        "        # Invariant R12 control site: newest closed release selection."
    )
    selection_start = cycle_source.index(selection_marker)
    selection_end = cycle_source.index("    if not releases:", selection_start)
    state_text = (root / "STATE.md").read_text()
    key = (
        cycle_source[selection_start:selection_end]
        + "\0"
        + cycle_source[start:end]
        + "\0"
        + state_text
    )
    cached = _R12_PUBLICATION_ADMISSION_ENTRY_CACHE.get(key)
    if cached is not None:
        return cached

    outputs: dict[str, tuple[int, str]] = {}
    with tempfile.TemporaryDirectory(
        prefix="invariant-scan-R12-publication-entry-"
    ) as raw:
        fixture = Path(raw) / "tree"
        _copy_tracked_tree(root, fixture)
        state_path = fixture / "STATE.md"
        header_match = cycle_check.STATE_HEADER_RE.search(state_text)
        if header_match is None:
            raise ConfigError(
                "STATE.md: publication admission control requires a valid "
                "baseline header"
            )
        cases = {
            "absent-state-file": None,
            "absent-as-of-header": state_text.replace(
                header_match.group(0), "", 1
            ),
            "unmatched-as-of-header": state_text.replace(
                "**As of:**", "**Recorded as of:**", 1
            ),
        }
        for name, planted_text in cases.items():
            if planted_text is None:
                state_path.unlink(missing_ok=True)
            else:
                state_path.write_text(planted_text)
            output = io.StringIO()
            with contextlib.redirect_stdout(output), contextlib.redirect_stderr(
                output
            ):
                status = cycle_check.run(
                    fixture,
                    verify_local_tag_refs=False,
                )
            outputs[name] = (status, output.getvalue())
            state_path.write_text(state_text)

    _R12_PUBLICATION_ADMISSION_ENTRY_CACHE[key] = outputs
    return outputs


_R12_GOVERNED_MARGIN_ENTRY_CACHE: dict[str, tuple[int, str]] = {}


def _governed_margin_entry_output(root: Path, cycle_check) -> tuple[int, str]:
    """Plant a mixed-kind row and exercise it through cycle_check.run."""
    cycle_source = (root / "tools" / "cycle_check.py").read_text()
    marker = (
        "    # Invariant R12 control site: governed review-export "
        "same-kind margin."
    )
    start = cycle_source.index(marker)
    end = cycle_source.index("\n\ndef governed_trigger_subjects", start)
    architecture_text = (root / "ARCHITECTURE.md").read_text()
    margin_matches = list(
        cycle_check.GOVERNED_EXPORT_MARGIN_SERIES_RE.finditer(
            architecture_text
        )
    )
    if len(margin_matches) != 1:
        raise ConfigError(
            "ARCHITECTURE.md: same-kind margin control requires one baseline "
            "series marker"
        )
    margin = margin_matches[0]
    prior_source = root / margin.group(2)
    current_source = root / margin.group(4)
    evaluated_source = root / margin.group(6)
    key = (
        cycle_source[start:end]
        + "\0"
        + architecture_text
        + "\0"
        + prior_source.read_text()
        + "\0"
        + current_source.read_text()
        + "\0"
        + evaluated_source.read_text()
    )
    cached = _R12_GOVERNED_MARGIN_ENTRY_CACHE.get(key)
    if cached is not None:
        return cached

    prior_value = int(margin.group(3)) + 1
    current_value = int(margin.group(5))
    denominator = current_value - prior_value
    numerator = int(margin.group(9))
    cycles = numerator / denominator
    planted_marker = (
        "Review-export margin: kind=`governed→governed`; "
        f"prior_progress=`{margin.group(2)}`; prior_bytes=`{prior_value}`; "
        f"current_progress=`{margin.group(4)}`; "
        f"current_bytes=`{current_value}`; "
        f"evaluated_progress=`{margin.group(6)}`; "
        f"evaluated_bytes=`{margin.group(7)}`; "
        f"denominator_bytes_per_cycle=`{denominator}`; "
        f"numerator_bytes=`{numerator}`; cycles=`{cycles:.2f}`."
    )
    planted_architecture = (
        architecture_text[: margin.start()]
        + planted_marker
        + architecture_text[margin.end() :]
    )

    with tempfile.TemporaryDirectory(
        prefix="invariant-scan-R12-margin-entry-"
    ) as raw:
        fixture = Path(raw) / "tree"
        _copy_tracked_tree(root, fixture)
        (fixture / "ARCHITECTURE.md").write_text(planted_architecture)
        output = io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(
            output
        ):
            status = cycle_check.run(
                fixture,
                verify_local_tag_refs=False,
            )
        result = (status, output.getvalue())

    _R12_GOVERNED_MARGIN_ENTRY_CACHE[key] = result
    return result


_R12_GOVERNED_MARGIN_BASIS_ENTRY_CACHE: dict[str, tuple[int, str]] = {}


def _governed_margin_basis_entry_output(
    root: Path,
    cycle_check,
) -> tuple[int, str]:
    """Plant the lower latest-positive pair through cycle_check.run."""
    cycle_source = (root / "tools" / "cycle_check.py").read_text()
    marker = (
        "    # Invariant R12 control site: governed review-export margin "
        "basis selection."
    )
    start = cycle_source.index(marker)
    end = cycle_source.index("\n\ndef governed_trigger_subjects", start)
    architecture_text = (root / "ARCHITECTURE.md").read_text()
    margin_matches = list(
        cycle_check.GOVERNED_EXPORT_MARGIN_SERIES_RE.finditer(
            architecture_text
        )
    )
    if len(margin_matches) != 1:
        raise ConfigError(
            "ARCHITECTURE.md: margin-basis control requires one baseline "
            "series marker"
        )
    margin = margin_matches[0]
    evaluated_match = cycle_check.GOVERNED_EXPORT_PROGRESS_PATH_RE.fullmatch(
        margin.group(6)
    )
    if evaluated_match is None:
        raise ConfigError(
            "ARCHITECTURE.md: margin-basis control requires a versioned "
            "evaluation progress path"
        )
    evaluated_version = tuple(
        int(part) for part in evaluated_match.group(1).split(".")
    )
    governed_series: dict[tuple[int, ...], tuple[Path, int]] = {}
    source_texts: list[str] = []
    for source in sorted((root / "docs" / "cycles").glob("PROGRESS-v*.md")):
        relative = source.relative_to(root)
        version_match = cycle_check.GOVERNED_EXPORT_PROGRESS_PATH_RE.fullmatch(
            relative.as_posix()
        )
        if version_match is None:
            continue
        version = tuple(
            int(part) for part in version_match.group(1).split(".")
        )
        if version > evaluated_version:
            continue
        source_text = source.read_text()
        measurements = list(
            cycle_check.GOVERNED_EXPORT_PROGRESS_RE.finditer(source_text)
        )
        if measurements:
            governed_series[version] = (
                relative,
                int(measurements[-1].group(2)),
            )
            source_texts.append(source_text)
    positive_pairs: list[
        tuple[tuple[int, ...], Path, int, Path, int]
    ] = []
    for version, (relative, value) in governed_series.items():
        if version[-1] == 0:
            continue
        previous = governed_series.get((*version[:-1], version[-1] - 1))
        if previous is not None and value > previous[1]:
            positive_pairs.append(
                (version, previous[0], previous[1], relative, value)
            )
    if len(positive_pairs) < 2:
        raise ConfigError(
            "ARCHITECTURE.md: margin-basis control needs two positive "
            "adjacent governed pairs"
        )
    _version, prior_path, prior_value, current_path, current_value = max(
        positive_pairs,
        key=lambda pair: pair[0],
    )
    denominator = current_value - prior_value
    numerator = int(margin.group(9))
    cycles = numerator / denominator
    planted_marker = (
        "Review-export margin: kind=`governed→governed`; "
        f"prior_progress=`{prior_path.as_posix()}`; "
        f"prior_bytes=`{prior_value}`; "
        f"current_progress=`{current_path.as_posix()}`; "
        f"current_bytes=`{current_value}`; "
        f"evaluated_progress=`{margin.group(6)}`; "
        f"evaluated_bytes=`{margin.group(7)}`; "
        f"denominator_bytes_per_cycle=`{denominator}`; "
        f"numerator_bytes=`{numerator}`; cycles=`{cycles:.2f}`."
    )
    planted_architecture = (
        architecture_text[: margin.start()]
        + planted_marker
        + architecture_text[margin.end() :]
    )
    key = (
        cycle_source[start:end]
        + "\0"
        + planted_architecture
        + "\0"
        + "\0".join(source_texts)
    )
    cached = _R12_GOVERNED_MARGIN_BASIS_ENTRY_CACHE.get(key)
    if cached is not None:
        return cached

    with tempfile.TemporaryDirectory(
        prefix="invariant-scan-R12-margin-basis-entry-"
    ) as raw:
        fixture = Path(raw) / "tree"
        _copy_tracked_tree(root, fixture)
        (fixture / "ARCHITECTURE.md").write_text(planted_architecture)
        output = io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(
            output
        ):
            status = cycle_check.run(
                fixture,
                verify_local_tag_refs=False,
            )
        result = (status, output.getvalue())

    _R12_GOVERNED_MARGIN_BASIS_ENTRY_CACHE[key] = result
    return result


_R12_STATE_REGION_ENTRY_CACHE: dict[str, tuple[int, str]] = {}


def _state_region_entry_output(root: Path, cycle_check) -> tuple[int, str]:
    """Remove the full permanent tail and exercise cycle_check.run."""
    cycle_source = (root / "tools" / "cycle_check.py").read_text()
    marker = (
        "    # Invariant R12 control site: State archival permanent-tail "
        "boundary."
    )
    start = cycle_source.index(marker)
    end = cycle_source.index("\n\ndef governed_export_row_value", start)
    state_text = (root / "STATE.md").read_text()
    if state_text.count(cycle_check.STATE_PERMANENT_TAIL_MARKER) != 1:
        raise ConfigError(
            "STATE.md: region control requires one baseline permanent-tail "
            "marker"
        )
    key = cycle_source[start:end] + "\0" + state_text
    cached = _R12_STATE_REGION_ENTRY_CACHE.get(key)
    if cached is not None:
        return cached

    with tempfile.TemporaryDirectory(
        prefix="invariant-scan-R12-state-region-entry-"
    ) as raw:
        fixture = Path(raw) / "tree"
        _copy_tracked_tree(root, fixture)
        tail_start = state_text.index(cycle_check.STATE_PERMANENT_TAIL_MARKER)
        (fixture / "STATE.md").write_text(state_text[:tail_start])
        output = io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(
            output
        ):
            status = cycle_check.run(
                fixture,
                verify_local_tag_refs=False,
            )
        result = (status, output.getvalue())

    _R12_STATE_REGION_ENTRY_CACHE[key] = result
    return result


def _load_cycle_check_for_control(root: Path):
    path = root / "tools" / "cycle_check.py"
    spec = importlib.util.spec_from_file_location(
        "_invariant_scan_cycle_check",
        path,
    )
    if spec is None or spec.loader is None:
        raise ConfigError(f"{path.relative_to(root)}: cannot load cycle checker")
    module = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(module)
    except (OSError, SyntaxError) as error:
        raise ConfigError(
            f"{path.relative_to(root)}: cannot execute cycle checker: {error}"
        ) from error
    return module


def _load_test_population_for_control(root: Path):
    path = root / "tools" / "test_population.py"
    spec = importlib.util.spec_from_file_location(
        "_invariant_scan_test_population",
        path,
    )
    if spec is None or spec.loader is None:
        raise ConfigError(
            f"{path.relative_to(root)}: cannot load test-population comparator"
        )
    module = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(module)
    except (OSError, SyntaxError) as error:
        raise ConfigError(
            f"{path.relative_to(root)}: cannot execute test-population "
            f"comparator: {error}"
        ) from error
    return module


def _load_version_check_for_control(root: Path):
    path = root / "tools" / "version_check.py"
    spec = importlib.util.spec_from_file_location(
        "_invariant_scan_version_check",
        path,
    )
    if spec is None or spec.loader is None:
        raise ConfigError(f"{path.relative_to(root)}: cannot load version checker")
    module = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(module)
    except (OSError, SyntaxError) as error:
        raise ConfigError(
            f"{path.relative_to(root)}: cannot execute version checker: {error}"
        ) from error
    return module


def _load_export_check_for_control(root: Path):
    path = root / "tools" / "export_check.py"
    spec = importlib.util.spec_from_file_location(
        "_invariant_scan_export_check",
        path,
    )
    if spec is None or spec.loader is None:
        raise ConfigError(f"{path.relative_to(root)}: cannot load export checker")
    module = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(module)
    except (OSError, SyntaxError) as error:
        raise ConfigError(
            f"{path.relative_to(root)}: cannot execute export checker: {error}"
        ) from error
    return module


def _load_checklist_audit_for_control(root: Path):
    path = root / "tools" / "checklist_audit.py"
    spec = importlib.util.spec_from_file_location(
        "_invariant_scan_checklist_audit",
        path,
    )
    if spec is None or spec.loader is None:
        raise ConfigError(f"{path.relative_to(root)}: cannot load checklist audit")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    try:
        spec.loader.exec_module(module)
    except (OSError, SyntaxError) as error:
        raise ConfigError(
            f"{path.relative_to(root)}: cannot execute checklist audit: {error}"
        ) from error
    finally:
        sys.modules.pop(spec.name, None)
    return module


def r12_findings(root: Path) -> list[str]:
    """Exercise lifecycle, population, and coverage rules against planted failures."""
    cycle_check = _load_cycle_check_for_control(root)
    export_check = _load_export_check_for_control(root)
    test_population = _load_test_population_for_control(root)
    version_check = _load_version_check_for_control(root)
    tag = "publication-control-tag"
    tag_object = "a" * 40
    tag_target = "b" * 40
    stale_object = "c" * 40
    stale_target = "d" * 40
    release_commit = "e" * 40
    descendant = "f" * 40
    valid_legacy_header = (
        "**As of:** published. Annotated tag object is "
        f"`{tag_object}`; release commit is `{tag_target}`.\n"
    )
    legacy_scenarios = (
        (
            "origin-main",
            "origin-main",
            valid_legacy_header.replace(
                "**As of:** published.",
                f"**As of:** published. origin/main is `{tag_target}`.",
            ),
            tag_object,
            tag_target,
            (0, ""),
            "publication status header must not assert a literal origin/main hash",
        ),
        (
            "tag-object-required",
            "tag-object-assertion",
            f"**As of:** published. Release commit is `{tag_target}`.\n",
            tag_object,
            tag_target,
            (0, ""),
            "publication assertion required: status header must assert the "
            "annotated tag object",
        ),
        (
            "tag-object-freshness",
            "tag-object-assertion",
            valid_legacy_header.replace(tag_object, stale_object),
            tag_object,
            tag_target,
            (0, ""),
            "publication assertion freshness: annotated tag object asserts",
        ),
        (
            "tag-target-required",
            "tag-target-assertion",
            f"**As of:** published. Annotated tag object is `{tag_object}`.\n",
            tag_object,
            tag_target,
            (0, ""),
            "publication assertion required: status header must assert the "
            "tag target",
        ),
        (
            "tag-target-freshness",
            "tag-target-assertion",
            valid_legacy_header.replace(tag_target, stale_target),
            tag_object,
            tag_target,
            (0, ""),
            "publication assertion freshness: tag target asserts",
        ),
        (
            "pending-publication",
            "pending-publication",
            valid_legacy_header.replace(
                "**As of:** published.",
                "**As of:** publication is pending.",
            ),
            tag_object,
            tag_target,
            (0, ""),
            "publication disposition agreement",
        ),
        (
            "tag-ref-unavailable",
            "tag-ref-unavailable",
            valid_legacy_header,
            None,
            tag_target,
            (0, ""),
            "publication verification unavailable: annotated tag ref",
        ),
        (
            "tag-target-unavailable",
            "tag-target-unavailable",
            valid_legacy_header,
            tag_object,
            None,
            (0, ""),
            "publication verification unavailable: annotated tag target",
        ),
        (
            "ancestry-unavailable",
            "ancestry-unavailable",
            valid_legacy_header,
            tag_object,
            tag_target,
            (128, "fatal: planted shallow-history control"),
            "publication ancestry verification unavailable",
        ),
    )
    tagged_runbook_text = (
        "# Closed cycle\n\n"
        "- [x] completed task\n\n"
        "## Cycle closing record\n\n"
        "- **Cycle closed:** 2026-07-29\n"
        "- **Release disposition:** release (as of 2026-07-29)\n"
        f"- **Release:** `{tag}`\n"
        f"- **Release commit:** `{release_commit}`\n"
    )
    valid_tagged_header = (
        f"**As of:** published. Release commit is `{release_commit}`.\n"
    )
    valid_post_push = (
        "- **Post-push verification date:** 2026-07-29\n"
        f"- **Post-push release:** `{tag}`\n"
        f"- **Post-push annotated tag object:** `{tag_object}`\n"
        f"- **Post-push closing commit:** `{tag_target}`\n"
        "- **Post-push hosted run:** `123456`\n"
    )
    valid_unpublished_observation = (
        "- **Publication observation date:** 2026-08-03\n"
        f"- **Publication observation release:** `{tag}`\n"
        "- **Publication observation status:** `unpublished-local-close`\n"
        "- **Publication observation remote:** `origin`\n"
        "- **Publication observation tag ref:** `absent`\n"
    )
    tagged_scenarios = (
        (
            "release-commit-required",
            "release-commit-assertion",
            "**As of:** published.\n",
            "",
            "tag",
            release_commit,
            tagged_runbook_text,
            tag_target,
            "publication assertion required: status header must assert the "
            "release commit",
        ),
        (
            "release-commit-freshness",
            "release-commit-assertion",
            valid_tagged_header.replace(release_commit, stale_target),
            "",
            "tag",
            release_commit,
            tagged_runbook_text,
            tag_target,
            "publication assertion freshness: release commit asserts",
        ),
        (
            "tag-type",
            "tag-type",
            valid_tagged_header,
            "",
            "commit",
            release_commit,
            tagged_runbook_text,
            tag_target,
            "must resolve to an annotated tag object",
        ),
        (
            "tagged-closing-parent",
            "tagged-closing-parent",
            valid_tagged_header,
            "",
            "tag",
            stale_target,
            tagged_runbook_text,
            tag_target,
            "tagged-closing parent agreement",
        ),
        (
            "tagged-closing-tree",
            "tagged-closing-tree",
            valid_tagged_header,
            "",
            "tag",
            release_commit,
            "# Open cycle\n\n- [ ] unfinished\n",
            tag_target,
            "tagged-closing tree agreement",
        ),
        (
            "post-push-required",
            "post-push-record",
            valid_tagged_header,
            "",
            "tag",
            release_commit,
            tagged_runbook_text,
            descendant,
            "publication post-push record required",
        ),
        (
            "post-push-date-invalid",
            "post-push-record",
            valid_tagged_header,
            valid_post_push.replace("2026-07-29", "2026-02-30"),
            "tag",
            release_commit,
            tagged_runbook_text,
            descendant,
            "invalid post-push verification date",
        ),
        (
            "post-push-object-freshness",
            "post-push-record",
            valid_tagged_header,
            valid_post_push.replace(tag_object, stale_object),
            "tag",
            release_commit,
            tagged_runbook_text,
            descendant,
            "publication post-push freshness: annotated tag object",
        ),
        (
            "post-push-target-freshness",
            "post-push-record",
            valid_tagged_header,
            valid_post_push.replace(tag_target, stale_target),
            "tag",
            release_commit,
            tagged_runbook_text,
            descendant,
            "publication post-push freshness: closing commit",
        ),
        (
            "post-push-run-required",
            "post-push-record",
            valid_tagged_header,
            valid_post_push.replace(
                "- **Post-push hosted run:** `123456`\n",
                "",
            ),
            "tag",
            release_commit,
            tagged_runbook_text,
            descendant,
            "publication post-push record required",
        ),
    )

    missed: dict[str, list[str]] = {}
    admission_entry_outputs = _publication_admission_entry_outputs(
        root,
        cycle_check,
    )
    admission_scenarios = (
        (
            "absent-state-file",
            "publication-state-file-admission",
            "publication admission file required",
        ),
        (
            "absent-as-of-header",
            "publication-header-admission",
            "publication admission header required",
        ),
        (
            "unmatched-as-of-header",
            "publication-header-shape-admission",
            "publication admission header shape",
        ),
    )
    missing_admission_scenarios: list[tuple[str, str]] = []
    for name, group, expected in admission_scenarios:
        status, output = admission_entry_outputs[name]
        if status == 0 or expected not in output:
            missing_admission_scenarios.append((name, group))
    if len(missing_admission_scenarios) == len(admission_scenarios):
        missed["publication-release-selection"] = [
            name for name, _group in missing_admission_scenarios
        ]
    else:
        for name, group in missing_admission_scenarios:
            missed.setdefault(group, []).append(name)

    margin_status, margin_output = _governed_margin_entry_output(
        root,
        cycle_check,
    )
    if (
        margin_status == 0
        or "governed export margin mixes or misstates measurement series"
        not in margin_output
    ):
        missed.setdefault("governed-export-margin-kind", []).append(
            "mixed-kind-export-row"
        )

    basis_status, basis_output = _governed_margin_basis_entry_output(
        root,
        cycle_check,
    )
    if (
        basis_status == 0
        or "governed export margin must use the maximum positive "
        "adjacent-cycle governed pair" not in basis_output
    ):
        missed.setdefault("governed-export-margin-basis", []).append(
            "quiet-cycle-lower-latest-margin-pair"
        )

    region_status, region_output = _state_region_entry_output(
        root,
        cycle_check,
    )
    if (
        region_status == 0
        or "State archival structural permanent-tail marker required exactly "
        "once"
        not in region_output
    ):
        missed.setdefault("state-region-contract", []).append(
            "missing-full-permanent-tail"
        )

    untracked_errors = export_check.untracked_export_errors(
        {"tracked.md"},
        {"tracked.md", "untracked.md"},
    )
    if untracked_errors != ["export contains untracked path: untracked.md"]:
        missed.setdefault("export-tracked", []).append(
            "untracked-export-entry"
        )

    raw_body = "observations/control/raw-body.bin"
    review_report = "observations/control/review-report.md"
    empty_raw_errors = export_check.raw_wire_exclusion_errors(set(), set())
    if "derived raw-wire exclusion class is empty" not in empty_raw_errors:
        missed.setdefault("raw-wire-population", []).append(
            "empty-derived-class"
        )
    missing_raw_errors = export_check.raw_wire_exclusion_errors(
        {raw_body},
        set(),
    )
    if (
        f"derived raw-wire body lacks an exact Repomix exclusion: {raw_body}"
        not in missing_raw_errors
    ):
        missed.setdefault("raw-wire-missing-exclusion", []).append(
            "unexcluded-derived-member"
        )
    extra_raw_errors = export_check.raw_wire_exclusion_errors(
        {raw_body},
        {raw_body, review_report},
    )
    if (
        "exact Repomix observation exclusion is not derived raw wire: "
        f"{review_report}" not in extra_raw_errors
    ):
        missed.setdefault("raw-wire-extra-exclusion", []).append(
            "configured-nonmember"
        )

    review_manifest = "config/control-protected-artifacts.json"
    other_manifest = "config/control-other-artifacts.json"
    empty_manifest_errors = export_check.review_manifest_exclusion_errors(
        set(), set()
    )
    if (
        "derived review-manifest exclusion class is empty"
        not in empty_manifest_errors
    ):
        missed.setdefault("review-manifest-population", []).append(
            "empty-derived-class"
        )
    missing_manifest_errors = export_check.review_manifest_exclusion_errors(
        {review_manifest}, set()
    )
    if (
        "derived review manifest lacks an exact Repomix exclusion: "
        f"{review_manifest}" not in missing_manifest_errors
    ):
        missed.setdefault("review-manifest-missing-exclusion", []).append(
            "unexcluded-derived-member"
        )
    extra_manifest_errors = export_check.review_manifest_exclusion_errors(
        {review_manifest}, {review_manifest, other_manifest}
    )
    if (
        "exact Repomix review-manifest exclusion is not derived: "
        f"{other_manifest}" not in extra_manifest_errors
    ):
        missed.setdefault("review-manifest-extra-exclusion", []).append(
            "configured-nonmember"
        )
    if (
        not export_check.review_projection_staleness_errors("fresh", "stale")
        or export_check.review_projection_staleness_errors("fresh", "fresh")
    ):
        missed.setdefault("review-projection-staleness", []).append(
            "stale-projection"
        )

    attention_boundary = 100
    attention_cycle = "v" + ".".join(("0", "39"))
    undisposed_attention = export_check.export_attention_errors(
        attention_boundary,
        attention_boundary,
        f"{attention_cycle} · 2026-08-04 — measured without disposition",
    )
    disposed_attention = export_check.export_attention_errors(
        attention_boundary,
        attention_boundary,
        f"{attention_cycle} · 2026-08-04 — trigger-fired disposition: "
        "kind=`measured-change`; subject=`review-export`; "
        "baseline_bytes=`101`; current_bytes=`100`.",
    )
    if not undisposed_attention or disposed_attention:
        missed.setdefault("review-export-attention-boundary", []).append(
            "crossed-boundary-disposition"
        )

    awareness_only = export_check.export_attention_errors(
        attention_boundary,
        attention_boundary,
        f"{attention_cycle} · 2026-08-04 — trigger-fired disposition: aware.",
    )
    truthful_unheld_lever = export_check.export_attention_errors(
        attention_boundary,
        attention_boundary,
        f"{attention_cycle} · 2026-08-04 — trigger-fired disposition: "
        "kind=`unheld-lever`; lever=`Grant E`; "
        "recoverable_bytes=`84896`.",
    )
    if not awareness_only or truthful_unheld_lever:
        missed.setdefault("trigger-disposition-substance", []).append(
            "awareness-only-or-unheld-lever-unsatisfiable"
        )

    vacuous_declaration = cycle_check.ScopeDeclaration(
        version=1,
        disposition_intent="no-release",
        allow=("`docs/cycles/**` (except active pair)",),
        release_authorities=(),
        forbid=(),
    )
    vacuous_errors = cycle_check.scope_pattern_population_errors(
        vacuous_declaration,
        {"docs/cycles/TASKS-control-EXECUTION.md"},
    )
    corrected_errors = cycle_check.scope_pattern_population_errors(
        vacuous_declaration._replace(allow=("docs/cycles/**",)),
        {"docs/cycles/TASKS-control-EXECUTION.md"},
    )
    if not vacuous_errors or corrected_errors:
        missed.setdefault("declared-scope-population", []).append(
            "vacuous-annotated-pattern"
        )

    with tempfile.TemporaryDirectory(prefix="invariant-scan-R12-status-") as raw:
        fixture = Path(raw)
        state_path = fixture / "STATE.md"
        runbook = fixture / "publication-control-runbook.md"
        runbook.write_text("# planted publication control\n")

        cycle_check.newest_closed_release = lambda _files: (
            cycle_check.ClosedRelease(
                runbook=runbook,
                tag=tag,
                release_commit=tag_target,
                recorded_tag_object=tag_object,
            )
        )
        for (
            name,
            group,
            header,
            measured_object,
            measured_target,
            ancestry,
            expected,
        ) in legacy_scenarios:
            state_path.write_text(f"# State\n\n{header}\n")

            def measured_legacy_ref(
                _root: Path,
                *args: str,
            ) -> str | None:
                if args == ("rev-parse", tag):
                    return measured_object
                if args == ("rev-parse", f"{tag}^{{}}"):
                    return measured_target
                if args == ("cat-file", "-t", tag_object):
                    return "tag"
                raise AssertionError(f"unexpected planted git query: {args}")

            cycle_check.git_output = measured_legacy_ref
            cycle_check.git_status = lambda _root, *_args: ancestry
            errors: list[str] = []
            cycle_check.check_publication_status(
                fixture,
                [runbook],
                errors,
            )
            if not any(expected in error for error in errors):
                missed.setdefault(group, []).append(name)

        cycle_check.newest_closed_release = lambda _files: (
            cycle_check.ClosedRelease(
                runbook=runbook,
                tag=tag,
                release_commit=release_commit,
                recorded_tag_object=None,
            )
        )
        for (
            name,
            group,
            header,
            body,
            measured_type,
            measured_parent,
            target_text,
            head,
            expected,
        ) in tagged_scenarios:
            state_path.write_text(f"# State\n\n{header}\n{body}")

            def measured_tagged_ref(
                _root: Path,
                *args: str,
            ) -> str | None:
                if args == ("rev-parse", tag):
                    return tag_object
                if args == ("rev-parse", f"{tag}^{{}}"):
                    return tag_target
                if args == ("cat-file", "-t", tag_object):
                    return measured_type
                if args == ("rev-parse", f"{tag_target}^"):
                    return measured_parent
                if args == ("show", f"{tag_target}:{runbook.name}"):
                    return target_text
                if args == ("rev-parse", "HEAD"):
                    return head
                raise AssertionError(f"unexpected planted git query: {args}")

            cycle_check.git_output = measured_tagged_ref
            cycle_check.git_status = lambda _root, *_args: (0, "")
            errors = []
            cycle_check.check_publication_status(
                fixture,
                [runbook],
                errors,
            )
            if not any(expected in error for error in errors):
                missed.setdefault(group, []).append(name)

        def measured_pre_tag_ref(
            _root: Path,
            *args: str,
        ) -> str | None:
            if args == ("rev-parse", tag):
                return None
            if args == ("rev-parse", f"{tag}^{{}}"):
                return tag_target
            if args == ("cat-file", "-t", None):
                return "tag"
            if args == ("rev-parse", f"{tag_target}^"):
                return release_commit
            if args == ("show", f"{tag_target}:{runbook.name}"):
                return tagged_runbook_text
            if args == ("rev-parse", "HEAD"):
                return release_commit
            raise AssertionError(f"unexpected planted git query: {args}")

        cycle_check.git_output = measured_pre_tag_ref
        cycle_check.git_status = lambda _root, *_args: (0, "")
        state_path.write_text(
            "# State\n\n"
            + valid_tagged_header.replace(release_commit, stale_target)
        )
        errors = []
        stale_pre_tag_status = cycle_check.check_publication_status(
            fixture,
            [runbook],
            errors,
        )
        if (
            not any(
                "publication assertion freshness: release commit asserts"
                in error
                for error in errors
            )
            or stale_pre_tag_status is None
            or "tag-independent-assertions=failed" not in stale_pre_tag_status
        ):
            missed.setdefault("release-commit-assertion", []).append(
                "pre-tag-stale-identity"
            )

        errors = []
        portable_pre_tag_status = cycle_check.check_publication_status(
            fixture,
            [runbook],
            errors,
            verify_local_tag_refs=False,
        )
        if (
            not any(
                "publication assertion freshness: release commit asserts"
                in error
                for error in errors
            )
            or portable_pre_tag_status is None
            or "tag-independent-assertions=failed"
            not in portable_pre_tag_status
        ):
            missed.setdefault("release-commit-assertion", []).append(
                "pre-tag-portable-stale"
            )

        state_path.write_text(f"# State\n\n{valid_tagged_header}")
        errors = []
        pre_tag_status = cycle_check.check_publication_status(
            fixture,
            [runbook],
            errors,
        )
        if (
            errors
            or pre_tag_status is None
            or "local-tag-reconciliation=pre-tag" not in pre_tag_status
            or "tag-independent-assertions=verified" not in pre_tag_status
        ):
            missed.setdefault("pre-tag-publication", []).append(
                "pre-tag-normal"
            )

        tagged_section = tagged_runbook_text.split(
            "## Cycle closing record",
            1,
        )[1]

        def measured_pre_tag_record(
            _root: Path,
            *args: str,
        ) -> str | None:
            if args == ("cat-file", "-t", release_commit):
                return "commit"
            if args == ("rev-parse", tag):
                return None
            if args == ("rev-parse", f"{tag}^{{}}"):
                return None
            if args == ("rev-parse", "HEAD"):
                return release_commit
            raise AssertionError(f"unexpected planted git query: {args}")

        cycle_check.git_output = measured_pre_tag_record
        errors = []
        cycle_check.check_release_record(
            runbook,
            tagged_section,
            fixture,
            1,
            errors,
            verify_local_tag_refs=True,
            require_dated_disposition=True,
            require_tagged_closing_commit=True,
        )
        if errors:
            missed.setdefault("pre-tag-record", []).append(
                "pre-tag-record-admission"
            )

        valid_withheld_record = (
            "- **Withheld release decision date:** 2026-08-04\n"
            f"- **Withheld release:** `{tag}`\n"
            "- **Withheld release status:** `permanently-withheld`\n"
            "- **Withheld release reason:** strict tagged-tree defect\n"
            "- **Withheld release tag expectation:** "
            "`local-only-never-remote`\n"
        )
        missing_reason_record = valid_withheld_record.replace(
            "- **Withheld release reason:** strict tagged-tree defect\n",
            "",
        )
        cycle_check.closed_releases = lambda _files: [
            (
                (1, 2, 3),
                cycle_check.ClosedRelease(
                    runbook=runbook,
                    tag=tag,
                    release_commit=release_commit,
                    recorded_tag_object=None,
                ),
            )
        ]
        errors = []
        cycle_check.check_withheld_release_records(
            state_path,
            missing_reason_record,
            [runbook],
            fixture,
            errors,
        )
        if not any("must carry a nonempty reason" in error for error in errors):
            missed.setdefault("withheld-record", []).append(
                "withheld-missing-reason"
            )
        errors = []
        withheld = cycle_check.check_withheld_release_records(
            state_path,
            valid_withheld_record,
            [runbook],
            fixture,
            errors,
        )
        if errors or withheld != frozenset({tag}):
            missed.setdefault("withheld-record", []).append(
                "withheld-valid-record"
            )

        state_path.write_text(
            "# State\n\n"
            "**As of:** permanently withheld; publication is pending. "
            f"Release commit is `{release_commit}`.\n\n"
            f"{valid_withheld_record}"
        )

        def measured_hosted_missing_ref(
            _root: Path,
            *args: str,
        ) -> str | None:
            if args == ("cat-file", "-t", release_commit):
                return "commit"
            if args == ("rev-parse", tag):
                return None
            if args == ("rev-parse", f"{tag}^{{}}"):
                return None
            if args == ("rev-parse", "HEAD"):
                return tag_target
            raise AssertionError(f"unexpected planted git query: {args}")

        cycle_check.git_output = measured_hosted_missing_ref
        errors = []
        cycle_check.check_publication_status(
            fixture,
            [runbook],
            errors,
            withheld_releases=withheld,
            hosted_ref_topology=True,
        )
        if not any(
            "must not be presented as a pending publication" in error
            for error in errors
        ):
            missed.setdefault("withheld-pending", []).append(
                "withheld-pending"
            )

        state_path.write_text(
            "# State\n\n"
            f"**As of:** permanently withheld. Release commit is "
            f"`{release_commit}`.\n\n{valid_withheld_record}"
        )
        errors = []
        withheld_status = cycle_check.check_publication_status(
            fixture,
            [runbook],
            errors,
            withheld_releases=withheld,
            hosted_ref_topology=True,
        )
        if (
            errors
            or withheld_status is None
            or "local-tag-reconciliation=withheld-hosted"
            not in withheld_status
        ):
            missed.setdefault("withheld-hosted-publication", []).append(
                "withheld-hosted"
            )

        errors = []
        ordinary_status = cycle_check.check_publication_status(
            fixture,
            [runbook],
            errors,
            withheld_releases=frozenset(),
            hosted_ref_topology=True,
        )
        if (
            not errors
            or ordinary_status is not None
            and "withheld-hosted" in ordinary_status
        ):
            missed.setdefault("withheld-hosted-publication", []).append(
                "ordinary-unpublished-hosted"
            )

        cycle_check.git_output = measured_hosted_missing_ref
        errors = []
        cycle_check.check_release_record(
            runbook,
            tagged_section,
            fixture,
            1,
            errors,
            verify_local_tag_refs=True,
            require_dated_disposition=True,
            require_tagged_closing_commit=True,
            withheld_releases=withheld,
            hosted_ref_topology=True,
        )
        if errors:
            missed.setdefault("withheld-hosted-record", []).append(
                "withheld-hosted-record"
            )

        errors = []
        cycle_check.check_release_record(
            runbook,
            tagged_section,
            fixture,
            1,
            errors,
            verify_local_tag_refs=True,
            require_dated_disposition=True,
            require_tagged_closing_commit=True,
            withheld_releases=frozenset(),
            hosted_ref_topology=True,
        )
        if not errors:
            missed.setdefault("withheld-hosted-record", []).append(
                "ordinary-hosted-record"
            )

        state_path.write_text(
            "# State\n\n"
            f"**As of:** closed locally and unpublished. Release commit is "
            f"`{release_commit}`.\n\n{valid_unpublished_observation}"
        )

        def measured_unpublished_ref(
            _root: Path,
            *args: str,
        ) -> str | None:
            if args == ("rev-parse", tag):
                return tag_object
            if args == ("rev-parse", f"{tag}^{{}}"):
                return tag_target
            if args == ("cat-file", "-t", tag_object):
                return "tag"
            if args == ("rev-parse", f"{tag_target}^"):
                return release_commit
            if args == ("show", f"{tag_target}:{runbook.name}"):
                return tagged_runbook_text
            if args == ("rev-parse", "HEAD"):
                return descendant
            raise AssertionError(f"unexpected planted git query: {args}")

        cycle_check.git_output = measured_unpublished_ref
        cycle_check.git_status = lambda _root, *_args: (0, "")
        errors = []
        status = cycle_check.check_publication_status(
            fixture,
            [runbook],
            errors,
        )
        if errors or status is None or "unpublished-local-close" not in status:
            missed.setdefault("unpublished-local-close", []).append(
                "unpublished-local-close"
            )

        legacy_section = (
            "\n- **Cycle closed:** 2026-07-29\n"
            "- **Release disposition:** release (as of 2026-07-29)\n"
            f"- **Release:** `{tag}`\n"
            f"- **Release commit:** `{release_commit}`\n"
            f"- **Annotated tag object:** `{tag_object}`\n"
        )

        def recorded_commit_type(_root: Path, *args: str) -> str | None:
            if args == ("cat-file", "-t", release_commit):
                return "commit"
            raise AssertionError(f"unexpected planted git query: {args}")

        cycle_check.git_output = recorded_commit_type
        errors = []
        cycle_check.check_release_record(
            runbook,
            legacy_section,
            fixture,
            1,
            errors,
            verify_local_tag_refs=False,
            require_dated_disposition=True,
            require_tagged_closing_commit=True,
        )
        expected = "declared closed cycle must use the tagged-closing protocol"
        if not any(expected in error for error in errors):
            missed.setdefault("tagged-closing-protocol", []).append(
                "prechange-active-tag-object"
            )

        scope_path = fixture / "scope-control-runbook.md"
        declaration = cycle_check.ScopeDeclaration(
            version=1,
            disposition_intent="release",
            allow=("AGENTS.md",),
            release_authorities=("Cargo.toml",),
            forbid=("apps/**", "Cargo.lock"),
        )
        errors = []
        cycle_check.validate_declared_scope(
            declaration,
            (
                "Cargo.toml",
                "apps/cored/Cargo.toml",
                "Cargo.lock",
            ),
            (
                "apps/cored/Cargo.toml",
                "Cargo.lock",
            ),
            set(),
            False,
            scope_path,
            fixture,
            errors,
        )
        expected_scope_failures = (
            "release-authority set rejects apps/cored/Cargo.toml",
            "release-authority set rejects Cargo.lock",
            "diff rejects apps/cored/Cargo.toml",
            "diff rejects Cargo.lock",
        )
        if not all(
            any(expected in error for error in errors)
            for expected in expected_scope_failures
        ):
            missed.setdefault("declared-scope", []).append(
                "v0.22-release-paths"
            )

        active_retention_cycle = cycle_check.resolve_cycle(root).name
        active_retention_version = (
            cycle_check.declared_scope_cycle_version(active_retention_cycle)
        )
        retention_parameter = inspect.signature(
            cycle_check.expected_review_export_retention_pattern
        ).parameters.get("retained_cycle_paths")
        if (
            retention_parameter is None
            or retention_parameter.default is not inspect.Parameter.empty
        ):
            missed.setdefault("review-export-retention", []).append(
                "optional-retained-set-parameter"
            )

        def cycle_name(version: tuple[int, ...]) -> str:
            return "v" + ".".join(str(part) for part in version)

        def retention_control_root(
            destination: Path,
            active_name: str,
            retained_versions: tuple[tuple[int, ...], ...],
            *,
            configured_pattern: str | None = None,
            pattern_suffix: str = "",
        ) -> Path:
            destination.mkdir()
            (destination / "AGENTS.md").write_text(
                f"**Active cycle:** {active_name}\n"
            )
            cycles = destination / "docs" / "cycles"
            cycles.mkdir(parents=True)
            for retained_version in retained_versions:
                retained_name = cycle_name(retained_version)
                (cycles / f"TASKS-{retained_name}-EXECUTION.md").write_text(
                    "# retained control cycle\n"
                )
                (cycles / f"PROGRESS-{retained_name}.md").write_text(
                    "# retained control progress\n"
                )
            for command in (["git", "init", "-q"], ["git", "add", "-A"]):
                result = subprocess.run(
                    command,
                    cwd=destination,
                    check=False,
                    capture_output=True,
                    text=True,
                )
                if result.returncode != 0:
                    raise ConfigError(
                        f"retention control {' '.join(command)} failed: "
                        f"{result.stderr.strip()}"
                    )
            if configured_pattern is None:
                retained_paths = (
                    cycle_check.expected_retained_cycle_paths(destination)
                )
                configured_pattern = (
                    cycle_check.expected_review_export_retention_pattern(
                        active_name,
                        retained_paths,
                    )
                )
            (destination / "repomix.config.json").write_text(
                json.dumps(
                    {
                        "ignore": {
                            "customPatterns": [
                                f"{configured_pattern}{pattern_suffix}"
                            ]
                        }
                    }
                )
                + "\n"
            )
            return destination

        consecutive_retained = tuple(
            (*active_retention_version[:-1], patch)
            for patch in range(
                active_retention_version[-1]
                - cycle_check.CYCLE_RETENTION_DEPTH
                + 1,
                active_retention_version[-1] + 1,
            )
        )
        stale_retention_root = retention_control_root(
            fixture / "retention-stale",
            active_retention_cycle,
            consecutive_retained,
            pattern_suffix=".stale",
        )
        errors = []
        cycle_check.check_review_export_retention_pattern(
            stale_retention_root,
            active_retention_cycle,
            errors,
        )
        if not any(
            "review-export retention pattern for " in error
            for error in errors
        ):
            missed.setdefault("review-export-retention", []).append(
                "stale-retention-pattern"
            )

        skipped_retention_version = (
            *active_retention_version[:-1],
            active_retention_version[-1] + 2,
        )
        skipped_retention_cycle = cycle_name(skipped_retention_version)
        prior_retained = tuple(
            (*active_retention_version[:-1], patch)
            for patch in range(
                active_retention_version[-1]
                - cycle_check.CYCLE_RETENTION_DEPTH
                + 2,
                active_retention_version[-1] + 1,
            )
        )
        consecutive_skipped = tuple(
            (*skipped_retention_version[:-1], patch)
            for patch in range(
                skipped_retention_version[-1]
                - cycle_check.CYCLE_RETENTION_DEPTH
                + 1,
                skipped_retention_version[-1] + 1,
            )
        )
        consecutive_skipped_root = retention_control_root(
            fixture / "retention-consecutive-for-skipped",
            skipped_retention_cycle,
            consecutive_skipped,
        )
        wrong_skipped_pattern = json.loads(
            (consecutive_skipped_root / "repomix.config.json").read_text()
        )["ignore"]["customPatterns"][0]
        skipped_retention_root = retention_control_root(
            fixture / "retention-skipped",
            skipped_retention_cycle,
            (*prior_retained, skipped_retention_version),
            configured_pattern=wrong_skipped_pattern,
        )
        errors = []
        cycle_check.check_review_export_retention_pattern(
            skipped_retention_root,
            skipped_retention_cycle,
            errors,
        )
        if not any(
            "agree with the tracked retained-cycle set" in error
            for error in errors
        ):
            missed.setdefault("review-export-retention", []).append(
                "skipped-cycle-retained-set"
            )

        original_freshness_boundary = (
            cycle_check.TRIGGER_FRESHNESS_FORWARD_BOUNDARY
        )
        original_floor_boundary = cycle_check.TRIGGER_FLOOR_FORWARD_BOUNDARY
        cycle_check.TRIGGER_FRESHNESS_FORWARD_BOUNDARY = (1,)
        cycle_check.TRIGGER_FLOOR_FORWARD_BOUNDARY = (0,)
        errors = []
        cycle_check.check_trigger_boundary_relationship(errors)
        cycle_check.TRIGGER_FRESHNESS_FORWARD_BOUNDARY = (
            original_freshness_boundary
        )
        cycle_check.TRIGGER_FLOOR_FORWARD_BOUNDARY = original_floor_boundary
        if not any(
            "TRIGGER_FLOOR_FORWARD_BOUNDARY must be greater than or equal to "
            "TRIGGER_FRESHNESS_FORWARD_BOUNDARY"
            in error
            for error in errors
        ):
            missed.setdefault("trigger-boundary-order", []).append(
                "floor-before-freshness"
            )

        unregistered_boundary_name = "PLANTED_UNREGISTERED_FORWARD_BOUNDARY"
        setattr(cycle_check, unregistered_boundary_name, (0, 30))
        errors = []
        try:
            cycle_check.check_trigger_boundary_relationship(errors)
        finally:
            delattr(cycle_check, unregistered_boundary_name)
        if not any(
            "tools/cycle_check.py module-scoped forward-boundary registry is "
            f"missing {unregistered_boundary_name}"
            in error
            for error in errors
        ):
            missed.setdefault("trigger-boundary-order", []).append(
                "unregistered-forward-boundary"
            )

        authority = version_check.OFFLINE_MSRV_AUTHORITIES[0]
        authority_text = (root / authority.path).read_text()
        no_authority_pins = authority.pattern.sub("", authority_text)
        try:
            version_check.offline_msrv_report(
                root,
                text_overrides={authority.path: no_authority_pins},
            )
        except ValueError as error:
            zero_authority_detected = (
                f"{authority.path}: {authority.label} yielded zero extracted "
                "executable pins"
                in str(error)
            )
        else:
            zero_authority_detected = False
        if not zero_authority_detected:
            missed.setdefault("rust-floor-restatement", []).append(
                "zero-authority-pins"
            )

        restatement = next(
            item
            for item in version_check.OFFLINE_MSRV_RESTATEMENTS
            if item.path == "README.md"
        )
        restatement_text = (root / restatement.path).read_text()
        restatement_match = restatement.pattern.search(restatement_text)
        if restatement_match is None:
            raise ConfigError(
                "README.md: cannot plant offline MSRV restatement control"
            )
        stale_restatement = (
            restatement_text[: restatement_match.start("version")]
            + "1.77"
            + restatement_text[restatement_match.end("version") :]
        )
        try:
            version_check.offline_msrv_report(
                root,
                text_overrides={restatement.path: stale_restatement},
            )
        except ValueError as error:
            stale_restatement_detected = (
                "README.md: offline toolchain table states 1.77->1.77, but "
                "executable offline MSRV pins derive 1.78"
                in str(error)
            )
        else:
            stale_restatement_detected = False
        if not stale_restatement_detected:
            missed.setdefault("rust-floor-restatement", []).append(
                "stale-offline-restatement"
            )

        run_net_authority, toolchain_net_authority = (
            version_check.NET_MSRV_AUTHORITIES
        )
        run_net_text = (root / run_net_authority.path).read_text()
        run_net_match = run_net_authority.pattern.search(run_net_text)
        if run_net_match is None:
            raise ConfigError(
                "run: cannot plant net MSRV authority control"
            )
        moved_run_net_block = run_net_match.group(0).replace(
            run_net_match.group("version"),
            "1.87.0",
        )
        moved_run_net = (
            run_net_text[: run_net_match.start()]
            + moved_run_net_block
            + run_net_text[run_net_match.end() :]
        )
        toolchain_net_text = (
            root / toolchain_net_authority.path
        ).read_text()
        toolchain_net_match = toolchain_net_authority.pattern.search(
            toolchain_net_text
        )
        if toolchain_net_match is None:
            raise ConfigError(
                "rust-toolchain.toml: cannot plant net MSRV authority control"
            )
        moved_toolchain_net = (
            toolchain_net_text[: toolchain_net_match.start("version")]
            + "1.87"
            + toolchain_net_text[toolchain_net_match.end("version") :]
        )
        try:
            version_check.net_msrv_report(
                root,
                text_overrides={
                    run_net_authority.path: moved_run_net,
                    toolchain_net_authority.path: moved_toolchain_net,
                },
            )
        except ValueError as error:
            stale_ledger_net_restatement_detected = (
                "docs/DEFERRED.md: ledger net-floor subject states "
                "1.86->1.86, but executable net MSRV pins derive 1.87"
                in str(error)
            )
        else:
            stale_ledger_net_restatement_detected = False
        if not stale_ledger_net_restatement_detected:
            missed.setdefault("net-floor-restatement", []).append(
                "stale-ledger-net-restatement"
            )

        unclassified_path = "tools/export_check.py"
        unclassified_text = (root / unclassified_path).read_text()
        derived_floor = version_check.offline_msrv_report(root).derived
        try:
            version_check.rust_floor_partition_report(
                root,
                text_overrides={
                    unclassified_path: (
                        unclassified_text
                        + f"\n# planted Rust floor {derived_floor}\n"
                    ),
                },
            )
        except ValueError as error:
            unclassified_file_detected = (
                f"{unclassified_path}: Rust floor literal(s) yielded zero "
                "file-level classifications"
                in str(error)
            )
        else:
            unclassified_file_detected = False
        if not unclassified_file_detected:
            missed.setdefault("rust-floor-partition", []).append(
                "unclassified-file"
            )

        try:
            version_check.rust_floor_partition_report(
                root,
                text_overrides={
                    unclassified_path: (
                        unclassified_text
                        + "\n# planted offline needs >= 1.75\n"
                    ),
                },
            )
        except ValueError as error:
            wrong_context_value_detected = (
                f"{unclassified_path}: floor-shaped context value(s) "
                "['1.75'] yielded zero file-level classifications"
                in str(error)
            )
        else:
            wrong_context_value_detected = False
        if not wrong_context_value_detected:
            missed.setdefault("rust-floor-context", []).append(
                "wrong-context-value"
            )

        release_restatement = version_check.RELEASE_VERSION_RESTATEMENTS[0]
        release_text = (root / release_restatement.path).read_text()
        release_match = release_restatement.pattern.search(release_text)
        if release_match is None:
            raise ConfigError(
                "README.md: cannot plant release-version restatement control"
            )
        stale_release_restatement = (
            release_text[: release_match.start("version")]
            + "9.9.9"
            + release_text[release_match.end("version") :]
        )
        canonical_release = tomllib.loads(
            (root / "apps/cored/Cargo.toml").read_text()
        )["package"]["version"]
        try:
            version_check.release_version_restatement_report(
                canonical_release,
                root,
                text_overrides={
                    release_restatement.path: stale_release_restatement
                },
            )
        except ValueError as error:
            stale_release_detected = (
                "README.md: project heading states 9.9.9, but executable "
                f"release authorities derive {canonical_release}"
                in str(error)
            )
        else:
            stale_release_detected = False
        if not stale_release_detected:
            missed.setdefault("release-version-restatement", []).append(
                "stale-readme-version"
            )

        governed_row_value = len("planted governed export row")
        governed_latest_value = governed_row_value + len("superseding")
        governed_architecture = (
            "# Architecture\n\n"
            "### Dated operational-residual dispositions\n\n"
            "| subject | disposition | trigger | measured observation |\n"
            "|---|---|---|---|\n"
            "| review-export size and retention bound (control) | accepted | "
            "export ceiling | control export of "
            f"**{governed_row_value} bytes / 1 file**. Governed "
            f"review-export bytes: `{governed_row_value}`. |\n"
        )
        governed_progress = (
            "# Progress\n\n"
            "- governed review-export measurement: "
            f"tree=`{'a' * 40}`; bytes=`{governed_row_value}`\n"
            "- governed review-export measurement: "
            f"tree=`{'b' * 40}`; bytes=`{governed_latest_value}`\n"
        )
        errors = []
        cycle_check.check_governed_export_margin(
            fixture / "ARCHITECTURE.md",
            governed_architecture,
            fixture / "PROGRESS.md",
            governed_progress,
            "closed",
            fixture,
            errors,
        )
        if not any(
            "governed review-export row is superseded" in error
            and f"latest_progress={governed_latest_value}" in error
            for error in errors
        ):
            missed.setdefault("governed-export-margin", []).append(
                "superseded-export-figure"
            )

        governed_audit_progress = (
            "# Progress\n\n"
            "- cycle-ending review-export audit: "
            f"closing_tree=`{'c' * 40}`; bytes=`{governed_row_value}`; "
            "audit_delta=`+0`\n"
            "- governed review-export measurement: "
            f"tree=`{'a' * 40}`; bytes=`{governed_row_value}`\n"
        )
        errors = []
        cycle_check.check_governed_export_margin(
            fixture / "ARCHITECTURE.md",
            governed_architecture,
            fixture / "PROGRESS.md",
            governed_audit_progress,
            "closed",
            fixture,
            errors,
        )
        if not any(
            "cycle-ending review-export audit must follow the last governed "
            "review-export measurement at the checked tree"
            in error
            for error in errors
        ):
            missed.setdefault("cycle-ending-export-audit", []).append(
                "misordered-cycle-ending-audit"
            )

        over_ceiling_value = cycle_check.MAX_EXPORT_BYTES + len(
            "planted written-figure excess"
        )
        over_ceiling_architecture = governed_architecture.replace(
            f"**{governed_row_value} bytes",
            f"**{over_ceiling_value} bytes",
        ).replace(
            f"review-export bytes: `{governed_row_value}`",
            f"review-export bytes: `{over_ceiling_value}`",
        )
        over_ceiling_progress = (
            "# Progress\n\n"
            "- governed review-export measurement: "
            f"tree=`{'a' * 40}`; bytes=`{over_ceiling_value}`\n"
        )
        errors = []
        cycle_check.check_governed_export_margin(
            fixture / "ARCHITECTURE.md",
            over_ceiling_architecture,
            fixture / "PROGRESS.md",
            over_ceiling_progress,
            "closed",
            fixture,
            errors,
        )
        if not any(
            "constrains the written figure at the checked tree and does not "
            "measure an export"
            in error
            for error in errors
        ):
            missed.setdefault("governed-export-ceiling", []).append(
                "written-figure-over-ceiling"
            )

        boundary_cycle = "v" + ".".join(
            str(part)
            for part in cycle_check.ARTIFACT_BYTE_BOUNDARY_FORWARD_BOUNDARY
        )
        boundary_runbook = (
            "# Boundary control\n\n"
            "- governed artifact byte boundary: path=`STATE.md`; bytes=`1`\n"
            "- governed artifact byte boundary: "
            "path=`config/protected-artifacts.json`; bytes=`1`\n\n"
            "## Deferred means deferred\n\n"
            "| Deferred item | Unchanged trigger | measured observation |\n"
            "|---|---|---|\n"
            "| Second `STATE.md` archival | the review-export attention "
            "predicate fires, "
            "or `STATE.md` reaches its governed artifact byte boundary | "
            f"{boundary_cycle} · 2026-08-01 — measured |\n"
        )
        live_architecture = (root / "ARCHITECTURE.md").read_text()
        live_prose_values = cycle_check.GOVERNED_EXPORT_ROW_PROSE_RE.findall(
            live_architecture
        )
        live_marker_values = cycle_check.GOVERNED_EXPORT_ROW_MARKER_RE.findall(
            live_architecture
        )
        if len(live_prose_values) != 1 or len(live_marker_values) != 1:
            raise ConfigError(
                "artifact-byte-boundary control requires exactly one live "
                "governed export prose value and machine marker"
            )
        live_prose = f"export of **{live_prose_values[0]} bytes**"
        live_marker = (
            "Governed review-export bytes: "
            f"`{live_marker_values[0]}`"
        )
        boundary_architecture = live_architecture.replace(
            live_prose,
            "export of **1 bytes**",
            1,
        ).replace(
            live_marker,
            "Governed review-export bytes: `1`",
            1,
        )
        boundary_fixture = fixture / "artifact-byte-boundary"
        (boundary_fixture / "config").mkdir(parents=True)
        (boundary_fixture / "STATE.md").write_text("crossed\n")
        (boundary_fixture / "config/protected-artifacts.json").write_text(
            "{}\n"
        )
        (boundary_fixture / "ARCHITECTURE.md").write_text(
            boundary_architecture
        )
        boundary_active = (
            boundary_fixture / f"TASKS-{boundary_cycle}-EXECUTION.md"
        )
        boundary_active.write_text(boundary_runbook)
        errors = []
        cycle_check.check_governed_artifact_byte_boundaries(
            boundary_active,
            boundary_runbook,
            boundary_fixture,
            errors,
            checked_tree="planted-tree",
        )
        if not any(
            "requires a dated 'trigger-fired disposition:'" in error
            for error in errors
        ):
            missed.setdefault("artifact-byte-boundary", []).append(
                "crossed-boundary-without-disposition"
            )

        original_state_spec = cycle_check.GOVERNED_ARTIFACT_ROW_SPECS[
            "STATE.md"
        ]
        cycle_check.GOVERNED_ARTIFACT_ROW_SPECS["STATE.md"] = (
            original_state_spec._replace(
                predicate_ids=(
                    *original_state_spec.predicate_ids,
                    "planted-undefined-predicate",
                )
            )
        )
        errors = []
        try:
            cycle_check.check_governed_artifact_trigger_predicates(errors)
        finally:
            cycle_check.GOVERNED_ARTIFACT_ROW_SPECS[
                "STATE.md"
            ] = original_state_spec
        if not any(
            "names undefined trigger predicate 'planted-undefined-predicate'"
            in error
            for error in errors
        ):
            missed.setdefault(
                "artifact-trigger-predicate-registry", []
            ).append("undefined-governed-trigger-predicate")

        attention_only_runbook = boundary_runbook.replace(
            "path=`STATE.md`; bytes=`1`",
            "path=`STATE.md`; bytes=`1000000`",
        ).replace(
            "path=`config/protected-artifacts.json`; bytes=`1`",
            "path=`config/protected-artifacts.json`; bytes=`1000000`",
        )
        (boundary_fixture / "ARCHITECTURE.md").write_text(live_architecture)
        errors = []
        cycle_check.check_governed_artifact_byte_boundaries(
            boundary_active,
            attention_only_runbook,
            boundary_fixture,
            errors,
            checked_tree="planted-attention-tree",
        )
        if not any(
            "review_export_attention=True" in error
            and "requires a dated 'trigger-fired disposition:'" in error
            for error in errors
        ):
            missed.setdefault(
                "artifact-trigger-predicate-evaluation", []
            ).append("attention-fired-row-reads-unfired")

        cycle_document_errors = cycle_check.cycle_document_crossing_errors(
            1,
            1,
            f"{boundary_cycle} · 2026-08-01 — measured without disposition",
        )
        if not any(
            "retained cycle-document set measures 1 raw bytes" in error
            for error in cycle_document_errors
        ):
            missed.setdefault("cycle-document-boundary", []).append(
                "crossing-without-disposition"
            )
        disposed_cycle_document_errors = (
            cycle_check.cycle_document_crossing_errors(
                1,
                1,
                f"{boundary_cycle} · 2026-08-01 — trigger-fired "
                "disposition: kind=`unheld-lever`; lever=`Grant H`; "
                "recoverable_bytes=`1`.",
            )
        )
        if disposed_cycle_document_errors:
            missed.setdefault("cycle-document-boundary", []).append(
                "valid-disposition-rejected"
            )

        trigger_cycle_parts = cycle_check.TRIGGER_IDENTITY_FORWARD_BOUNDARY
        active_trigger_cycle = "v" + ".".join(
            str(part) for part in trigger_cycle_parts
        )
        prior_trigger_cycle = (
            f"v{trigger_cycle_parts[0]}.{trigger_cycle_parts[1] - 1}"
        )
        ledger_cycle_parts = cycle_check.DEFERRED_LEDGER_FORWARD_BOUNDARY
        active_ledger_cycle = "v" + ".".join(
            str(part) for part in ledger_cycle_parts
        )
        prior_ledger_cycle = (
            f"v{ledger_cycle_parts[0]}.{ledger_cycle_parts[1] - 1}"
        )
        ledger_fixture = fixture / "deferred-ledger-control"
        ledger_path = ledger_fixture / cycle_check.DEFERRED_LEDGER_PATH
        ledger_path.parent.mkdir(parents=True)
        ledger_text = (
            "# Deferred ledger control\n\n"
            f"- **Ledger observation cycle:** `{prior_ledger_cycle}`\n\n"
            "## Deferred means deferred\n\n"
            "| Deferred item | Unchanged trigger | measured observation |\n"
            "|---|---|---|\n"
            "| active baseline | still active | "
            f"{prior_ledger_cycle} · 2026-07-30 — measured |\n"
        )
        ledger_path.write_text(ledger_text)
        ledger_errors = []
        cycle_check.deferred_authority(
            ledger_fixture / "docs/cycles/TASKS.md",
            "# Active control\n",
            ledger_fixture / "docs/cycles/PROGRESS.md",
            active_ledger_cycle,
            ledger_fixture,
            ledger_errors,
        )
        if not any(
            "canonical deferred ledger must name active cycle" in error
            for error in ledger_errors
        ):
            missed.setdefault("deferred-ledger-cycle", []).append(
                "stale-active-cycle"
            )

        trigger_path = fixture / "trigger-control.md"
        legacy_trigger_text = (
            "# Trigger control\n\n"
            "### Dated operational-residual dispositions\n\n"
            "| subject | disposition | trigger | measured observation |\n"
            "|---|---|---|---|\n"
            "| planted event | deferred | an operator session | "
            "no operator session occurred |\n"
        )
        errors = []
        trigger_rows = cycle_check.check_trigger_table(
            trigger_path,
            legacy_trigger_text,
            cycle_check.DATED_DISPOSITIONS_HEADING,
            "subject",
            fixture,
            errors,
        )
        expected_trigger_failure = (
            "trigger-bearing row 'planted event' requires a valid dated "
            "measured observation"
        )
        if trigger_rows != 1 or not any(
            expected_trigger_failure in error for error in errors
        ):
            missed.setdefault("trigger-freshness", []).append(
                "missing-trigger-measurement-date"
            )

        trigger_text = (
            "# Trigger control\n\n"
            "### Dated operational-residual dispositions\n\n"
            "| subject | disposition | trigger | Measured 2026-07-30 |\n"
            "|---|---|---|---|\n"
            "| planted event | deferred | an operator session | "
            f"{active_trigger_cycle} — no operator session occurred |\n"
        )
        errors = []
        trigger_rows = cycle_check.check_trigger_table(
            trigger_path,
            trigger_text,
            cycle_check.DATED_DISPOSITIONS_HEADING,
            "subject",
            fixture,
            errors,
            active_trigger_cycle,
        )
        if trigger_rows != 1 or not any(
            expected_trigger_failure in error for error in errors
        ):
            missed.setdefault("trigger-freshness", []).append(
                "header-only-trigger-measurement-date"
            )

        stale_trigger_text = trigger_text.replace(
            f"{active_trigger_cycle} — no operator session occurred",
            f"{prior_trigger_cycle} · 2026-07-30 — "
            "no operator session occurred",
        )
        errors = []
        trigger_rows = cycle_check.check_trigger_table(
            trigger_path,
            stale_trigger_text,
            cycle_check.DATED_DISPOSITIONS_HEADING,
            "subject",
            fixture,
            errors,
            active_trigger_cycle,
        )
        expected_cycle_failure = (
            "trigger-bearing row 'planted event' requires a measured "
            f"observation naming active cycle {active_trigger_cycle!r}"
        )
        if trigger_rows != 1 or not any(
            expected_cycle_failure in error for error in errors
        ):
            missed.setdefault("trigger-freshness", []).append(
                "stale-trigger-cycle-identity"
            )

        cycles = fixture / "docs" / "cycles"
        cycles.mkdir(parents=True)
        prior_runbook = (
            cycles
            / f"TASKS-{prior_trigger_cycle}-EXECUTION.md"
        )
        active_runbook = (
            cycles
            / f"TASKS-{active_trigger_cycle}-EXECUTION.md"
        )
        prior_runbook.write_text(
            "# Prior trigger control\n\n"
            "## Deferred means deferred\n\n"
            "| Deferred item | Unchanged trigger | measured observation |\n"
            "|---|---|---|\n"
            "| planted carry-forward | still active | "
            f"{prior_trigger_cycle} · 2026-07-30 — measured |\n"
        )
        active_text = (
            "# Active trigger control\n\n"
            "## Deferred means deferred\n\n"
            "| Deferred item | Unchanged trigger | measured observation |\n"
            "|---|---|---|\n"
            "| active baseline | still active | "
            f"{active_trigger_cycle} · 2026-07-30 — measured |\n"
        )
        active_runbook.write_text(active_text)
        errors = []
        cycle_check.check_deferred_carry_forward(
            active_runbook,
            active_text,
            fixture,
            errors,
            prior_path=prior_runbook,
            prior_text=prior_runbook.read_text(),
        )
        expected_carry_failure = (
            "deferred subject 'planted carry-forward' from immediately prior "
        )
        if not any(
            expected_carry_failure in error for error in errors
        ):
            missed.setdefault("trigger-carry-forward", []).append(
                "silently-dropped-trigger-subject"
            )

        reworded_text = prior_runbook.read_text().replace(
            "still active", "reworded trigger"
        )
        errors = []
        cycle_check.check_deferred_carry_forward(
            active_runbook,
            reworded_text,
            fixture,
            errors,
            prior_path=prior_runbook,
            prior_text=prior_runbook.read_text(),
        )
        if not any("changes its trigger" in error for error in errors):
            missed.setdefault("trigger-byte-fidelity", []).append(
                "reworded-trigger"
            )

    population_node = "tests/test_population.py::test_on_site"
    local_population = {
        "schema_version": 1,
        "collected": 1,
        "passed": 1,
        "failed": 0,
        "on_site": [population_node],
        "skipped": [],
    }
    unmarked_hosted_population = {
        "schema_version": 1,
        "collected": 1,
        "passed": 0,
        "failed": 0,
        "on_site": [population_node],
        "skipped": [
            {
                "node_id": population_node,
                "reason": "planted on-site environment difference",
                "markers": ["skipif"],
            }
        ],
    }
    try:
        local_summary = test_population.parse_summary(
            local_population,
            "local planted control",
        )
        hosted_summary = test_population.parse_summary(
            unmarked_hosted_population,
            "hosted planted control",
        )
        test_population.compare_populations(local_summary, hosted_summary)
    except test_population.PopulationError:
        pass
    else:
        missed.setdefault("test-population", []).append("unmarked-skip")

    coverage_path = root / "apps/cored/src/main.rs"
    coverage_source = production_text(
        coverage_path.relative_to(root),
        coverage_path.read_text(),
    )
    assessment_call = ".assess_source_window_coverage_before_insert("
    append_call = ".append_new("
    assessment_position = coverage_source.find(assessment_call)
    append_position = coverage_source.find(append_call)
    if (
        coverage_source.count(assessment_call) != 1
        or append_position < 0
        or assessment_position > append_position
    ):
        missed.setdefault("coverage-detection", []).append(
            "overlap-before-insert"
        )
    partitioned_call = (
        ".assess_source_window_coverage_before_insert(sel.source.id(), &docs)"
    )
    if coverage_source.count(partitioned_call) != 1:
        missed.setdefault("coverage-detection", []).append(
            "per-source-partition"
        )

    findings: list[str] = []
    for group, names in missed.items():
        marker = PUBLICATION_CONTROL_MARKERS[group]
        if group == "test-population":
            source_relative = "tools/test_population.py"
        elif group == "coverage-detection":
            source_relative = "apps/cored/src/main.rs"
        elif group in {
            "export-tracked",
            "raw-wire-population",
            "raw-wire-missing-exclusion",
            "raw-wire-extra-exclusion",
            "review-manifest-population",
            "review-manifest-missing-exclusion",
            "review-manifest-extra-exclusion",
            "review-projection-staleness",
            "review-export-attention-boundary",
            "trigger-disposition-substance",
        }:
            source_relative = "tools/export_check.py"
        elif group in {
            "rust-floor-restatement",
            "net-floor-restatement",
            "rust-floor-partition",
            "rust-floor-context",
            "release-version-restatement",
        }:
            source_relative = "tools/version_check.py"
        else:
            source_relative = "tools/cycle_check.py"
        source_path = root / source_relative
        source = source_path.read_text()
        if source.count(marker) != 1:
            raise ConfigError(
                f"{source_relative}: R12 marker {marker!r} must occur once"
            )
        line = source.count("\n", 0, source.index(marker)) + 1
        if group == "test-population":
            finding_kind = "test-population planted controls"
        elif group == "coverage-detection":
            finding_kind = "coverage-detection planted controls"
        elif group == "review-export-retention":
            finding_kind = "review-export-retention planted controls"
        elif group == "export-tracked":
            finding_kind = "tracked-export planted controls"
        elif group == "raw-wire-population":
            finding_kind = "raw-wire-population planted controls"
        elif group == "raw-wire-missing-exclusion":
            finding_kind = "raw-wire-missing-exclusion planted controls"
        elif group == "raw-wire-extra-exclusion":
            finding_kind = "raw-wire-extra-exclusion planted controls"
        elif group == "review-manifest-population":
            finding_kind = "review-manifest-population planted controls"
        elif group == "review-manifest-missing-exclusion":
            finding_kind = "review-manifest-missing-exclusion planted controls"
        elif group == "review-manifest-extra-exclusion":
            finding_kind = "review-manifest-extra-exclusion planted controls"
        elif group == "review-projection-staleness":
            finding_kind = "review-projection-staleness planted controls"
        elif group == "review-export-attention-boundary":
            finding_kind = "review-export-attention-boundary planted controls"
        elif group == "trigger-disposition-substance":
            finding_kind = "trigger-disposition-substance planted controls"
        elif group == "declared-scope-population":
            finding_kind = "declared-scope-population planted controls"
        elif group == "trigger-boundary-order":
            finding_kind = "trigger-boundary-order planted controls"
        elif group == "rust-floor-restatement":
            finding_kind = "rust-floor-restatement planted controls"
        elif group == "net-floor-restatement":
            finding_kind = "net-floor-restatement planted controls"
        elif group == "rust-floor-partition":
            finding_kind = "rust-floor-partition planted controls"
        elif group == "rust-floor-context":
            finding_kind = "rust-floor-context planted controls"
        elif group == "release-version-restatement":
            finding_kind = "release-version-restatement planted controls"
        elif group == "governed-export-margin":
            finding_kind = "governed-export-margin planted controls"
        elif group == "governed-export-margin-kind":
            finding_kind = "governed-export-margin-kind planted controls"
        elif group == "governed-export-margin-basis":
            finding_kind = "governed-export-margin-basis planted controls"
        elif group == "state-region-contract":
            finding_kind = "state-region-contract planted controls"
        elif group == "governed-export-ceiling":
            finding_kind = "governed-export-ceiling planted controls"
        elif group == "artifact-byte-boundary":
            finding_kind = "artifact-byte-boundary planted controls"
        elif group == "artifact-trigger-predicate-registry":
            finding_kind = "artifact-trigger-predicate-registry planted controls"
        elif group == "artifact-trigger-predicate-evaluation":
            finding_kind = (
                "artifact-trigger-predicate-evaluation planted controls"
            )
        elif group == "cycle-ending-export-audit":
            finding_kind = "cycle-ending-export-audit planted controls"
        elif group == "cycle-document-boundary":
            finding_kind = "cycle-document-boundary planted controls"
        elif group in {
            "deferred-ledger-cycle",
            "trigger-carry-forward",
            "trigger-byte-fidelity",
        }:
            finding_kind = "deferred-ledger planted controls"
        else:
            finding_kind = "publication planted controls"
        findings.append(
            f"{source_relative}:{line}: {finding_kind} "
            f"were not detected: {', '.join(names)}"
        )
    return findings


def r17_findings(root: Path) -> list[str]:
    """Exercise remote measurement and publication-order controls."""
    cycle_check = _load_cycle_check_for_control(root)
    boundary = cycle_check.REMOTE_WITNESS_FORWARD_BOUNDARY
    forward_cycle = "v" + ".".join(str(part) for part in boundary)
    historical_parts = (*boundary[:-1], boundary[-1] - 1)
    historical_cycle = "v" + ".".join(str(part) for part in historical_parts)
    expected = "a" * 40
    measured = "b" * 40
    spec = cycle_check.RemoteWitnessSpec(
        "origin",
        {"refs/heads/main": expected},
        frozenset(),
        "test-no-relation",
        {},
    )
    missed: list[tuple[str, str]] = []

    mismatch = cycle_check.evaluate_remote_witness(
        root,
        spec,
        {"refs/heads/main": measured},
        "queried",
    )
    if mismatch.verdict != "disagreeing" or not mismatch.errors:
        missed.append(
            (
                "remote disagreement is fatal.",
                "remote-mismatch",
            )
        )

    offline = cycle_check.evaluate_remote_witness(
        root,
        spec,
        None,
        "offline-control",
    )
    if offline.verdict != "unavailable" or offline.errors:
        missed.append(
            (
                "offline remote-witness satisfiability.",
                "offline-unavailable",
            )
        )

    same_cycle_errors: list[str] = []
    cycle_check.check_published_cycle_audit_contract(
        forward_cycle,
        "absent",
        "no audit in the published progress blob",
        same_cycle_errors,
    )
    if not same_cycle_errors:
        missed.append(
            (
                "same-cycle publication audit ordering.",
                "same-cycle-audit-outside-tip",
            )
        )

    historical_errors: list[str] = []
    cycle_check.check_published_cycle_audit_contract(
        historical_cycle,
        "absent",
        "historical cross-cycle shape",
        historical_errors,
    )
    if historical_errors:
        missed.append(
            (
                "historical cross-cycle admission boundary.",
                "historical-cross-cycle",
            )
        )

    source_path = root / "tools/cycle_check.py"
    source = source_path.read_text()
    findings: list[str] = []
    for marker_suffix, name in missed:
        marker = f"# Invariant R17 control site: {marker_suffix}"
        if source.count(marker) != 1:
            raise ConfigError(
                f"tools/cycle_check.py: R17 marker {marker!r} must occur once"
            )
        line = source.count("\n", 0, source.index(marker)) + 1
        findings.append(
            f"tools/cycle_check.py:{line}: remote-witness planted controls "
            f"were not detected: {name}"
        )
    return findings


def r18_findings(root: Path) -> list[str]:
    markers = (*RETIRED_AMENDMENT_BASENAMES, RETIRED_AMENDMENT_FAMILY_PATTERN)
    findings: list[str] = []
    for path, source in tracked_texts(root):
        relative = path.relative_to(root)
        dated_history = relative == Path("STATE.md") or (
            relative.parent == Path("docs/cycles")
            and DATED_CYCLE_RECORD.fullmatch(relative.name) is not None
        )
        for marker in markers:
            for match in re.finditer(re.escape(marker), source):
                if dated_history:
                    continue
                findings.append(
                    f"{location(root, path, source, match.start())}: retired "
                    "amendment-input token appears outside the dated-"
                    "history allowance"
                )
    return findings


def r19_findings(root: Path) -> list[str]:
    """Require each governed directional series to use one measured stage."""
    relative = Path("ARCHITECTURE.md")
    path = root / relative
    try:
        source = path.read_text()
    except OSError as error:
        raise ConfigError(f"{relative}: {error}") from error

    matches = list(GOVERNED_DIRECTIONAL_SERIES_RE.finditer(source))
    findings: list[str] = []
    if source.count(GOVERNED_DIRECTIONAL_SERIES_PREFIX) != len(matches):
        findings.append(
            f"{relative}:1: governed directional series marker is malformed"
        )
        return findings
    if len(matches) != 2:
        findings.append(
            f"{relative}:1: governed directional series requires exactly "
            f"export and state markers, found {len(matches)}"
        )
        return findings

    shapes: dict[str, list[tuple[tuple[int, ...], str, int]]] = {}
    for match in matches:
        line_start = source.rfind("\n", 0, match.start()) + 1
        line_end = source.find("\n", match.end())
        if line_end < 0:
            line_end = len(source)
        if not source[line_start:line_end].startswith(
            "| review-export size and retention bound ("
        ):
            findings.append(
                f"{location(root, path, source, match.start())}: governed "
                "directional series must occur in the review-export "
                "governed row's measured cell"
            )
            continue

        metric = match.group("metric")
        if metric not in {"export", "state"} or metric in shapes:
            findings.append(
                f"{location(root, path, source, match.start())}: governed "
                f"directional series metric is duplicate or unknown: {metric}"
            )
            continue

        raw_members = match.group("members").split(",")
        members = [
            GOVERNED_DIRECTIONAL_MEMBER_RE.fullmatch(raw)
            for raw in raw_members
        ]
        if len(members) < 3 or any(member is None for member in members):
            findings.append(
                f"{location(root, path, source, match.start())}: governed "
                f"directional {metric} series requires at least three valid "
                "cycle@stage=value witnesses"
            )
            continue

        parsed: list[tuple[tuple[int, ...], str, int]] = []
        labels: list[str] = []
        for member in members:
            assert member is not None
            cycle_label = member.group("cycle")
            version = tuple(
                int(part) for part in cycle_label[1:].split(".")
            )
            stage = member.group("stage")
            parsed.append((version, stage, int(member.group("value"))))
            labels.append(f"{cycle_label}={stage}")

        stages = {stage for _, stage, _ in parsed}
        # Invariant R19 control site: cross-kind directional member rejection.
        if len(stages) != 1:
            findings.append(
                f"{location(root, path, source, match.start())}: governed "
                f"directional {metric} series mixes measurement stages: "
                + ", ".join(labels)
            )
            continue

        versions = [version for version, _, _ in parsed]
        consecutive = all(
            len(previous) == len(current)
            and previous[:-1] == current[:-1]
            and current[-1] == previous[-1] + 1
            for previous, current in zip(versions, versions[1:])
        )
        if not consecutive:
            findings.append(
                f"{location(root, path, source, match.start())}: governed "
                f"directional {metric} series cycles are not consecutive"
            )
            continue

        values = [value for _, _, value in parsed]
        declared_window = (int(match.group("lower")), int(match.group("upper")))
        derived_window = (min(values), max(values))
        if declared_window != derived_window:
            findings.append(
                f"{location(root, path, source, match.start())}: governed "
                f"directional {metric} window {declared_window[0]}-"
                f"{declared_window[1]} disagrees with member-derived "
                f"{derived_window[0]}-{derived_window[1]}"
            )
            continue
        shapes[metric] = parsed

    if set(shapes) == {"export", "state"}:
        export_shape = [(version, stage) for version, stage, _ in shapes["export"]]
        state_shape = [(version, stage) for version, stage, _ in shapes["state"]]
        if export_shape != state_shape:
            first = matches[0]
            findings.append(
                f"{location(root, path, source, first.start())}: governed "
                "directional export and state series do not share one "
                "cycle/stage population"
            )
    return findings


def r20_findings(root: Path) -> list[str]:
    """Bind the one-step successor cap to three same-kind observations."""
    relative = Path("ARCHITECTURE.md")
    path = root / relative
    try:
        source = path.read_text()
    except OSError as error:
        raise ConfigError(f"{relative}: {error}") from error

    matches = list(GOVERNED_ONE_STEP_CAP_RE.finditer(source))
    findings: list[str] = []
    if source.count(GOVERNED_ONE_STEP_CAP_PREFIX) != len(matches):
        findings.append(f"{relative}:1: governed one-step cap marker is malformed")
        return findings
    if len(matches) != 2:
        findings.append(
            f"{relative}:1: governed one-step cap requires exactly export and "
            f"state markers, found {len(matches)}"
        )
        return findings

    shapes: dict[str, list[tuple[tuple[int, ...], str, int]]] = {}
    for match in matches:
        line_start = source.rfind("\n", 0, match.start()) + 1
        line_end = source.find("\n", match.end())
        if line_end < 0:
            line_end = len(source)
        if not source[line_start:line_end].startswith(
            "| review-export size and retention bound ("
        ):
            findings.append(
                f"{location(root, path, source, match.start())}: governed "
                "one-step cap must occur in the review-export governed row's "
                "measured cell"
            )
            continue

        metric = match.group("metric")
        if metric not in {"export", "state"} or metric in shapes:
            findings.append(
                f"{location(root, path, source, match.start())}: governed "
                f"one-step cap metric is duplicate or unknown: {metric}"
            )
            continue
        if (
            match.group("method") != "latest-plus-max-positive-difference"
            or match.group("refutes") != "above-cap"
            or match.group("on_refute")
            != "measured-only-zero-positive-allowance"
        ):
            findings.append(
                f"{location(root, path, source, match.start())}: governed "
                f"one-step {metric} cap has an unsupported method, refutation "
                "direction, or successor"
            )
            continue

        raw_members = match.group("members").split(",")
        members = [
            GOVERNED_DIRECTIONAL_MEMBER_RE.fullmatch(raw)
            for raw in raw_members
        ]
        if len(members) != 3 or any(member is None for member in members):
            findings.append(
                f"{location(root, path, source, match.start())}: governed "
                f"one-step {metric} cap requires exactly three valid "
                "cycle@stage=value witnesses"
            )
            continue

        parsed: list[tuple[tuple[int, ...], str, int]] = []
        for member in members:
            assert member is not None
            parsed.append(
                (
                    tuple(
                        int(part)
                        for part in member.group("cycle")[1:].split(".")
                    ),
                    member.group("stage"),
                    int(member.group("value")),
                )
            )
        if len({stage for _, stage, _ in parsed}) != 1:
            findings.append(
                f"{location(root, path, source, match.start())}: governed "
                f"one-step {metric} cap mixes measurement stages"
            )
            continue
        versions = [version for version, _, _ in parsed]
        if not all(
            len(previous) == len(current)
            and previous[:-1] == current[:-1]
            and current[-1] == previous[-1] + 1
            for previous, current in zip(versions, versions[1:])
        ):
            findings.append(
                f"{location(root, path, source, match.start())}: governed "
                f"one-step {metric} cap cycles are not consecutive"
            )
            continue

        values = [value for _, _, value in parsed]
        differences = [
            current - previous for previous, current in zip(values, values[1:])
        ]
        derived_cap = values[-1] + max(0, *differences)
        declared_cap = int(match.group("cap"))
        # Invariant R20 control site: derived one-step cap rejection.
        if declared_cap != derived_cap:
            findings.append(
                f"{location(root, path, source, match.start())}: governed "
                f"one-step {metric} cap {declared_cap} disagrees with derived "
                f"{derived_cap}"
            )
            continue
        shapes[metric] = parsed

    if set(shapes) == {"export", "state"}:
        export_shape = [(version, stage) for version, stage, _ in shapes["export"]]
        state_shape = [(version, stage) for version, stage, _ in shapes["state"]]
        if export_shape != state_shape:
            first = matches[0]
            findings.append(
                f"{location(root, path, source, first.start())}: governed "
                "one-step export and state caps do not share one cycle/stage "
                "population"
            )
    return findings


CHECKLIST_CONTROL_MARKERS = {
    "all-unbolded": (
        "Invariant R13 control site: bold and plain checked task boxes."
    ),
    "unmatched-progress": (
        "Invariant R13 control site: progress-entry correspondence."
    ),
    "zero-valid": (
        "Invariant R13 control site: zero-valid rejection."
    ),
    "invalid-not-silenced": (
        "Invariant R13 control site: invalid entries remain findings."
    ),
    "unordered": (
        "Invariant R13 control site: append-order supersession authority."
    ),
    "unconditional-supersession": (
        "Invariant R13 control site: append-order supersession authority."
    ),
    "append-order-not-date": (
        "Invariant R13 control site: append-order supersession authority."
    ),
    "missing-step-box": (
        "Invariant R13 control site: derived step-to-box coverage."
    ),
    "unqualified-forward": (
        "Invariant R13 control site: forward runbook qualification."
    ),
}


def _r13_fixture_result(
    checklist_audit,
    runbook_text: str,
    progress_text: str,
) -> tuple[int, str]:
    with tempfile.TemporaryDirectory(prefix="invariant-scan-R13-") as raw:
        fixture = Path(raw) / "tree"
        cycles = fixture / "docs" / "cycles"
        config = fixture / "config"
        cycles.mkdir(parents=True)
        config.mkdir(parents=True)
        fixture_cycle = "v" + "1.0"
        fixture_runbook = f"TASKS-{fixture_cycle}-EXECUTION.md"
        fixture_progress = f"PROGRESS-{fixture_cycle}.md"
        (cycles / fixture_runbook).write_text(runbook_text)
        (cycles / fixture_progress).write_text(progress_text)
        empty_exemptions = {
            "schema_version": 1,
            "record_date": "2026-08-03",
            "accepted_by": "R13 planted control",
            "exemptions": [],
        }
        empty_retractions = {
            "schema_version": 1,
            "record_date": "2026-08-03",
            "accepted_by": "R13 planted control",
            "retractions": [],
        }
        (config / "checklist-exemptions.json").write_text(
            json.dumps(empty_exemptions)
        )
        (config / "checklist-retractions.json").write_text(
            json.dumps(empty_retractions)
        )
        prior_commit_exists = checklist_audit.commit_exists
        checklist_audit.commit_exists = lambda _root, _commit: True
        output = io.StringIO()
        try:
            with contextlib.redirect_stdout(output), contextlib.redirect_stderr(
                output
            ):
                status = checklist_audit.run(fixture)
        finally:
            checklist_audit.commit_exists = prior_commit_exists
        return status, output.getvalue()


def r13_findings(root: Path) -> list[str]:
    """Prove checklist coverage is non-vacuous on planted runbook shapes."""
    checklist_audit = _load_checklist_audit_for_control(root)
    valid_plain_runbook = (
        "# fixture\n\n"
        "## Step 1 · PLAIN — fixture\n\n"
        "## Cycle checklist\n\n"
        "- [x] PLAIN — unbolded task box\n"
    )
    valid_plain_progress = (
        "# progress\n\n"
        "### 2026-08-03 · PLAIN — fixture\n\n"
        f"- runbook: `TASKS-{'v' + '1.0'}-EXECUTION.md`\n"
        "- commit: aaaaaaa\n"
    )
    unmatched_runbook = (
        "# fixture\n\n"
        "## Step 1 · MISSING — fixture\n\n"
        "## Cycle checklist\n\n"
        "- [x] **MISSING** — task box\n"
    )
    unmatched_progress = (
        "# progress\n\n"
        "### 2026-08-03 · OTHER — fixture\n\n"
        "- commit: bbbbbbb\n"
    )
    missing_step_runbook = (
        "# fixture\n\n"
        "## Step 1 · ONE — fixture\n\n"
        "## Step 2 · TWO — fixture\n\n"
        "## Cycle checklist\n\n"
        "- [x] **ONE** — sole task box\n"
    )
    missing_step_progress = (
        "# progress\n\n"
        "### 2026-08-03 · ONE — fixture\n\n"
        "- commit: ccccccc\n"
    )
    unqualified_progress = (
        "# progress\n\n"
        "### 2026-08-03 · PLAIN — fixture\n\n"
        "- commit: ddddddd\n"
    )
    duplicate_runbook = (
        "# fixture\n\n"
        "## Step 1 · REPEAT\n\n"
        "## Cycle checklist\n\n"
        "- [x] REPEAT — repeated task box\n"
    )
    append_order_progress = (
        "# progress\n\n"
        "### 2026-08-05 · REPEAT — lexically later commit first\n\n"
        f"- runbook: `TASKS-{'v' + '1.0'}-EXECUTION.md`\n"
        "- commit: fffffff\n\n"
        "### 2026-08-05 · REPEAT — lexically earlier commit last\n\n"
        f"- runbook: `TASKS-{'v' + '1.0'}-EXECUTION.md`\n"
        "- commit: aaaaaaa\n"
    )
    zero_valid_progress = append_order_progress.replace(
        "- commit: fffffff", "- commit: invalid-a"
    ).replace("- commit: aaaaaaa", "- commit: invalid-b")
    invalid_then_valid_progress = append_order_progress.replace(
        "- commit: fffffff", "- commit: invalid-a"
    )

    missed: list[str] = []
    status, _ = _r13_fixture_result(
        checklist_audit,
        valid_plain_runbook,
        valid_plain_progress,
    )
    if status != 0:
        missed.append("all-unbolded")

    status, output = _r13_fixture_result(
        checklist_audit,
        unmatched_runbook,
        unmatched_progress,
    )
    if status != 1 or "has no matching entry" not in output:
        missed.append("unmatched-progress")

    status, output = _r13_fixture_result(
        checklist_audit,
        missing_step_runbook,
        missing_step_progress,
    )
    if status != 1 or "has no task box; expected exactly one" not in output:
        missed.append("missing-step-box")

    status, output = _r13_fixture_result(
        checklist_audit,
        valid_plain_runbook,
        unqualified_progress,
    )
    if status != 1 or "requires one runbook-qualified entry" not in output:
        missed.append("unqualified-forward")

    status, output = _r13_fixture_result(
        checklist_audit,
        duplicate_runbook,
        zero_valid_progress,
    )
    if status != 1 or "resolves to zero valid candidate entries" not in output:
        missed.append("zero-valid")

    status, output = _r13_fixture_result(
        checklist_audit,
        duplicate_runbook,
        invalid_then_valid_progress,
    )
    if status != 1 or "non-hash commit value 'invalid-a'" not in output:
        missed.append("invalid-not-silenced")

    reversed_entries = [
        checklist_audit.Entry(
            "REOPEN",
            "2026-08-05",
            20,
            ["- commit: aaaaaaa"],
            f"TASKS-{'v' + '1.0'}-EXECUTION.md",
        ),
        checklist_audit.Entry(
            "REOPEN",
            "2026-08-05",
            10,
            ["- commit: bbbbbbb"],
            f"TASKS-{'v' + '1.0'}-EXECUTION.md",
        ),
    ]
    prior_commit_exists = checklist_audit.commit_exists
    checklist_audit.commit_exists = lambda _root, _commit: True
    try:
        _, order_failures = checklist_audit.matching_commit(
            Path("."),
            Path(f"TASKS-{'v' + '1.0'}-EXECUTION.md"),
            Path(f"PROGRESS-{'v' + '1.0'}.md"),
            reversed_entries,
            checklist_audit.Box("REOPEN", 1, True, False),
            True,
        )
    finally:
        checklist_audit.commit_exists = prior_commit_exists
    if not any(
        "cannot be ordered by append position" in item
        for item in order_failures
    ):
        missed.append("unordered")

    status, output = _r13_fixture_result(
        checklist_audit,
        duplicate_runbook,
        append_order_progress,
    )
    if status != 0 or "authoritative=aaaaaaa" not in output:
        missed.append("unconditional-supersession")

    status, output = _r13_fixture_result(
        checklist_audit,
        duplicate_runbook,
        append_order_progress,
    )
    if status != 0 or "authoritative=aaaaaaa" not in output:
        missed.append("append-order-not-date")

    source_relative = Path("tools/checklist_audit.py")
    source_text = (root / source_relative).read_text()
    findings: list[str] = []
    for name in missed:
        marker = CHECKLIST_CONTROL_MARKERS[name]
        if source_text.count(marker) != 1:
            raise ConfigError(
                f"{source_relative}: expected exactly one R13 marker {marker!r}"
            )
        line = source_text.count("\n", 0, source_text.index(marker)) + 1
        findings.append(
            f"{source_relative}:{line}: checklist planted controls were not "
            f"detected: {name}"
        )
    return findings


def r14_findings(root: Path) -> list[str]:
    """Prove store and view consume one sector-partitioned identity rule."""
    expected_sites = {
        (EXTRACT, "dedup_near", False),
        (STORE, "assign_canonical_ids_tx", True),
    }
    seen: set[tuple[Path, str, bool]] = set()
    findings: list[str] = []

    for path in rust_files(root):
        relative = path.relative_to(root)
        source = production_text(relative, path.read_text())
        for match in DEDUP_IDENTITY_CALL.finditer(source):
            prefix = source[max(0, match.start() - 32) : match.start()]
            if re.search(r"\bfn\s*$", prefix):
                continue
            declaration = _enclosing_function(source, match.start())
            caller = (
                declaration.group("name")
                if declaration is not None
                else "<module>"
            )
            site = (relative, caller, match.group("qualified") is not None)
            if site not in expected_sites:
                findings.append(
                    f"{location(root, path, source, match.start())}: unexpected "
                    f"assign_dedup_identity call in {caller}"
                )
            seen.add(site)

    for relative, caller, qualified in sorted(
        expected_sites - seen,
        key=lambda item: (str(item[0]), item[1], item[2]),
    ):
        path = root / relative
        source = production_text(relative, path.read_text())
        declaration = next(
            (
                item
                for item in RUST_FUNCTION.finditer(source)
                if item.group("name") == caller
            ),
            None,
        )
        line = (
            location(root, path, source, declaration.start())
            if declaration is not None
            else f"{relative}:1"
        )
        prefix = "intel_extract::" if qualified else ""
        findings.append(
            f"{line}: {caller} must call {prefix}assign_dedup_identity"
        )

    extract_path = root / EXTRACT
    extract_source = production_text(EXTRACT, extract_path.read_text())
    declarations = [
        declaration
        for declaration in RUST_FUNCTION.finditer(extract_source)
        if declaration.group("name") == "assign_dedup_identity"
    ]
    partition = (
        "let kept = kept_by_sector.entry(candidate.sector.clone()).or_default();"
    )
    if len(declarations) != 1 or extract_source.count(partition) != 1:
        line = (
            location(root, extract_path, extract_source, declarations[0].start())
            if declarations
            else f"{EXTRACT}:1"
        )
        findings.append(
            f"{line}: assign_dedup_identity must partition candidates by sector"
        )
    return findings


DOMAIN_MANIFEST_ERROR_RE = re.compile(
    r"^domain-manifest: ERROR: (?P<kind>[^ ]+) at (?P<path>.+): before=",
    re.MULTILINE,
)
DOMAIN_MODEL_PATH = Path("shell/intel_shell/api_models.py")
DOMAIN_CONTROL_MARKERS = {
    "enum-variant-added": (
        "# Invariant R15 control site: signal-kind value domain.",
        "public response-domain manifest must reject an added enum variant",
    ),
    "field-removed": (
        "# Invariant R15 control site: signals graph field domain.",
        "public response-domain manifest must reject a removed field",
    ),
    "field-type-changed": (
        "# Invariant R15 control site: search rank type domain.",
        "public response-domain manifest must reject a changed field type",
    ),
}


def r15_findings(root: Path) -> list[str]:
    """Bind every declared public response field/domain to its release baseline."""
    environment = os.environ.copy()
    python_path = str(root / "shell")
    if environment.get("PYTHONPATH"):
        python_path += os.pathsep + environment["PYTHONPATH"]
    environment["PYTHONPATH"] = python_path
    result = subprocess.run(
        [sys.executable, "tools/domain_manifest.py", "check"],
        cwd=root,
        env=environment,
        check=False,
        text=True,
        capture_output=True,
    )
    if result.returncode == 0:
        return []
    if result.returncode != 1:
        detail = (result.stdout + result.stderr).strip()
        raise ConfigError(
            "public response-domain manifest check could not execute: "
            f"status={result.returncode} output={detail!r}"
        )

    differences = [match.groupdict() for match in DOMAIN_MANIFEST_ERROR_RE.finditer(result.stdout)]
    if not differences:
        raise ConfigError(
            "public response-domain manifest failed without a parseable difference: "
            f"{result.stdout.strip()!r}"
        )

    controls: set[str] = set()
    generic: list[dict[str, str]] = []
    for difference in differences:
        kind = difference["kind"]
        path = difference["path"]
        if kind == "value-added" and path.endswith(
            ".fields.kind.domain.values"
        ):
            controls.add("enum-variant-added")
        elif kind == "field-removed" and path.endswith(".fields.graph"):
            controls.add("field-removed")
        elif kind == "type-changed" and path.endswith(
            ".fields.rank.domain.kind"
        ):
            controls.add("field-type-changed")
        else:
            generic.append(difference)

    source = (root / DOMAIN_MODEL_PATH).read_text()
    findings: list[str] = []
    for control in sorted(controls):
        marker, message = DOMAIN_CONTROL_MARKERS[control]
        if source.count(marker) != 1:
            raise ConfigError(
                f"{DOMAIN_MODEL_PATH}: expected exactly one R15 marker {marker!r}"
            )
        line = source.count("\n", 0, source.index(marker)) + 1
        findings.append(f"{DOMAIN_MODEL_PATH}:{line}: {message}")

    if generic:
        marker = "class Difference:"
        tool_path = Path("tools/domain_manifest.py")
        tool_source = (root / tool_path).read_text()
        if tool_source.count(marker) != 1:
            raise ConfigError(
                f"{tool_path}: expected exactly one generic difference anchor"
            )
        line = tool_source.count("\n", 0, tool_source.index(marker)) + 1
        for difference in generic:
            findings.append(
                f"{tool_path}:{line}: public response-domain manifest differs: "
                f"{difference['kind']} at {difference['path']}"
            )
    return findings


RUN_HARNESS = Path("run")
R16_PREFLIGHT = (
    '  step "artifact-integrity preflight — verify protected evidence bytes"\n'
    "  cmd_verify_artifacts\n"
)


def _shell_function(source: str, name: str, following: str) -> tuple[str, int]:
    declaration = f"{name}() {{"
    matches = list(re.finditer(rf"(?m)^{re.escape(declaration)}$", source))
    if len(matches) != 1:
        raise ConfigError(
            f"{RUN_HARNESS}: expected exactly one {declaration!r}"
        )
    start = matches[0].start()
    end = source.index(f"\n}}\n\n{following}", start) + 2
    return source[start:end], start


def r16_findings(root: Path) -> list[str]:
    """Bind the bounded SEC wire command to its executable safety contract."""
    path = root / RUN_HARNESS
    source = path.read_text()
    function, function_start = _shell_function(
        source,
        "cmd_harvest_sec",
        "# Print resolved, non-secret configuration",
    )
    protected, protected_start = _shell_function(
        source,
        "refuse_protected_harvest",
        "need_cargo() {",
    )
    harvest_path, harvest_path_start = _shell_function(
        source,
        "harvest_db_path",
        "refuse_protected_harvest() {",
    )
    fresh_path, fresh_path_start = _shell_function(
        source,
        "fresh_harvest_db_path",
        "harvest_db_path() {",
    )

    function_line = source.count("\n", 0, function_start) + 1
    protected_line = source.count("\n", 0, protected_start) + 1
    harvest_path_line = source.count("\n", 0, harvest_path_start) + 1
    fresh_path_line = source.count("\n", 0, fresh_path_start) + 1
    findings: list[str] = []

    def function_finding(message: str) -> None:
        findings.append(f"{RUN_HARNESS}:{function_line}: {message}")

    preflight_position = function.find(R16_PREFLIGHT)
    later_work = (
        "need_cargo; ensure_venv",
        "cargo build -p cored --features net --locked",
        'CORE_DB="$HARVEST_DB" _start_cored "config/core.json"',
        "curl -sS",
    )
    later_positions = [function.find(fragment) for fragment in later_work]
    verifier = (
        "cmd_verify_artifacts() {\n"
        '  python3 tools/evidence_artifacts.py "$@" verify\n'
        "}"
    )
    if (
        function.count(R16_PREFLIGHT) != 1
        or preflight_position < 0
        or any(position < 0 for position in later_positions)
        or any(preflight_position > position for position in later_positions)
        or source.count(verifier) != 1
    ):
        function_finding(
            "harvest-sec must run the artifact verifier before any "
            "environment setup or network-capable work"
        )

    protected_call = (
        'if ! refuse_protected_harvest "$HARVEST_DB" "harvest-sec"; then'
    )
    protected_call_position = function.find(protected_call)
    bind_position = function.find(
        'CORE_DB="$HARVEST_DB" _start_cored "config/core.json"'
    )
    if (
        function.count(protected_call) != 1
        or protected_call_position < 0
        or bind_position < 0
        or protected_call_position > bind_position
    ):
        function_finding(
            "harvest-sec must refuse a protected database before core bind"
        )
    if (
        protected.count(
            'tools/evidence_artifacts.py \\\n'
            '      --manifest "$EVIDENCE_MANIFEST" --root . protected "$target"'
        )
        != 1
        or protected.count('red "REFUSED: live harvest target') != 1
        or protected.count("    return 1\n") != 1
    ):
        findings.append(
            f"{RUN_HARNESS}:{protected_line}: protected-target helper must "
            "return failure for a manifest-protected harvest destination"
        )

    contact_guard = 'if [ -z "${INTEL_CRAWLER_CONTACT:-}" ]; then'
    contact_position = function.find(contact_guard)
    contact_return_position = function.find("    return 2", contact_position)
    if (
        function.count(contact_guard) != 1
        or contact_position < 0
        or bind_position < 0
        or contact_position > bind_position
        or "INTEL_CRAWLER_CONTACT is required" not in function
        or contact_return_position < contact_position
        or contact_return_position > bind_position
    ):
        function_finding(
            "harvest-sec must require declared crawler contact before core bind"
        )

    request = (
        "-d "
        "'{\"sectors\":[\"finance\"],"
        "\"sources\":[\"sec-edgar-usgaap\"]}'"
    )
    if (
        function.count(request) != 1
        or function.count("if len(rows) != 1:") != 1
        or function.count('"source_id": "sec-edgar-usgaap"') != 1
        or function.count('CORE_DB="$HARVEST_DB" _start_cored "config/core.json"')
        != 1
    ):
        function_finding(
            "harvest-sec must request and validate exactly the configured "
            "sec-edgar-usgaap source"
        )

    fresh_default = (
        'if [ "$CORE_DB_EXPLICIT" = "1" ]; then\n'
        '    printf \'%s\\n\' "$CORE_DB"\n'
        "  else\n"
        "    fresh_harvest_db_path\n"
        "  fi"
    )
    if harvest_path.count(fresh_default) != 1:
        findings.append(
            f"{RUN_HARNESS}:{harvest_path_line}: default harvest database "
            "selection must use fresh_harvest_db_path"
        )
    fresh_fragments = (
        'candidate="${base}.db"',
        'while [ -e "$candidate" ]; do',
        "suffix=$((suffix + 1))",
        'candidate="${base}-${suffix}.db"',
        "done",
        "printf '%s\\n' \"$candidate\"",
    )
    fresh_positions = [
        fresh_path.find(fragment) for fragment in fresh_fragments
    ]
    if (
        any(position < 0 for position in fresh_positions)
        or fresh_positions != sorted(fresh_positions)
    ):
        findings.append(
            f"{RUN_HARNESS}:{fresh_path_line}: fresh_harvest_db_path must "
            "advance past every existing candidate"
        )
    if (
        function.count('"coverage": "first_window"') != 1
        or function.count("fetched <= 0 or new != fetched") != 1
        or function.count(
            'facts["documents"] <= 0 or facts["documents"] '
            '!= facts["sec_documents"]'
        )
        != 1
    ):
        function_finding(
            "a successful harvest-sec run must prove first-window, all-new, "
            "SEC-only archive results"
        )

    if "observations/" in function or "fixtures/" in function:
        function_finding(
            "harvest-sec must not consume an observation or fixture as its "
            "publisher-response input"
        )
    if source.count("harvest-sec)   cmd_harvest_sec") != 1:
        function_finding(
            "the harvest-sec dispatcher must enter cmd_harvest_sec exactly once"
        )

    config_path = Path("config/core.json")
    try:
        core_config = json.loads((root / config_path).read_text())
    except (OSError, json.JSONDecodeError) as error:
        raise ConfigError(f"{config_path}: {error}") from error
    configured = [
        (sector.get("id"), item)
        for sector in core_config.get("sectors", [])
        for item in sector.get("sources", [])
        if item.get("id") == "sec-edgar-usgaap"
    ]
    if len(configured) != 1 or configured[0][0] != "finance":
        config_source = (root / config_path).read_text()
        marker = '"sectors"'
        line = config_source.count("\n", 0, config_source.find(marker)) + 1
        findings.append(
            f"{config_path}:{line}: sec-edgar-usgaap must be configured "
            "exactly once in finance"
        )
    return findings


CHECKS: dict[str, Callable[[Path], list[str]]] = {
    "R1": r1_findings,
    "R2": r2_findings,
    "R3": r3_findings,
    "R4": r4_findings,
    "R5": r5_findings,
    "R6": r6_findings,
    "R7": r7_findings,
    "R8": r8_findings,
    "R9": r9_findings,
    "R10": r10_findings,
    "R11": r11_findings,
    "R12": r12_findings,
    "R13": r13_findings,
    "R14": r14_findings,
    "R15": r15_findings,
    "R16": r16_findings,
    "R17": r17_findings,
    "R18": r18_findings,
    "R19": r19_findings,
    "R20": r20_findings,
}


def load_rules(path: Path) -> list[Rule]:
    try:
        raw = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError) as error:
        raise ConfigError(f"{path}: {error}") from error
    if not isinstance(raw, dict) or set(raw) != {"schema_version", "rules"}:
        raise ConfigError(
            f"{path}: root keys must be exactly schema_version and rules"
        )
    if raw["schema_version"] != 4:
        raise ConfigError(f"{path}: schema_version must be 4")
    if not isinstance(raw["rules"], list) or not raw["rules"]:
        raise ConfigError(f"{path}: rules must be a non-empty array")

    rules: list[Rule] = []
    seen: set[str] = set()
    fields = {
        "id",
        "claim",
        "source",
        "scope",
        "fail_before",
        "fail_before_note",
    }
    required_control_fields = {
        "file",
        "find",
        "replace_with",
        "expected_fail",
        "expected_file",
        "expected_anchor",
    }
    optional_control_fields = {"expected_anchor_line_offset"}
    for index, item in enumerate(raw["rules"]):
        where = f"{path}:rules[{index}]"
        if not isinstance(item, dict) or set(item) != fields:
            raise ConfigError(f"{where}: keys must be exactly {sorted(fields)}")
        for field in fields - {"fail_before"}:
            if not isinstance(item[field], str) or not item[field].strip():
                raise ConfigError(f"{where}.{field}: must be a non-empty string")
        if item["id"] in seen:
            raise ConfigError(f"{where}.id: duplicate rule {item['id']}")
        if item["id"] not in CHECKS:
            raise ConfigError(f"{where}.id: no implemented check for {item['id']}")

        controls_raw = item["fail_before"]
        if not isinstance(controls_raw, list) or not controls_raw:
            raise ConfigError(f"{where}.fail_before: must be a non-empty array")
        controls: list[FailBefore] = []
        for control_index, control in enumerate(controls_raw):
            control_where = f"{where}.fail_before[{control_index}]"
            if (
                not isinstance(control, dict)
                or not required_control_fields.issubset(control)
                or set(control) - required_control_fields
                != set(control) & optional_control_fields
            ):
                raise ConfigError(
                    f"{control_where}: keys must be exactly required "
                    f"{sorted(required_control_fields)} plus optional "
                    f"{sorted(optional_control_fields)}"
                )
            for field in {
                "file",
                "find",
                "expected_fail",
                "expected_file",
                "expected_anchor",
            }:
                if (
                    not isinstance(control[field], str)
                    or not control[field].strip()
                ):
                    raise ConfigError(
                        f"{control_where}.{field}: must be a non-empty string"
                    )
            relative = Path(control["file"])
            if relative.is_absolute() or ".." in relative.parts:
                raise ConfigError(
                    f"{control_where}.file: must be a safe relative path"
                )
            expected_relative = Path(control["expected_file"])
            if (
                expected_relative.is_absolute()
                or ".." in expected_relative.parts
            ):
                raise ConfigError(
                    f"{control_where}.expected_file: must be a safe "
                    "relative path"
                )
            if control["expected_file"] != control["file"]:
                raise ConfigError(
                    f"{control_where}.expected_file: must equal the mutated "
                    "file"
                )
            anchor_offset = control.get("expected_anchor_line_offset", 0)
            if (
                not isinstance(anchor_offset, int)
                or isinstance(anchor_offset, bool)
                or anchor_offset < 0
            ):
                raise ConfigError(
                    f"{control_where}.expected_anchor_line_offset: must be a "
                    "non-negative integer"
                )
            anchor_line_count = control["expected_anchor"].count("\n") + 1
            if anchor_offset >= anchor_line_count:
                raise ConfigError(
                    f"{control_where}.expected_anchor_line_offset: "
                    f"{anchor_offset} is outside the "
                    f"{anchor_line_count}-line expected_anchor"
                )
            replacement = control["replace_with"]
            if (
                not isinstance(replacement, list)
                or not replacement
                or any(not isinstance(part, str) for part in replacement)
            ):
                raise ConfigError(
                    f"{control_where}.replace_with: must be a non-empty "
                    "array of strings"
                )
            if "".join(replacement) == control["find"]:
                raise ConfigError(
                    f"{control_where}: replacement must change the file"
                )
            controls.append(
                FailBefore(
                    file=control["file"],
                    find=control["find"],
                    replace_with=tuple(replacement),
                    expected_fail=control["expected_fail"],
                    expected_file=control["expected_file"],
                    expected_anchor=control["expected_anchor"],
                    expected_anchor_line_offset=anchor_offset,
                )
            )
        seen.add(item["id"])
        rules.append(
            Rule(
                id=item["id"],
                claim=item["claim"],
                source=item["source"],
                scope=item["scope"],
                fail_before=tuple(controls),
                fail_before_note=item["fail_before_note"],
            )
        )
    return rules


def run_rules(root: Path, rules: list[Rule]) -> int:
    failed = False
    for rule in rules:
        resolved_root = root.resolve()
        findings = CHECKS[rule.id](resolved_root)
        if findings:
            failed = True
            for finding in findings:
                print(f"invariant-scan: {rule.id} FAIL: {finding}")
        else:
            suffix = ""
            if rule.id == "R10":
                report = r10_report(resolved_root)
                suffix = (
                    f" (local_jobs={report.local_jobs}, "
                    f"local_checks={report.local_checks}, "
                    f"blocking_jobs={report.blocking_jobs}, "
                    f"hosted_checks={report.hosted_checks}, "
                    f"exemptions={len(report.exemptions)})"
                )
            print(f"invariant-scan: {rule.id} PASS: {rule.claim}{suffix}")
    if failed:
        return 1
    print(f"invariant-scan: PASS ({len(rules)}/{len(rules)} registered rules)")
    return 0


def select_rules(rules: list[Rule], rule_ids: set[str] | None) -> list[Rule]:
    if rule_ids is None:
        return rules
    known = {rule.id for rule in rules}
    unknown = sorted(rule_ids - known)
    if unknown:
        raise ConfigError(f"requested rule is not registered: {', '.join(unknown)}")
    return [rule for rule in rules if rule.id in rule_ids]


def run(
    root: Path,
    rules_path: Path,
    rule_ids: set[str] | None = None,
) -> int:
    try:
        rules = load_rules(rules_path)
        selected = select_rules(rules, rule_ids)
    except ConfigError as error:
        print(f"invariant-scan: CONFIG FAIL: {error}")
        return 2
    return run_rules(root, selected)


def _tracked_paths(root: Path) -> list[Path]:
    result = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z"],
        check=False,
        capture_output=True,
    )
    if result.returncode != 0:
        message = result.stderr.decode(errors="replace").strip()
        raise ConfigError(f"git ls-files failed for {root}: {message}")
    return [
        Path(raw.decode())
        for raw in result.stdout.split(b"\0")
        if raw
    ]


def _copy_tracked_tree(root: Path, destination: Path) -> None:
    destination.mkdir(parents=True)
    for relative in _tracked_paths(root):
        source = root / relative
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        if source.is_symlink():
            os.symlink(os.readlink(source), target)
        else:
            shutil.copy2(source, target)

    for command in (["git", "init", "-q"], ["git", "add", "-A"]):
        result = subprocess.run(
            command,
            cwd=destination,
            check=False,
            text=True,
            capture_output=True,
        )
        if result.returncode != 0:
            raise ConfigError(
                f"{' '.join(command)} failed in self-test copy: "
                f"{result.stderr.strip()}"
            )


def _apply_control(root: Path, control: FailBefore) -> None:
    path = root / control.file
    try:
        text = path.read_text()
    except OSError as error:
        raise ConfigError(
            f"{control.file}: cannot apply fail-before: {error}"
        ) from error
    occurrences = text.count(control.find)
    if occurrences != 1:
        raise ConfigError(
            f"{control.file}: fail-before find text occurs {occurrences} "
            "times; expected exactly 1"
        )
    path.write_text(text.replace(control.find, "".join(control.replace_with), 1))


def resolve_expected_anchor(root: Path, control: FailBefore) -> int:
    """Derive the expected finding line from the already-constructed mutant."""
    path = root / control.expected_file
    try:
        text = path.read_text()
    except OSError as error:
        raise ConfigError(
            f"{control.expected_file}: cannot resolve expected anchor: {error}"
        ) from error
    occurrences = text.count(control.expected_anchor)
    if occurrences != 1:
        raise ConfigError(
            f"{control.expected_file}: expected_anchor occurs {occurrences} "
            "times in constructed mutant; expected exactly 1"
        )
    anchor_start = text.index(control.expected_anchor)
    return (
        text.count("\n", 0, anchor_start)
        + 1
        + control.expected_anchor_line_offset
    )


def exercise_fail_before(
    root: Path,
    rule: Rule,
    control: FailBefore,
) -> tuple[int, str, int]:
    with tempfile.TemporaryDirectory(prefix=f"invariant-scan-{rule.id}-") as raw:
        copied_root = Path(raw) / "tree"
        _copy_tracked_tree(root, copied_root)
        _apply_control(copied_root, control)
        expected_line = resolve_expected_anchor(copied_root, control)
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            status = run_rules(copied_root, [rule])
        return status, output.getvalue(), expected_line


def expected_control_finding(
    rule: Rule,
    control: FailBefore,
    expected_line: int,
) -> str:
    return (
        f"invariant-scan: {rule.id} FAIL: {control.expected_file}:"
        f"{expected_line}: {control.expected_fail}"
    )


def self_test(
    root: Path,
    rules_path: Path,
    rule_ids: set[str] | None = None,
) -> int:
    try:
        rules = load_rules(rules_path)
        selected = select_rules(rules, rule_ids)
    except ConfigError as error:
        print(f"invariant-scan: CONFIG FAIL: {error}")
        return 2

    if run_rules(root, selected) != 0:
        print("invariant-scan: SELF-TEST FAIL: unmutated tree is not clean")
        return 1

    controls_run = 0
    for rule in selected:
        for index, control in enumerate(rule.fail_before, start=1):
            controls_run += 1
            try:
                status, output, expected_line = exercise_fail_before(
                    root,
                    rule,
                    control,
                )
            except ConfigError as error:
                print(
                    f"invariant-scan: SELF-TEST {rule.id}/{index} FAIL: {error}"
                )
                return 1
            if status == 0:
                print(
                    f"invariant-scan: SELF-TEST {rule.id}/{index} FAIL: "
                    "mutation did not make the rule fail"
                )
                return 1
            if status != 1:
                print(
                    f"invariant-scan: SELF-TEST {rule.id}/{index} FAIL: "
                    f"rule exited {status}, expected 1"
                )
                return 1
            expected_finding = expected_control_finding(
                rule,
                control,
                expected_line,
            )
            if expected_finding not in output.splitlines():
                observed = [
                    line
                    for line in output.splitlines()
                    if line.startswith(f"invariant-scan: {rule.id} FAIL:")
                ]
                print(
                    f"invariant-scan: SELF-TEST {rule.id}/{index} FAIL: "
                    f"missing expected finding {expected_finding!r}; "
                    f"observed={observed!r}"
                )
                return 1
            print(
                f"invariant-scan: SELF-TEST {rule.id}/{index} PASS: "
                f"{control.expected_file}:{expected_line}: "
                f"{control.expected_fail}"
            )

    print(
        "invariant-scan: SELF-TEST PASS "
        f"({len(selected)}/{len(selected)} rules, {controls_run} controls)"
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--rules", type=Path, dest="rules_path")
    parser.add_argument("--rule", action="append", dest="rule_ids")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    root = args.root.resolve()
    rules_path = (
        args.rules_path.resolve()
        if args.rules_path is not None
        else root / RULES_FILE
    )
    selected = set(args.rule_ids) if args.rule_ids else None
    # No-argument execution is the CI path (through ``./run invariant-scan``).
    # Keep the executable controls on by default so the existing local/hosted
    # job cannot accidentally regress to clean-tree checks alone.
    if args.self_test or (args.rules_path is None and args.rule_ids is None):
        return self_test(root, rules_path, selected)
    return run(root, rules_path, selected)


if __name__ == "__main__":
    raise SystemExit(main())
