# Healthcare RAG System

A production-oriented Retrieval-Augmented Generation (RAG) system designed for medical question answering using a trusted medical knowledge base, semantic retrieval, session-aware conversational memory, and Gemini-powered response generation.

---

## Overview

Healthcare information systems face a critical challenge: large language models can generate convincing but incorrect medical information. In medical applications, hallucinations can have serious consequences.

This project addresses that problem by combining:

* A curated medical encyclopedia knowledge base
* Semantic retrieval using vector search
* Entity-aware medical routing
* Session-based conversational memory
* Safety guardrails for sensitive medical queries
* Source-grounded answer generation

Instead of relying solely on an LLM's internal knowledge, responses are generated using relevant information retrieved from a medical reference database, improving factual grounding and transparency.

---

## Key Features

### Medical Question Answering

Supports disease-specific questions such as:

* What is diabetes?
* What causes hypertension?
* How is asthma diagnosed?
* What are the symptoms of epilepsy?

---

### Symptom-Based Disease Discovery

Supports symptom-driven queries:

* I have fever and cough
* Persistent headache and dizziness
* Fatigue with weight loss

The system retrieves diseases associated with the provided symptoms and generates evidence-backed responses.

---

### Disease Comparison

Compare two medical conditions:

* Compare diabetes and hypertension
* Difference between asthma and COPD

The system retrieves information for both conditions and generates structured comparisons.

---

### Disease Overview Generation

Generate comprehensive disease summaries:

* Give me a complete overview of diabetes
* Overview of Alzheimer's disease

The system combines multiple medical sections including:

* Definition
* Causes
* Symptoms
* Diagnosis
* Treatment
* Prevention
* Prognosis

---

### Patient-Friendly Explanations

Supports simplified medical explanations:

* Explain diabetes in simple words
* Explain hypertension like I'm a patient

Medical terminology is translated into more understandable language while remaining grounded in retrieved medical content.

---

### Session-Based Conversational Memory

Supports multi-turn interactions:

Example:

User:

> What is diabetes?

User:

> What are its symptoms?

User:

> How is it treated?

The system remembers the previously discussed medical condition and resolves follow-up questions using session memory.

---

### Pronoun Resolution

Supports contextual references:

* What are its symptoms?
* How is it diagnosed?
* What causes it?

The query is automatically rewritten using the current session context before retrieval.

---

### Medical Safety Layer

Includes safeguards for high-risk medical topics.

Special handling exists for:

* Emergency symptoms
* Self-harm related queries
* Pregnancy-related questions
* Infant health questions
* Medication safety questions

The goal is to avoid unsafe or misleading responses.

---

### Source Attribution

Every response includes supporting sources:

* Medical entry name
* Section used
* Page range
* Retrieval similarity score

This improves transparency and trustworthiness.

---

# System Architecture

```text
User Query
     │
     ▼
Session Memory
     │
     ▼
Query Rewriter
     │
     ▼
Query Classifier
     │
     ▼
Safety Layer
     │
     ▼
Entity Extraction
     │
     ▼
Vector Retrieval
     │
     ▼
Context Builder
     │
     ▼
Gemini LLM
     │
     ▼
Grounded Medical Response
```

---

# Retrieval Pipeline

## Knowledge Base Construction

Source:

* The Gale Encyclopedia of Medicine (3rd Edition)

Pipeline:

```text
PDF
 │
 ▼
TOC Extraction
 │
 ▼
Medical Entries
 │
 ▼
Section Segmentation
 │
 ▼
Chunk Generation
 │
 ▼
Embedding Generation
 │
 ▼
ChromaDB Vector Store
```

---

## Retrieval Workflow

```text
Question
 │
 ▼
Entity Detection
 │
 ▼
Section Detection
 │
 ▼
Embedding Search
 │
 ▼
Top-k Medical Chunks
 │
 ▼
Context Assembly
 │
 ▼
Gemini Generation
```

---

# Project Structure

```text
backend/
│
├── app/
│   ├── api/
│   ├── rag/
│   ├── ingestion/
│   ├── vectorstore/
│   ├── evaluation/
│   └── utils/
│
├── tests/
│   └── evaluation/
│
├── chroma_db/
│
├── docs/
│
└── main.py
```

---

# Core Components

## Query Classifier

Classifies incoming requests into:

* Disease Query
* Symptom Query
* Comparison Query
* Overview Query
* Explanation Query
* Emergency Query

---

## Entity Extractor

Detects medical entities from user questions using:

* Exact matching
* Alias mapping
* Fuzzy matching (RapidFuzz)

Examples:

* diabetes → Diabetes mellitus
* COPD → Chronic obstructive pulmonary disease
* heart attack → Myocardial infarction

---

## Query Router

Detects the intended medical section:

* Definition
* Causes
* Symptoms
* Diagnosis
* Treatment
* Prevention
* Prognosis

---

## Session Memory

Stores conversation context:

```python
{
    "last_entity": "Diabetes mellitus",
    "history": [
        "What is diabetes?",
        "What are its symptoms?"
    ]
}
```

This enables multi-turn medical conversations.

---

## Vector Store

Uses ChromaDB to store:

* Medical chunks
* Metadata
* Embeddings

Supports semantic similarity search with filtering by:

* Disease
* Medical section

---

# Evaluation

The system includes dedicated evaluation utilities for measuring retrieval quality.

## Entity Evaluation

Measures:

* Entity extraction accuracy
* Alias resolution performance
* Medical terminology normalization

Current benchmark:

* Entity Accuracy: 100%

---

## Retrieval Evaluation

Measures:

* Correct document retrieval
* Section relevance
* Source quality

Evaluated across:

* Definitions
* Symptoms
* Diagnosis
* Treatment
* Causes

---

# Technology Stack

### Backend

* Python
* FastAPI
* Pydantic

### Retrieval

* ChromaDB
* Sentence Transformers

### LLM

* Google Gemini 2.5 Flash

### NLP

* RapidFuzz
* Regex-based Routing

### Evaluation

* Custom Evaluation Framework

---

# Installation

## Clone Repository

```bash
git clone https://github.com/shashankraj0410/healthcare-rag-system.git

cd healthcare-rag-system
```

## Create Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Configure Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

# Run the Application

```bash
uvicorn app.main:app --reload
```

API Documentation:

```text
http://localhost:8000/docs
```

---

# Example Request

```json
{
  "session_id": "chat_1",
  "question": "What is diabetes?"
}
```

---

# Example Follow-Up

```json
{
  "session_id": "chat_1",
  "question": "What are its symptoms?"
}
```

The system automatically resolves the reference to:

```text
What are symptoms of Diabetes mellitus?
```

before retrieval.

---

# Current Capabilities

* Medical RAG
* Symptom Search
* Disease Comparison
* Disease Overview
* Patient-Friendly Explanation
* Session Memory
* Pronoun Resolution
* Safety Guardrails
* Source Attribution
* Evaluation Framework

---

# Future Roadmap

* Frontend Chat Interface
* Conversation Management UI
* Advanced Multi-Turn Reasoning
* Hybrid Retrieval (BM25 + Vector Search)
* RAGAS Evaluation
* LangSmith Observability
* Redis-Based Memory Layer
* User Authentication
* Medical Knowledge Base Expansion

---

# Author

**Shashank Raj**

GitHub:
https://github.com/shashankraj0410

Project:
https://github.com/shashankraj0410/healthcare-rag-system
