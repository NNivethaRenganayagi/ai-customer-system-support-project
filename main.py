from workflows.support_workflow import app

print("\n=== AI Customer Support System ===")

query = input("\nEnter customer query: ")

initial_state = {
    "query": query,
    "intent": "",
    "priority": "",
    "docs": [],
    "response": "",
    "escalate": False,
    "escalation_reason": "",
    "final_status": ""
}

# Run workflow
result = app.invoke(initial_state)

print("\n--- FINAL RESULT ---")

print("\nIntent:", result["intent"])
print("Priority:", result["priority"])

print("\nRetrieved Docs:")
for i, doc in enumerate(result["docs"], 1):
    print(f"\nDocument {i}:")
    print(doc)

print("\nAI Response:")
print(result["response"])

print("\nEscalation:")
print(result["escalate"])

print("\nReason:")
print(result["escalation_reason"])

print("\nFinal Status:")
print(result["final_status"])