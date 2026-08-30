# SITOps AI

> **Agentic RAG-Powered IT Operations Copilot**

SITOps AI is an enterprise-style **Generative AI operations assistant** designed to help IT/operations teams investigate incidents, retrieve approved operational policies, look up infrastructure assets, and generate structured incident-response plans.

The system combines **LLM reasoning, Agentic RAG, LangGraph, FAISS, FastAPI, SQLite audit logging, response validation, and a Streamlit interface** into a single practical AI operations workflow.

---

## 🎯 Problem Statement

IT operations teams often need to search across incident records, infrastructure inventory, and operational policies while responding to production issues.

Traditional workflows can require engineers to:

- Search incident/ticket systems manually
- Look up infrastructure assets separately
- Find the correct operational policy
- Determine the appropriate response based on incident severity
- Document investigation and response activity
- Maintain an auditable record of AI-assisted decisions

SITOps AI provides a unified conversational interface that can **retrieve enterprise knowledge, select operational tools, combine their results, and produce a grounded response**.

---

## 💡 What Does SITOps AI Solve?

For example, an engineer can ask:

> **"Check incident INC-1001 and tell me what response is required according to company policy."**

Instead of manually checking multiple systems, SITOps AI can:

1. Identify the incident.
2. Retrieve the incident details.
3. Determine its severity and current status.
4. Search the relevant operational policy.
5. Generate a structured response plan.
6. Validate the generated response.
7. Record the interaction, tools used, and sources in the audit database.

This demonstrates how an enterprise AI assistant can connect **LLM reasoning with deterministic operational systems and approved knowledge sources**.

---

## 🏗️ Architecture

```text
                         ┌──────────────────────┐
                         │   Streamlit UI       │
                         │  Conversational App  │
                         └──────────┬───────────┘
                                    │
                                    ▼
                         ┌──────────────────────┐
                         │     FastAPI API      │
                         │    /api/chat         │
                         └──────────┬───────────┘
                                    │
                                    ▼
                     ┌─────────────────────────────┐
                     │   LangGraph ReAct Agent     │
                     │                             │
                     │ Gemini + System Prompt      │
                     │ Dynamic Tool Selection      │
                     └──────────────┬──────────────┘
                                    │
             ┌──────────────────────┼──────────────────────┐
             │                      │                      │
             ▼                      ▼                      ▼
     ┌───────────────┐      ┌───────────────┐      ┌─────────────────┐
     │ Incident Tool │      │ Inventory Tool│      │ Policy / RAG    │
     │               │      │               │      │ Tool            │
     │ incidents.json│      │ inventory.json│      │ FAISS + Docs    │
     └───────────────┘      └───────────────┘      └─────────────────┘
             │                      │                      │
             └──────────────────────┼──────────────────────┘
                                    │
                                    ▼
                         ┌──────────────────────┐
                         │ Response Validation  │
                         │ Grounding / Safety   │
                         └──────────┬───────────┘
                                    │
                                    ▼
                         ┌──────────────────────┐
                         │   SQLite Database    │
                         │     Audit Logs       │
                         └──────────────────────┘
```

---

## 🔄 End-to-End Workflow

```text
User Question
      │
      ▼
Streamlit Frontend
      │
      ▼
FastAPI /api/chat
      │
      ▼
LangGraph ReAct Agent
      │
      ├──► incident_lookup
      │
      ├──► inventory_lookup
      │
      ├──► policy_search ──► FAISS Retriever
      │                           │
      │                           ▼
      │                    Enterprise Documents
      │
      └──► incident_response_workflow
                    │
                    ▼
             Structured Response
                    │
                    ▼
             Response Validator
                    │
             ┌──────┴──────┐
             ▼             ▼
          Valid          Invalid
             │             │
             ▼             ▼
        Audit Log       Error Response
             │
             ▼
        API Response
             │
             ▼
       Streamlit UI
```

---

## ✨ Key Features

### 1. Agentic AI

