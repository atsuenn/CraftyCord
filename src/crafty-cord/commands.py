import discord

from discord.ext import commands
from discord import app_commands

from crafty import Server

def with_server_id_autocomplete(command):
    async def autocomplete(interaction: discord.Interaction, current: str) -> list[app_commands.Choice[str]]:
        bot = interaction.client
        server_ids = bot.config_store.server_ids

        matches = [
            server_id
            for server_id in server_ids
            if current.casefold() in server_id.casefold()
        ]

        return [
            app_commands.Choice(name=server_id, value=server_id)
            for server_id in matches[:25]
        ]

    command.autocomplete("server_id")(autocomplete)
    return command


class ConfigureModal(discord.ui.Modal):
    def __init__(self,
                config_store,
                setting: str,
                action: str | None,
                ):
        super().__init__(title=f"Configure {setting.replace('_', ' ')}")
        self.config_store = config_store
        self.setting = setting
        self.action = action

        field_details = {
    "base_url": ("Crafty base URL", "https://ip:port - DO NOT include /api/v2/"),
    "api_key": ("Crafty API key", "Paste your API key"),
    "server_ids": ("Server ID", "Enter the server ID to add or remove"),
}
        label, placeholder = field_details[setting]

        self.value_input = discord.ui.TextInput(
            label=label,
            placeholder=placeholder,
            required=True,
        )
        self.add_item(self.value_input)
    
    async def on_submit(self, interaction: discord.Interaction):
        value = self.value_input.value.strip()

        if self.setting == "base_url":
            self.config_store.base_url = value + "/api/v2/"
            self.config_store.save_config()
            message = "Crafty base URL saved."

        elif self.setting == "api_key":
            self.config_store.api_key = value
            self.config_store.headers = {"Authorization": f"Bearer {self.config_store.api_key}"}
            self.config_store.save_config()
            message = "Crafty API key saved."

        else:
            server_ids = self.config_store.server_ids

            if self.action == "add":
                if value in server_ids:
                    message = "That server ID is already configured."
                else:
                    server_ids.append(value)
                    self.config_store.save_config()
                    message = "Server ID added."

            elif self.action == "remove":
                if value not in server_ids:
                    message = "That server ID is not configured."
                else:
                    server_ids.remove(value)
                    self.config_store.save_config()
                    message = "Server ID removed."

            else:
                message = "Choose whether to add or remove a server ID."

        await interaction.response.send_message(message, ephemeral=True)


class ConfigurationCommands(commands.GroupCog, group_name="configure", group_description="Configure bot"):
    def __init__(self, bot):
        self.config_store = bot.config_store
    @app_commands.command(name="base-url", description="Set the Crafty base URL")
    async def base_url(self, interaction):
        await interaction.response.send_modal(
            ConfigureModal(self.config_store, "base_url", None)
        )

    @app_commands.command(name="api-key", description="Set the Crafty API key")
    async def api_key(self, interaction):
        await interaction.response.send_modal(
            ConfigureModal(self.config_store, "api_key", None)
        )

    @app_commands.command(name="server-id", description="Add or remove a server ID")
    @app_commands.choices(
        action=[
            app_commands.Choice(name="Add", value="add"),
            app_commands.Choice(name="Remove", value="remove"),
        ]
    )
    async def server_id(self, interaction, action: str):
        await interaction.response.send_modal(
            ConfigureModal(self.config_store, "server_ids", action)
        )


class ServerCommands(commands.Cog):
    """
    Cog that stores all the server related commands
    """
    def __init__(self, bot):
        self.bot = bot
        self.server = Server(bot.config_store)

    @with_server_id_autocomplete
    @app_commands.command(name="start", description="Starts the server")
    async def start_server(self, interaction: discord.Interaction, server_id: str):
        server_ids = self.bot.config_store.server_ids
        if server_id not in server_ids:
            await interaction.response.send_message("That server ID is not configured.", ephemeral=True)
            return

        self.server.start_server(server_id)

        await interaction.response.send_message("Server started!", ephemeral=True)

    @with_server_id_autocomplete
    @app_commands.command(name="stop", description="Stops the server")
    async def stop_server(self, interaction: discord.Interaction, server_id: str):

        self.server.stop_server(server_id)

        await interaction.response.send_message("Server stopped!", ephemeral=True)