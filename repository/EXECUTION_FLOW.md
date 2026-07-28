# CAMEAL Repository Layer – Execution Flow

**Version:** 1.0.0  
**Status:** Execution Baseline  
**Owner:** CAMEAL Core Architecture Team  
**Last Updated:** 2026-07-21  

---

## 1. Overview

This document describes the end‑to‑end execution flow through the CAMEAL Repository Layer. It illustrates how a user request is processed, how repositories are invoked, how events are emitted, and how the flow connects to CAMEAL intelligence services.

We use a realistic scenario: **Climate Resilience Decision Support for a County Government in Kenya**.

**Scenario:**  
A county agricultural officer asks:  
*“What are the most effective adaptation strategies for maize farmers in semi‑arid areas facing increasing drought risk?”*

The system follows the CAMEAL lifecycle:
Context → Evidence → Knowledge → Analytics → Recommendation → Decision → Implementation → Evaluation → Learning

text
Copy
Download

---

## 2. Actors and Components

| Actor/Component | Role |
|-----------------|------|
| **User** | County agricultural officer |
| **Security Layer** | Authenticates, authorises, enforces policies |
| **Query History Repository** | Logs queries, responses, feedback |
| **Context Engine** | Resolves domain, jurisdiction, constraints |
| **Evidence Repository** | Retrieves validated evidence |
| **Knowledge Repository** | Resolves concepts, entities, policies |
| **Analytics/Model Repository** | Generates predictions, scenarios |
| **Governance Repository** | Applies rules, thresholds, HITL/HOTL |
| **Decision Repository** | Stores recommendations, decisions, approvals |
| **Strategy Repository** | Stores strategies, implementation plans |
| **Implementation Repository** | Tracks programs, activities, milestones |
| **Evaluation Repository** | Stores monitoring results, evaluations, lessons |
| **Learning Repository** | Captures feedback, adaptation events |

---

## 3. Step‑by‑Step Flow

### Step 1: User Request

The user submits a query via the CAMEAL application interface.

**Data:**