Uses a **LangGraph ReAct agent** powered by Gemini to determine which operational tools are required for a user's question.

The agent has access to:

- `incident_lookup`
- `inventory_lookup`
- `policy_search`
- `incident_response_workflow`

---

### 2. Retrieval-Augmented Generation

The RAG pipeline allows the system to answer enterprise-policy questions using approved internal documentation instead of relying solely on the LLM's pretrained knowledge.

Pipeline:

```text
Enterprise Documents
        │
        ▼
Document Ingestion
        │
        ▼
Chunking
        │
        ▼
Embeddings
        │
        ▼
FAISS Vector Store
        │
        ▼
Similarity Retrieval
        │
        ▼
Relevant Context
        │
        ▼
Gemini
        │
        ▼
Grounded Answer
```

Enterprise documents currently include:

- `ai_governance.md`
- `incident_management.md`
- `inventory_policy.md`
- `procurement_policy.md`
- `supplier_policy.md`

---

### 3. Incident Lookup

Retrieves operational incident information from structured incident data.

Example:

```text
INC-1001
Production API unavailable
Severity: Critical
Status: Open
Service: Production API
Owner: Infrastructure Team
```

---

### 4. Infrastructure Inventory Lookup

Allows the agent to retrieve infrastructure asset information such as:

- Asset ID
- Asset type
- Status
- Location
- Owner
- Criticality

Example:

```text
SRV-204
Production Server
Status: Down
Location: Data Center 1
Criticality: Critical
```

---

### 5. Incident Response Workflow

The `incident_response_workflow` tool combines:

- Incident information
- Incident severity
- Incident status
- Affected service
- Operational policy

It produces a structured response plan including priority and recommended actions.

For a critical incident, the workflow can include actions such as:

- Acknowledge the incident
- Identify affected service and scope
- Assign an incident owner
- Document investigation findings
- Escalate appropriately
- Assess business continuity impact
- Begin mitigation
- Maintain an incident timeline
- Verify service recovery before closure

---

### 6. Response Validation

Generated responses pass through a validation layer before being returned.

The validator helps check that the response:

- Contains an answer
- Uses expected operational information
- Preserves source information
- Reports validation errors/warnings
- Prevents invalid agent responses from silently reaching the user

---

### 7. Audit Logging

Every `/api/chat` interaction can be recorded in SQLite.

Stored information includes:

- Timestamp
- User question
- Generated answer
- Tools used
- Sources used

This provides an audit trail for AI-assisted operational interactions.

---

### 8. REST API

FastAPI exposes endpoints for:

- Health checking
- Incident lookup
- Asset lookup
- Policy search
- Conversational agent interaction
- Audit-log retrieval

Interactive API documentation is automatically available through FastAPI's Swagger UI.

---

## 🧰 Tech Stack

| Category | Technology |
|---|---|
| Language | Python |
| LLM | Google Gemini |
| Agent Framework | LangGraph |
| LLM Framework | LangChain |
| RAG | LangChain + FAISS |
| Embeddings | Google Generative AI Embeddings |
| Backend | FastAPI |
| Validation | Pydantic + Custom Response Validator |
| Database | SQLite |
| ORM | SQLAlchemy |
| Frontend | Streamlit |
| Vector Database | FAISS |
| Testing | Python Test Modules |
| Configuration | Environment Variables |
| Version Control | Git + GitHub |

---

## 📁 Project Structure

