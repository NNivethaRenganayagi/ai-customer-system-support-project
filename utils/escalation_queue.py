import json
import os

ESCALATION_FILE = "logs/escalations.json"

def load_escalations():

    if not os.path.exists(ESCALATION_FILE):
        return []

    with open(ESCALATION_FILE, "r") as file:

        content = file.read().strip()

        if not content:
            return []

        return json.loads(content)

# SAVE ESCALATIONS
def save_escalations(data):

    os.makedirs(
        "logs",
        exist_ok=True
    )

    with open(
        ESCALATION_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            indent=4
        )


# ADD ESCALATION
def add_escalation(ticket):

    escalations = load_escalations()

    escalations.append(ticket)

    save_escalations(
        escalations
    )


# UPDATE STATUS
def update_ticket_status(
    ticket_id,
    new_status
):

    escalations = load_escalations()

    for ticket in escalations:

        if ticket["ticket_id"] == ticket_id:

            ticket["status"] = new_status

    save_escalations(
        escalations
    )


# SAVE HUMAN RESPONSE
def add_human_response(
    ticket_id,
    response
):

    escalations = load_escalations()

    for ticket in escalations:

        if ticket["ticket_id"] == ticket_id:

            ticket["human_response"] = response

    save_escalations(
        escalations
    )

# GET USER TICKETS
def get_user_tickets(username):

    escalations = load_escalations()

    user_tickets = []

    for ticket in escalations:

        if ticket["username"] == username:

            user_tickets.append(ticket)

    return user_tickets