import discord

from discord.ext import commands
from discord import app_commands

from crafty import Server

class ConfigurationCommands(commands.cog):
    """
    Configuration related commands for the bot
    """
    def __init__(self, bot):
        self.bot = bot
        self.config_store = bot.config_store
        self.server = Server(bot.settings)

    @app_commands.command(name="configure", description="Configures the bot")
    async def configure(self, interaction: discord.Interaction):
        print("Configure")


class ServerCommands(commands.Cog):
    """
    Cog that stores all the server related commands
    """
    def __init__(self, bot):
        self.bot = bot
        self.server = Server(bot.settings)


    @app_commands.command(name="start", description="Starts the server")
    async def start_server(self, interaction: discord.Interaction):

        self.server.start_server()

        await interaction.response.send_message("Server started!", ephemeral=True)

    @app_commands.command(name="stop", description="Stops the server")
    async def stop_server(self, interaction: discord.Interaction):

        self.server.stop_server()

        await interaction.response.send_message("Server stopped!", ephemeral=True)