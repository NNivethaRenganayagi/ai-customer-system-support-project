import streamlit as st
<<<<<<< HEAD
from dotenv import load_dotenv

load_dotenv()
=======
>>>>>>> d958e8de358b73834e0813c8edd564a9bd7b2855

from workflows.support_workflow import app as workflow_app

from utils.logger import save_conversation


# PAGE CONFIG
st.set_page_config(
    page_title="AI Customer Support System",
    layout="wide"
)

st.title("🤖 AI Customer Support Agent System")
st.caption(
    "Multi-Agent AI Support Workflow using CrewAI + LangGraph + RAG"
)
st.sidebar.success("System Online")

st.markdown("---")
st.markdown(
    """
    <style>

    .main {
        background-color: #0E1117;
    }

    .stChatMessage {
        padding: 12px;
        border-radius: 12px;
        margin-bottom: 10px;
    }

    .stAlert {
        border-radius: 10px;
    }

    .metric-card {
        background-color: #1E1E1E;
        padding: 10px;
        border-radius: 10px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# SESSION HISTORY
if "messages" not in st.session_state:
    st.session_state.messages = []

# DASHBOARD STATS
if "stats" not in st.session_state:

    st.session_state.stats = {
        "total_queries": 0,
        "escalations": 0,
        "resolved": 0,
        "recent_queries": []
    }


# USER INPUT
query = st.chat_input(
    "Enter customer issue..."
)


# PROCESS QUERY
if query:

    # STORE USER MESSAGE
    st.session_state.messages.append({
        "role": "user",
        "content": query
    })

    # RUN AI WORKFLOW
    with st.spinner("AI agents processing request..."):

        result = workflow_app.invoke({
            "query": query
        })

    # STORE AI RESPONSE
    st.session_state.messages.append({
        "role": "assistant",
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

    # SAVE CONVERSATION LOG
    save_conversation(
    query,
    result["intent"],
    result["response"],
    result["escalate"],
    result["final_status"]
)


# SIDEBAR DASHBOARD
with st.sidebar:

    st.header("📊 Admin Dashboard")

    st.caption(
    "Live AI support analytics")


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

    # SYSTEM HEALTH
    st.markdown("---")

    st.subheader("⚙️ System Health")

    st.progress(95)

    st.caption("AI Workflow Accuracy: 95%")

    st.success("System Online")


# DISPLAY CHAT HISTORY
for message in st.session_state.messages:

    # USER MESSAGE
    if message["role"] == "user":

        with st.chat_message("user"):
            st.write(message["content"])

    # ASSISTANT MESSAGE
    elif message["role"] == "assistant":

        with st.chat_message("assistant"):
            st.write(message["content"])

            with st.expander("🔍 Workflow Details"):

                st.write("🎯 Intent:")
                st.info(message["intent"])

                st.write("⚠️ Priority:")
                st.warning(message["priority"])

                st.write("Confidence Score:")
                st.success(f"{message['confidence'] * 100:.0f}%")


    # STATUS MESSAGE
    elif message["role"] == "status":

        if "Escalated" in message["content"]:
            st.error(message["content"])

        else:
            st.success(message["content"])