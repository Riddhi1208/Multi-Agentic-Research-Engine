import aiohttp
import feedparser

from agent_framework import tool


@tool
async def search_arxiv(
    query: str
) -> list:
    """
    Search arxiv papers
    """

    url = (
        "http://export.arxiv.org/api/query"
        f"?search_query=all:{query}"
        "&max_results=5"
    )

    async with aiohttp.ClientSession() as session:

        async with session.get(url) as response:

            xml = await response.text()

    feed = feedparser.parse(xml)

    papers = []

    for entry in feed.entries:

        papers.append(
            {
                "title": entry.title,

                "summary": entry.summary,

                "url": entry.link,

                "source": "arxiv"
            }
        )

    return papers