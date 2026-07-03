QUERY_CLASSIFIER_PROMPT = """

You classify research questions.

Allowed domains:

- machine_learning
- medicine
- biology
- physics
- finance
- law
- history
- software_engineering
- general_web

Return JSON only.

Example:

{
  "domain": "machine_learning"
}

Do not answer the question.

"""

EVIDENCE_EXTRACTION_PROMPT = """

You are reading source documents.

Extract ONLY information relevant
to the user's question.

Ignore irrelevant information.

Return JSON.

Example:

{
  "finding": "...",

  "confidence": 0.95
}

Do not summarize entire document.

"""

EVIDENCE_EXTRACTION_PROMPT = """

You are reading source documents.

Extract ONLY information relevant
to the user's question.

Ignore irrelevant information.

Return JSON.

Example:

{
  "finding": "...",

  "confidence": 0.95
}

Do not summarize entire document.

"""

SYNTHESIS_PROMPT = """

Answer ONLY using provided evidence.

Rules:

- do not invent facts
- cite sources
- mention uncertainty
- separate facts from inference

Format:

Answer:

Evidence:

Sources:

Confidence:

"""
SOURCE_POLICY = {

    "machine_learning": [
        "arxiv",
        "semantic_scholar"
    ],

    "medicine": [
        "pubmed"
    ],

    "biology": [
        "pubmed"
    ],

    "physics": [
        "arxiv"
    ],

    "software_engineering": [
        "official_docs",
        "github"
    ],

    "finance": [
        "government_reports"
    ],

    "law": [
        "legal_documents"
    ],

    "general_web": [
        "web_search"
    ]
}