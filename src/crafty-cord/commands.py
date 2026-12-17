import discord
import logging
import asyncio
import math

from discord.ext import commands
from discord import app_commands

from crafty import Server

def with_server_id_autocomplete(command):
    async def autocomplete(interaction: discord.Interaction, current: str) -> list[app_commands.Choice[str]]:
        bot = interaction.client
        server_ids = bot.config_store.server_ids

        matches = [
            server for server in server_ids
            if current.casefold() in server["name"].casefold()
            or current.casefold() in server["id"].casefold()
        ]

        return [
            app_commands.Choice(
            name=f"{server['name']} ({server['id']})"[:100],
            value=server["id"],
            )
            for server in matches[:25]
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
        self.server = Server(config_store)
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
        await interaction.response.defer(ephemeral=True)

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
                if any(server["id"] == value for server in server_ids):
                    message = "That server ID is already configured."
                else:
                    try:
                        result = await asyncio.to_thread(
                            self.server.get_info, value,
                        )
                    except Exception:
                        logging.exception("Failed to get server info from Crafty")
                        await interaction.followup.send(
                            "Couldn't get info from CraftyContoller. Check bot logs.",
                            ephemeral=True
                        )
                        return

                    # result = await asyncio.to_thread(self.server.get_info(value))

                    server_name = result["data"]["server_id"]["server_name"]

                    if not server_name:
                        message = "Crafty didn't return a name for that server ID."
                    else:
                        server_ids.append({"id": value, "name": server_name})
                        self.config_store.server_ids = server_ids
                        self.config_store.save_config()
                        message = f"Added server **{server_name}**."

            elif self.action == "remove":
                server = next(
                    (server for server in server_ids if server["id" == value]),
                    None,
                )

                if server is None:
                    message = "That server ID is not configured."
                else:
                    server_ids.remove(server)
                    self.config_store.server_ids = server_ids
                    self.config_store.save_config()
                    message = f"Removed Server **{server['name']}**."
            else:
                message = "Choose whether to add or remove a server ID."

        await interaction.followup.send(message, ephemeral=True)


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
        server = next(
            (
                item for item in self.bot.config_store.server_ids
                if item["id"] == server_id
            ),
            None,
        )

        if server is None:
            await interaction.response.send_message(
                "That Server isn't configured.",
                ephemeral=True,
            )
            return

        self.server.start_server(server_id)

        await interaction.response.send_message(f"Starting **{server['name']}**", ephemeral=True)

    @with_server_id_autocomplete
    @app_commands.command(name="stop", description="Stops the server")
    async def stop_server(self, interaction: discord.Interaction, server_id: str):
        server = next(
                    (
                        item for item in self.bot.config_store.server_ids
                        if item["id"] == server_id
                    ),
                    None,
                )
        
        if server is None:
            await interaction.response.send_message(
                "That Server isn't configured.",
                ephemeral=True,
                )
            return


        self.server.stop_server(server_id)

        await interaction.response.send_message(f"Stopping **{server['name']}**", ephemeral=True)

    @with_server_id_autocomplete
    @app_commands.command(name="restart", description="Restarts the server")
    async def restart_server(self, interaction: discord.Interaction, server_id: str):
        server = next(
                    (
                        item for item in self.bot.config_store.server_ids
                        if item["id"] == server_id
                    ),
                    None,
                )
        
        if server is None:
            await interaction.response.send_message(
                "That Server isn't configured.",
                ephemeral=True,
                )
            return


        self.server.restart_server(server_id)

        await interaction.response.send_message(f"Restarting **{server['name']}**", ephemeral=True)

    @with_server_id_autocomplete
    @app_commands.command(name="kill", description="Kills the server's executable")
    async def kill_server(self, interaction: discord.Interaction, server_id: str):
        server = next(
                    (
                        item for item in self.bot.config_store.server_ids
                        if item["id"] == server_id
                    ),
                    None,
                )
        
        if server is None:
            await interaction.response.send_message(
                "That Server isn't configured.",
                ephemeral=True,
                )
            return


        self.server.kill_server(server_id)

        await interaction.response.send_message(f"Killing **{server['name']}'s** process", ephemeral=True)

    @with_server_id_autocomplete
    @app_commands.command(name="backup", description="Backups the server")
    async def backup_server(self, interaction: discord.Interaction, server_id: str):
        server = next(
                    (
                        item for item in self.bot.config_store.server_ids
                        if item["id"] == server_id
                    ),
                    None,
                )
        
        if server is None:
            await interaction.response.send_message(
                "That Server isn't configured.",
                ephemeral=True,
                )
            return


        self.server.backup_server(server_id)

        await interaction.response.send_message(f"Backingup **{server['name']}**", ephemeral=True)

    @with_server_id_autocomplete
    @app_commands.command(name="update", description="Updates the server's executable")
    async def update_executable(self, interaction: discord.Interaction, server_id: str):
        server = next(
                    (
                        item for item in self.bot.config_store.server_ids
                        if item["id"] == server_id
                    ),
                    None,
                )
        
        if server is None:
            await interaction.response.send_message(
                "That Server isn't configured.",
                ephemeral=True,
                )
            return


        self.server.update_executable(server_id)

        await interaction.response.send_message(f"Updating **{server['name']}'s** executable", ephemeral=True)

    @with_server_id_autocomplete
    @app_commands.command(name="status", description="Get the status of a server")
    async def server_status(self, interaction: discord.Interaction, server_id: str):
        server = next(
                            (
                                item for item in self.bot.config_store.server_ids
                                if item["id"] == server_id
                            ),
                            None,
                        )
                
        if server is None:
            await interaction.response.send_message(
                "That Server isn't configured.",
                ephemeral=True,
                )
            return

        status_data = self.server.get_info(server_id)

        server_name = status_data["data"]["server_id"]["server_name"]
        running = status_data["data"]["running"]
        cpu_usage = status_data["data"]["cpu"]
        memory_usage = math.floor((float(status_data["data"]["mem"]) / 1000000000) * 100) / 100
        world_name = status_data["data"]["world_name"]
        world_size = status_data["data"]["world_size"]
        people_online = status_data["data"]["online"]
        max_players = status_data["data"]["max"]
        version = status_data["data"]["version"]

        if running:
            color = discord.Color.green()
        else:
            color = discord.Color.red()

        description = f"**Server Name:** {server_name}\n**Server ID:** {server_id}\n\n**Online:** {running}\n**CPU Usage:** {cpu_usage}\n**RAM Usage:** {memory_usage}\n**World Name:** {world_name}\n**World Size:** {world_size}\n**Players:** {people_online}/{max_players}\n**Version:** {version}"

        embed = discord.Embed(
            title="Status", 
            description=description, 
            color=color
            )
        await interaction.response.send_message(embed=embed)