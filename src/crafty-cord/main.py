import discord

from bot import Client

def main():
    print("Intializing Crafty Cord...")

    i = discord.Intents.default()
    i.message_content = True

    bot = Client(i=i, commandPrefix="!")
    bot.run('')

if __name__ == "__main__":
    main()