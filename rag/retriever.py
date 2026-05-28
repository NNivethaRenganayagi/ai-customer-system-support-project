import streamlit as st
import pandas as pd
#import speech_recognition as sr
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
# INITIALIZE DATABASE + ADMIN
# =====================================================
 
create_default_admin()
 
 
# =====================================================
# VOICE INPUT
# =====================================================
 
'''def listen_to_voice():
 
    recognizer = sr.Recognizer()
 
    with sr.Microphone() as source:
 
        st.info("🎤 Listening...")
 
        audio = recognizer.listen(source)
 
    try:
 
        text = recognizer.recognize_google(audio)
 
        return text
 
    except Exception:
 
        return None
'''
 
# =====================================================
# CLEAR SESSION
# =====================================================
 
def clear_session():
 
    keys_to_clear = [
        "authenticated",
        "username",
        "role",
        "messages",
        "stats"
    ]
 
    for key in keys_to_clear:
 
        if key in st.session_state:
            del st.session_state[key]
 
 
# =====================================================
# LOGIN SESSION
# =====================================================
 
if "authenticated" not in st.session_state:
 
    st.session_state.authenticated = False
 
 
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
 
                role = user[0]
 
                st.session_state.authenticated = True
                st.session_state.username = username
                st.session_state.role = role
 
                st.success(
                    f"Welcome {username}!"
                )
 
                st.rerun()
 
            else:
 
                st.error(
                    "Invalid username or password"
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
 
            elif len(new_password) < 4:
 
                st.warning(
                    "Password too short"
                )
 
            else:
 
                add_user(
                    new_username,
                    new_password,
                    "customer"
                )
 
                st.success(
                    "Account created successfully!"
                )
 
    st.stop()
 
 
# =====================================================
# SESSION MEMORY
# =====================================================
 
if "messages" not in st.session_state:
 
    st.session_state.messages = []
 
 
# =====================================================
# DASHBOARD STATS
# =====================================================
 
if "stats" not in st.session_state:
 
    st.session_state.stats = {
        "total_queries": 0,
        "escalations": 0,
        "resolved": 0,
        "recent_queries": [],
        "positive": 0,
        "neutral": 0,
        "negative": 0
    }
 
 
# =====================================================
# CUSTOMER CHATBOT
# =====================================================
 
if st.session_state.role == "customer":
 
    query = st.chat_input(
        "Enter customer issue..."
    )
 
    voice_button = st.button(
        "🎤 Speak"
    )
 
    '''if voice_button:
 
        voice_query = listen_to_voice()
 
        if voice_query:
 
            st.success(
                f"You said: {voice_query}"
            )
 
            query = voice_query
 
        else:
 
            st.error(
                "Could not recognize voice"
            )
    '''
 
    # PROCESS QUERY
    if query and query.strip():
 
        ticket_id = str(uuid.uuid4())[:8]
 
        user_history = get_user_history(
            st.session_state.username
        )
 
        st.session_state.messages.append({
            "role": "user",
            "content": query
        })
 
        # SENTIMENT
        sentiment_result = analyze_sentiment(
            query
        )
 
        sentiment = sentiment_result[
            "sentiment"
        ]
 
        # WORKFLOW
        with st.spinner(
            "AI agents processing request..."
        ):
 
            result = workflow_app.invoke({
                "query": query,
                "history": user_history,
                "sentiment": sentiment
            })
 
        # SUMMARY
        summary = f"""
Customer Issue:
{query}
 
AI Response:
{result['response']}
 
Detected Sentiment:
{sentiment}
 
Escalation Status:
{"Escalated to Human Support" if result["escalate"] else "Resolved by AI"}
 
Conversation Summary:
Customer contacted support regarding the issue above.
AI generated an automated response and analyzed customer sentiment.
"""
 
        # STORE AI RESPONSE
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
 
        # STATUS
        escalation_status = (
            "🚨 Escalated to Human Support"
            if result["escalate"]
            else "✅ Resolved by AI Agent"
        )
 
        st.session_state.messages.append({
            "role": "status",
            "content": escalation_status
        })
 
        # STATS
        st.session_state.stats[
            "total_queries"
        ] += 1
 
        if result["escalate"]:
 
            add_escalation({
                "ticket_id": ticket_id,
                "username": st.session_state.username,
                "query": query,
                "intent": result["intent"],
                "priority": result["priority"],
                "status": "Open"
            })
 
            st.session_state.stats[
                "escalations"
            ] += 1
 
        else:
 
            st.session_state.stats[
                "resolved"
            ] += 1
 
        # SAVE LOG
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
        f"Logged in as: "
        f"{st.session_state.username}"
    )
 
    st.write(
        f"Role: "
        f"{st.session_state.role}"
    )
 
    st.markdown("---")
 
    # CUSTOMER SIDEBAR
    if st.session_state.role == "customer":
 
        st.subheader("👤 Customer Panel")
 
        st.info(
            "Submit support requests and "
            "track your tickets."
        )
 
        st.markdown("---")
 
        st.subheader("🎫 My Support Tickets")
 
        user_tickets = get_user_tickets(
            st.session_state.username
        )
 
        if user_tickets:
 
            for ticket in reversed(user_tickets):
 
                with st.expander(
                    f"Ticket {ticket['ticket_id']}"
                ):
 
                    st.write(
                        f"Issue: {ticket['query']}"
                    )
 
                    st.write(
                        f"Intent: {ticket['intent']}"
                    )
 
                    st.warning(
                        f"Status: {ticket['status']}"
                    )
 
                    if "human_response" in ticket:
 
                        st.success(
                            "👨‍💼 Admin Response"
                        )
 
                        st.info(
                            ticket["human_response"]
                        )
 
                    else:
 
                        st.info(
                            "No admin response yet"
                        )
 
        else:
 
            st.info(
                "No support tickets found"
            )
 
    st.markdown("---")
 
    if st.button("Logout"):
 
        clear_session()
 
        st.rerun()
 
 
