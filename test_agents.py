from agents.crew_agents import (
    triage_agent,
    resolution_agent,
    escalation_agent
)

print("\n=== CrewAI Agents Loaded ===")

print("\nTriage Agent:")
print(triage_agent.role)

print("\nResolution Agent:")
print(resolution_agent.role)

print("\nEscalation Agent:")
print(escalation_agent.role)