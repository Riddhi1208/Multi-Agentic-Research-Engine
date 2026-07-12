# Multi-Agentic-Research-Engine
# Research Engine

A multi-agent research assistant built using the Microsoft Agent Framework and Azure AI Foundry model endpoints.

The system answers user questions by retrieving information from trusted sources, extracting relevant evidence, and generating grounded, well-structured responses.

---

# Features

* Multi-agent architecture using Microsoft Agent Framework (MAF)
* Azure AI Foundry/OpenAI-compatible model endpoint
* Workflow orchestration using MAF Workflows
* Domain-aware query understanding
* Retrieval from authoritative sources
* Evidence extraction before synthesis
* Structured final answers with citations

---

# Architecture

```
                   User Question
                         │
                         ▼
               Query Classifier Agent
                         │
                         ▼
                 Retrieval Agent(s)
                         │
                         ▼
              Evidence Extraction Agent
                         │
                         ▼
                Response Synthesis Agent
                         │
                         ▼
                  Final Research Report
```

Each stage is implemented as an independent MAF agent responsible for a single task.

---

# Project Structure

```
research_engine/

│
├── agents/
│   ├── client.py
│   ├── query_classifier.py
│   ├── retrieval_agent.py
│   ├── evidence_extractor.py
│   ├── synthesis_agent.py
│
├── workflow/
│   └── research_workflow.py
│
├── tools/
│
├── prompts/
│
├── models/
│   └── state.py
│
├── config.py
├── main.py
├── requirements.txt
└── README.md
```

---

# Workflow

1. User submits a research question.
2. Query Classifier identifies the research domain.
3. Retrieval Agent gathers relevant documents from trusted sources.
4. Evidence Extraction Agent identifies useful facts and findings.
5. Synthesis Agent produces a grounded response with references.

---

# Technology Stack

* Python 3.11+
* Microsoft Agent Framework
* Azure AI Foundry
* OpenAI Python SDK
* AsyncIO
* Pydantic

---

# Installation

Create a virtual environment.

```bash
python3 -m venv .venv
```

Activate it.

macOS/Linux

```bash
source .venv/bin/activate
```

Windows

```powershell
.venv\Scripts\activate
```

Upgrade pip.

```bash
pip install --upgrade pip
```

Install dependencies.

```bash
pip install -r requirements.txt
```

---

# Configuration

Create a `.env` file.

```
AZURE_OPENAI_ENDPOINT=<your_foundry_endpoint>

AZURE_OPENAI_API_KEY=<your_api_key>

AZURE_OPENAI_MODEL=<deployment_name>
```

Example endpoint:

```
https://<resource>.services.ai.azure.com/openai/v1/
```

The model name should match the deployment name created in Azure AI Foundry.

---

# Running

Start the application.

```bash
python main.py
```

Example:

```
Question:

What are transformer architectures?
```

The workflow executes:

```
Classifier

↓

Retriever

↓

Evidence Extraction

↓

Synthesis
```

and returns a research report.

---

# Agents

## Query Classifier

Responsibilities

* Understand user intent
* Identify research domain
* Route downstream processing

---

## Retrieval Agent

Responsibilities

* Search trusted sources
* Retrieve documents
* Return metadata

Example sources

* arXiv
* Semantic Scholar
* PubMed
* Crossref

---

## Evidence Extraction Agent

Responsibilities

* Read retrieved documents
* Extract relevant findings
* Remove irrelevant information

---

## Synthesis Agent

Responsibilities

* Combine evidence
* Resolve conflicting findings
* Produce a coherent answer
* Include references

---


# License

MIT License.
