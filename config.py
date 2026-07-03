import os
from dotenv import load_dotenv

load_dotenv()


class Settings:

    API_KEY = os.getenv(
        "AZURE_OPENAI_API_KEY"
    )

    BASE_URL = os.getenv(
        "AZURE_OPENAI_ENDPOINT"
    )

    MODEL_NAME = os.getenv(
        "AZURE_OPENAI_DEPLOYMENT"
    )

    MAX_TOKENS = 4000

    TEMPERATURE = 0.1


settings = Settings()