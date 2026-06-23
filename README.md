
# 🚀 Business Process Automation Agent


An AI-powered Business Process Automation platform that converts plain-English workflow descriptions into executable DAG-based automation pipelines.

## ✨ Features

- 🤖 LangChain-powered AI Workflow Agent
- 🧠 Intelligent trigger + action + condition extraction
- 🔄 DAG workflow generation
- 📊 Mermaid.js live flowchart rendering
- 💬 Conversational workflow refinement chat
- ⚡ FastAPI backend
- 🎨 React frontend
- 🔌 Prebuilt automation actions
- 📦 Production-ready project structure

---
## 🛠 Tech Stack

### Backend
- Python
- FastAPI
- LangChain
- OpenAI / Claude support
- Pydantic

### Frontend
- React
- Vite
- Mermaid.js
- Axios

---

## 📂 Project Structure

```bash
business-process-automation-agent/
├── backend/
├── frontend/
├── docs/
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone Repository

```bash
git clone <your-repo-url>
cd business-process-automation-agent
```

---

### 2. Backend Setup

```bash
cd backend
pip install -r requirements.txt
```

Create `.env`

```env
OPENAI_API_KEY=your_key_here
```

Run server:

```bash
uvicorn main:app --reload
```

Backend runs on:

```bash
http://localhost:8000
```

---

### 3. Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend runs on:

```bash
http://localhost:5173
```

---

## 🧠 Example Prompt

```text
When an invoice arrives over email, extract vendor name,
amount and due date. Check duplicates. If amount is over
₹50,000 get manager approval, then log into accounting system.
```

---

## 📈 Output Formats

- DAG JSON Schema
- Mermaid Flowchart
- Plain-English Summary

---

## 🔥 Future Improvements

- Real workflow execution engine
- Zapier/N8N integrations
- OAuth integrations
- PostgreSQL persistence
- Human-in-the-loop review dashboard
- Multi-agent orchestration

---

## 👩‍💻 Built For

AI Automation Engineering • LangChain • Agentic AI • Workflow Automation • SaaS MVPs

---

