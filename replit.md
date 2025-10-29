# Tsurutaro Kataoka Discord Bot

## Overview
This is a Discord bot project built with Python and discord.py. The bot includes a keep-alive web server to maintain uptime when hosted on Replit.

## Project Structure
- `main.py` - Main Discord bot code with commands
- `keep_alive.py` - Flask web server to keep the bot alive
- `day.jpeg` - Image file used by the bot (upload this file to the workspace)

## Setup Instructions

### 1. Get Your Discord Bot Token
1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Create a new application or select an existing one
3. Go to the "Bot" section and create a bot
4. Copy the bot token

### 2. Add the Token to Replit
1. You need to add your Discord bot token as a secret
2. The bot looks for the `DISCORD_TOKEN` environment variable
3. Use Replit's Secrets feature to add it securely

### 3. Upload day.jpeg
- Drag and drop the `day.jpeg` file into the Files panel
- The bot uses this image for the `!day` command

### 4. Invite the Bot to Your Server
1. Go to OAuth2 > URL Generator in Discord Developer Portal
2. Select scopes: `bot`
3. Select permissions: `Send Messages`, `Attach Files`, `Read Messages/View Channels`
4. Copy and open the generated URL to invite the bot

## Bot Commands
- `!hello` - Bot greets the user
- `!day` - Bot sends the day.jpeg image
- `!ping` - Shows bot latency

## Current State
- Python 3.11 environment set up
- Discord.py and Flask installed
- Bot files created
- Workflow configured to run the bot
- Ready to run once DISCORD_TOKEN is provided

## Recent Changes
- **2025-10-29**: Initial project setup with Discord bot structure
