# Parking RAG Chatbot with LangGraph Orchestration

## Project Overview

The Parking RAG Chatbot is an intelligent reservation management system built using LangChain, LangGraph, FastAPI, and FAISS. The project demonstrates complete orchestration of multiple AI and backend components in a unified workflow pipeline.

The system supports:

- RAG-based chatbot interaction
- Reservation request handling
- Human-in-the-loop administrator approval
- MCP-based storage processing
- LangGraph workflow orchestration
- API integration
- Automated testing
- Load testing using Locust

This project was developed as part of the Stage 4 orchestration task.

---

# Objectives

The main objectives of this project are:

- Implement orchestration using LangGraph
- Integrate all system components into one pipeline
- Process reservation requests through approval workflow
- Store approved reservations
- Perform testing and load evaluation
- Provide production-style project structure and documentation

---

# Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend API framework |
| LangChain | RAG implementation |
| LangGraph | Workflow orchestration |
| FAISS | Vector database |
| Streamlit | Frontend UI |
| Pytest | Automated testing |
| Locust | Load testing |
| Uvicorn | ASGI server |
| dotenv | Environment variable management |

---

# System Architecture

## Workflow Architecture

```text
                 ┌──────────────────┐
                 │ User Query       │
                 └────────┬─────────┘
                          │
                          ▼
                ┌──────────────────┐
                │ Chatbot Node     │
                │ (RAG Agent)      │
                └────────┬─────────┘
                         │
          Reservation Request Detected
                         │
                         ▼
               ┌───────────────────┐
               │ Admin Approval    │
               │ Human-in-the-loop │
               └────────┬──────────┘
                        │
                Approved/Rejected
                        │
                        ▼
               ┌───────────────────┐
               │ MCP Storage Node  │
               │ Data Processing   │
               └────────┬──────────┘
                        │
                        ▼
               ┌───────────────────┐
               │ Reservation Saved │
               └───────────────────┘
```

---

# Project Structure

```text
parking-rag-chatbot/
│
├── app/
│   ├── api/
│   │   └── routes.py
│   │
│   ├── chatbot/
│   │   └── chatbot.py
│   │
│   ├── database/
│   │
│   ├── evaluation/
│   │   └── metrics.py
│   │
│   ├── guardrails/
│   │   └── validation.py
│   │
│   ├── langgraph/
│   │   ├── workflow.py
│   │   └── state.py
│   │
│   ├── mcp/
│   │   ├── file_writer.py
│   │   └── notification.py
│   │
│   ├── rag/
│   │   ├── rag_pipeline.py
│   │   └── embeddings.py
│   │
│   ├── reservation/
│   │   ├── reservation_handler.py
│   │   └── admin_agent.py
│   │
│   └── storage/
│       └── approved_reservations.txt
│
├── tests/
│   ├── test_chatbot.py
│   ├── test_langgraph.py
│   ├── test_admin_agent.py
│   ├── test_file_writer.py
│   ├── test_guardrails.py
│   ├── test_metrics.py
│   └── test_reservation.py
│
├── data/
├── faiss_index/
├── ScreenShot/
│
├── locustfile.py
├── create_index.py
├── frontend.py
├── main.py
├── pytest.ini
├── requirements.txt
├── Dockerfile
├── README.md
└── .env
```

---

# Workflow Logic

## 1. Chatbot Node

The chatbot node performs:
- User interaction
- Question answering using RAG
- Reservation intent detection

Example:
```text
User: "What are parking charges?"
→ RAG response generated

User: "I want to reserve parking"
→ Reservation workflow triggered
```

---

## 2. Administrator Approval Node

The admin node simulates a human-in-the-loop approval system.

Responsibilities:
- Receive reservation request
- Approve or reject reservation
- Return decision to workflow

Example:
```text
Admin Decision: APPROVED
```

---

## 3. MCP Storage Node

The MCP node:
- Processes approved reservations
- Stores records into storage file
- Maintains reservation history

Stored format:
```text
Name | Vehicle | Date | Time | Timestamp
```

---

# LangGraph Orchestration

The entire pipeline is orchestrated using LangGraph.

## Graph Flow

```python
START
  ↓
Chatbot Node
  ↓
Admin Node
  ↓
Storage Node
  ↓
END
```

## Benefits of LangGraph
- Stateful workflow execution
- Multi-agent coordination
- Easy node integration
- Modular architecture
- Scalable orchestration

---

# RAG Implementation

The chatbot uses Retrieval-Augmented Generation.

