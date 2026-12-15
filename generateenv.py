from pathlib import Path

env_path = Path(".env")

if env_path.exists():
    raise SystemExit(".env already exists; leaving it unchanged.")

env_path.write_text(
    "\n".join(
        [
            "DISCORD_TOKEN=",
            "CRAFTY_BASE_URL=",
            "CRAFTY_API_KEY=",
            "SERVER_ID=",
        ]
    ),
    encoding="utf-8",
)

print("Created .env. Fill in its values, and do not commit it to Git.")
