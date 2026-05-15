def check_escalation(query, response, docs):

    query_lower = query.lower()

    escalation_keywords = [
        "refund",
        "lawsuit",
        "angry",
        "complaint",
        "cancel immediately",
        "fraud",
        "legal",
        "sue",
        "not happy",
        "bad service",
        "manager",
        "payment",
        "billing",
        "cancel account"
    ]

    # Rule 1: Sensitive keywords
    for keyword in escalation_keywords:
        if keyword in query_lower:
            return {
                "escalate": True,
                "reason": f"Sensitive issue detected: {keyword}"
            }

    # Rule 2: No relevant docs
    if len(docs) == 0:
        return {
            "escalate": True,
            "reason": "No relevant documents found"
        }

    # Rule 3: Very short AI response
    if len(response) < 40:
        return {
            "escalate": True,
            "reason": "Low-quality AI response"
        }

    return {
        "escalate": False,
        "reason": "AI handled successfully"
    }