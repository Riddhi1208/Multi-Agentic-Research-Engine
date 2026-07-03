import aiohttp

from agent_framework import tool


API = (
    "https://api.semanticscholar.org/"
    "graph/v1/paper/search"
)


@tool
async def search_semantic_scholar(
    query: str
) -> list:
    """
    Search semantic scholar
    """

    params = {

        "query": query,

        "limit": 5,

        "fields":
        "title,abstract,url"
    }

    async with aiohttp.ClientSession() as session:

        async with session.get(
            API,
            params=params
        ) as response:

            data = await response.json()

    papers = []

    for paper in data.get("data", []):

        papers.append(
            {
                "title":
                paper.get("title"),

                "summary":
                paper.get("abstract"),

                "url":
                paper.get("url"),

                "source":
                "semantic_scholar"
            }
        )

    return papers