```text
SITOps-AI/
│
├── app/
│   ├── agent/
│   │   ├── agent.py
│   │   ├── graph.py
│   │   ├── nodes.py
│   │   ├── state.py
│   │   └── tools.py
│   │
│   ├── api/
│   │   ├── main.py
│   │   ├── routes/
│   │   │   ├── assets.py
│   │   │   ├── audit.py
│   │   │   ├── chat.py
│   │   │   ├── incidents.py
│   │   │   └── policies.py
│   │   │
│   │   └── schemas/
│   │       ├── asset.py
│   │       ├── chat.py
│   │       └── incident.py
│   │
│   ├── database/
│   │   ├── db.py
│   │   ├── init_db.py
│   │   └── models.py
│   │
│   ├── llm/
│   │   └── model.py
│   │
│   ├── rag/
│   │   ├── chunking.py
│   │   ├── embeddings.py
│   │   ├── ingestion.py
│   │   ├── qa.py
│   │   ├── retriever.py
│   │   └── vector_store.py
│   │
│   ├── tools/
│   │   ├── calculator_tool.py
│   │   ├── incident_tool.py
│   │   ├── inventory_tool.py
│   │   ├── policy_tool.py
│   │   ├── rag_tool.py
│   │   └── workflow_tool.py
│   │
│   └── validation/
│       └── validator.py
│
├── data/
│   ├── documents/
│   ├── incidents.json
│   ├── inventory.json
│   └── vector_store/
│
├── frontend/
│   └── streamlit_app.py
│
├── tests/
│   ├── test_agent.py
│   ├── test_agent_tools.py
│   ├── test_audit_api.py
│   ├── test_database.py
│   ├── test_ingestion.py
│   ├── test_llm.py
│   ├── test_observability.py
│   ├── test_qa.py
│   ├── test_rag_tool.py
│   ├── test_retriever.py
│   ├── test_tools.py
│   ├── test_validator.py
│   ├── test_vector_store.py
│   └── test_workflow.py
│
├── .env.example
├── .gitignore
├── Dockerfile
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- Google Gemini API key
- Git

### 1. Clone the repository

```bash
git clone https://github.com/Krishna-Vadher1416/SITOps-AI.git
cd SITOps-AI
```

### 2. Create a virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file from `.env.example`.

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

**Never commit the real API key to GitHub.**

### 5. Initialize the database

```bash
python -m app.database.init_db
```

### 6. Start the FastAPI backend

Use the project's application entry point with Uvicorn:

```bash
uvicorn app.api.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

### 7. Start the Streamlit frontend

In a second terminal:

```bash
streamlit run frontend/streamlit_app.py
```

---

## 🔌 API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API status |
| GET | `/health` | Health check |
| POST | `/api/chat` | Ask the AI operations assistant |
| GET | `/api/audit` | Retrieve audit logs |
| Incident routes | `/api/incidents/...` | Incident operations |
| Asset routes | `/api/assets/...` | Inventory operations |
| Policy routes | `/api/policies/...` | Policy retrieval |

For the exact request/response schemas and available routes, use the generated Swagger documentation at `/docs`.

---

## 💬 Example Queries

### Incident investigation

```text
Check incident INC-1001.
```

### Incident + policy reasoning

```text
Check incident INC-1001 and tell me what response is required according to company policy.
```

### Asset lookup

```text
What is the status of asset SRV-204?
```

### Policy question

```text
What information should an incident owner document for a critical incident?
```

### Combined operational reasoning

```text
INC-1001 is affecting the Production API. What should the operations team do immediately?
```

---

## 🧪 Testing

The project contains separate tests for the major components.

Examples:

```bash
python -m tests.test_agent_tools
python -m tests.test_workflow
python -m tests.test_database
python -m tests.test_audit_api
python -m tests.test_rag_tool
python -m tests.test_validator
```

The implemented components were tested independently, including:

- Agent tools
- Incident lookup
- Inventory lookup
- Policy retrieval
- RAG retrieval
- Incident response workflow
- Database audit logging
- Audit API
- Response validation
- Agent observability

The final application flow was also verified with the Gemini-powered agent and API.

---

## 🔐 Security Considerations

The project follows several basic security practices:

- Gemini API credentials are loaded from environment variables.
- `.env` is excluded from Git.
- `.env.example` contains only a placeholder.
- Company-specific information is intended to come from approved tools/knowledge sources.
- The agent is instructed not to invent enterprise-specific information.
- Responses are validated before being returned.
- AI-assisted operational interactions are recorded through audit logging.

