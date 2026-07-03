from dataclasses import dataclass, field
from typing import List, Dict, Any


@dataclass
class ResearchState:

    # original user question
    question: str

    # domain classification
    domain: str = ""

    # allowed source providers
    selected_sources: List[str] = field(
        default_factory=list
    )

    # retrieved raw docs
    retrieved_documents: List[
        Dict[str, Any]
    ] = field(
        default_factory=list
    )

    # extracted evidence chunks
    extracted_evidence: List[
        Dict[str, Any]
    ] = field(
        default_factory=list
    )

    # ranked evidence
    ranked_evidence: List[
        Dict[str, Any]
    ] = field(
        default_factory=list
    )

    # final answer
    final_answer: str = ""

    # final citations
    citations: List[str] = field(
        default_factory=list
    )

    # confidence score
    confidence: float = 0.0