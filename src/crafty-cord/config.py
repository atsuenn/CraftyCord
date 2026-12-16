import os

import discord

from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent / "data" / ".env"
load_dotenv(env_path)

class Settings():
    def __init__(self):
        self.discord_token = os.getenv("DISCORD_TOKEN")
        self.bot_intents = discord.Intents.default()
        self.bot_intents.message_content = True