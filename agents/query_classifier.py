from openai import AsyncOpenAI

from agent_framework import Agent

from config import settings

from prompts.prompts import (
    QUERY_CLASSIFIER_PROMPT
)

client = AsyncOpenAI(

    api_key=settings.API_KEY,

    base_url=settings.BASE_URL
)

query_classifier_agent = Agent(

    client=client,

    name="query_classifier",

    instructions=
    QUERY_CLASSIFIER_PROMPT
)
async def classify_query(
    question: str
):

    response = await query_classifier_agent.run(

        question
    )

    return response