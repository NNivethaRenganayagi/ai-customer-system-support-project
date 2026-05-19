import json
import os

from datetime import datetime


LOG_FILE = "logs/conversations.json"


def save_conversation(
    username,
    ticket_id,
    query,
    triage,
    response,
    escalation,
    final_status
):

    # CREATE LOGS FOLDER
    os.makedirs(
        "logs",
        exist_ok=True
    )

    # CONVERSATION OBJECT
    conversation = {
        "username": username,
        "ticket_id": ticket_id,
        "timestamp": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        ),
        "query": query,
        "triage": triage,
        "response": response,
        "escalation": escalation,
        "final_status": final_status
    }

    # LOAD EXISTING LOGS
    if os.path.exists(LOG_FILE):

        with open(LOG_FILE, "r") as file:

            try:
                conversations = json.load(file)

            except json.JSONDecodeError:
                conversations = []

    else:
        conversations = []

    # APPEND NEW CONVERSATION
    conversations.append(conversation)

    # SAVE UPDATED LOGS
    with open(LOG_FILE, "w") as file:

        json.dump(
            conversations,
            file,
            indent=4
        )

    print(
        "\nConversation saved successfully!"
    )