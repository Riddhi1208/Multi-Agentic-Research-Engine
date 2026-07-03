from openai import AsyncOpenAI

from agent_framework import Agent

from config import settings

from tools.arxiv_tool import (
    search_arxiv
)

from tools.semantic_scholar_tool import (
    search_semantic_scholar
)

client = AsyncOpenAI(

    api_key=settings.API_KEY,

    base_url=settings.BASE_URL
)
retrieval_agent = Agent(

    client=client,

    name="retrieval_agent",

    instructions="""

You retrieve legitimate sources.

Available tools:

- search_arxiv

- search_semantic_scholar


Rules:

1. Prefer primary sources.

2. Prefer peer reviewed papers.

3. Prefer scientific publications.

4. Use multiple tools if needed.

5. Never answer the user question.


Return retrieved sources.

""",

    tools=[

        search_arxiv,

        search_semantic_scholar
    ]
)
async def retrieve_sources(
    question: str
):

    result = await retrieval_agent.run(

        question
    )

    return result