## Components
- Document Loader
- Text Splitter
- Embedding Model
- FAISS Vector Store
- Retriever
- QA Chain

## Knowledge Base
Parking-related information stored in:
```text
/data
```

## FAISS Index
Generated using:
```bash
python create_index.py
```

---

# FastAPI APIs

## Swagger UI

Open:
```text
http://127.0.0.1:8000/docs
```

---

# API Endpoints

## Chat Endpoint

### POST `/chat`

Example Request:
```json
{
  "message": "What are parking charges?"
}
```

Example Response:
```json
{
  "response": "Parking charges are Rs.50/hour."
}
```

---

## Reservation Request

Example:
```json
{
  "message": "I want to reserve parking"
}
```

Workflow Response:
```json
{
  "response": "Reservation workflow completed successfully",
  "workflow_result": {
    "admin_decision": "APPROVED",
    "file_status": "STORED"
  }
}
```

---

## Admin Pending Reservations

### GET `/admin/pending`

Returns all pending reservations.

---

## Approve Reservation

### POST `/admin/approve/{reservation_id}`

Approves reservation request.

---

## Reject Reservation

### POST `/admin/reject/{reservation_id}`

Rejects reservation request.

---

# Installation Guide

## Step 1: Clone Repository

```bash
git clone <your_repository_link>
```

---

## Step 2: Navigate to Project

```bash
cd parking-rag-chatbot
```

---

## Step 3: Create Virtual Environment

### Windows
```bash
python -m venv venv
```

Activate:
```bash
venv\Scripts\activate
```

### Linux/Mac
```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Step 5: Configure Environment Variables

Create `.env`

Example:
```env
OPENAI_API_KEY=your_api_key
```

---

## Step 6: Create FAISS Index

```bash
python create_index.py
```

---

## Step 7: Run FastAPI Server

```bash
uvicorn main:app --reload
```

---

## Step 8: Open Swagger UI

```text
http://127.0.0.1:8000/docs
```

---

# Frontend Execution

Run Streamlit frontend:

```bash
streamlit run frontend.py
```

---

# Running Automated Tests

Run all tests:

```bash
pytest
```

Example Output:
```text
14 passed in 0.36s
```

---

# Test Coverage

The project contains:
- Unit tests
- Integration tests
- Workflow tests

## Modules Tested

| Module | Tests |
|---|---|
| Chatbot | Yes |
| LangGraph Workflow | Yes |
| Admin Agent | Yes |
| MCP Storage | Yes |
| Reservation Logic | Yes |
| Guardrails | Yes |
| Evaluation Metrics | Yes |

Each module contains at least 2 test cases.

---

# Load Testing

Load testing was conducted using Locust.

## Start Load Test

```bash
locust -f locustfile.py
```

Open:
```text
http://localhost:8089
```

---

# Load Test Configuration

| Parameter | Value |
|---|---|
| Users | 10 |
| Spawn Rate | 2 |
| Endpoint | `/chat` |

---

# Load Test Results

| Metric | Result |
|---|---|
| Total Requests | 72,437 |
| Failures | 0 |
| Average Response Time | 33 ms |
| Max Response Time | 364 ms |
| Requests Per Second | 274+ |

Result:
- Stable performance
- Zero failures
- Successful orchestration under load

---

# Sample Reservation Workflow

## User Query
```text
I want to reserve parking
```

## Chatbot Node
```text
Reservation request detected
```

## Admin Node
```text
APPROVED
```

## Storage Node
```text
Reservation stored successfully
```

---

# Storage Output Example

File:
```text
app/storage/approved_reservations.txt
```

Stored Record:
```text
Md Wasim Akhtar | JH 10 GN 2573 | 18th May 2026 9:00 AM
```

---

# Screenshots Included

The project includes screenshots for:

- Swagger UI
- Chat API Execution
- Reservation Workflow
- LangGraph Execution Logs
- MCP Storage File
- Load Testing Results
- Pytest Results
- Project Structure


---

# Future Improvements

Possible enhancements:
- Real database integration
- Real administrator dashboard
- Authentication system
- Kubernetes deployment
- Terraform Infrastructure as Code
- CI/CD using GitHub Actions
- Cloud deployment

---

# Conclusion

This project successfully implements:
- LangGraph orchestration
- RAG chatbot integration
- Human-in-the-loop reservation approval
- MCP data processing
- Automated testing
- Load testing
- Complete workflow execution

The system demonstrates stable operation and seamless integration between all components.

---

# Author

## Md Wasim Akhtar

Parking RAG Chatbot with LangGraph Orchestration Project

