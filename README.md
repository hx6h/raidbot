# RaidBOT - spoiledromance

> ⚠️ **Disclaimer**: This project is for **educational and demonstration purposes only**. Using it to disrupt Discord servers may violate **Discord Terms of Service** and local laws. The author assumes **no responsibility** for misuse.

A modular **Discord bot** written in Python using `discord.py`. It uses a **bot token** (not a user/self token) and loads commands dynamically via cogs.

---

## key points

* Uses **Discord Bot Token** (OAuth2 bot application)
* **Prefix commands**: `,[command]`
* Modular cog-based architecture
* You dont need the perms - the bot does

---

## 🚀 Setup

1. **Get this bot**
* Clone & cd into this repo

2. **Setup the bot token**
* Go to Discord *[Developer Portal](https://discord.com/developers/applications/)*
* Create an application → Bot
* Copy the **BOT TOKEN**
* Enable **Server Members Intent** and **Message Content Intent**
* Create token.json file
* Paste this in: ```{"TOKEN": "YOUR_BOT_TOKEN"}```
* Replace "YOUR_BOT_TOKEN" with your actual token
 
3. **Run the bot**
```bash
uv sync
uv run python main.py
```

---

## ⚠️ Legal & Safety Notes

* Use **only** in servers you own or have **explicit permission** to manage
* Some commands are **destructive** by design
* Logging or tracking users without consent may be **illegal** in some regions

This repository is intended to showcase **Discord API automation techniques**, not to encourage abuse.

---

## 📄 License

Educational / demonstration use only. If you want to edit this, mention me in the README.
