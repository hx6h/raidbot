# RaidBOT - spoiledromance

> ⚠️ **Disclaimer**: This project is for **educational and demonstration purposes only**. Using it to disrupt Discord servers may violate **Discord Terms of Service** and local laws. The author assumes **no responsibility** for misuse.

A modular Discord bot written in Python using `discord.py`. It uses a **bot token** (not a user/self token) and loads commands dynamically as cogs from `funcs/`.

## Key Points

- Uses a **Discord Bot Token** (OAuth2 bot application)
- **Prefix**: `,` (e.g. `,ban`)
- Modular cog-based architecture
- You don't need the permissions — the bot does

## Setup

Requires **Python 3.14+** and [`uv`](https://docs.astral.sh/uv/).

1. **Clone the repo and enter the folder**

```bash
git clone <repo-url>
cd raidbot
```

2. **Create the bot and get its token**
   - Go to the [Discord Developer Portal](https://discord.com/developers/applications/)
   - Create an application → **Bot**
   - Copy the **Bot Token**
   - Under **Privileged Gateway Intents**, enable **Server Members Intent** and **Message Content Intent**
   - Invite the bot to your server with the permissions it needs

3. **Create `token.json`** in the project root:

```json
{"TOKEN": "YOUR_BOT_TOKEN"}
```

Replace `YOUR_BOT_TOKEN` with your actual token. Keep `token.json` private and out of version control.

4. **Run the bot**

```bash
uv sync
uv run python main.py
```

## Commands

All commands use the `,` prefix. Most command output goes to the terminal running the bot.

| Command | Description |
| --- | --- |
| `,ban` | Bans every member except the author. Requires **Ban Members** |
| `,ch` | Deletes channels and creates 200 text channels |
| `,ci` | Changes the server name and sets the icon from `assets/pfp.jpg` |
| `,i` | Prints server info (name, members, channels, roles) to the console |
| `,p` | Purges all messages in every text channel |
| `,r [new_name]` | Renames all members (default: `we all love spoiledromance`) |
| `,role` | Deletes all roles and creates 100 new roles |
| `,spam` | Loops webhook messages in every text channel every second |
| `,cspam` | Loops "creepy" webhook messages in every text channel every second |
| `,pspam` | Loops `@everyone` webhook messages in every text channel every second |
| `,emoji` | Deletes all emojis and uploads up to 50 from `assets/pfp.jpg`. Requires **Manage Emojis** |
| `,invite` | Creates 10 invites per text channel and prints them to the console |
| `,m1` | Loops a music link in the current channel every second |
| `,m2` | Loops a music link in the current channel every second |
| `,m3` | Loops a music link in the current channel every second |
| `,v1` | Loops a video link in the current channel every second |
| `,wb` | Lists all server webhooks and URLs in the console. Requires **Manage Webhooks** |

> The built-in help command is disabled. View the commands table above instead.

## Legal & Safety Notes

- Use **only** in servers you own or have **explicit permission** to manage
- Some commands are **destructive** by design and cannot be undone
- Logging or tracking users without consent may be **illegal** in some regions
- Running this against servers without permission may violate the **Discord Terms of Service**

This repository is intended to showcase **Discord API automation techniques**, not to encourage abuse.

## License

Educational / demonstration use only. If you want to edit this, mention me in the README.
