# AI Customer Support Agent System

A multi-agent AI customer support system built using CrewAI, LangGraph, RAG, and Streamlit.

---

## Features

- Multi-agent workflow
- Triage Agent
- Resolution Agent
- Escalation Agent
- RAG-powered document retrieval
- Human escalation routing
- Streamlit dashboard UI
- Conversation logging
- LangGraph workflow orchestration

---

## Tech Stack

- Python
- CrewAI
- LangGraph
- LangChain
- FAISS
- HuggingFace Embeddings
- NVIDIA LLM API
- Streamlit

---

## Architecture Diagram

<<<<<<< HEAD
![Architecture Diagram](assets/architecture.png)
=======
![Architecture Diagram](architecture.png)
>>>>>>> d958e8de358b73834e0813c8edd564a9bd7b2855

---

## Workflow

1. Customer submits query
2. Triage agent classifies issue
3. RAG retrieves relevant company policies
4. Resolution agent drafts response
5. Escalation agent determines if human review is needed
6. Conversation stored in logs

---

## Streamlit Dashboard

### Running Application Screenshot

<<<<<<< HEAD
![Dashboard Screenshot](assets/dashboard.png)
=======
![Dashboard Screenshot](dashboard.png)
>>>>>>> d958e8de358b73834e0813c8edd564a9bd7b2855

---

## Public Demo Link

Live Demo: https://badge-exact-reflector.ngrok-free.dev

---

## Installation

Clone the repository:

```bash
git clone https://github.com/NivethaRenganayagi/ai-customer-system-support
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

## Run Project

Run Streamlit app:

```bash
streamlit run app.py
```

---

## Project Structure

```text
agents/
rag/
workflows/
logs/
assets/
app.py
main.py
requirements.txt
README.md
```

---

## Example Queries

- "I need refund for duplicate payment"
- "My payment failed but money was deducted"
- "I want to cancel my subscription"
- "I did not receive password reset email"

---

## Future Improvements

- Add authentication
- Add real database integration
- Add analytics dashboard
- Add voice support
- Deploy permanently to cloud

---

## Author

Nivetha Renganayagi
<<<<<<< HEAD



=======
>>>>>>> d958e8de358b73834e0813c8edd564a9bd7b2855