# =====================================================
# ADMIN DASHBOARD
# =====================================================
 
if st.session_state.role == "admin":
 
    st.subheader("👨‍💼 Admin Panel")
 
    # ANALYTICS
    st.markdown("---")
 
    st.subheader("📊 Analytics")
 
    conversations = load_conversations()
 
    total_queries = len(conversations)
 
    escalations = len(load_escalations())
 
    resolved = total_queries - escalations
 
    col1, col2, col3 = st.columns(3)
 
    with col1:
        st.metric(
            "Total Queries",
            total_queries
        )
 
    with col2:
        st.metric(
            "Resolved by AI",
            resolved
        )
 
    with col3:
        st.metric(
            "Escalations",
            escalations
        )
 
    # KNOWLEDGE BASE
    st.markdown("---")
 
    st.subheader(
        "📚 Upload Knowledge Base"
    )
 
    uploaded_file = st.file_uploader(
        "Upload TXT or PDF",
        type=["txt", "pdf"]
    )
 
    if uploaded_file:
 
        save_path = os.path.join(
            "knowledge_base",
            uploaded_file.name
        )
 
        with open(
            save_path,
            "wb"
        ) as file:
 
            file.write(
                uploaded_file.getbuffer()
            )
 
        from rag.retriever import (
            save_vector_store
        )
 
        save_vector_store()
 
        st.success(
            f"{uploaded_file.name} uploaded!"
        )
 
        st.info(
            "Vector database updated!"
        )
 
    # ESCALATION QUEUE
    st.markdown("---")
 
    st.subheader("🚨 Escalation Queue")
 
    escalations_data = load_escalations()
 
    if escalations_data:
 
        for ticket in reversed(
            escalations_data
        ):
 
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
                    f"Current Status: "
                    f"{ticket['status']}"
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
                        "Status updated!"
                    )
 
                    st.rerun()
 
                st.markdown("---")
 
                st.subheader(
                    "👨‍💼 Human Agent Response"
                )
 
                human_reply = st.text_area(
                    "Write response",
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
                        "Human response saved!"
                    )
 
                    st.rerun()
 
                if "human_response" in ticket:
 
                    st.info(
                        ticket["human_response"]
                    )
 
    else:
 
        st.success(
            "No escalated tickets"
        )
 
    # CONVERSATION HISTORY
    st.markdown("---")
 
    st.subheader(
        "📝 Conversation History"
    )
 
    conversations = load_conversations()
 
    search_term = st.text_input(
        "Search Conversations"
    )
 
    filtered_conversations = []
 
    if search_term:
 
        for convo in conversations:
 
            if (
                search_term.lower()
                in convo.lower()
            ):
 
                filtered_conversations.append(
                    convo
                )
 
    else:
 
        filtered_conversations = (
            conversations
        )
 
    if filtered_conversations:
 
        for convo in reversed(
            filtered_conversations[-5:]
        ):
 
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
                    f"🎫 Ticket ID: "
                    f"{message['ticket_id']}"
                )
 
                with st.expander(
                    "🔍 Workflow Details"
                ):
 
                    st.write("🎯 Intent:")
                    st.info(
                        message["intent"]
                    )
 
                    st.write("⚠️ Priority:")
                    st.warning(
                        message["priority"]
                    )
 
                    st.write("😊 Sentiment:")
                    st.info(
                        message["sentiment"]
                    )
 
                    st.write(
                        "Confidence Score:"
                    )
 
                    st.progress(
                        int(
                            message[
                                "confidence"
                            ] * 100
                        )
                    )
 
                    st.write(
                        f"{int(message['confidence'] * 100)}%"
                    )
 
                    st.write(
                        "📝 AI Conversation Summary"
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