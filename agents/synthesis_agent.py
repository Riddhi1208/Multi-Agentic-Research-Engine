from openai import AsyncOpenAI

from agent_framework import Agent

from config import settings

from prompts.prompts import (
    SYNTHESIS_PROMPT
)
client = AsyncOpenAI(

    api_key=settings.API_KEY,

    base_url=settings.BASE_URL
)
synthesis_agent = Agent(

    client=client,

    name="synthesis_agent",

    instructions=
    SYNTHESIS_PROMPT
)
async def synthesize_answer(

    question: str,

    evidence: str
):

    prompt = f"""

Question:

{question}


Evidence:

{evidence}

"""

    response = await synthesis_agent.run(

        prompt
    )

    return response