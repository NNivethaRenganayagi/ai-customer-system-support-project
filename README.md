# AI Customer Support Agent System

A multi-agent AI customer support system built using CrewAI, LangGraph, RAG, and Streamlit.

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

## Tech Stack

- Python
- CrewAI
- LangGraph
- LangChain
- ChromaDB
- HuggingFace Embeddings
- NVIDIA LLM API
- Streamlit

## Architecture Diagram

![Architecture Diagram](assets/architecture.png)

## Workflow

1. Customer submits query
2. Triage agent classifies issue
3. RAG retrieves relevant company policies
4. Resolution agent drafts response
5. Escalation agent determines if human review is needed
6. Conversation stored in logs

## Run Project

Install dependencies:

```bash
pip install -r requirements.txt