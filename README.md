# AutoStream – Social-to-Lead Agentic Workflow

## Overview
This project implements a conversational AI agent for AutoStream, a fictional SaaS product that provides automated video editing tools for content creators. The agent is designed to convert user conversations into qualified leads by answering product questions, identifying high-intent users, and triggering backend actions.

---

## How to Run the Project Locally

### Prerequisites
- Python 3.10 or 3.11
- pip

### Steps
```bash
git clone link
cd autostream-social-to-lead-agent

python -m venv venv
venv\Scripts\activate   # Windows

pip install -r requirements.txt
python app.py
The agent will start in the terminal and accept user input.

Architecture Explanation

This project uses LangGraph to build a stateful, agentic conversational workflow rather than a simple chatbot. LangGraph was chosen because it allows explicit control over conversation flow, intent-based routing, and safe tool execution, which are essential for real-world social-to-lead automation systems.

The agent maintains a shared state object across multiple conversation turns. This state stores the conversation history, detected intent, and lead-related information such as name, email, and creator platform. Once a high-intent signal is detected, the agent locks into a lead-capture mode and sequentially collects the required details without re-running intent classification.

Retrieval-Augmented Generation (RAG) is implemented using a local Markdown knowledge base containing product pricing, features, and company policies. The content is embedded using a local sentence-transformer model and indexed with FAISS for semantic retrieval. This ensures that all responses are grounded in verified information and prevents hallucination.

Tool execution is gated by state checks to ensure that the mock lead capture function is triggered only after all required user details are collected. This architecture closely mirrors production-grade agent workflows used for automated lead generation.

WhatsApp Integration Using Webhooks

This agent can be integrated with WhatsApp using the WhatsApp Cloud API or Twilio WhatsApp Webhooks. Incoming WhatsApp messages would be received via a webhook endpoint hosted on a backend server (for example, using FastAPI or Flask).

Each incoming message would be mapped to a unique user identifier such as the phone number. The agent’s conversation state would be stored in a database or Redis keyed by that identifier. The message would then be passed to the agent, and the agent’s response would be sent back to the user using the WhatsApp send message API.

This webhook-based architecture enables the agent to handle multiple concurrent conversations while maintaining per-user state, making it suitable for real-world social-to-lead automation scenarios.