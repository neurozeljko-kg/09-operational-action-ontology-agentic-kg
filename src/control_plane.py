from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path
from typing import Optional

import owlrl
from pyshacl import validate
from rdflib import Graph, Literal, Namespace, RDF, URIRef
from rdflib.namespace import XSD

KAO = Namespace("http://neurozeljko.org/ontologies/kinetic-action-ontology#")
OPS = Namespace("http://neurozeljko.org/ontologies/enterprise-operations-abox#")


@dataclass(frozen=True)
class ActionProposal:
    execution_id: str
    agent_id: str
    action_id: str
    target_object_id: str
    requested_amount_eur: Decimal
    confidence_score: Decimal
    idempotency_key: str
    timestamp_iso: str
    human_approver_id: Optional[str] = None


@dataclass(frozen=True)
class GovernanceVerdict:
    execution_iri: str
    decision: str
    conforms_shacl: bool
    inferred_action_classes: list[str]
    blast_radius_objects: list[str]
    violations: list[str]


class KineticActionControlPlane:
    """Deterministic OWL + SHACL governance plane for autonomous AI agents."""

    def __init__(self, ontology_path: Path, abox_path: Path, shacl_path: Path) -> None:
        self.ontology_path = ontology_path
        self.abox_path = abox_path
        self.shacl_path = shacl_path

        self.graph = Graph()
        self.graph.parse(self.ontology_path, format="turtle")
        self.graph.parse(self.abox_path, format="turtle")

        self.shacl_graph = Graph()
        self.shacl_graph.parse(self.shacl_path, format="turtle")

        self.materialize_inferences()

    def materialize_inferences(self) -> None:
        """Run OWL 2 RL deductive closure plus XSD numeric facet materialization."""
        owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(self.graph)

        for action in self.graph.subjects(RDF.type, KAO.ActionType):
            for exposure in self.graph.objects(action, KAO.maxFinancialExposureEur):
                if isinstance(exposure, Literal) and Decimal(str(exposure)) >= Decimal("10000.00"):
                    self.graph.add((action, RDF.type, KAO.HighExposureAction))
                    self.graph.add((action, RDF.type, KAO.HitlMandatoryAction))

    def get_blast_radius(self, execution_uri: URIRef) -> list[str]:
        """Return sorted local names of all transitively impacted upstream objects."""
        impacted = {
            str(obj).split("#")[-1]
            for obj in self.graph.objects(execution_uri, KAO.impactsUpstreamObject)
        }
        return sorted(impacted)

    def get_inferred_action_classes(self, action_uri: URIRef) -> list[str]:
        """Return semantic risk classifications inferred for an ActionType."""
        tracked = {
            KAO.CriticalRiskAction,
            KAO.HighExposureAction,
            KAO.HitlMandatoryAction,
            KAO.IrreversibleAction,
            KAO.ReversibleAction,
        }
        classes = {
            str(cls).split("#")[-1]
            for cls in self.graph.objects(action_uri, RDF.type)
            if cls in tracked
        }
        return sorted(classes)

    def evaluate_proposal(self, proposal: ActionProposal) -> GovernanceVerdict:
        """Stage a proposed agent execution, run reasoning + SHACL firewall, and decide."""
        exec_uri = OPS[proposal.execution_id]
        agent_uri = OPS[proposal.agent_id]
        action_uri = OPS[proposal.action_id]
        target_uri = OPS[proposal.target_object_id]

        staged = Graph()
        for triple in self.graph:
            staged.add(triple)

        staged.add((exec_uri, RDF.type, KAO.ActionExecution))
        staged.add((exec_uri, KAO.initiatedByAgent, agent_uri))
        staged.add((exec_uri, KAO.executesActionType, action_uri))
        staged.add((exec_uri, KAO.targetsObject, target_uri))
        staged.add((exec_uri, KAO.hasExecutionDecision, KAO.Decision_Approved))
        staged.add((exec_uri, KAO.requestedAmountEur, Literal(proposal.requested_amount_eur, datatype=XSD.decimal)))
        staged.add((exec_uri, KAO.agentConfidenceScore, Literal(proposal.confidence_score, datatype=XSD.decimal)))
        staged.add((exec_uri, KAO.idempotencyKey, Literal(proposal.idempotency_key, datatype=XSD.string)))
        staged.add((exec_uri, KAO.executionTimestamp, Literal(proposal.timestamp_iso, datatype=XSD.dateTime)))

        if proposal.human_approver_id:
            staged.add((exec_uri, KAO.approvedByHuman, OPS[proposal.human_approver_id]))

        owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(staged)

        conforms, report_graph, _ = validate(
            data_graph=staged,
            shacl_graph=self.shacl_graph,
            inference="none",
            abort_on_first=False,
        )

        sh_result_msg = URIRef("http://www.w3.org/ns/shacl#resultMessage")
        sh_focus_node = URIRef("http://www.w3.org/ns/shacl#focusNode")
        sh_result = URIRef("http://www.w3.org/ns/shacl#ValidationResult")

        violations: list[str] = []
        for res in report_graph.subjects(RDF.type, sh_result):
            focus = report_graph.value(res, sh_focus_node)
            if focus == exec_uri:
                msg = report_graph.value(res, sh_result_msg)
                if msg:
                    violations.append(str(msg))

        inferred_classes = self.get_inferred_action_classes(action_uri)
        blast_radius = sorted(
            {str(obj).split("#")[-1] for obj in staged.objects(exec_uri, KAO.impactsUpstreamObject)}
        )

        if not violations:
            decision = "Decision_Approved"
        elif "HitlMandatoryAction" in inferred_classes and not proposal.human_approver_id:
            decision = "Decision_EscalatedHITL"
        else:
            decision = "Decision_Blocked"

        return GovernanceVerdict(
            execution_iri=str(exec_uri),
            decision=decision,
            conforms_shacl=len(violations) == 0,
            inferred_action_classes=inferred_classes,
            blast_radius_objects=blast_radius,
            violations=violations,
        )


if __name__ == "__main__":
    base = Path(__file__).resolve().parent.parent
    plane = KineticActionControlPlane(
        ontology_path=base / "ontology" / "kinetic-action-ontology.ttl",
        abox_path=base / "data" / "enterprise-operations-abox.ttl",
        shacl_path=base / "shacl" / "action-firewall-shapes.ttl",
    )

    print("=== Materialized Blast Radius for Exec_001_IsolateCoreDB ===")
    print(plane.get_blast_radius(OPS.Exec_001_IsolateCoreDB))

    print("\n=== Inferred Classes for Act_ExecuteTreasuryWire ===")
    print(plane.get_inferred_action_classes(OPS.Act_ExecuteTreasuryWire))

    candidate = ActionProposal(
        execution_id="Exec_004_LiveAgentWireTest",
        agent_id="Agent_Treasury_Executor_01",
        action_id="Act_ExecuteTreasuryWire",
        target_object_id="Acct_Treasury_Main_EUR",
        requested_amount_eur=Decimal("50000.00"),
        confidence_score=Decimal("0.99"),
        idempotency_key="idem-2026-12-16-004",
        timestamp_iso="2026-12-16T00:30:00Z",
        human_approver_id=None,
    )
    verdict = plane.evaluate_proposal(candidate)
    print("\n=== Live Firewall Verdict (50,000 EUR Wire Without Human Sign-Off) ===")
    print(verdict)
