import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ees_sdk.manifests import validate_code_ownership


class ManifestTests(unittest.TestCase):
    def test_factory_internal_runtime_dependency_is_rejected(self):
        manifest = {
            "artifacts": [{
                "artifact_id": "factory-builder",
                "code_class": "FACTORY_INTERNAL",
                "owner": "Enterprise SDK"
            }],
            "runtime_dependencies": [{
                "artifact_id": "factory-builder",
                "credential_owner": "pilot-company"
            }]
        }
        self.assertTrue(validate_code_ownership(manifest))

    def test_pinned_sdk_capability_is_allowed(self):
        manifest = {
            "artifacts": [{
                "artifact_id": "ees-loop-guard",
                "code_class": "DELIVERABLE_RUNTIME_CAPABILITY",
                "owner": "Enterprise SDK"
            }],
            "runtime_dependencies": [{
                "artifact_id": "ees-loop-guard",
                "credential_owner": "pilot-company"
            }]
        }
        self.assertEqual(validate_code_ownership(manifest), [])


if __name__ == "__main__":
    unittest.main()
