# Discord Bot 🤖

A feature-rich Discord bot built with Python and `discord.py`:
moderation, member utilities, fun commands and a welcome message.

## Commands

| Command | What it does | Permission |
|---|---|---|
| `!ping` | Bot latency | - |
| `!avatar [@user]` | Show avatar | - |
| `!userinfo [@user]` | Member info card | - |
| `!purge <n>` | Delete last n messages | manage_messages |
| `!kick @user [reason]` | Kick a member | kick_members |
| `!giverole @user @role` | Add a role | manage_roles |
| `!roll 2d6` | Roll dice | - |
| `!coinflip` | Flip a coin | - |
| `!help` | List commands | - |

Also: welcomes new members in `#welcome` and replies to "hello" once in a while.

## Setup

1. Create an app at [discord.com/developers](https://discord.com/developers/applications) → **Bot** → copy the token.
2. Enable **Message Content** and **Server Members** intents.
3. Invite the bot with the `bot` scope and permissions: Manage Messages, Kick Members, Manage Roles.
4. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
5. Copy `.env.example` to `.env` and paste your token.
6. Run:
   ```
   python bot.py
   ```

## Notes

- Never commit `.env` - it holds your token.
- Add a `welcome` text channel for the join message.
