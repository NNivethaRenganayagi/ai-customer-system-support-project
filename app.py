# ============================
# app.py
# ============================

import streamlit as st
import uuid
import os

from dotenv import load_dotenv
load_dotenv()

from workflows.support_workflow import app as workflow_app

from auth import (
    verify_user,
    add_user,
    user_exists,
    create_default_admin
)

from utils.escalation_queue import (
    add_escalation,
    load_escalations,
    update_ticket_status,
    add_human_response,
    get_user_tickets
)

from utils.logger import (
    save_conversation,
    load_conversations
)

from utils.memory import get_user_history
from utils.sentiment import analyze_sentiment


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="AI Customer Support System",
    layout="wide"
)

st.title("🤖 AI Customer Support Agent System")

st.markdown("---")


# =====================================================
# INITIALIZE ADMIN
# =====================================================

create_default_admin()


# =====================================================
# SESSION
# =====================================================

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if "messages" not in st.session_state:
    st.session_state.messages = []


# =====================================================
# CLEAR SESSION
# =====================================================

def clear_session():

    keys = [
        "authenticated",
        "username",
        "role",
        "messages"
    ]

    for key in keys:

        if key in st.session_state:
            del st.session_state[key]


# =====================================================
# LOGIN / REGISTER
# =====================================================

if not st.session_state.authenticated:

    tab1, tab2 = st.tabs([
        "🔐 Login",
        "📝 Register"
    ])

    # LOGIN
    with tab1:

        st.subheader("Login")

        username = st.text_input(
            "Username",
            key="login_user"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="login_pass"
        )

        if st.button("Login"):

            user = verify_user(
                username,
                password
            )

            if user:

                st.session_state.authenticated = True
                st.session_state.username = username
                st.session_state.role = user[0]

                st.success(
                    f"Welcome {username}"
                )

                st.rerun()

            else:

                st.error(
                    "Invalid credentials"
                )

    # REGISTER
    with tab2:

        st.subheader("Create Account")

        new_username = st.text_input(
            "New Username",
            key="register_user"
        )

        new_password = st.text_input(
            "New Password",
            type="password",
            key="register_pass"
        )

        if st.button("Register"):

            if user_exists(new_username):

                st.error(
                    "Username already exists"
                )

            else:

                add_user(
                    new_username,
                    new_password,
                    "customer"
                )

                st.success(
                    "Account created successfully"
                )

    st.stop()


# =====================================================
# CUSTOMER PANEL
# =====================================================

if st.session_state.role == "customer":

    query = st.chat_input(
        "Enter customer issue..."
    )

    st.button("🎤 Voice Input")

    if query and query.strip():

        ticket_id = str(uuid.uuid4())[:8]

        st.session_state.messages.append({
            "role": "user",
            "content": query
        })

        user_history = get_user_history(
            st.session_state.username
        )

        sentiment_result = analyze_sentiment(
            query
        )

        sentiment = sentiment_result[
            "sentiment"
        ]

        with st.spinner(
            "AI agents processing..."
        ):

            result = workflow_app.invoke({
                "query": query,
                "history": user_history,
                "sentiment": sentiment
            })

        summary = f"""
Customer Issue:
{query}

AI Response:
{result['response']}

Detected Sentiment:
{sentiment}

Escalation:
{"Yes" if result["escalate"] else "No"}
"""

        st.session_state.messages.append({
            "role": "assistant",
            "ticket_id": ticket_id,
            "content": result["response"],
            "intent": result["intent"],
            "priority": result["priority"],
            "confidence": result["confidence"],
            "sentiment": sentiment,
            "summary": summary
        })

        escalation_status = (
            "🚨 Escalated to Human Support"
            if result["escalate"]
            else "✅ Resolved by AI"
        )

        st.session_state.messages.append({
            "role": "status",
            "content": escalation_status
        })

        if result["escalate"]:

            add_escalation({
                "ticket_id": ticket_id,
                "username": st.session_state.username,
                "query": query,
                "intent": result["intent"],
                "priority": result["priority"],
                "status": "Open"
            })

        save_conversation(
            username=st.session_state.username,
            ticket_id=ticket_id,
            query=query,
            triage=result["intent"],
            response=result["response"],
            escalation=result["escalate"],
            final_status=result["final_status"]
        )


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.title("⚙️ Dashboard")

    st.write(
        f"User: {st.session_state.username}"
    )

    st.write(
        f"Role: {st.session_state.role}"
    )

    st.markdown("---")

    if st.session_state.role == "customer":

        st.subheader("🎫 My Tickets")

        tickets = get_user_tickets(
            st.session_state.username
        )

        if tickets:

            for ticket in reversed(tickets):

                with st.expander(
                    f"Ticket {ticket['ticket_id']}"
                ):

                    st.write(
                        f"Issue: {ticket['query']}"
                    )

                    st.warning(
                        f"Status: {ticket['status']}"
                    )

                    if "human_response" in ticket:

                        st.success(
                            ticket["human_response"]
                        )

    st.markdown("---")

    if st.button("Logout"):

        clear_session()

        st.rerun()


