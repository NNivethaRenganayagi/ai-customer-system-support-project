from typing import TypedDict, List

from agents.crew_runner import (
    run_triage,
    run_resolution,
    run_escalation
)

from rag.retriever import retrieve_docs

from langgraph.graph import StateGraph, END


# Shared workflow state
class SupportState(TypedDict):
    query: str
    intent: str
    priority: str
    docs: List[str]
    response: str
    escalate: bool
    escalation_reason: str
    final_status: str
    confidence: float

# Triage node
# Triage node
def triage_node(state: SupportState):

    result = run_triage(state["query"])

    # STORE FULL TRIAGE RESULT
    state["intent"] = str(result)

    # PRIORITY NORMALIZATION
    priority_text = str(result).lower()

    if "high" in priority_text:
        priority = "High"

    elif "medium" in priority_text:
        priority = "Medium"

    else:
        priority = "Low"

    state["priority"] = priority

    return state


# Retrieval node
def retrieval_node(state: SupportState):

    docs = retrieve_docs(state["query"])

    state["docs"] = docs

    return state


# Resolution node
def resolution_node(state: SupportState):

    response = run_resolution(
        state["query"],
        state["docs"]
    )

    state["response"] = response

    return state


# Escalation node
def escalation_node(state: SupportState):

    query = state["query"].lower()

    # BUSINESS RULES
    escalation_keywords = [
        "refund",
        "payment",
        "billing",
        "fraud",
        "lawsuit",
        "legal",
        "angry",
        "cancel account"
    ]

    should_escalate = any(
        keyword in query
        for keyword in escalation_keywords
    )

    # AI REVIEW
    ai_result = run_escalation(
        state["query"],
        state["response"]
    )

    # FINAL DECISION
    state["escalate"] = should_escalate

    state["escalation_reason"] = ai_result
    state["confidence"]= 0.92

    return state

# Human review node
def human_review_node(state: SupportState):

    state["final_status"] = "Escalated to Human Support"

    return state


# Success node
def success_node(state: SupportState):

    state["final_status"] = "Resolved Automatically"

    return state


# Conditional routing
def route_escalation(state: SupportState):

    if state["escalate"]:
        return "human_review"

    return "success"


# Create workflow graph
workflow = StateGraph(SupportState)

# Add nodes
workflow.add_node("triage", triage_node)
workflow.add_node("retrieval", retrieval_node)
workflow.add_node("resolution", resolution_node)
workflow.add_node("escalation", escalation_node)
workflow.add_node("human_review", human_review_node)
workflow.add_node("success", success_node)

# Entry point
workflow.set_entry_point("triage")

# Workflow edges
workflow.add_edge("triage", "retrieval")
workflow.add_edge("retrieval", "resolution")
workflow.add_edge("resolution", "escalation")

# Conditional routing
workflow.add_conditional_edges(
    "escalation",
    route_escalation,
    {
        "human_review": "human_review",
        "success": "success"
    }
)

# End nodes
workflow.add_edge("human_review", END)
workflow.add_edge("success", END)

# Compile app
app = workflow.compile()