> **Important:** This is an educational/portfolio implementation and should undergo additional security, authentication, authorization, privacy, monitoring, and compliance hardening before production deployment.

---

## 🧠 Design Decisions

### Why RAG?

Enterprise operational information changes frequently and should not be expected to exist in an LLM's pretrained knowledge.

RAG allows the assistant to retrieve relevant approved documentation at query time.

### Why an Agent?

Different questions require different sources.

For example:

```text
"Status of INC-1001?"
        ↓
incident_lookup

"What does the policy say?"
        ↓
policy_search

"Status of SRV-204?"
        ↓
inventory_lookup

"What should we do about INC-1001?"
        ↓
incident_response_workflow
```

The agent provides a flexible decision layer over these tools.

### Why LangGraph?

LangGraph provides an explicit framework for building tool-using agent workflows and managing the interaction between the model and tools.

### Why FAISS?

FAISS provides efficient local vector similarity search and is suitable for a lightweight portfolio/enterprise-prototype RAG system without requiring a separately hosted vector database.

### Why FastAPI?

FastAPI provides a clean Python backend with typed request/response schemas and automatically generated API documentation.

### Why SQLite?

SQLite keeps the audit layer lightweight and self-contained while still providing persistent relational storage through SQLAlchemy.

---

## 🛡️ Grounding & Reliability Strategy

SITOps AI is designed around the principle:

> **The LLM should reason over enterprise information rather than invent enterprise information.**

The system therefore uses several layers:

```text
Approved Data
     +
Retrieved Knowledge
     +
Operational Tools
     ↓
Gemini Agent
     ↓
Response Validation
     ↓
Auditable Response
```

The system also explicitly instructs the agent to state when required information cannot be verified.

---

## 📊 Example Incident Workflow

For a critical open incident such as `INC-1001`:

```text
Incident:
Production API unavailable

Severity:
Critical

Status:
Open

Priority:
Immediate
```

The workflow can produce actions such as:

```text
1. Acknowledge the incident
2. Identify the affected service and scope
3. Assign an incident owner
4. Document investigation findings
5. Escalate to the appropriate operations leadership
6. Assess business continuity impact
7. Begin immediate mitigation
8. Maintain an incident timeline
9. Verify service recovery before closing the incident
```

The corresponding incident-management policy is retrieved from the enterprise knowledge base and included as supporting context.

---

## 🔭 Future Improvements

Potential production-oriented extensions include:

- Authentication and role-based access control
- PostgreSQL instead of SQLite
- Hosted vector database
- Streaming responses
- Conversation/session memory
- Human-in-the-loop approval for high-risk actions
- Real incident-management system integrations
- Real-time monitoring integrations
- Alerting integrations
- Evaluation datasets and automated RAG evaluation
- LLM observability dashboards
- Rate limiting
- Structured logging and metrics
- Dockerized deployment
- CI/CD pipeline
- Cloud deployment
- More sophisticated retrieval and reranking

---

## ⚠️ Limitations

This project is a **portfolio/engineering prototype**, not a production incident-management replacement.

Current limitations include:

- Sample enterprise data is locally stored.
- Operational actions are represented as recommendations rather than real infrastructure changes.
- Authentication/authorization is not implemented.
- The local FAISS index is used for retrieval.
- Gemini API availability and quota depend on the configured Google AI account.
- Production deployment would require additional security and reliability controls.

---

## 👨‍💻 Author

**Krishna Vadher**

BE Information & Communication Technology  
Government Engineering College, Bhavnagar

Interested in:

- Generative AI
- AI Agents
- Retrieval-Augmented Generation
- LLM Applications
- AI Backend Engineering
- Python Backend Development

---

## ⭐ Project Highlights

**SITOps AI demonstrates practical implementation of:**

`Generative AI` · `Agentic AI` · `RAG` · `LLM Tool Calling` · `LangGraph` · `Gemini` · `FAISS` · `FastAPI` · `Streamlit` · `SQLAlchemy` · `SQLite` · `Response Validation` · `Audit Logging`

