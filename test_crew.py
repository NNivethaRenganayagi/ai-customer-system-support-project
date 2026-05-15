from agents.crew_runner import (
    run_triage,
    run_resolution,
    run_escalation
)

query = "I want refund for duplicate payment"

print("\n=== TRIAGE ===")
triage = run_triage(query)
print(triage)

print("\n=== RESOLUTION ===")
resolution = run_resolution(
    query,
    ["Refunds are available within 7 days."]
)
print(resolution)

print("\n=== ESCALATION ===")
escalation = run_escalation(
    query,
    resolution
)
print(escalation)