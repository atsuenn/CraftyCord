import discord

from bot import Client
from config import Settings

def main():
    print("Intializing Crafty Cord...")

    settings = Settings()

    bot = Client(settings=settings, commandPrefix="!")
    bot.run(settings.discord_token)

if __name__ == "__main__":
    main()