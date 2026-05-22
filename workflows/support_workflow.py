from typing import TypedDict

from langgraph.graph import StateGraph, END

from agents.triage_agent import classify_issue
from agents.resolution_agent import generate_response

from rag.retriever import retrieve_context


# WORKFLOW STATE
class SupportState(TypedDict):

    query: str

    history: list

    sentiment: str

    intent: str

    priority: str

    context: str

    response: str

    escalate: bool

    confidence: float

    final_status: str

    summary: str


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

    history_text = history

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

    sentiment = state.get(
        "sentiment",
        "Neutral"
    )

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

    # DEFAULTS
    escalate = False

    confidence = 0.92

    # LEGAL / SECURITY
    if any(
        word in lower_query
        for word in legal_keywords
    ):

        escalate = True

        confidence = 0.98

    # NEGATIVE SENTIMENT
    elif sentiment == "Negative":

        escalate = True

        confidence = 0.75

    # LOW CONFIDENCE RESPONSE
    elif len(response) < 60:

        escalate = True

        confidence = 0.60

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


# SUMMARY NODE
def summary_node(state: SupportState):

    query = state["query"]

    response = state["response"]

    sentiment = state["sentiment"]

    escalate = state["escalate"]

    summary = f"""
Customer Issue:
{query}

AI Response:
{response}

Detected Sentiment:
{sentiment}

Escalation Status:
{"Escalated to Human Support" if escalate else "Resolved by AI"}

Conversation Summary:
Customer contacted support regarding the issue above.
AI generated an automated response and analyzed customer sentiment.
"""

    return {
        **state,
        "summary": summary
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

workflow.add_node(
    "summary",
    summary_node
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
    "summary"
)

workflow.add_edge(
    "summary",
    END
)


# COMPILE
app = workflow.compile()