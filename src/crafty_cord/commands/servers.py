from discord import app_commands
from discord.ext import commands

class ServerCommands(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

async def setup(bot: commands.Bot) -> None:
    """
    Setup function to add the ServerCommands cog to the bot.
    """
    await bot.add_cog(ServerCommands(bot))