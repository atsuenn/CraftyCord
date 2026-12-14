import discord
from discord.ext import commands

from crafty_cord.config import Settings

class CraftyCord(commands.Bot):
    """
    Bot class for Crafty Cord, extending discord.py's commands.Bot
    """
    def __init__(self, settings: Settings):

        intents = discord.Intents.default()
        intents.message_content = True  # Enable message content intent if needed
        intents.messages = True  # Enable messages intent if needed

        super().__init__(command_prefix="!", intents=intents)

        self.settings = settings

    async def setup_hook(self) -> None:
        """
        Loads commands into the bot. This method is called after the bot is initialized but before it connects to Discord.
        """

        await self.load_extension("crafty_cord.commands.servers")

        await self.tree.sync()

def create_bot(settings: Settings) -> CraftyCord:
    """
    Factory function to create a CraftyCord bot instance.
    """
    return CraftyCord(settings)