```json
{
  "query": "effective adaptation strategies for maize farmers in semi-arid areas facing drought",
  "domain": "agriculture",
  "jurisdiction": "Kakamega",
  "user_id": "ag_officer_123"
}
Step 2: Security Layer
The request passes through the Security Layer:

Authentication: verifies user identity.

Authorisation: checks if the user has permission to access agriculture data.

Policy check: ensures the query complies with data governance rules.

Outcome: Request is allowed. User and jurisdiction are logged.

Step 3: Query History Repository – Log Request
The system logs the incoming request for audit and future analysis.

Repository Action:

python
Copy
Download
query_history_repo.log_query(
    user_id="ag_officer_123",
    query="effective adaptation strategies...",
    domain="agriculture",
    jurisdiction="Kakamega"
)
Event Emitted: QueryLogged

Step 4: Context Engine
The Context Engine resolves contextual information:

Domain: agriculture

Jurisdiction: Kakamega

Relevant policies: National Climate Change Policy, County Agriculture Act

Constraints: budget, seasonality, stakeholder priorities

Data Retrieved:

From Knowledge Repository: concepts like “semi‑arid”, “maize”, “drought adaptation”, and relevant policies.

From Governance Repository: adaptation rules, decision constraints.

Outcome: A structured context object is created and passed to the next stage.

Step 5: Evidence Repository – Retrieve Evidence
The system searches for validated evidence related to the query.

Repository Action:

python
Copy
Download
evidence_results = evidence_repo.query_evidence(
    query_text="adaptation strategies maize drought",
    filters={"domain": "agriculture", "jurisdiction": "Kakamega"}
)
Data Retrieved: Evidence objects containing:

Claims (e.g., “drought-resistant maize varieties improve yield by 20%”)

Confidence scores

Source references

Event Emitted: EvidenceRetrieved

Step 6: Knowledge Repository – Resolve Concepts
The system retrieves relevant concepts, entities, and policies to enrich the context.

Repository Action:

python
Copy
Download
concepts = knowledge_repo.search_concepts("drought adaptation maize")
policies = knowledge_repo.search_policies({"domain": "agriculture", "jurisdiction": "Kakamega"})
Data Retrieved:

Concepts: “drought”, “semi‑arid”, “maize”, “adaptation”

Entities: “County Government”, “Ministry of Agriculture”

Policies: National Climate Change Policy, County Agriculture Act

Event Emitted: KnowledgeRetrieved

Step 7: Analytics / Model Repository – Generate Insights
The system uses predictive models and analytics to generate adaptation options.

Repository Action:

python
Copy
Download
# Retrieve model
model = model_repo.get_model("crop_yield_predictor")
# Get embeddings for query
query_embedding = vector_repo.query_semantic("adaptation strategies maize drought")
# Retrieve relevant scenarios
scenarios = analytics_repo.get_scenarios({"domain": "agriculture", "impact": "drought"})
Data Retrieved:

Prediction results (e.g., yield forecasts under different adaptation options)

Scenarios: “irrigation expansion”, “drought‑tolerant seeds”, “conservation agriculture”

Event Emitted: PredictionGenerated

Step 8: Governance Repository – Apply Rules and Thresholds
The Governance Repository checks rules and thresholds:

Checks:

Confidence threshold: if model confidence < 0.75 → trigger HITL review.

Risk assessment: if adaptation option is high‑risk → require senior approval.

Repository Action:

python
Copy
Download
rules = governance_repo.get_adaptation_rules(domain="agriculture")
hitl_required = any(rule.condition == "confidence < 0.75" and rule.action == "HITL_review" for rule in rules)
Outcome: HITL review is required.

Event Emitted: GovernanceRuleApplied

Step 9: HITL / HOTL Review (if required)
The system routes the recommendation to a human reviewer.

Repository Actions:

python
Copy
Download
# Store HITL request
hitl_review = HITLReview(
    request_id=request_id,
    status="pending",
    reviewer=None,
    comments=None,
    reviewed_at=None
)
governance_repo.store_hitl_review(hitl_review)
Event Emitted: HITLRequested

Human Reviewer: Reviews the evidence, predictions, and options, and approves or rejects.

After approval:

python
Copy
Download
governance_repo.update_hitl_review(request_id, status="approved", reviewer="senior_ag_advisor")
Event Emitted: HITLApproved

Step 10: Decision Repository – Store Recommendation
The approved recommendation is stored as a decision.

Repository Action:

python
Copy
Download
decision = Decision(
    question="Which adaptation strategy is most effective for maize farmers in semi-arid areas?",
    options=["irrigation_expansion", "drought_tolerant_seeds", "conservation_agriculture"],
    selected_option="drought_tolerant_seeds",
    evidence_sources=[doc.id for doc in evidence_results],
    approved_by="senior_ag_advisor",
    approval_date=datetime.now(),
    outcome="pending"
)
decision_id = decision_repo.store_decision(decision)
Event Emitted: DecisionApproved

Step 11: Strategy Repository – Link to Strategy
The decision is linked to an existing or new strategy.

Repository Action:

python
Copy
Download
strategy = Strategy(
    title="Drought Resilience Strategy for Maize Farmers",
    domain="agriculture",
    description="Implement drought‑tolerant seed distribution in semi‑arid areas",
    objectives=["increase yield by 20%", "reduce crop failure by 15%"],
    indicators=["seed uptake", "yield per hectare", "farmer satisfaction"]
)
strategy_id = strategy_repo.store_strategy(strategy)
Event Emitted: StrategyUpdated

Step 12: Implementation Repository – Track Execution
Implementation activities are created and tracked.

Repository Actions:

python
Copy
Download
program = Program(
    name="Drought‑tolerant Seed Distribution",
    strategy_id=strategy_id,
    activities=[
        {"name": "Seed procurement", "start": "2026-08-01", "end": "2026-08-15"},
        {"name": "Farmer training", "start": "2026-08-16", "end": "2026-08-31"},
        {"name": "Distribution", "start": "2026-09-01", "end": "2026-09-15"}
    ],
    responsible_actor="County Agriculture Department"
)
impl_repo.create_program(program)
Event Emitted: ImplementationStarted

Step 13: Evaluation Repository – Monitor and Evaluate
Monitoring data is collected and stored.

Repository Actions:

python
Copy
Download
# Store monitoring data
evaluation_repo.store_evaluation(
    Evaluation(
        program_id=program.id,
        metric="yield_per_hectare",
        value=2.5,
        target=2.0,
        period="2026-09"
    )
)

# Record lesson if target exceeded
lesson = LessonLearned(
    title="Drought‑tolerant seeds improve yields under dry conditions",
    domain="agriculture",
    source="program_evaluation",
    recommendation="Scale up to other semi‑arid counties"
)
evaluation_repo.record_lesson(lesson)
Event Emitted: EvaluationCompleted, LessonRecorded

Step 14: Learning Repository – Adapt and Improve
The system captures feedback and updates learning models.

Repository Actions:

python
Copy
Download
learning_repo.store_feedback(
    FeedbackSignal(
        entity_id=decision_id,
        feedback="Yield improvement exceeded expectations; consider early planting training",
        source="farmer_survey"
    )
)

learning_repo.update_learning_model(
    model_id="crop_yield_predictor",
    new_version="2.0.0",
    improvement="Incorporated farmer survey feedback"
)
Event Emitted: FeedbackReceived, LearningUpdated

Step 15: Query History Repository – Store Final Response
The complete response is logged.

Repository Action:

python
Copy
Download
query_history_repo.store_response(
    query_id=query_id,
    response={
        "recommendation": "drought_tolerant_seeds",
        "confidence": 0.85,
        "evidence_count": 12,
        "decision_id": decision_id,
        "strategy_id": strategy_id
    },
    feedback_url="/feedback/query/123"
)
Event Emitted: ResponseStored

4. Summary of Repository Interactions
Step	Repository	Action
3	Query History	log_query()
5	Evidence	query_evidence()
6	Knowledge	search_concepts(), search_policies()
7	Model, Vector, Analytics	get_model(), query_semantic(), get_scenarios()
8	Governance	get_adaptation_rules()
9	Governance	store_hitl_review(), update_hitl_review()
10	Decision	store_decision()
11	Strategy	store_strategy()
12	Implementation	create_program()
13	Evaluation	store_evaluation(), record_lesson()
14	Learning	store_feedback(), update_learning_model()
15	Query History	store_response()
5. Events Emitted
Event	Trigger
QueryLogged	Step 3
EvidenceRetrieved	Step 5
KnowledgeRetrieved	Step 6
PredictionGenerated	Step 7
GovernanceRuleApplied	Step 8
HITLRequested	Step 9
HITLApproved	Step 9
DecisionApproved	Step 10
StrategyUpdated	Step 11
ImplementationStarted	Step 12
EvaluationCompleted	Step 13
LessonRecorded	Step 13
FeedbackReceived	Step 14
LearningUpdated	Step 14
ResponseStored	Step 15
These events can be consumed by:

Monitoring Services – for alerts and dashboards.

Audit Services – for compliance.

Adaptation Services – to adjust rules and models.

Reporting Services – to generate reports.

6. Diagram (Textual Representation)
text
Copy
Download
User Request
      │
      ▼
Security Layer
      │
      ▼
Query History (log)
      │
      ▼
Context Engine
      │
      ▼
Evidence Repository (query)
      │
      ▼
Knowledge Repository (resolve)
      │
      ▼
Analytics / Models (generate)
      │
      ▼
Governance Repository (check rules)
      │
      ▼
HITL / HOTL Review (if needed)
      │
      ▼
Decision Repository (store)
      │
      ▼
Strategy Repository (link)
      │
      ▼
Implementation Repository (track)
      │
      ▼
Evaluation Repository (monitor)
      │
      ▼
Learning Repository (adapt)
      │
      ▼
Query History (store response)
7. Related Documents
ARCHITECTURE.md – System architecture

DESIGN.md – Design decisions

API.md – API reference

EXTENSION_GUIDE.md – How to extend the repository layer

text
Copy
Download

---

This completes the `EXECUTION_FLOW.md`. The repository layer documentation is now comprehensive, covering architecture, design, API, and execution flow. Would you like to proceed with **Phase 1: Foundation** implementation?
