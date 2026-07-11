"""Company Project Manifest boundary checks."""

from __future__ import annotations

from typing import Any


FACTORY_OWNERS = {"Enterprise SDK", "Enterprise Projects", "Enterprise Agent Factory"}


def validate_code_ownership(manifest: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    artifact_classes = {
        item.get("artifact_id"): item.get("code_class")
        for item in manifest.get("artifacts", [])
    }

    for item in manifest.get("artifacts", []):
        if item.get("code_class") == "COMPANY_SPECIFIC" and item.get("owner") in FACTORY_OWNERS:
            errors.append(
                f"Company-Specific artifact {item.get('artifact_id')!r} cannot be owned by {item.get('owner')!r}"
            )

    for dependency in manifest.get("runtime_dependencies", []):
        artifact_id = dependency.get("artifact_id")
        if artifact_classes.get(artifact_id) == "FACTORY_INTERNAL":
            errors.append(f"Factory Internal artifact {artifact_id!r} cannot be a Runtime dependency")
        credential_owner = dependency.get("credential_owner")
        if credential_owner in FACTORY_OWNERS:
            errors.append(f"Runtime dependency {artifact_id!r} uses Factory-owned credentials")
    return errors
