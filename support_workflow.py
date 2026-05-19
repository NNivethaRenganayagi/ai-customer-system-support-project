from typing import TypedDict

from langgraph.graph import StateGraph, END

from agents.triage_agent import classify_issue
from agents.resolution_agent import generate_response
from agents.escalation_agent import should_escalate

from rag.retriever import retrieve_context


# WORKFLOW STATE
class SupportState(TypedDict):

    query: str

    history: list

    intent: str

    priority: str

    context: str

    response: str

    escalate: bool

    confidence: float

    final_status: str


# TRIAGE NODE
def triage_node(state: SupportState):

    query = state["query"]

    result = classify_issue(query)

    return {
        **state,
        "intent": result["intent"],
        "priority": result["priority"]
    }


# RAG NODE
def retrieval_node(state: SupportState):

    query = state["query"]

    context = retrieve_context(query)

    return {
        **state,
        "context": context
    }


# RESOLUTION NODE
def resolution_node(state: SupportState):

    query = state["query"]

    context = state["context"]

    history = state.get("history", [])

    # FORMAT HISTORY
    history_text = ""

    for item in history:

        history_text += f"""
Previous Ticket ID: {item['ticket_id']}
Customer Query: {item['query']}
AI Response: {item['response']}

"""

    # ENHANCED QUERY WITH MEMORY
    enhanced_query = f"""
Customer Query:
{query}

Previous Customer Interactions:
{history_text}

Relevant Company Context:
{context}

Respond professionally and helpfully.
"""

    response = generate_response(
        enhanced_query
    )

    return {
        **state,
        "response": response
    }


# ESCALATION NODE
def escalation_node(state: SupportState):

    query = state["query"]

    response = state["response"]

    lower_query = query.lower()

    # LEGAL / SECURITY KEYWORDS
    legal_keywords = [
        "suing",
        "lawsuit",
        "lawyer",
        "court",
        "legal",
        "privacy breach",
        "data leak",
        "security breach",
        "hack",
        "leaked"
    ]

    # FORCE ESCALATION
    if any(
        word in lower_query
        for word in legal_keywords
    ):

        escalate = True

        confidence = 0.95

    else:

        escalate = should_escalate(
            query,
            response
        )

        confidence = 0.92

    final_status = (
        "Escalated to Human Support"
        if escalate
        else "Resolved by AI Agent"
    )

    return {
        **state,
        "escalate": escalate,
        "confidence": confidence,
        "final_status": final_status
    }


# BUILD GRAPH
workflow = StateGraph(SupportState)

workflow.add_node(
    "triage",
    triage_node
)

workflow.add_node(
    "retrieval",
    retrieval_node
)

workflow.add_node(
    "resolution",
    resolution_node
)

workflow.add_node(
    "escalation",
    escalation_node
)


# FLOW
workflow.set_entry_point(
    "triage"
)

workflow.add_edge(
    "triage",
    "retrieval"
)

workflow.add_edge(
    "retrieval",
    "resolution"
)

workflow.add_edge(
    "resolution",
    "escalation"
)

workflow.add_edge(
    "escalation",
    END
)


# COMPILE
app = workflow.compile()