"""Audit the four-repository EES foundation without third-party dependencies."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


def _required_paths(root: Path) -> list[Path]:
    relative = [
        "enterprise-constitution/governance/factory_construction_governance.md",
        "enterprise-constitution/governance/factory_project_boundary.md",
        "enterprise-constitution/roles/role_matrix.yaml",
        "enterprise-constitution/boot/manifest.yaml",
        "enterprise-specification/architecture/factory_construction_model.md",
        "enterprise-specification/architecture/factory_process_tree.md",
        "enterprise-specification/architecture/company_project_reference_architecture.md",
        "enterprise-specification/adr/ADR-001-company-world-factory-construction.md",
        "enterprise-specification/adr/ADR-002-code-ownership-and-sdk-language.md",
        "enterprise-specification/adr/ADR-003-bounded-a2a-and-evidence-evolution.md",
        "enterprise-specification/project_state.yaml",
        "enterprise-specification/schemas/company_world.schema.json",
        "enterprise-specification/schemas/company_world_gap_analysis.schema.json",
        "enterprise-specification/schemas/decision_point_registry.schema.json",
        "enterprise-specification/schemas/workflow.schema.json",
        "enterprise-specification/schemas/company_agent.schema.json",
        "enterprise-specification/schemas/context_memory_contract.schema.json",
        "enterprise-specification/schemas/a2a_interaction.schema.json",
        "enterprise-specification/schemas/company_project_manifest.schema.json",
        "enterprise-specification/schemas/pattern_candidate.schema.json",
        "enterprise-sdk/src/ees_sdk/contracts.py",
        "enterprise-sdk/src/ees_sdk/safety.py",
        "enterprise-sdk/sdk_manifest.json",
        "enterprise-projects/projects.yaml",
        "enterprise-projects/workspaces/shipment-order-organization-pilot/project_context.yaml",
    ]
    return [root / item for item in relative]


def _audit_text_quality(root: Path) -> list[str]:
    errors: list[str] = []
    text_suffixes = {".md", ".py", ".json", ".yaml", ".yml", ".toml"}
    link_pattern = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")

    for repository in root.glob("enterprise-*"):
        if not repository.is_dir():
            continue
        for path in repository.rglob("*"):
            if not path.is_file() or ".git" in path.parts or path.suffix.lower() not in text_suffixes:
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError as error:
                errors.append(f"non-UTF-8 text {path.relative_to(root)}: {error}")
                continue

            if path.suffix.lower() == ".md" and sum(
                line.lstrip().startswith("```") for line in text.splitlines()
            ) % 2:
                errors.append(f"unbalanced Markdown code fence: {path.relative_to(root)}")

            for line_number, line in enumerate(text.splitlines(), start=1):
                match = re.search(r"[ \t]+$", line)
                if not match:
                    continue
                trailing = match.group(0)
                markdown_hard_break = path.suffix.lower() == ".md" and trailing == "  "
                if not markdown_hard_break:
                    errors.append(
                        f"unexpected trailing whitespace {path.relative_to(root)}:{line_number}"
                    )

            if path.suffix.lower() != ".md":
                continue
            for match in link_pattern.finditer(text):
                destination = match.group(1).strip()
                if destination.startswith("<") and destination.endswith(">"):
                    destination = destination[1:-1]
                elif " " in destination:
                    destination = destination.split(" ", 1)[0]
                if not destination or destination.startswith(("#", "http://", "https://", "mailto:")):
                    continue
                local_path = destination.split("#", 1)[0]
                if local_path and not (path.parent / local_path).resolve().exists():
                    errors.append(
                        f"broken relative link {path.relative_to(root)} -> {destination}"
                    )
    return errors


def _frontmatter(skill_file: Path) -> dict[str, str]:
    text = skill_file.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        raise ValueError("missing YAML frontmatter")
    values: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" not in line:
            raise ValueError(f"invalid frontmatter line: {line!r}")
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip()
    return values


def audit(root: Path) -> list[str]:
    errors: list[str] = []
    for path in _required_paths(root):
        if not path.is_file():
            errors.append(f"missing required file: {path.relative_to(root)}")

    for path in root.glob("enterprise-*/**/*.json"):
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            errors.append(f"invalid JSON {path.relative_to(root)}: {error}")

    errors.extend(_audit_text_quality(root))

    sdk_src = root / "enterprise-sdk" / "src"
    sys.path.insert(0, str(sdk_src))
    from ees_sdk.contracts import validate_file
    from ees_sdk.manifests import validate_code_ownership

    spec = root / "enterprise-specification" / "schemas"
    pilot = root / "enterprise-projects" / "workspaces" / "shipment-order-organization-pilot"
    contract_pairs = [
        (pilot / "company_world" / "company_world.json", spec / "company_world.schema.json"),
        (pilot / "gap_analysis" / "company_world_gap_analysis.json", spec / "company_world_gap_analysis.schema.json"),
        (pilot / "decision_points" / "decision_point_registry.json", spec / "decision_point_registry.schema.json"),
        (pilot / "specifications" / "workflow.json", spec / "workflow.schema.json"),
        (pilot / "specifications" / "mapping_exception_agent.json", spec / "company_agent.schema.json"),
        (pilot / "specifications" / "context_memory_contract.json", spec / "context_memory_contract.schema.json"),
        (pilot / "detachment" / "company_project_manifest.json", spec / "company_project_manifest.schema.json"),
    ]
    for artifact, schema in contract_pairs:
        try:
            validate_file(artifact, schema)
        except Exception as error:
            errors.append(f"contract violation {artifact.relative_to(root)}: {error}")

    manifest_path = pilot / "detachment" / "company_project_manifest.json"
    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        errors.extend(f"manifest ownership: {item}" for item in validate_code_ownership(manifest))

    skills_root = root / "enterprise-sdk" / "skills"
    expected_skills = {
        "company-world-construction",
        "decision-point-design",
        "company-workflow-specification",
        "company-project-implementation",
        "company-project-review-and-promotion",
    }
    for skill_name in expected_skills:
        skill_file = skills_root / skill_name / "SKILL.md"
        if not skill_file.is_file():
            errors.append(f"missing skill: {skill_name}")
            continue
        try:
            values = _frontmatter(skill_file)
        except ValueError as error:
            errors.append(f"skill {skill_name}: {error}")
            continue
        if set(values) != {"name", "description"}:
            errors.append(f"skill {skill_name}: frontmatter must contain only name and description")
        if values.get("name") != skill_name:
            errors.append(f"skill {skill_name}: name does not match folder")
        if not values.get("description"):
            errors.append(f"skill {skill_name}: description is empty")
        if "TODO" in skill_file.read_text(encoding="utf-8"):
            errors.append(f"skill {skill_name}: TODO remains")
        openai_yaml = skill_file.parent / "agents" / "openai.yaml"
        if not openai_yaml.is_file() or f"${skill_name}" not in openai_yaml.read_text(encoding="utf-8"):
            errors.append(f"skill {skill_name}: openai.yaml is missing or has no explicit skill invocation")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path, help="Directory containing all four repositories")
    args = parser.parse_args()
    errors = audit(args.root.resolve())
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("FOUNDATION VALID")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
