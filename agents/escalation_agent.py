def should_escalate(
    query,
    intent,
    priority,
    sentiment
):

    query_lower = query.lower()

    # SECURITY / LEGAL ESCALATION
    critical_keywords = [
        "suing",
        "lawsuit",
        "lawyer",
        "court",
        "data leak",
        "privacy breach",
        "hack",
        "security breach",
        "fraud"
    ]

    if any(
        word in query_lower
        for word in critical_keywords
    ):

        return {
            "escalate": True,
            "reason": (
                "Critical legal/security issue detected"
            ),
            "final_status": (
                "Escalated to Human Support"
            ),
            "confidence": 0.98
        }

    # HIGH PRIORITY
    if priority == "High":

        return {
            "escalate": True,
            "reason": (
                "High priority issue detected"
            ),
            "final_status": (
                "Escalated to Human Support"
            ),
            "confidence": 0.92
        }

    # NEGATIVE SENTIMENT
    if sentiment == "Negative":

        return {
            "escalate": True,
            "reason": (
                "Negative customer sentiment detected"
            ),
            "final_status": (
                "Escalated to Human Support"
            ),
            "confidence": 0.88
        }

    # DEFAULT
    return {
        "escalate": False,
        "reason": "Handled by AI support",
        "final_status": "Resolved by AI",
        "confidence": 0.95
    }