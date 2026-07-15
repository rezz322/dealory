from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    bot_token: str = "YOUR_BOT_TOKEN_HERE"
    backend_api_url: str = "http://backend:3000"
    news_channel: str = "@Dealory_News"
    community_chat: str = "@Dealory_RUS"
    updates_channel: str = "@Dealory_Updates"

    class Config:
        env_file = ".env"

config = Settings()