# =====================================================
# ADMIN PANEL
# =====================================================

if st.session_state.role == "admin":

    st.subheader("👨‍💼 Admin Dashboard")

    st.markdown("---")

    # ANALYTICS
    conversations = load_conversations()

    total_queries = len(conversations)

    escalations = len(load_escalations())

    resolved = total_queries - escalations

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Queries",
        total_queries
    )

    col2.metric(
        "Resolved",
        resolved
    )

    col3.metric(
        "Escalations",
        escalations
    )

    # KNOWLEDGE BASE
    st.markdown("---")

    st.subheader("📚 Upload Knowledge Base")

    uploaded_file = st.file_uploader(
        "Upload TXT or PDF",
        type=["txt", "pdf"]
    )

    if uploaded_file:

        os.makedirs(
            "knowledge_base",
            exist_ok=True
        )

        save_path = os.path.join(
            "knowledge_base",
            uploaded_file.name
        )

        with open(save_path, "wb") as file:

            file.write(
                uploaded_file.getbuffer()
            )

        from rag.retriever import save_vector_store

        save_vector_store()

        st.success(
            "Knowledge base updated"
        )

    # ESCALATION QUEUE
    st.markdown("---")

    st.subheader("🚨 Escalation Queue")

    escalations_data = load_escalations()

    if escalations_data:

        for ticket in reversed(escalations_data):

            with st.expander(
                f"Ticket {ticket['ticket_id']}"
            ):

                st.write(
                    f"User: {ticket['username']}"
                )

                st.write(
                    f"Issue: {ticket['query']}"
                )

                st.write(
                    f"Intent: {ticket['intent']}"
                )

                st.write(
                    f"Priority: {ticket['priority']}"
                )

                st.warning(
                    f"Status: {ticket['status']}"
                )

                new_status = st.selectbox(
                    "Update Status",
                    [
                        "Open",
                        "In Progress",
                        "Resolved",
                        "Closed"
                    ],
                    key=ticket["ticket_id"]
                )

                if st.button(
                    f"Save {ticket['ticket_id']}"
                ):

                    update_ticket_status(
                        ticket["ticket_id"],
                        new_status
                    )

                    st.success(
                        "Status updated"
                    )

                    st.rerun()

                st.subheader(
                    "👨‍💼 Human Response"
                )

                human_reply = st.text_area(
                    "Reply",
                    key=f"reply_{ticket['ticket_id']}"
                )

                if st.button(
                    f"Send Reply {ticket['ticket_id']}"
                ):

                    add_human_response(
                        ticket["ticket_id"],
                        human_reply
                    )

                    st.success(
                        "Reply sent"
                    )

                    st.rerun()

    else:

        st.success(
            "No escalations"
        )

    # CONVERSATION HISTORY
    st.markdown("---")

    st.subheader(
        "📝 Conversation History"
    )

    if conversations:

        for convo in reversed(conversations[-10:]):

            with st.expander(
                "Conversation Record"
            ):

                st.text(convo)

    else:

        st.info(
            "No conversations found"
        )


# =====================================================
# DISPLAY CHAT HISTORY
# =====================================================

if st.session_state.role == "customer":

    for message in st.session_state.messages:

        if message["role"] == "user":

            with st.chat_message("user"):

                st.write(
                    message["content"]
                )

        elif message["role"] == "assistant":

            with st.chat_message(
                "assistant"
            ):

                st.write(
                    message["content"]
                )

                st.caption(
                    f"🎫 Ticket ID: {message['ticket_id']}"
                )

                with st.expander(
                    "🔍 Workflow Details"
                ):

                    st.info(
                        f"Intent: {message['intent']}"
                    )

                    st.warning(
                        f"Priority: {message['priority']}"
                    )

                    st.info(
                        f"Sentiment: {message['sentiment']}"
                    )

                    st.progress(
                        float(message["confidence"])
                    )

                    st.write(
                        f"{int(message['confidence'] * 100)}%"
                    )

                    st.text_area(
                        "Summary",
                        message["summary"],
                        height=220
                    )

        elif message["role"] == "status":

            if "Escalated" in message[
                "content"
            ]:

                st.error(
                    message["content"]
                )

            else:

                st.success(
                    message["content"]
                )