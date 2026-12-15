import discord

from discord.ext import commands
from discord import app_commands

class ServerCommands(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="hello", description="Says hello to the user")
    async def hello(self, interaction: discord.Interaction):
        await interaction.response.send_message("Hello World!")