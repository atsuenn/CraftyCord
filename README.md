# CraftyCord

A self-hosted Python Discord bot for interacting with your [Crafty Controller](https://craftycontrol.com/) instance.

> **Status:** Early development. Features, configuration, and deployment details may change.

## Features

- Connects a Discord bot to a Crafty Controller instance.
- Designed to run as a self-hosted Docker container.
- Setup done in discord
- App Commands

## Requirements

- A Discord application and bot token
- A Crafty Controller instance and API key
- Docker and Docker Compose (for container deployment)

## Configuration

CraftyCord uses these environment variables for now:

| Variable | Description | Example |
|---|---|---|
| `DISCORD_TOKEN` | Token for your Discord bot | `DISCORD_TOKEN=YOUR_TOKEN_HERE` |

Keep your Discord token and Crafty API key secret. Don’t commit them to your repository or share them publicly.

The rest of the configuration is done via the /configure <action> commands

| Command | Description | Notes |
|---|---|---|
| `/configure base-url` | Used to add the URL of your crafty controller panel for it to interact with the api | Do not add /api/v2 to it, only the https:// with the ip and port. |
| `/configure api-key` | Used to add the CraftyController's API key, for the api requests | Do not share. |
| `configure server-id <add/remove>` | Used to add or remove Server IDs | do the /configure server-id, then choose add or remove (depending on your desired result) and then enter the server_id itself that you want to remove.

## Docker Compose

Download the [compose.yaml](./compose.yaml) file

OR

Create your own `compose.yaml` file and replace the image placeholder with the image name and tag you distribute:

```yaml
services:
  craftycord:
    container_name: CraftyCord
    image: ghcr.io/atsuenn/craftycord:latest
    environment:
      - DISCORD_TOKEN=YOUR_TOKEN_HERE
    restart: unless-stopped
    network_mode: bridge
```

# License

This project is using the GNU GPLv3 License, for more info please go to [LICENSE](LICENSE)
