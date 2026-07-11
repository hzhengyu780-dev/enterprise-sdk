import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ees_sdk.contracts import validate


class ContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        schemas = ROOT.parent / "enterprise-specification" / "schemas"
        cls.schema = json.loads(
            (schemas / "decision_point_registry.schema.json").read_text(encoding="utf-8")
        )
        cls.a2a_schema = json.loads(
            (schemas / "a2a_interaction.schema.json").read_text(encoding="utf-8")
        )
        cls.pattern_schema = json.loads(
            (schemas / "pattern_candidate.schema.json").read_text(encoding="utf-8")
        )

    def test_valid_decision_registry(self):
        artifact = {
            "registry_id": "shipment-decisions",
            "company_id": "pilot-company",
            "version": "0.1.0",
            "status": "DRAFT",
            "decisions": [{
                "decision_id": "unknown-customer-mapping",
                "workflow_id": "shipment-order-organization",
                "owner": "shipment-owner",
                "authority_source": "company-policy",
                "inputs": ["source-order"],
                "expected_outputs": ["mapping-proposal"],
                "risk": "MEDIUM",
                "reversibility": "REVERSIBLE",
                "required_evidence": ["customer-master"],
                "implementation_class": "AGENT_ASSISTED",
                "completion_condition": "proposal produced",
                "stop_conditions": ["missing evidence"],
                "escalation_target": "human-authority"
            }]
        }
        self.assertEqual(validate(artifact, self.schema), [])

    def test_missing_authority_is_invalid(self):
        artifact = {
            "registry_id": "bad",
            "company_id": "pilot-company",
            "version": "0.1.0",
            "status": "DRAFT",
            "decisions": [{"decision_id": "bad"}]
        }
        errors = validate(artifact, self.schema)
        self.assertTrue(any("authority_source" in error for error in errors))

    def test_valid_bounded_a2a_interaction(self):
        artifact = {
            "interaction_id": "shipment-to-production-001",
            "trace_id": "trace-001",
            "company_id": "pilot-company",
            "relation_type": "REQUEST",
            "sender": "shipment-agent",
            "receiver": "production-agent",
            "authority_basis": ["decision-point:capacity-exception"],
            "active_scope": "single-order-capacity-check",
            "requested_outcome": "capacity-assessment",
            "inputs": {"order_ref": "order-001"},
            "allowed_actions": ["read-capacity", "return-assessment"],
            "prohibited_actions": ["change-production-plan"],
            "data_scope": ["order-summary", "capacity-window"],
            "response_contract": "capacity-assessment-v1",
            "completion_condition": "assessment returned or request blocked",
            "limits": {
                "max_hops": 2,
                "max_retries": 1,
                "timeout_seconds": 30,
                "max_cost_units": 2,
            },
            "duplicate_key": "order-001:capacity-check",
            "escalation_target": "shipment-owner",
            "status": "PROPOSED",
        }
        self.assertEqual(validate(artifact, self.a2a_schema), [])

    def test_a2a_without_limits_is_invalid(self):
        artifact = {
            "interaction_id": "unbounded",
            "trace_id": "trace-002",
            "company_id": "pilot-company",
            "relation_type": "REQUEST",
            "sender": "shipment-agent",
            "receiver": "production-agent",
            "authority_basis": ["decision-point:capacity-exception"],
            "active_scope": "capacity-check",
            "requested_outcome": "assessment",
            "inputs": {},
            "allowed_actions": [],
            "prohibited_actions": [],
            "data_scope": [],
            "response_contract": "capacity-assessment-v1",
            "completion_condition": "assessment returned",
            "duplicate_key": "capacity-check",
            "escalation_target": "shipment-owner",
            "status": "PROPOSED",
        }
        errors = validate(artifact, self.a2a_schema)
        self.assertTrue(any("limits" in error for error in errors))

    def test_valid_pattern_candidate(self):
        artifact = {
            "candidate_id": "candidate-001",
            "candidate_type": "VALIDATION_PATTERN",
            "status": "CANDIDATE",
            "source_project_refs": ["shipment-pilot:evidence-001"],
            "problem": "Repeated unknown-customer mapping exceptions",
            "proposed_boundary": "mapping proposals only",
            "evidence_refs": ["evidence-001"],
            "counterevidence": [],
            "limitations": ["not approved for automatic master-data updates"],
            "transfer_conditions": ["same authority and mapping semantics"],
            "company_permission": "PENDING",
            "redaction_status": "PENDING",
            "applicability": "shipment order mapping workflows",
            "prohibited_generalization": ["cross-company customer identity inference"],
            "proposed_destination": "enterprise-specification validation patterns",
            "architect_analysis": None,
            "reviewer_assessment": None,
            "required_approval": "Human Authority",
        }
        self.assertEqual(validate(artifact, self.pattern_schema), [])


if __name__ == "__main__":
    unittest.main()
