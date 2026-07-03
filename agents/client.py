from openai import AsyncOpenAI

from config import settings


client = AsyncOpenAI(

    api_key=settings.API_KEY,

    base_url=settings.BASE_URL
)