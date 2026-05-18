from crewai import Crew

from agents.tasks import (
    create_triage_task,
    create_resolution_task,
    create_escalation_task
)


# Run triage crew
def run_triage(query):

    task = create_triage_task(query)

    crew = Crew(
        agents=[task.agent],
        tasks=[task],
        verbose=True
    )

    result = crew.kickoff()

    return str(result)


# Run resolution crew
def run_resolution(query, docs):

    task = create_resolution_task(query, docs)

    crew = Crew(
        agents=[task.agent],
        tasks=[task],
        verbose=True
    )

    result = crew.kickoff()

    return str(result)


# Run escalation crew
def run_escalation(query, response):

    task = create_escalation_task(query, response)

    crew = Crew(
        agents=[task.agent],
        tasks=[task],
        verbose=True
    )

    result = crew.kickoff()

    return str(result)