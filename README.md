# 📧 AI Email Agent — Gmail Automation with RAG & Groq

An end-to-end **AI-powered email automation system** that reads incoming emails, understands user queries, retrieves relevant airline policy information using **RAG (Retrieval-Augmented Generation)**, and sends accurate, professional replies automatically.

This project demonstrates **real-world backend engineering + LLM integration**, combining Gmail APIs, LangChain, LangGraph, and Groq LLM into a production-style pipeline.

---

## 🚀 Features

* 📥 **Automated Email Ingestion**

  * Fetches emails from Gmail using custom label (`agent_inbox`)
* 🧠 **Context-Aware Responses (RAG)**

  * Retrieves relevant airline policies from a vector database
* 🤖 **LLM-Powered Reply Generation**

  * Uses Groq LLM via LangChain for fast, high-quality responses
* 🛡️ **Response Validation & Rewrite Loop**

  * Ensures responses are accurate, safe, and policy-grounded
* 📤 **Automated Reply System**

  * Sends replies via Gmail API in the same email thread
* 🏷️ **Email State Management**

  * Moves processed emails to `processed_agent_inbox`
  * Prevents duplicate processing
* 📊 **Structured Logging**

  * Tracks flow: retrieval → validation → rewrite → send

---

## 🏗️ Architecture Overview

```
Incoming Email (Gmail)
        ↓
Label: agent_inbox
        ↓
Gmail Client (Fetch Emails)
        ↓
LangGraph Agent Flow
   ├── Retrieve Policy (RAG)
   ├── Generate Draft (Groq LLM)
   ├── Validate Response
   └── Rewrite (if needed)
        ↓
Send Reply (Gmail API)
        ↓
Move to processed_agent_inbox
```

---


## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/nimishgarg24/EMAIL-AUTOMATION-USING-LANGGRAPH.git
cd email-agent-project
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Configure Environment Variables

Create a `.env` file in the root directory:

```
GROQ_API_KEY=your_groq_api_key
```

---

### 5️⃣ Setup Gmail API

1. Go to Google Cloud Console
2. Create a project
3. Enable **Gmail API**
4. Configure OAuth consent screen
5. Download `credentials.json`
6. Place it in the project root

Run once to generate `token.json`:

```bash
python main.py
```

Login with your **bot Gmail account**

---

### 6️⃣ Create Gmail Labels (IMPORTANT)

In your bot Gmail account, create:

```
agent_inbox
processed_agent_inbox
```

---

### 7️⃣ Setup Email Filter (Recommended)

Automatically label incoming emails:

* Go to Gmail → Filters
* Create filter:

  * To: your bot email
* Apply label: `agent_inbox`

---

### 8️⃣ Ingest Policy Document (RAG Setup)

```bash
python -m scripts.ingest_policy
```

This creates the vector database from your airline policy file.

---

## ▶️ Running the Project

```bash
python main.py
```

---

## 🧪 Testing the System

1. Send an email to the bot:

**Subject:** Refund Query
**Body:**

```
I cancelled my flight yesterday. Am I eligible for a refund?
```

2. Run the agent:

```bash
python main.py
```

3. Verify:

* ✅ Reply sent
* ✅ Email moved to `processed_agent_inbox`
* ✅ No duplicate replies on re-run

---

## 🧠 Key Concepts Demonstrated

* Retrieval-Augmented Generation (RAG)
* Agent-based workflow using LangGraph
* Gmail API integration with OAuth
* State management & idempotency
* LLM validation and correction loops

---

## ⚠️ Important Notes

* Do NOT commit:

  * `.env`
  * `token.json`
  * `credentials.json`
  * `venv/`

* Gmail API uses **label IDs internally**, not label names

---

## 🔮 Future Improvements

* ⏱️ Scheduler / always-on agent
* 🌐 FastAPI deployment
* 🐳 Dockerization
* 📊 Monitoring & metrics
* 🧠 Multi-agent orchestration

---

## 👨‍💻 Author

**Nimish Garg**

---

## ⭐ If you found this useful

Give it a star on GitHub ⭐
