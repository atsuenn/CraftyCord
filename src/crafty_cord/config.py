import os

from dotenv import load_dotenv

from dataclasses import dataclass

load_dotenv()

def required_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value

@dataclass(frozen=True)
class Settings:
    discord_token: str = required_env("DISCORD_TOKEN")
    crafty_base_url: str = required_env("CRAFTY_BASE_URL")
    crafty_api_key: str = required_env("CRAFTY_API_KEY")