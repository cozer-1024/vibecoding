#!/usr/bin/env python3
"""Check whether a project has the minimum vibecoding engineering guardrails."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


REQUIRED_DOC_FILES_BY_MODE = {
    "bootstrap": [
        "README.md",
        "project-initiation.md",
        "architecture.md",
        "acceptance.md",
    ],
    "adoption": [
        "README.md",
        "current-state-audit.md",
        "architecture.md",
        "acceptance.md",
    ],
}

REQUIRED_README_LINKS_BY_MODE = {
    "bootstrap": [
        "project-initiation.md",
        "architecture.md",
        "acceptance.md",
    ],
    "adoption": [
        "current-state-audit.md",
        "architecture.md",
        "acceptance.md",
    ],
}

REQUIRED_HEADINGS = {
    "project-initiation.md": [
        "## 4. Non-Goals",
        "## 5. First Closed Loop",
        "## 8. Stop Condition",
    ],
    "current-state-audit.md": [
        "## Existing Truth Inventory",
        "## Product Boundary",
        "## Current Call Chains",
        "## Dangerous Adoption Actions",
        "## Handoff State",
    ],
    "architecture.md": [
        "## Decision",
        "## Owner Layers",
        "## Forbidden Paths",
    ],
    "acceptance.md": [
        "## Stop Conditions",
        "## Evidence Log",
        "## Drift Checklist",
        "## Drift Lock",
    ],
}

REQUIRED_SNIPPETS = {
    "AGENTS.md": [
        "架构优先",
        "设计优先",
        "真源",
        "停止条件",
        "用户明确否定的概念必须",
    ],
    "project-initiation.md": [
        "Non-Goals",
        "Stop Condition",
    ],
    "current-state-audit.md": [
        "current truth",
        "Dangerous Adoption Actions",
        "Handoff State",
    ],
    "architecture.md": [
        "single recommended architecture",
        "Do not",
    ],
    "acceptance.md": [
        "Stop Conditions",
        "Evidence Log",
        "Drift Lock",
    ],
}

REQUIRED_SNIPPETS_BY_MODE = {
    "bootstrap": {
        "AGENTS.md": [
            "立项期临时宪法",
            "禁止选项剧场",
            "框架",
        ],
        "project-initiation.md": [
            "Idea Shaping",
            "single recommended mainline",
            "Potential leverage",
        ],
        "architecture.md": [
            "Technology Stack Decision",
            "Framework Best-Practice Contract",
            "private competing architecture",
        ],
        "acceptance.md": [
            "Bootstrap Gates",
            "Framework Practice Gate",
            "one recommended mainline",
        ],
    },
    "adoption": {},
}

PLACEHOLDER_MARKERS = [
    "[TODO",
    "TODO:",
    "TBD",
    "<Project>",
]

DRIFT_MARKERS = [
    "后续再补",
    "先留着",
    "暂时兼容",
    "临时兼容",
    "以后再说",
    "later maybe",
]

NEGATED_MARKER_TERMS = [
    "禁止",
    "不得",
    "不能",
    "不要",
    "Do not",
    "Never",
]


def is_empty_field(line: str) -> bool:
    stripped = line.strip()
    if not stripped.startswith("- ") or ":" not in stripped:
        return False
    key, value = stripped[2:].split(":", 1)
    return bool(key.strip()) and not value.strip()


def is_negated_marker_line(line: str) -> bool:
    return any(term in line for term in NEGATED_MARKER_TERMS)


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(errors="replace")


def required_files(truth_dir: str, mode: str) -> list[str]:
    return ["AGENTS.md"] + [f"{truth_dir}/{name}" for name in REQUIRED_DOC_FILES_BY_MODE[mode]]


def doc_key_for(rel: str, truth_dir: str) -> str:
    prefix = f"{truth_dir}/"
    if rel.startswith(prefix):
        return rel[len(prefix):]
    return rel


def check_project(
    root: Path,
    allow_template: bool = False,
    truth_dir: str = "dev-docs",
    mode: str = "bootstrap",
) -> dict:
    missing = []
    placeholders = []
    empty_fields = []
    drift_markers = []
    missing_headings = []
    missing_snippets = []
    for rel in required_files(truth_dir, mode):
        file_path = root / rel
        if not file_path.exists():
            missing.append(rel)
            continue
        doc_key = doc_key_for(rel, truth_dir)
        text = read_text(file_path)
        for marker in PLACEHOLDER_MARKERS:
            if marker in text:
                placeholders.append({"file": rel, "marker": marker})
        for line_no, line in enumerate(text.splitlines(), start=1):
            for marker in DRIFT_MARKERS:
                if marker in line and not is_negated_marker_line(line):
                    drift_markers.append({"file": rel, "line": line_no, "marker": marker})
            if is_empty_field(line):
                empty_fields.append({"file": rel, "line": line_no, "field": line.strip()[2:]})
        for heading in REQUIRED_HEADINGS.get(doc_key, []):
            if heading not in text:
                missing_headings.append({"file": rel, "heading": heading})
        for snippet in REQUIRED_SNIPPETS.get(doc_key, []):
            if snippet not in text:
                missing_snippets.append({"file": rel, "snippet": snippet})
        for snippet in REQUIRED_SNIPPETS_BY_MODE.get(mode, {}).get(doc_key, []):
            if snippet not in text:
                missing_snippets.append({"file": rel, "snippet": snippet})

    truth_readme_missing_links = []
    readme_path = root / truth_dir / "README.md"
    if readme_path.exists():
        readme = read_text(readme_path)
        for link in REQUIRED_README_LINKS_BY_MODE[mode]:
            if link not in readme:
                truth_readme_missing_links.append(link)

    docs_external = root / "docs"
    dev_docs = root / "dev-docs"
    truth_path = root / truth_dir
    has_truth_dir = truth_path.exists()

    failures = []
    if missing:
        failures.append("missing_required_files")
    if placeholders and not allow_template:
        failures.append("placeholder_markers")
    if empty_fields and not allow_template:
        failures.append("empty_required_fields")
    if drift_markers and not allow_template:
        failures.append("drift_markers")
    if truth_readme_missing_links:
        failures.append("truth_readme_missing_links")
    if missing_headings:
        failures.append("missing_required_headings")
    if missing_snippets:
        failures.append("missing_required_snippets")
    if not has_truth_dir:
        failures.append("missing_truth_directory")
        if truth_dir == "dev-docs":
            failures.append("missing_dev_docs_directory")

    return {
        "root": str(root),
        "truth_dir": truth_dir,
        "mode": mode,
        "ok": not failures,
        "failures": failures,
        "missing_required_files": missing,
        "placeholder_markers": placeholders,
        "empty_required_fields": empty_fields,
        "drift_markers": drift_markers,
        "missing_required_headings": missing_headings,
        "missing_required_snippets": missing_snippets,
        "truth_readme_missing_links": truth_readme_missing_links,
        "dev_docs_readme_missing_links": truth_readme_missing_links,
        "has_truth_dir": has_truth_dir,
        "has_dev_docs": dev_docs.exists(),
        "has_docs": docs_external.exists(),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_root", help="Project root to check")
    parser.add_argument("--json", action="store_true", help="Emit JSON only")
    parser.add_argument(
        "--truth-dir",
        choices=["dev-docs", "docs"],
        default="dev-docs",
        help="Directory that contains the vibecoding truth docs for the selected mode",
    )
    parser.add_argument(
        "--mode",
        choices=["bootstrap", "adoption"],
        default="bootstrap",
        help="bootstrap checks project-initiation docs; adoption checks mid-project takeover docs",
    )
    parser.add_argument(
        "--docs-only",
        action="store_true",
        help="Alias for --truth-dir docs for existing repos that have docs/ but no dev-docs/",
    )
    parser.add_argument(
        "--allow-template",
        action="store_true",
        help="Allow placeholder markers when checking bundled starter templates",
    )
    args = parser.parse_args()

    root = Path(args.project_root).expanduser().resolve()
    truth_dir = "docs" if args.docs_only else args.truth_dir
    result = check_project(root, allow_template=args.allow_template, truth_dir=truth_dir, mode=args.mode)

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        status = "OK" if result["ok"] else "FAIL"
        print(f"{status}: {root}")
        for key in [
            "missing_required_files",
            "placeholder_markers",
            "empty_required_fields",
            "drift_markers",
            "truth_readme_missing_links",
            "missing_required_headings",
            "missing_required_snippets",
        ]:
            if result[key]:
                print(f"{key}: {json.dumps(result[key], ensure_ascii=False)}")
        print(f"truth_dir: {result['truth_dir']}")
        print(f"mode: {result['mode']}")
        print(f"has_truth_dir: {result['has_truth_dir']}")
        print(f"has_dev_docs: {result['has_dev_docs']}")
        print(f"has_docs: {result['has_docs']}")

    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

