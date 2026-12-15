from crafty_cord.bot import create_bot
from crafty_cord.config import Settings


def main() -> None:
    settings = Settings()
    bot = create_bot(settings)
    bot.run(settings.discord_token)


if __name__ == "__main__":
    main()