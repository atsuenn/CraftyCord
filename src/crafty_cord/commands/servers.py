import discord
from discord import app_commands
from discord.ext import commands

class ServerCommands(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="status", description="Show thestatus of the server.")
    async def status(self, interaction: discord.Interaction):
        """
        Command to show the status of the server.
        """
        # Placeholder for actual server status logic
        await interaction.response.send_message("Server is running smoothly!", ephemeral=True)

async def setup(bot: commands.Bot) -> None:
    """
    Setup function to add the ServerCommands cog to the bot.
    """
    await bot.add_cog(ServerCommands(bot))