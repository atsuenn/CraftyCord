import os

import discord

from dotenv import load_dotenv

load_dotenv()

class Settings():
    def __init__(self):
        self.discord_token = os.getenv("DISCORD_TOKEN")
        self.crafty_base_url = os.getenv("CRAFTY_BASE_URL")
        self.crafty_api_key = os.getenv("CRAFTY_API_KEY")
        self.server_id = os.getenv("SERVER_ID")
        self.bot_intents = discord.Intents.default()
        self.bot_intents.message_content = True