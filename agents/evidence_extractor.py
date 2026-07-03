from openai import AsyncOpenAI

from agent_framework import Agent

from config import settings

from prompts.prompts import (
    EVIDENCE_EXTRACTION_PROMPT
)

client = AsyncOpenAI(

    api_key=settings.API_KEY,

    base_url=settings.BASE_URL
)

evidence_extractor_agent = Agent(

    client=client,

    name="evidence_extractor",

    instructions=
    EVIDENCE_EXTRACTION_PROMPT
)
async def extract_evidence(

    question: str,

    retrieved_documents: str
):

    prompt = f"""

Question:

{question}


Retrieved documents:

{retrieved_documents}

"""

    response = await evidence_extractor_agent.run(

        prompt
    )

    return response