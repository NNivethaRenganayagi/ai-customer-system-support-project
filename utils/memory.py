import os

LOG_FILE = "logs/conversations.txt"


def get_user_history(username):

    if not os.path.exists(LOG_FILE):

        return ""

    with open(
        LOG_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        logs = file.read()

    user_sections = []

    sections = logs.split(
        "=================================================="
    )

    for section in sections:

        if f"User: {username}" in section:

            user_sections.append(section)

    recent_history = "\n".join(
        user_sections[-3:]
    )

    return recent_history