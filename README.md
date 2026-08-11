# Cost Optimizer Agent

An AI-powered cloud cost optimization system built using **FastAPI**, **LangGraph**, **Machine Learning**, and **MongoDB**.

This project analyzes cloud resource utilization, predicts optimization opportunities, estimates cost savings, and provides intelligent recommendations using a hybrid ML + LLM architecture.

---

# Features

- FastAPI REST API
- LangGraph Agent Workflow
- Machine Learning Recommendation Engine
- Feature Engineering Pipeline
- Synthetic Dataset Generator
- Cost Anomaly Detection
- Knowledge Manager Integration (Mock)
- Infrastructure Monitoring Integration (Mock)
- MongoDB Recommendation Storage
- Azure OpenAI Fallback (Upcoming)

---

# Architecture

Billing Data
        │
Infrastructure Metrics
        │
Knowledge Context
        │
        ▼
Feature Engineering
        │
        ▼
ML Prediction
        │
        ▼
Recommendation Service
        │
        ▼
LangGraph Workflow
        │
        ▼
FastAPI
        │
        ▼
MongoDB

---

# Tech Stack

- Python
- FastAPI
- LangGraph
- LangChain
- Scikit-Learn
- Pandas
- Pydantic
- MongoDB
- Joblib

---

# Folder Structure

cost_optimizer/
    api/
    clients/
    core/
    db/
    graph/
    ml/
    models/
    services/
tests/
requirements.txt

---

# Running

Create virtual environment

python -m venv .venv

Activate

Windows

.venv\Scripts\activate

Install dependencies

pip install -r requirements.txt

Run

python main.py

---

# Current Progress

Completed:

- Configuration
- Resource Loader
- Feature Engineering
- ML Training
- Recommendation Engine
- LangGraph Workflow
- FastAPI Backend
- MongoDB Integration

Pending:

- Azure OpenAI Integration
- React Dashboard

---

Author

Ritwik Bhandari