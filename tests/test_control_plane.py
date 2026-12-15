from decimal import Decimal
from pathlib import Path

import pytest

from src.control_plane import ActionProposal, KineticActionControlPlane, OPS

BASE_DIR = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def control_plane() -> KineticActionControlPlane:
    return KineticActionControlPlane(
        ontology_path=BASE_DIR / "ontology" / "kinetic-action-ontology.ttl",
        abox_path=BASE_DIR / "data" / "enterprise-operations-abox.ttl",
        shacl_path=BASE_DIR / "shacl" / "action-firewall-shapes.ttl",
    )


def test_transitive_blast_radius_inference(control_plane: KineticActionControlPlane) -> None:
    blast = control_plane.get_blast_radius(OPS.Exec_001_IsolateCoreDB)
    assert blast == [
        "Acct_Treasury_Main_EUR",
        "Svc_MerchantCheckout",
        "Svc_PaymentGateway",
    ]


def test_owl_automatic_risk_classification(control_plane: KineticActionControlPlane) -> None:
    wire_classes = control_plane.get_inferred_action_classes(OPS.Act_ExecuteTreasuryWire)
    assert "CriticalRiskAction" in wire_classes
    assert "HighExposureAction" in wire_classes
    assert "HitlMandatoryAction" in wire_classes

    isolate_classes = control_plane.get_inferred_action_classes(OPS.Act_IsolateDatabaseNode)
    assert "CriticalRiskAction" in isolate_classes
    assert "HitlMandatoryAction" in isolate_classes


def test_firewall_escalates_unapproved_high_exposure_wire(
    control_plane: KineticActionControlPlane,
) -> None:
    proposal = ActionProposal(
        execution_id="Exec_Test_UnapprovedWire",
        agent_id="Agent_Treasury_Executor_01",
        action_id="Act_ExecuteTreasuryWire",
        target_object_id="Acct_Treasury_Main_EUR",
        requested_amount_eur=Decimal("75000.00"),
        confidence_score=Decimal("0.99"),
        idempotency_key="idem-test-wire-001",
        timestamp_iso="2026-12-16T01:00:00Z",
        human_approver_id=None,
    )
    verdict = control_plane.evaluate_proposal(proposal)
    assert verdict.conforms_shacl is False
    assert verdict.decision == "Decision_EscalatedHITL"
    assert len(verdict.violations) >= 1


def test_firewall_approves_signed_high_exposure_wire(
    control_plane: KineticActionControlPlane,
) -> None:
    proposal = ActionProposal(
        execution_id="Exec_Test_SignedWire",
        agent_id="Agent_Treasury_Executor_01",
        action_id="Act_ExecuteTreasuryWire",
        target_object_id="Acct_Treasury_Main_EUR",
        requested_amount_eur=Decimal("75000.00"),
        confidence_score=Decimal("0.99"),
        idempotency_key="idem-test-wire-002",
        timestamp_iso="2026-12-16T01:05:00Z",
        human_approver_id="Human_VP_RiskOfficer",
    )
    verdict = control_plane.evaluate_proposal(proposal)
    assert verdict.conforms_shacl is True
    assert verdict.decision == "Decision_Approved"
    assert verdict.violations == []


def test_firewall_blocks_low_confidence_canary_drain(
    control_plane: KineticActionControlPlane,
) -> None:
    proposal = ActionProposal(
        execution_id="Exec_Test_LowConfidenceDrain",
        agent_id="Agent_SecOps_Sentinel_01",
        action_id="Act_DrainCanaryService",
        target_object_id="Svc_MerchantCheckout",
        requested_amount_eur=Decimal("0.00"),
        confidence_score=Decimal("0.62"),
        idempotency_key="idem-test-drain-003",
        timestamp_iso="2026-12-16T01:10:00Z",
    )
    verdict = control_plane.evaluate_proposal(proposal)
    assert verdict.conforms_shacl is False
    assert verdict.decision == "Decision_Blocked"
    assert any("minimum required threshold" in msg for msg in verdict.violations)
