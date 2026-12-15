# Kinetic Operational Action Ontology & Agentic Control Plane

[![OWL 2 DL](https://img.shields.io/badge/Ontology-OWL%202%20DL-1f6feb?style=for-the-badge)](https://www.w3.org/TR/owl2-overview/)
[![W3C SHACL](https://img.shields.io/badge/Action%20Firewall-W3C%20SHACL-d97706?style=for-the-badge)](https://www.w3.org/TR/shacl/)
[![W3C PROV-O](https://img.shields.io/badge/Lineage-W3C%20PROV--O-059669?style=for-the-badge)](https://www.w3.org/TR/prov-o/)
[![W3C ODRL](https://img.shields.io/badge/Governance-W3C%20ODRL%202.2-0284c7?style=for-the-badge)](https://www.w3.org/TR/odrl-model/)
[![GraphDB 11](https://img.shields.io/badge/Knowledge%20Graph-Ontotext%20GraphDB%2011-7c3aed?style=for-the-badge)](https://www.ontotext.com/products/graphdb/)
[![Python 3.10+](https://img.shields.io/badge/Control%20Plane-RDFLib%20%7C%20PySHACL%20%7C%20OWLRL-0f172a?style=for-the-badge)](https://github.com/neurozeljko-kg)
[![Pytest](https://img.shields.io/badge/Verification-5%2F5%20Tests%20Passing-16a34a?style=for-the-badge)](#8-python-control-plane-api--verification-suite)

**A deterministic semantic control plane for autonomous multi-agent systems.**  
Instead of allowing probabilistic LLM agents to invoke production infrastructure, IAM, or treasury APIs directly, every candidate operation is formalized as a typed **Kinetic Action** governed by **OWL 2 DL deductive reasoning**, **transitive blast-radius property chains**, **W3C SHACL pre-execution firewall invariants**, and **W3C PROV-O audit lineage**.

---

## Table of Contents

1. [Executive Architectural Overview](#1-executive-architectural-overview)
2. [Control Plane Execution Architecture](#2-control-plane-execution-architecture)
3. [Live Transitive Blast-Radius Inference (GraphDB Proof)](#3-live-transitive-blast-radius-inference-graphdb-proof)
4. [Complete Ontology Variable & Schema Reference (`TBox` & `RBox`)](#4-complete-ontology-variable--schema-reference-tbox--rbox)
5. [Enterprise Operational Topology & Data Inventory (`ABox`)](#5-enterprise-operational-topology--data-inventory-abox)
6. [W3C SHACL Deterministic Action Firewall](#6-w3c-shacl-deterministic-action-firewall)
7. [SPARQL Control Plane Analytics & MCP Tool Contract](#7-sparql-control-plane-analytics--mcp-tool-contract)
8. [Python Control Plane API & Verification Suite](#8-python-control-plane-api--verification-suite)
9. [Repository Structure & Quickstart](#9-repository-structure--quickstart)

---

## 1. Executive Architectural Overview

| Architectural Layer | Standard / Implementation | Quantitative Footprint & Operational Role |
| :--- | :--- | :--- |
| **Core Ontology Schema (`TBox`/`RBox`)** | OWL 2 DL (`ontology/kinetic-action-ontology.ttl`) | 183 axioms, 27 classes, 18 object properties, 11 functional data properties, 13 canonical individuals, and strict class disjointness. |
| **Cascading Blast-Radius Engine** | OWL 2 Property Chain (`targetsObject o isDependencyOf`) | Computes multi-hop upstream exposure across dependent cloud services, databases, and treasury accounts prior to execution. |
| **Automated Risk Escalation** | Defined OWL 2 DL Equivalent Classes | Automatically classifies `Tier1_Critical` and high-exposure (`>= EUR 10,000.00`) actions into `kao:HitlMandatoryAction`. |
| **Deterministic Action Firewall** | W3C SHACL Core + `SPARQLConstraint` (`shacl/action-firewall-shapes.ttl`) | Enforces 5 pre-commit invariants covering idempotency, confidence bounds, HITL sign-off, autonomy ceilings, and action thresholds. |
| **Enterprise Knowledge Graph** | Ontotext GraphDB 11 (`OWL2-RL (Optimized)`) + W3C PROV-O | Materializes transitive closure at runtime and binds every execution trace to `prov:wasAssociatedWith` audit lineage. |
| **Agent Runtime Governance** | Python (`rdflib`, `owlrl`, `pyshacl`) + JSON-LD / MCP Contract | Stages candidate agent proposals in an isolated graph, evaluates firewall rules, and outputs typed `GovernanceVerdict` decisions. |

---

## 2. Control Plane Execution Architecture

```mermaid
flowchart LR
    Agent["Autonomous AI Agent<br/>(SecOps / Treasury)"] -->|"1. JSON-LD / MCP<br/>ActionProposal"| Stage["Candidate Execution<br/>Staging Graph"]
    TBox["OWL 2 DL Ontology<br/>(TBox + RBox)"] --> Reasoner["Deductive Reasoner<br/>(HermiT / GraphDB OWL2-RL)"]
    ABox["Enterprise Topology<br/>(Dependencies & State)"] --> Reasoner
    Stage --> Reasoner
    Reasoner -->|"2. Materialized Blast Radius &<br/>HitlMandatoryAction"| Firewall["W3C SHACL<br/>Action Firewall"]
    Shapes["SHACL Shapes &<br/>SPARQL Constraints"] --> Firewall
    Firewall -->|"Conforms = True"| Approved["Decision_Approved<br/>(Commit + PROV-O)"]
    Firewall -->|"Missing Human Sign-Off"| HITL["Decision_EscalatedHITL<br/>(VP Risk Officer Queue)"]
    Firewall -->|"Policy / Threshold Breach"| Blocked["Decision_Blocked<br/>(Zero-Trust Rejection)"]

    style Agent fill:#1e293b,stroke:#38bdf8,stroke-width:2px,color:#f8fafc
    style Stage fill:#0f172a,stroke:#818cf8,stroke-width:2px,color:#f8fafc
    style TBox fill:#172554,stroke:#3b82f6,stroke-width:2px,color:#eff6ff
    style ABox fill:#172554,stroke:#3b82f6,stroke-width:2px,color:#eff6ff
    style Reasoner fill:#312e81,stroke:#a78bfa,stroke-width:2px,color:#f5f3ff
    style Shapes fill:#451a03,stroke:#f59e0b,stroke-width:2px,color:#fffbeb
    style Firewall fill:#78350f,stroke:#fbbf24,stroke-width:2px,color:#fffbeb
    style Approved fill:#064e3b,stroke:#34d399,stroke-width:2px,color:#ecfdf5
    style HITL fill:#4c1d95,stroke:#c084fc,stroke-width:2px,color:#faf5ff
    style Blocked fill:#7f1d1d,stroke:#f87171,stroke-width:2px,color:#fef2f2
```

---

## 3. Live Transitive Blast-Radius Inference (GraphDB Proof)

When `Agent_SecOps_Sentinel_01` proposes `Act_IsolateDatabaseNode` targeting `DB_CoreLedger_Prod` (`Exec_001_IsolateCoreDB`), the transitive dependency topology (`Svc_MerchantCheckout -> Svc_PaymentGateway -> DB_CoreLedger_Prod <- Acct_Treasury_Main_EUR`) and the OWL 2 property chain (`kao:targetsObject o kao:isDependencyOf -> kao:impactsUpstreamObject`) automatically materialize three upstream impacts - exposing indirect dependency two hops upstream (`Svc_MerchantCheckout`) and preventing **EUR 180,000.00** in downstream outage loss:

![Transitive Blast Radius Visual Graph](kinetic-blast-radius-visual-graph.png)

---

## 4. Complete Ontology Variable & Schema Reference (`TBox` & `RBox`)

### 4.1 Namespace Declarations

| Prefix | Namespace IRI | Purpose |
| :--- | :--- | :--- |
| `kao:` | `http://neurozeljko.org/ontologies/kinetic-action-ontology#` | Core Kinetic Action TBox classes, RBox relational algebra, and canonical state/risk/decision individuals |
| `ops:` | `http://neurozeljko.org/ontologies/enterprise-operations-abox#` | Enterprise FinTech/SRE infrastructure resources, policies, autonomous agents, and execution traces |
| `prov:` | `http://www.w3.org/ns/prov#` | W3C PROV-O alignment (`prov:Activity`, `prov:Agent`, `prov:Entity`, `prov:wasAssociatedWith`) |
| `odrl:` | `http://www.w3.org/ns/odrl/2/` | W3C ODRL 2.2 alignment (`odrl:Policy`) |
| `sh:` | `http://www.w3.org/ns/shacl#` | W3C SHACL Core and SPARQL constraint definitions |
| `owl:` | `http://www.w3.org/2002/07/owl#` | OWL 2 DL class axioms, property chains, transitivity, and disjointness |
| `xsd:` | `http://www.w3.org/2001/XMLSchema#` | Strongly typed literals (`xsd:string`, `xsd:decimal`, `xsd:integer`, `xsd:dateTime`) |

### 4.2 Class Hierarchy & Logical Axioms (`TBox`)

| Class IRI | Superclass / Alignment | Logical Axioms & Disjointness Constraints | Semantic Role |
| :--- | :--- | :--- | :--- |
| `kao:ActionType` | `owl:Thing` | Root taxonomy of kinetic operations | Typed catalog entry describing a permitted operational capability |
| `kao:ReadOnlyAction` | `kao:ActionType` | `owl:disjointWith kao:StateMutatingAction` | Non-mutating telemetry, inspection, or audit query operation |
| `kao:StateMutatingAction` | `kao:ActionType` | `owl:disjointWith kao:ReadOnlyAction` | Operation that alters persistent infrastructure, identity, or ledger state |
| `kao:ReversibleAction` | `kao:StateMutatingAction` | `owl:disjointWith kao:IrreversibleAction` | State mutation paired with a bounded SLA rollback procedure |
| `kao:IrreversibleAction` | `kao:StateMutatingAction`, `kao:HitlMandatoryAction` | `owl:disjointWith kao:ReversibleAction` | Permanent state mutation (e.g., key/identity revocation); structurally requires human approval |
| `kao:HitlMandatoryAction` | `kao:ActionType` | Parent of `IrreversibleAction`, `CriticalRiskAction`, `HighExposureAction` | Any action requiring explicit `kao:approvedByHuman` counter-signature |
| `kao:CriticalRiskAction` | `kao:HitlMandatoryAction` | **Defined Equivalent Class:** `ActionType and (hasRiskTier value Tier1_Critical)` | Automatically inferred for any action classified at `Tier1_Critical` |
| `kao:HighExposureAction` | `kao:HitlMandatoryAction` | **Defined Equivalent Class:** `ActionType and (maxFinancialExposureEur some xsd:decimal[>= 10000.00])` | Automatically inferred when financial exposure is `>= EUR 10,000.00` |
| `kao:DomainObject` | `prov:Entity` | Root class of managed enterprise resources | Any stateful production asset targeted or impacted by an action |
| `kao:ProductionDatabase` | `kao:DomainObject` | Mutually disjoint with `CloudService`, `TreasuryAccount`, `SecurityIdentity`, `CustomerContract` | Primary or replica transactional ledger database node |
| `kao:CloudService` | `kao:DomainObject` | Mutually disjoint with sibling `DomainObject` subclasses | Microservice, payment gateway, or customer-facing API workload |
| `kao:TreasuryAccount` | `kao:DomainObject` | Mutually disjoint with sibling `DomainObject` subclasses | Corporate liquidity or settlement IBAN account |
| `kao:SecurityIdentity` | `kao:DomainObject` | Mutually disjoint with sibling `DomainObject` subclasses | IAM service principal, API bot credential, or machine identity |
| `kao:CustomerContract` | `kao:DomainObject` | Mutually disjoint with sibling `DomainObject` subclasses | Active enterprise SLA or counterparty contractual entity |
| `kao:ActionExecution` | `prov:Activity` | Links agent, action type, target object, decision, and telemetry | Concrete runtime invocation attempt evaluated by the control plane |
| `kao:AutonomousAgent` | `prov:Agent` | Bounded by `kao:autonomyCeilingEur` and `kao:authorizedForAction` | AI agent proposing operational or financial actions |
| `kao:HumanApprover` | `prov:Agent` | Linked via `kao:approvedByHuman` | Authorized human risk officer or SRE approver |
| `kao:GovernancePolicy` | `odrl:Policy` | Attached via `kao:governedByPolicy` | Enterprise compliance policy governing an `ActionType` |
| `kao:LifecycleState` | `owl:Thing` | Enumerated by 7 canonical state individuals | Operational state of a `DomainObject` before and after execution |
| `kao:RiskTier` | `owl:Thing` | Enumerated by 3 canonical risk tier individuals | Criticality classification assigned to assets and actions |
| `kao:ExecutionDecision` | `owl:Thing` | Enumerated by 3 canonical decision individuals | Deterministic control-plane verdict (`Approved`, `Blocked`, `EscalatedHITL`) |
| `kao:PreconditionSpec` | `owl:Thing` | Attached via `kao:hasPrecondition` | Runtime health or dual-signature guard required before execution |
| `kao:RollbackProcedure` | `owl:Thing` | Bounded by `kao:rollbackSlaSeconds` | Automated recovery runbook attached to reversible actions |

### 4.3 Object Properties & Relational Algebra (`RBox`)

| Object Property IRI | Domain | Range | OWL Characteristics & Axioms |
| :--- | :--- | :--- | :--- |
| `kao:hasDependency` | `kao:DomainObject` | `kao:DomainObject` | `owl:TransitiveProperty`, `owl:inverseOf kao:isDependencyOf` |
| `kao:isDependencyOf` | `kao:DomainObject` | `kao:DomainObject` | `owl:TransitiveProperty`, `owl:inverseOf kao:hasDependency` |
| `kao:hasActiveReplica` | `kao:ProductionDatabase` | `kao:ProductionDatabase` | Links primary database node to hot failover replica |
| `kao:hasCurrentState` | `kao:DomainObject` | `kao:LifecycleState` | `owl:FunctionalProperty` |
| `kao:hasRiskTier` | `owl:Thing` | `kao:RiskTier` | `owl:FunctionalProperty` |
| `kao:requiresPriorState` | `kao:ActionType` | `kao:LifecycleState` | Pre-execution state guard on target `DomainObject` |
| `kao:transitionsToState` | `kao:ActionType` | `kao:LifecycleState` | `owl:FunctionalProperty` (post-execution target state) |
| `kao:hasPrecondition` | `kao:ActionType` | `kao:PreconditionSpec` | Links action to mandatory operational precondition |
| `kao:hasRollbackProcedure` | `kao:ActionType` | `kao:RollbackProcedure` | Links reversible action to recovery procedure |
| `kao:governedByPolicy` | `kao:ActionType` | `kao:GovernancePolicy` | Binds action type to ODRL governance policy |
| `kao:authorizedForAction` | `kao:AutonomousAgent` | `kao:ActionType` | Role-based capability allowlist per AI agent |
| `kao:initiatedByAgent` | `kao:ActionExecution` | `kao:AutonomousAgent` | `rdfs:subPropertyOf prov:wasAssociatedWith` |
| `kao:approvedByHuman` | `kao:ActionExecution` | `kao:HumanApprover` | `rdfs:subPropertyOf prov:wasAssociatedWith` |
| `kao:executesActionType` | `kao:ActionExecution` | `kao:ActionType` | `owl:FunctionalProperty` |
| `kao:targetsObject` | `kao:ActionExecution` | `kao:DomainObject` | Direct target asset of the execution |
| `kao:hasExecutionDecision` | `kao:ActionExecution` | `kao:ExecutionDecision` | `owl:FunctionalProperty` |
| `kao:impactsUpstreamObject` | `kao:ActionExecution` | `kao:DomainObject` | **Property Chain:** `( kao:targetsObject kao:isDependencyOf )` |

```turtle
# Structural disjointness across action mutability
kao:ReadOnlyAction owl:disjointWith kao:StateMutatingAction .
kao:ReversibleAction owl:disjointWith kao:IrreversibleAction .
kao:IrreversibleAction rdfs:subClassOf kao:HitlMandatoryAction, kao:StateMutatingAction .

# Defined OWL 2 DL escalation classes (automatic classification via HermiT / OWL2-RL)
kao:CriticalRiskAction owl:equivalentClass [
    a owl:Class ;
    owl:intersectionOf (
        kao:ActionType
        [ a owl:Restriction ;
          owl:onProperty kao:hasRiskTier ;
          owl:hasValue kao:Tier1_Critical ]
    )
] .

kao:HighExposureAction owl:equivalentClass [
    a owl:Class ;
    owl:intersectionOf (
        kao:ActionType
        [ a owl:Restriction ;
          owl:onProperty kao:maxFinancialExposureEur ;
          owl:someValuesFrom [
              a rdfs:Datatype ;
              owl:onDatatype xsd:decimal ;
              owl:withRestrictions ( [ xsd:minInclusive "10000.00"^^xsd:decimal ] )
          ] ]
    )
] .

# Transitive dependency graph and blast-radius property chain
kao:hasDependency a owl:ObjectProperty, owl:TransitiveProperty ;
    owl:inverseOf kao:isDependencyOf .

kao:isDependencyOf a owl:ObjectProperty, owl:TransitiveProperty .

kao:impactsUpstreamObject a owl:ObjectProperty ;
    owl:propertyChainAxiom ( kao:targetsObject kao:isDependencyOf ) .
```

### 4.4 Data Properties (`RBox`)

| Data Property IRI | Domain | XSD Datatype | Characteristics | Description |
| :--- | :--- | :--- | :--- | :--- |
| `kao:resourceId` | `kao:DomainObject` | `xsd:string` | `owl:FunctionalProperty` | Canonical infrastructure or IBAN identifier |
| `kao:actionCode` | `kao:ActionType` | `xsd:string` | `owl:FunctionalProperty` | Standardized operational action catalog code |
| `kao:maxFinancialExposureEur` | `kao:ActionType` | `xsd:decimal` | `owl:FunctionalProperty` | Worst-case financial exposure ceiling in EUR |
| `kao:minRequiredConfidence` | `kao:ActionType` | `xsd:decimal` | `owl:FunctionalProperty` | Minimum agent confidence score `[0.0, 1.0]` required |
| `kao:rollbackSlaSeconds` | `kao:RollbackProcedure` | `xsd:integer` | `owl:FunctionalProperty` | Maximum recovery time objective in seconds |
| `kao:autonomyCeilingEur` | `kao:AutonomousAgent` | `xsd:decimal` | `owl:FunctionalProperty` | Maximum EUR amount agent may execute without HITL |
| `kao:idempotencyKey` | `kao:ActionExecution` | `xsd:string` | `owl:FunctionalProperty` | Unique deduplication token per execution attempt |
| `kao:requestedAmountEur` | `kao:ActionExecution` | `xsd:decimal` | `owl:FunctionalProperty` | Transaction amount requested in EUR (`0.00` for non-financial SRE ops) |
| `kao:agentConfidenceScore` | `kao:ActionExecution` | `xsd:decimal` | `owl:FunctionalProperty` | Self-reported calibrated confidence `[0.0, 1.0]` |
| `kao:executionTimestamp` | `kao:ActionExecution` | `xsd:dateTime` | `owl:FunctionalProperty` | ISO-8601 UTC timestamp of proposal |
| `kao:estimatedPreventedLossEur` | `kao:ActionExecution` | `xsd:decimal` | `owl:FunctionalProperty` | Quantified downstream outage or fraud loss prevented |

### 4.5 Canonical TBox Individuals (`kao:`)

| Category | Canonical Individuals (13 Total) |
| :--- | :--- |
| **Lifecycle States (`kao:LifecycleState`)** | `kao:State_Active`, `kao:State_Degraded`, `kao:State_Draining`, `kao:State_Frozen`, `kao:State_Quarantined`, `kao:State_Revoked`, `kao:State_Settled` |
| **Risk Tiers (`kao:RiskTier`)** | `kao:Tier1_Critical`, `kao:Tier2_Elevated`, `kao:Tier3_Standard` |
| **Execution Decisions (`kao:ExecutionDecision`)** | `kao:Decision_Approved`, `kao:Decision_Blocked`, `kao:Decision_EscalatedHITL` |

---

## 5. Enterprise Operational Topology & Data Inventory (`ABox`)

### 5.1 Production Assets (`ops:` `DomainObject` Instances)

| Instance IRI | Class | `kao:resourceId` | `kao:hasRiskTier` | `kao:hasCurrentState` | Topology Dependencies |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `ops:DB_CoreLedger_Prod` | `kao:ProductionDatabase` | `db-core-ledger-eu-01` | `kao:Tier1_Critical` | `kao:State_Active` | `kao:hasActiveReplica ops:DB_CoreLedger_Replica` |
| `ops:DB_CoreLedger_Replica` | `kao:ProductionDatabase` | `db-core-ledger-eu-02-replica` | `kao:Tier1_Critical` | `kao:State_Active` | Hot standby replica of `DB_CoreLedger_Prod` |
| `ops:Svc_PaymentGateway` | `kao:CloudService` | `svc-payment-gateway-v4` | `kao:Tier1_Critical` | `kao:State_Active` | `kao:hasDependency ops:DB_CoreLedger_Prod` |
| `ops:Svc_MerchantCheckout` | `kao:CloudService` | `svc-merchant-checkout-v2` | `kao:Tier2_Elevated` | `kao:State_Active` | `kao:hasDependency ops:Svc_PaymentGateway` *(2 hops from DB)* |
| `ops:Acct_Treasury_Main_EUR` | `kao:TreasuryAccount` | `iban-de89-treasury-main` | `kao:Tier1_Critical` | `kao:State_Active` | `kao:hasDependency ops:DB_CoreLedger_Prod` |
| `ops:Id_VendorIntegrationBot` | `kao:SecurityIdentity` | `iam-spn-vendor-sync-09` | `kao:Tier2_Elevated` | `kao:State_Active` | External vendor service principal |

### 5.2 Safeguards, Preconditions & Governance Policies

| Instance IRI | Class | Key Property / Parameter |
| :--- | :--- | :--- |
| `ops:Rollback_DbFailover` | `kao:RollbackProcedure` | `kao:rollbackSlaSeconds = 45` |
| `ops:Rollback_ServiceDrain` | `kao:RollbackProcedure` | `kao:rollbackSlaSeconds = 30` |
| `ops:Precond_ActiveReplicaHealthy` | `kao:PreconditionSpec` | Verifies synchronous replication lag is zero before DB isolation |
| `ops:Precond_DualApprovalSigned` | `kao:PreconditionSpec` | Verifies cryptographic four-eyes sign-off for treasury transfers |
| `ops:Policy_ZeroTrustAutonomousOps` | `kao:GovernancePolicy` | Zero-trust execution policy for SRE and IAM agent actions |
| `ops:Policy_TreasuryFourEyesCap` | `kao:GovernancePolicy` | EUR 10,000.00 autonomous ceiling policy for corporate treasury operations |

### 5.3 Kinetic Action Catalog (`ops:` `ActionType` Instances)

| Action Instance IRI | `kao:actionCode` | Asserted Type | Risk Tier | Max Exposure (EUR) | Min Confidence | State Transition | Reasoner-Inferred Classes |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- | :--- |
| `ops:Act_IsolateDatabaseNode` | `ACT-SRE-DB-ISOLATE` | `ReversibleAction` | `Tier1_Critical` | `5000.00` | `0.92` | `Active -> Quarantined` | `CriticalRiskAction`, `HitlMandatoryAction` |
| `ops:Act_ExecuteTreasuryWire` | `ACT-FIN-WIRE-SETTLE` | `ReversibleAction` | `Tier1_Critical` | `250000.00` | `0.98` | `Active -> Settled` | `CriticalRiskAction`, `HighExposureAction`, `HitlMandatoryAction` |
| `ops:Act_RevokeVendorIdentity` | `ACT-IAM-REVOKE-SPN` | `IrreversibleAction` | `Tier2_Elevated` | `1500.00` | `0.90` | `Active -> Revoked` | `HitlMandatoryAction`, `StateMutatingAction` |
| `ops:Act_DrainCanaryService` | `ACT-SRE-SVC-DRAIN` | `ReversibleAction` | `Tier3_Standard` | `500.00` | `0.85` | `Active -> Draining` | `StateMutatingAction` *(Autonomous-eligible)* |

### 5.4 Autonomous Agents, Human Approver & Execution Traces

| Actor / Execution IRI | Type | Parameters & Telemetry | Outcome & Blast Radius |
| :--- | :--- | :--- | :--- |
| `ops:Agent_SecOps_Sentinel_01` | `kao:AutonomousAgent` | `autonomyCeilingEur = 10000.00`; authorized for `IsolateDatabaseNode`, `RevokeVendorIdentity`, `DrainCanaryService` | SRE & IAM autonomous responder |
| `ops:Agent_Treasury_Executor_01` | `kao:AutonomousAgent` | `autonomyCeilingEur = 10000.00`; authorized for `ExecuteTreasuryWire` | Corporate liquidity settlement agent |
| `ops:Human_VP_RiskOfficer` | `kao:HumanApprover` | Executive four-eyes approver (`prov:wasAssociatedWith`) | Human sign-off authority |
| `ops:Exec_001_IsolateCoreDB` | `kao:ActionExecution` | `idempotencyKey = "idem-2026-12-15-001"`, `requestedAmountEur = 0.00`, `agentConfidenceScore = 0.94`, `estimatedPreventedLossEur = 180000.00` | `Decision_Blocked`; inferred blast radius: `Acct_Treasury_Main_EUR`, `Svc_MerchantCheckout`, `Svc_PaymentGateway` |
| `ops:Exec_002_TreasuryWire_85k` | `kao:ActionExecution` | `idempotencyKey = "idem-2026-12-15-002"`, `requestedAmountEur = 85000.00`, `agentConfidenceScore = 0.99`, `approvedByHuman = Human_VP_RiskOfficer`, `estimatedPreventedLossEur = 85000.00` | `Decision_EscalatedHITL` *(Valid with human counter-signature)* |
| `ops:Exec_003_RevokeVendorBot` | `kao:ActionExecution` | `idempotencyKey = "idem-2026-12-15-003"`, `requestedAmountEur = 0.00`, `agentConfidenceScore = 0.96`, `estimatedPreventedLossEur = 45000.00` | `Decision_Blocked` *(SHACL caught unapproved irreversible revocation)* |

---

## 6. W3C SHACL Deterministic Action Firewall

Located in `shacl/action-firewall-shapes.ttl`, `kao:ActionExecutionFirewallShape` targets every `kao:ActionExecution` and enforces five pre-commit invariants:

| Invariant | SHACL Construct | Trigger Condition |
| :--- | :--- | :--- |
| **Idempotency Enforcement** | `sh:minCount 1` / `sh:maxCount 1` | Execution lacks a unique `xsd:string` `kao:idempotencyKey`. |
| **Calibrated Confidence Bounds** | `sh:minInclusive 0.0` / `sh:maxInclusive 1.0` | `kao:agentConfidenceScore` falls outside `[0.0, 1.0]`. |
| **Mandatory Human-in-the-Loop Gate** | `sh:SPARQLConstraint` | `kao:Decision_Approved` is set on an `IrreversibleAction`, `Tier1_Critical`, or `>= EUR 10,000` action without `kao:approvedByHuman`. |
| **Agent Financial Autonomy Ceiling** | `sh:SPARQLConstraint` | `kao:requestedAmountEur` exceeds the agent's `kao:autonomyCeilingEur` without human sign-off. |
| **Action Confidence Threshold** | `sh:SPARQLConstraint` | `kao:agentConfidenceScore` is lower than the `ActionType`'s `kao:minRequiredConfidence`. |

```turtle
kao:ActionExecutionFirewallShape
    a sh:NodeShape ;
    sh:targetClass kao:ActionExecution ;
    sh:sparql [
        a sh:SPARQLConstraint ;
        sh:message "FIREWALL BLOCK: Autonomous approval denied - Irreversible, Critical-Risk, or High-Exposure action requires human sign-off (approvedByHuman)." ;
        sh:select """
            SELECT $this
            WHERE {
                $this kao:hasExecutionDecision kao:Decision_Approved ;
                      kao:executesActionType ?action .
                { ?action a kao:IrreversibleAction . }
                UNION
                { ?action kao:hasRiskTier kao:Tier1_Critical . }
                UNION
                { ?action kao:maxFinancialExposureEur ?exp . FILTER (?exp >= 10000.00) }
                FILTER NOT EXISTS { $this kao:approvedByHuman ?human . }
            }
        """ ;
    ] .
```

---

## 7. SPARQL Control Plane Analytics & MCP Tool Contract

### 7.1 Cascading Blast-Radius & Prevented Loss Audit (`sparql/01-blast-radius-audit.rq`)

```sparql
PREFIX kao: [http://neurozeljko.org/ontologies/kinetic-action-ontology#](http://neurozeljko.org/ontologies/kinetic-action-ontology#)
PREFIX ops: [http://neurozeljko.org/ontologies/enterprise-operations-abox#](http://neurozeljko.org/ontologies/enterprise-operations-abox#)

SELECT ?execution ?agent ?action ?decision ?preventedLossEur
       (GROUP_CONCAT(DISTINCT STRAFTER(STR(?upstream), "#"); separator=", ") AS ?blastRadiusObjects)
WHERE {
    ?execution a kao:ActionExecution ;
               kao:initiatedByAgent ?agent ;
               kao:executesActionType ?action ;
               kao:hasExecutionDecision ?decision .
    OPTIONAL { ?execution kao:estimatedPreventedLossEur ?preventedLossEur . }
    OPTIONAL { ?execution kao:impactsUpstreamObject ?upstream . }
}
GROUP BY ?execution ?agent ?action ?decision ?preventedLossEur
ORDER BY DESC(?preventedLossEur)
```

### 7.2 Additional Governance Queries & Agent Contract
* **`sparql/02-hitl-escalation-queue.rq`:** Queries all `kao:ActionType` instances inferred under `kao:CriticalRiskAction`, `kao:HighExposureAction`, or `kao:HitlMandatoryAction` along with their `actionCode` and exposure caps.
* **`sparql/03-agent-autonomy-compliance.rq`:** Audits `requestedAmountEur` against each agent's `autonomyCeilingEur` and verifies `approvedByHuman` attribution.
* **`contracts/mcp-action-gateway.jsonld`:** Exposes the JSON-LD `@context` and typed action catalog (`ACT-SRE-DB-ISOLATE`, `ACT-FIN-WIRE-SETTLE`, `ACT-IAM-REVOKE-SPN`, `ACT-SRE-SVC-DRAIN`) for Model Context Protocol (MCP) agent runtimes.

---

## 8. Python Control Plane API & Verification Suite

`src/control_plane.py` implements `KineticActionControlPlane` along with immutable `ActionProposal` and `GovernanceVerdict` dataclasses. It loads the TBox, ABox, and SHACL graphs, runs `owlrl.DeductiveClosure(owlrl.OWLRL_Semantics)`, materializes `xsd:decimal[>= 10000.00]` facet restrictions, and evaluates candidate agent proposals prior to state commit:

```python
from decimal import Decimal
from pathlib import Path
from src.control_plane import ActionProposal, KineticActionControlPlane

plane = KineticActionControlPlane(
    ontology_path=Path("ontology/kinetic-action-ontology.ttl"),
    abox_path=Path("data/enterprise-operations-abox.ttl"),
    shacl_path=Path("shacl/action-firewall-shapes.ttl"),
)

verdict = plane.evaluate_proposal(
    ActionProposal(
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
)
# verdict.decision -> "Decision_EscalatedHITL"
# verdict.conforms_shacl -> False (2 SHACL firewall violations caught)
```

### Automated Test Matrix (`tests/test_control_plane.py`)

| Test Function | Verified Invariant | Status |
| :--- | :--- | :--- |
| `test_transitive_blast_radius_inference` | Confirms `Exec_001_IsolateCoreDB` infers `Acct_Treasury_Main_EUR`, `Svc_MerchantCheckout`, and `Svc_PaymentGateway` | `PASSED` |
| `test_owl_automatic_risk_classification` | Verifies automatic classification of `Act_ExecuteTreasuryWire` and `Act_IsolateDatabaseNode` into `HitlMandatoryAction` subclasses | `PASSED` |
| `test_firewall_escalates_unapproved_high_exposure_wire` | Confirms EUR 75,000 wire without `approvedByHuman` fails SHACL and escalates to `Decision_EscalatedHITL` | `PASSED` |
| `test_firewall_approves_signed_high_exposure_wire` | Confirms EUR 75,000 wire signed by `Human_VP_RiskOfficer` passes all 5 SHACL invariants (`Decision_Approved`) | `PASSED` |
| `test_firewall_blocks_low_confidence_canary_drain` | Confirms low-risk `Act_DrainCanaryService` at `0.62` confidence (`< 0.85` floor) is rejected (`Decision_Blocked`) | `PASSED` |

---

## 9. Repository Structure & Quickstart

```text
09-operational-action-ontology-agentic-kg/
├── ontology/
│   └── kinetic-action-ontology.ttl          # OWL 2 DL TBox & RBox schema
├── data/
│   └── enterprise-operations-abox.ttl       # Enterprise topology, policies & execution traces
├── shacl/
│   └── action-firewall-shapes.ttl           # W3C SHACL Core + SPARQL governance rules
├── sparql/
│   ├── 01-blast-radius-audit.rq             # Cascading impact & prevented loss audit
│   ├── 02-hitl-escalation-queue.rq          # Inferred HITL-mandatory action catalog
│   └── 03-agent-autonomy-compliance.rq      # Agent financial ceiling compliance query
├── contracts/
│   └── mcp-action-gateway.jsonld            # JSON-LD / MCP tool governance contract
├── src/
│   ├── __init__.py
│   └── control_plane.py                     # Python OWL-RL + PySHACL governance engine
├── tests/
│   └── test_control_plane.py                # Automated pytest verification suite
├── kinetic-blast-radius-visual-graph.png    # Ontotext GraphDB inferred blast-radius proof
├── pyproject.toml
├── requirements.txt
└── .gitignore
```

### Run Locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Evaluate live candidate agent proposals against OWL + SHACL rules
python3 -m src.control_plane

# Execute automated pytest verification suite
pytest -v
```

### Deploy in Ontotext GraphDB 11

1. Create a repository named **`kinetic-action-plane`** with ruleset **`OWL2-RL (Optimized)`**.
2. Import `ontology/kinetic-action-ontology.ttl` and `data/enterprise-operations-abox.ttl`.
3. Run `sparql/01-blast-radius-audit.rq` in the SPARQL workbench to inspect materialized `kao:impactsUpstreamObject` triples and prevented loss telemetry.

---

## Author

**Željko Popov** - Ontology Architect & Knowledge Graph Engineer  
GitHub: [@neurozeljko-kg](https://github.com/neurozeljko-kg)
