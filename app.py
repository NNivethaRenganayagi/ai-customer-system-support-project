import streamlit as st
import pandas as pd
import speech_recognition as sr
import uuid

from utils.memory import get_user_history
from workflows.support_workflow import app as workflow_app
from auth import (
    verify_user,
    add_user,
    user_exists,
    create_default_admin
)
from utils.logger import save_conversation


# PAGE CONFIG
st.set_page_config(
    page_title="AI Customer Support System",
    layout="wide"
)

st.title("🤖 AI Customer Support Agent System")

st.markdown("---")
# INITIALIZE DATABASE + ADMIN
create_default_admin()


# VOICE INPUT
def listen_to_voice():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        st.info("🎤 Listening...")

        audio = recognizer.listen(source)

    try:

        text = recognizer.recognize_google(audio)

        return text

    except Exception:

        return None


# CLEAR SESSION DATA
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


# LOGIN SESSION
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False


# LOGIN / REGISTER SYSTEM
if not st.session_state.authenticated:

    tab1, tab2 = st.tabs([
        "🔐 Login",
        "📝 Register"
    ])

    # LOGIN TAB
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

        login_button = st.button("Login")

        if login_button:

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

    # REGISTER TAB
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

        register_button = st.button(
            "Register"
        )

        if register_button:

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


# SESSION HISTORY
if "messages" not in st.session_state:
    st.session_state.messages = []


# DASHBOARD STATS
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


# USER INPUT
query = st.chat_input(
    "Enter customer issue..."
)

voice_button = st.button(
    "🎤 Speak"
)

if voice_button:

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


# PROCESS QUERY
if query and query.strip():

    # GET USER HISTORY
    user_history = get_user_history(
        st.session_state.username
    )

    # GENERATE TICKET ID
    ticket_id = str(uuid.uuid4())[:8]

    # STORE USER MESSAGE
    st.session_state.messages.append({
        "role": "user",
        "content": query
    })

    # RUN AI WORKFLOW
    with st.spinner("AI agents processing request..."):

        result = workflow_app.invoke({
            "query": query,
            "history": user_history
        })

    # STORE AI RESPONSE
    st.session_state.messages.append({
        "role": "assistant",
        "ticket_id": ticket_id,
        "content": result["response"],
        "intent": result["intent"],
        "priority": result["priority"],
        "confidence": result["confidence"]
    })

    # STORE ESCALATION STATUS
    escalation_status = (
        "🚨 Escalated to Human Support"
        if result["escalate"]
        else "✅ Resolved by AI Agent"
    )

    st.session_state.messages.append({
        "role": "status",
        "content": escalation_status
    })

    # UPDATE DASHBOARD STATS
    st.session_state.stats["total_queries"] += 1

    st.session_state.stats["recent_queries"].append(query)

    if result["escalate"]:
        st.session_state.stats["escalations"] += 1
    else:
        st.session_state.stats["resolved"] += 1

    # SENTIMENT ANALYSIS
    lower_query = query.lower()

    negative_words = [
        "angry",
        "refund",
        "bad",
        "worst",
        "fraud",
        "hate",
        "cancel",
        "terrible",
        "suing",
        "sue",
        "lawsuit",
        "court",
        "lawyer",
        "privacy",
        "breach",
        "leaked",
        "data leak",
        "security issue",
        "complaint"
    ]

    positive_words = [
        "thanks",
        "good",
        "great",
        "happy",
        "excellent"
    ]

    if any(word in lower_query for word in negative_words):
        st.session_state.stats["negative"] += 1

    elif any(word in lower_query for word in positive_words):
        st.session_state.stats["positive"] += 1

    else:
        st.session_state.stats["neutral"] += 1

    # SAVE CONVERSATION LOG
    save_conversation(
        username=st.session_state.username,
        ticket_id=ticket_id,
        query=query,
        triage=result["intent"],
        response=result["response"],
        escalation=result["escalate"],
        final_status=result["final_status"]
    )


# SIDEBAR
with st.sidebar:

    st.success(
        f"Logged in as {st.session_state.role}"
    )

    st.caption(
        f"User: {st.session_state.username}"
    )

    if st.button("Logout"):

        clear_session()

        st.success("Logged out successfully")

        st.rerun()

    # ADMIN ONLY DASHBOARD
    if st.session_state.role == "admin":

        st.header("📊 Support Dashboard")

        stats = st.session_state.stats

        st.metric(
            "Total Queries",
            stats["total_queries"]
        )

        st.metric(
            "Escalations",
            stats["escalations"]
        )

        st.metric(
            "Resolved by AI",
            stats["resolved"]
        )

        st.markdown("---")

        st.subheader("Recent Queries")

        recent = stats["recent_queries"][-5:]

        for item in reversed(recent):
            st.caption(item)

        # ANALYTICS
        st.markdown("---")

        st.subheader("📈 Analytics")

        analytics_data = pd.DataFrame({
            "Category": ["Resolved", "Escalated"],
            "Count": [
                stats["resolved"],
                stats["escalations"]
            ]
        })

        st.bar_chart(
            analytics_data.set_index("Category")
        )

        # SENTIMENT ANALYSIS
        st.markdown("---")

        st.subheader("😊 Sentiment Analysis")

        sentiment_data = pd.DataFrame({
            "Sentiment": [
                "Positive",
                "Neutral",
                "Negative"
            ],
            "Count": [
                stats["positive"],
                stats["neutral"],
                stats["negative"]
            ]
        })

        st.bar_chart(
            sentiment_data.set_index("Sentiment")
        )


# CUSTOMER VIEW
if st.session_state.role == "customer":

    st.info(
        "You are logged in as a customer."
    )


# DISPLAY CHAT HISTORY
for message in st.session_state.messages:

    if message["role"] == "user":

        with st.chat_message("user"):
            st.write(message["content"])

    elif message["role"] == "assistant":

        with st.chat_message("assistant"):

            st.write(message["content"])

            st.caption(
                f"🎫 Ticket ID: {message['ticket_id']}"
            )

            with st.expander("🔍 Workflow Details"):

                st.write("🎯 Intent:")
                st.info(message["intent"])

                st.write("⚠️ Priority:")
                st.warning(message["priority"])

                st.write("Confidence Score:")

                st.progress(
                    int(message["confidence"] * 100)
                )

                st.write(
                    f"{int(message['confidence'] * 100)}%"
                )

    elif message["role"] == "status":

        if "Escalated" in message["content"]:
            st.error(message["content"])

        else:
            st.success(message["content"])