from crewai import Task

from agents.crew_agents import (
    triage_agent,
    resolution_agent,
    escalation_agent
)


# Triage Task
def create_triage_task(query):

    return Task(
        description=f"""
        Analyze the customer query below.

        Customer Query:
        {query}

        Identify:
        - customer intent
        - issue priority

        Return a concise analysis.
        """,

        expected_output="""
        A short classification of the
        customer issue and priority.
        """,

        agent=triage_agent
    )


# Resolution Task
def create_resolution_task(query, docs):

    context = "\n".join(docs)

    return Task(
        description=f"""
        Customer Query:
        {query}

        Company Knowledge Base:
        {context}

        Generate a professional customer support response.

        Keep the response concise and realistic.

        Do not make up policies or information.
        
        sOnly use the provided company knowledge base.

        End the response with:

        Best regards,
        AI Customer Support Assistant.
        """,

        expected_output="""
        A professional customer support response.
        """,

        agent=resolution_agent
    )


# Escalation Task
def create_escalation_task(query, response):

    return Task(
        description=f"""
        Customer Query:
        {query}

        AI Response:
        {response}

        Determine whether this issue
        should be escalated to human support.

        Consider:
        - refunds
        - legal threats
        - customer dissatisfaction
        - sensitive issues
        """,

        expected_output="""
        Clearly state whether escalation
        is required and why.
        """,

        agent=escalation_agent
    )