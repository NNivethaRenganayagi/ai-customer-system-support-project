import os

from datetime import datetime


LOG_FILE = "logs/conversations.txt"


def save_conversation(
    username,
    ticket_id,
    query,
    triage,
    response,
    escalation,
    final_status
):

    os.makedirs(
        "logs",
        exist_ok=True
    )

    with open(
        LOG_FILE,
        "a",
        encoding="utf-8"
    ) as file:

        file.write(
            f"""
==================================================
Timestamp: {datetime.now()}
User: {username}
Ticket ID: {ticket_id}

Customer Query:
{query}

Detected Intent:
{triage}

AI Response:
{response}

Escalated:
{escalation}

Final Status:
{final_status}
==================================================

"""
        )

# LOAD CONVERSATIONS
def load_conversations():

    if not os.path.exists(LOG_FILE):

        return []

    with open(
        LOG_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        logs = file.read()

    conversations = logs.split(
        "=================================================="
    )

    cleaned = []

    for convo in conversations:

        convo = convo.strip()

        if convo:

            cleaned.append(convo)

    return cleaned