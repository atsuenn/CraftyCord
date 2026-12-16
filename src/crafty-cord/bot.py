import discord

from discord.ext import commands
from config import Settings

from commands import ConfigurationCommands
from commands import ServerCommands
from storage import ConfigStore

class Client(commands.Bot):
    def __init__(self, settings: Settings, commandPrefix: str):
        self.settings = settings
        self.config_store = ConfigStore()
        self.config_store.load_config()

        super().__init__(command_prefix=commandPrefix, intents=settings.bot_intents)

    @commands.Cog.listener()
    async def on_ready(self):
        print("------")
        print(f"Logged in as {self.user} (ID: {self.user.id})")
        print("------")

    
    async def setup_hook(self):
        await self.add_cog(ConfigurationCommands(self))
        await self.add_cog(ServerCommands(self))

        test_server = discord.Object(id=1441473308355723377)
        self.tree.clear_commands(guild=test_server)

        synced = await self.tree.sync()
        print(f"Synced {len(synced)} command(s)")