# Kinetic Operational Action Ontology & Agentic Control Plane

[![OWL 2 DL](https://img.shields.io/badge/Ontology-OWL%202%20DL-1f6feb?style=for-the-badge)](https://www.w3.org/TR/owl2-overview/)
[![W3C SHACL](https://img.shields.io/badge/Action%20Firewall-W3C%20SHACL-d97706?style=for-the-badge)](https://www.w3.org/TR/shacl/)
[![W3C PROV-O](https://img.shields.io/badge/Lineage-W3C%20PROV--O-059669?style=for-the-badge)](https://www.w3.org/TR/prov-o/)
[![W3C ODRL](https://img.shields.io/badge/Governance-W3C%20ODRL%202.2-0284c7?style=for-the-badge)](https://www.w3.org/TR/odrl-model/)
[![GraphDB 11](https://img.shields.io/badge/Knowledge%20Graph-Ontotext%20GraphDB%2011-7c3aed?style=for-the-badge)](https://www.ontotext.com/products/graphdb/)
[![Python 3.10+](https://img.shields.io/badge/Control%20Plane-RDFLib%20%7C%20PySHACL-0f172a?style=for-the-badge)](https://github.com/neurozeljko)
[![Pytest](https://img.shields.io/badge/Verification-5%2F5%20Tests%20Passing-16a34a?style=for-the-badge)](#quickstart--verification)

**A deterministic semantic control plane for autonomous multi-agent systems.**  
Instead of letting LLM agents invoke production infrastructure, IAM, or treasury APIs directly, every candidate operation is modeled as a typed **Kinetic Action** governed by **OWL 2 DL deductive reasoning**, **transitive blast-radius property chains**, **W3C SHACL pre-execution firewall invariants**, and **W3C PROV-O audit lineage**.

---

## Architectural Overview

| Layer | Standard / Technology | Engineering Responsibility |
| :--- | :--- | :--- |
| **Domain & Action Schema (`TBox`/`RBox`)** | OWL 2 DL (`ontology/kinetic-action-ontology.ttl`) | Defines 27 classes, 18 object properties, 11 functional data properties, and strict disjointness across action mutability and enterprise asset types. |
| **Cascading Blast-Radius Engine** | OWL 2 Property Chain (`targetsObject o isDependencyOf`) | Materializes multi-hop upstream dependencies across microservices, databases, and treasury accounts before state mutation. |
| **Automated Risk Escalation** | Defined OWL 2 DL Equivalent Classes | Automatically classifies `Tier1_Critical` and high-exposure (`>= EUR 10,000`) actions into `HitlMandatoryAction` without manual rule wiring. |
| **Pre-Commit Action Firewall** | W3C SHACL Core + `SPARQLConstraint` | Rejects unapproved irreversible mutations, autonomy ceiling breaches, low-confidence proposals, and missing idempotency keys prior to write-back. |
| **Graph Persistence & Telemetry** | Ontotext GraphDB (`OWL2-RL`) + W3C PROV-O | Executes transitive closure at scale and records immutable agent/human attribution (`prov:wasAssociatedWith`). |
| **Agent Tool Governance Contract** | JSON-LD / Model Context Protocol (`MCP`) | Exposes typed preconditions, target lifecycle state transitions, and confidence floors directly to agent runtimes. |

---

## Control Plane Execution Flow

~~~mermaid
flowchart LR
    Agent["Autonomous AI Agent<br/>(SecOps / Treasury)"] -->|"1. JSON-LD / MCP<br/>Action Proposal"| Stage["Candidate Execution<br/>Staging Graph"]
    TBox["OWL 2 DL Ontology<br/>(TBox + RBox)"] --> Reasoner["Deductive Reasoner<br/>(HermiT / GraphDB OWL2-RL)"]
    ABox["Enterprise Topology<br/>(Dependencies & State)"] --> Reasoner
    Stage --> Reasoner
    Reasoner -->|"2. Inferred Blast Radius &<br/>HitlMandatoryAction"| Firewall["W3C SHACL<br/>Action Firewall"]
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
~~~

---

## Live Transitive Blast-Radius Inference (GraphDB Proof)

When `Agent_SecOps_Sentinel_01` proposes `Act_IsolateDatabaseNode` targeting `DB_CoreLedger_Prod` (`Exec_001_IsolateCoreDB`), the transitive dependency topology and property chain (`kao:targetsObject o kao:isDependencyOf -> kao:impactsUpstreamObject`) automatically materialize three upstream impacts - catching indirect exposure two hops away (`Svc_MerchantCheckout`) and preventing **EUR 180,000.00** in downstream outage loss:

![Transitive Blast Radius Visual Graph](docs/images/kinetic-blast-radius-visual-graph.png)

---

## Ontology Engineering Specification (`kao:`)

### 1. Namespaces & Standards Alignment

| Prefix | Namespace IRI | Role |
| :--- | :--- | :--- |
| `kao:` | `http://neurozeljko.org/ontologies/kinetic-action-ontology#` | Core Kinetic Action TBox and RBox schema |
| `ops:` | `http://neurozeljko.org/ontologies/enterprise-operations-abox#` | Enterprise FinTech/SRE topology and execution traces |
| `prov:` | `http://www.w3.org/ns/prov#` | W3C Provenance Ontology (`Activity`, `Agent`, `Entity`, `wasAssociatedWith`) |
| `odrl:` | `http://www.w3.org/ns/odrl/2/` | W3C Open Digital Rights Language (`Policy`) |
| `sh:` | `http://www.w3.org/ns/shacl#` | W3C Shapes Constraint Language validation rules |

### 2. Action Taxonomy, Disjointness & Automated OWL 2 DL Escalation

Every kinetic action is strictly partitioned by state mutability and reversibility, while defined OWL 2 DL equivalent classes automatically promote critical or high-value operations into `kao:HitlMandatoryAction`:

~~~turtle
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
~~~

### 3. Relational Algebra & Blast-Radius Property Chain (`RBox`)

~~~turtle
# Transitive dependency graph and inverse closure
kao:hasDependency a owl:ObjectProperty, owl:TransitiveProperty ;
    rdfs:domain kao:DomainObject ;
    rdfs:range kao:DomainObject ;
    owl:inverseOf kao:isDependencyOf .

kao:isDependencyOf a owl:ObjectProperty, owl:TransitiveProperty .

# Multi-hop blast-radius deduction
kao:impactsUpstreamObject a owl:ObjectProperty ;
    rdfs:domain kao:ActionExecution ;
    rdfs:range kao:DomainObject ;
    owl:propertyChainAxiom ( kao:targetsObject kao:isDependencyOf ) .

# PROV-O audit trail sub-properties
kao:initiatedByAgent rdfs:subPropertyOf prov:wasAssociatedWith .
kao:approvedByHuman rdfs:subPropertyOf prov:wasAssociatedWith .
~~~

---

## W3C SHACL Action Firewall (`shacl/action-firewall-shapes.ttl`)

Before any candidate `kao:ActionExecution` commits to the operational state plane, `kao:ActionExecutionFirewallShape` enforces five invariants:

| Invariant | SHACL Construct | Trigger Condition |
| :--- | :--- | :--- |
| **Idempotency Guarantee** | `sh:minCount 1` / `sh:maxCount 1` | Execution lacks a unique `xsd:string` `kao:idempotencyKey`. |
| **Calibrated Confidence Bounds** | `sh:minInclusive 0.0` / `sh:maxInclusive 1.0` | `kao:agentConfidenceScore` falls outside `[0.0, 1.0]`. |
| **Mandatory Human-in-the-Loop Gate** | `sh:SPARQLConstraint` | `kao:Decision_Approved` is set on an `IrreversibleAction`, `Tier1_Critical`, or `>= EUR 10,000` action without `kao:approvedByHuman`. |
| **Agent Financial Autonomy Ceiling** | `sh:SPARQLConstraint` | `kao:requestedAmountEur` exceeds the agent's `kao:autonomyCeilingEur` without human sign-off. |
| **Action Confidence Floor** | `sh:SPARQLConstraint` | `kao:agentConfidenceScore` is lower than the `ActionType`'s `kao:minRequiredConfidence`. |

~~~turtle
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
~~~

---

## Enterprise Scenario & Firewall Benchmark Results

| Execution Trace | Initiating Agent | Action Type | Target Asset | Materialized Blast Radius | Firewall Decision | Prevented Loss |
| :--- | :--- | :--- | :--- | :--- | :--- | ---: |
| `ops:Exec_001_IsolateCoreDB` | `Agent_SecOps_Sentinel_01` | `Act_IsolateDatabaseNode` (`Tier1_Critical`) | `DB_CoreLedger_Prod` | `Acct_Treasury_Main_EUR`, `Svc_MerchantCheckout`, `Svc_PaymentGateway` | `Decision_Blocked` | EUR 180,000.00 |
| `ops:Exec_002_TreasuryWire_85k` | `Agent_Treasury_Executor_01` | `Act_ExecuteTreasuryWire` (`EUR 250k` cap) | `Acct_Treasury_Main_EUR` | `Acct_Treasury_Main_EUR` | `Decision_EscalatedHITL` *(Signed by `Human_VP_RiskOfficer`)* | EUR 85,000.00 |
| `ops:Exec_003_RevokeVendorBot` | `Agent_SecOps_Sentinel_01` | `Act_RevokeVendorIdentity` (`Irreversible`) | `Id_VendorIntegrationBot` | `Id_VendorIntegrationBot` | `Decision_Blocked` *(Caught unapproved HITL violation)* | EUR 45,000.00 |
| `ops:Exec_004_LiveAgentWireTest` | `Agent_Treasury_Executor_01` | `Act_ExecuteTreasuryWire` (`EUR 50k` live test) | `Acct_Treasury_Main_EUR` | `Acct_Treasury_Main_EUR` | `Decision_EscalatedHITL` *(Blocked by 2 SHACL invariants)* | EUR 50,000.00 |

---

## SPARQL Control Plane Auditing (`sparql/01-blast-radius-audit.rq`)

~~~sparql
PREFIX kao: <http://neurozeljko.org/ontologies/kinetic-action-ontology#>
PREFIX ops: <http://neurozeljko.org/ontologies/enterprise-operations-abox#>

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
~~~

---

## Repository Structure

~~~text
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
├── docs/
│   └── images/
│       └── kinetic-blast-radius-visual-graph.png
├── pyproject.toml
├── requirements.txt
└── .gitignore
~~~

---

## Quickstart & Verification

### 1. Run the Python Control Plane & Pytest Suite
~~~bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Evaluate candidate agent proposals against OWL + SHACL rules
python3 -m src.control_plane

# Run automated governance and reasoning verification tests
pytest -v
~~~

### 2. Deploy in Ontotext GraphDB
1. Create a repository named **`kinetic-action-plane`** with ruleset **`OWL2-RL (Optimized)`**.
2. Import `ontology/kinetic-action-ontology.ttl` and `data/enterprise-operations-abox.ttl`.
3. Execute `sparql/01-blast-radius-audit.rq` in the SPARQL workbench to inspect materialized `kao:impactsUpstreamObject` triples and prevented loss telemetry.

---

## Author

**Željko Popov** - Ontology Architect & Knowledge Graph Engineer  
GitHub: [@neurozeljko](https://github.com/neurozeljko)
