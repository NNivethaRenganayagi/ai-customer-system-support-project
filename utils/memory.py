import json
import os


LOG_FILE = "logs/conversations.json"


# GET USER CONVERSATION HISTORY
def get_user_history(username):

    if not os.path.exists(LOG_FILE):
        return []

    with open(LOG_FILE, "r") as file:

        try:
            conversations = json.load(file)

        except json.JSONDecodeError:
            return []

    user_history = []

    for convo in conversations:

        if convo.get("username") == username:

            user_history.append({
                "query": convo.get("query"),
                "response": convo.get("response"),
                "ticket_id": convo.get("ticket_id")
            })

    return user_history[-5:]