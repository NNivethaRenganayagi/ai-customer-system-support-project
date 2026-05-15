def classify_query(query):
    query = query.lower()

    if "refund" in query or "payment" in query:
        return {
            "intent": "billing",
            "priority": "high"
        }

    elif "password" in query or "login" in query:
        return {
            "intent": "account",
            "priority": "medium"
        }

    elif "subscription" in query or "cancel" in query:
        return {
            "intent": "subscription",
            "priority": "medium"
        }

    elif "error" in query or "bug" in query:
        return {
            "intent": "technical",
            "priority": "high"
        }

    else:
        return {
            "intent": "general",
            "priority": "low"
        }