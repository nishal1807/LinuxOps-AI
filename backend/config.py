import os


class Settings:
    app_name = "Linux Operations Assistant"
    command_timeout = int(os.getenv("COMMAND_TIMEOUT", "15"))
    ai_provider = os.getenv("AI_PROVIDER", "local")
    openai_api_key = os.getenv("OPENAI_API_KEY", "")


settings = Settings()