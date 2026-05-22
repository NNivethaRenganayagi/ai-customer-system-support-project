# AI Customer Support Agent System

An AI-powered multi-agent customer support platform built using LangGraph, LangChain, RAG, NVIDIA LLM API, and Streamlit.

The system automates customer query handling, ticket escalation, sentiment analysis, knowledge retrieval, and admin-side support management through an intelligent workflow pipeline.

---

## Features

### Customer Features

* AI-powered customer support chatbot
* Voice input support
* Smart ticket generation
* Conversation memory
* Sentiment analysis
* Automated issue classification
* Human escalation support
* Ticket status tracking
* AI-generated conversation summaries

### Admin Features

* Admin dashboard
* Escalation queue management
* Human agent response system
* Ticket status updates
* Conversation history viewer
* Searchable conversation logs
* Knowledge base upload
* Analytics dashboard

### AI System Features

* Multi-agent workflow orchestration
* Triage Agent
* Resolution Agent
* Escalation Agent
* Retrieval-Augmented Generation (RAG)
* FAISS vector search
* HuggingFace embeddings
* LangGraph workflow pipeline

---

## Tech Stack

* Python
* Streamlit
* LangGraph
* LangChain
* FAISS
* HuggingFace Embeddings
* NVIDIA LLM API
* SpeechRecognition
* SQLite
* Pandas

---

## Architecture Diagram

![Architecture Diagram](assets/architecture.png)

---

## Workflow

1. Customer submits a query
2. Triage agent classifies issue type
3. Sentiment analysis detects customer tone
4. RAG retrieves relevant company knowledge
5. Resolution agent generates AI response
6. Escalation agent decides if human support is required
7. Ticket gets routed to admin dashboard if escalated
8. Conversation gets stored in logs and memory

---

## Dashboard Screenshots

### Customer Chatbot
![Customer Dashboard](assets/dashboard1.png)

### Workflow details

![Workflow details](assets/dashboard2.png)

### Admin Analytics and Knowledge base dashboard

![Admin Analytics and Knowledge Base Upload](assets/dashboard3.png)

### Escalation Queue

![Escalation Queue](assets/dashboard4.png)

### Human agent response and Conversation History

![Human Agent Response and Conversation History](assets/dashboard5.png)

---

## Public Demo Link

Live Demo: https://badge-exact-reflector.ngrok-free.dev

---

## Installation

Clone the repository:

```bash
git clone https://github.com/NivethaRenganayagi/ai-customer-support-system
cd ai-customer-support-system
```

Create virtual environment:

```bash
python -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file:

```env
NVIDIA_API_KEY=your_nvidia_api_key
```

---

## Run Project

Run Streamlit application:

```bash
streamlit run app.py
```

---

## Project Structure

```text
agents/
rag/
utils/
workflows/
knowledge_base/
logs/
assets/
app.py
auth.py
requirements.txt
README.md
```

---

## Example Queries

* "I need refund for duplicate payment"
* "My payment failed but money was deducted"
* "I want to cancel my subscription"
* "I did not receive password reset email"
* "My order has not been delivered"
* "I am unable to login to my account"

---

## Analytics Dashboard

The admin dashboard provides:

* Total query tracking
* Escalation statistics
* Resolution tracking
* Ticket management
* Conversation history monitoring

---

## Future Improvements

* Permanent cloud deployment
* Real database integration
* Multi-language support
* Email notifications
* WhatsApp integration
* Advanced analytics visualization
* Live agent chat integration
* Role-based authentication system

---

## Author

Nivetha Renganayagi

