import json
import os
import uuid

from datetime import datetime

LOG_FILE = "logs/conversations.json"


def save_conversation(
    query,
    triage,
    response,
    escalation,
    final_status
):

    # Create logs folder
    os.makedirs("logs", exist_ok=True)

    # Conversation object
    conversation = {

        "conversation_id": str(uuid.uuid4()),

        "timestamp": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        ),

        "query": query,

        "triage": triage,

        "response": response,

        "escalation": escalation,

        "final_status": final_status
    }

    # Load existing logs
    if os.path.exists(LOG_FILE):

        with open(LOG_FILE, "r") as file:

            try:
                conversations = json.load(file)

            except json.JSONDecodeError:
                conversations = []

    else:
        conversations = []

    # Append conversation
    conversations.append(conversation)

    # Save logs
    with open(LOG_FILE, "w") as file:

        json.dump(
            conversations,
            file,
            indent=4
        )

    print("\nConversation saved successfully!")