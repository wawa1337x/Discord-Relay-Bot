<div align="center">

<img src="assets/banner.svg" alt="Discord Relay Bot" width="760">

# Discord Relay Bot

Deletes every message posted in the channels you choose and re-posts it through the app: anonymous, discreet or normal.

<p>
  <img alt="Python 3.15" src="https://img.shields.io/badge/Python-3.15-3776AB?logo=python&amp;logoColor=white">
  <img alt="discord.py 2.5+" src="https://img.shields.io/badge/discord.py-2.5%2B-5865F2?logo=discord&amp;logoColor=white">
  <img alt="Railway" src="https://img.shields.io/badge/Hosting-Railway-0B0D0E?logo=railway&amp;logoColor=white">
</p>

[🇪🇸 Español](README.es.md) · **🇬🇧 English** · [🇧🇷 Português](README.pt.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · [🇮🇹 Italiano](README.it.md)

</div>

---

- 🔒 **Three privacy modes**: anonymous, discreet or normal.
- 🧩 **Keeps everything**: replies, images, GIFs, files, stickers and FakeNitro emojis.
- 🌍 **Six languages**, for the bot's texts and for this guide.
- 🚂 **24/7 hosting on Railway** (free plan), explained step by step.

## Contents

- [1. What it does](#1-what-it-does)
- [2. Privacy modes](#2-privacy-modes)
- [3. Create and set up the bot in the Discord Developer Portal](#3-create-and-set-up-the-bot-in-the-discord-developer-portal)
- [4. Set up the script](#4-set-up-the-script)
- [5. Test it on your PC (Windows)](#5-test-it-on-your-pc-windows)
- [6. Run it 24/7 on Railway](#6-run-it-247-on-railway)
- [7. Railway costs and limits (checked December 2026)](#7-railway-costs-and-limits-checked-december-2026)
- [8. Update, stop, change the token](#8-update-stop-change-the-token)
- [9. Private GitHub repository](#9-private-github-repository)
- [10. Troubleshooting](#10-troubleshooting)

## Project files

| File | What it is |
|---|---|
| `main.py` | Launcher (hosts such as Railway detect this name) |
| `bot_relay.py` | The bot. Its `CONFIGURATION` block is the only thing you edit |
| `requirements.txt` | Libraries (`discord.py`, `python-dotenv`) |
| `.python-version` | Python version for the host (3.15) |
| `.gitignore` | Keeps your secrets out of GitHub |
| `README.md`, `README.*.md` | This guide, in six languages |
| `assets/banner.svg` | The banner at the top of this guide |
| `.env` | **Your token**: only on your PC, never upload it |

## 1. What it does

Every message a member posts in the chosen channels is **deleted and re-posted by the app**, so it shows with the `APP` tag. Replies, images, GIFs, files, stickers and FakeNitro emojis are carried over. If the message being replied to was deleted, the reply says *"The original message was deleted"*.

```mermaid
flowchart LR
    A["👤 A member writes in a relayed channel"] --> B["🤖 The bot reads the message"]
    B --> C["🗑️ It deletes the original"]
    B --> D["📨 It re-posts it with the APP tag"]
```

## 2. Privacy modes

Chosen with the `PRIVACY_MODE` option:

| Mode | Name | What members see |
|:---:|---|---|
| `0` | **Anonymous** | Everything appears with the bot's own name and photo. Nobody is named. |
| `1` | **Discreet** | Appears with the sender's name and photo (webhook). Replies show their `@username` as plain text, **no ping**. |
| `2` | **Normal** | Like Discreet, but the reply mentions the person and **does** notify them. |

> [!IMPORTANT]
> This hides who wrote what from other members, but it does **not** stop reports. Anyone can report the app's messages, and Discord can still see who wrote the original and who runs the app. Follow Discord's [Terms of Service](https://discord.com/tos) and [Community Guidelines](https://discord.com/guidelines).

## 3. Create and set up the bot in the Discord Developer Portal

Everything is done at <https://discord.com/developers/applications>.

> [!WARNING]
> The bot **token** is a password. Never share it, never write it in the code and never upload your `.env` file.

1. Click **New Application**, give it a name (it cannot contain "discord"), accept the terms and click **Create**.
2. In **General Information** copy the **Application ID**. You need it for the invite link.
3. Open the **Bot** tab. You can change the name and picture here: this is what people see in Anonymous mode.
4. Under **Token** click **Reset Token**, confirm (it may ask for your 2FA code) and copy the token. It is shown **once**, so keep it somewhere safe. If it ever leaks, repeat this step: the old token stops working.
5. Still in the **Bot** tab, scroll to **Privileged Gateway Intents**, turn on **Message Content Intent** and click **Save Changes**. Without it the bot cannot read messages. *Presence* and *Server Members* are not needed.
6. Make it private (so only you can add it to servers), **in this order**:
   1. **Installation** tab → *Install Link* = **None** → save.
   2. **Bot** tab → turn **off** *Public Bot* → save.

   In the opposite order you get *"Private application cannot have a default authorization link"*. Keep *Requires OAuth2 Code Grant* **off**.
7. Invite it to your server by opening this link (replace `YOUR_APPLICATION_ID`):

   ```text
   https://discord.com/oauth2/authorize?client_id=YOUR_APPLICATION_ID&scope=bot&permissions=137976212480
   ```

   Pick the server (you need **Manage Server**) and click **Authorize**. That number already contains the permissions: View Channels, Send Messages, Manage Messages, Embed Links, Attach Files, Read Message History, Use External Emojis, Use External Stickers and Manage Webhooks. The *Bot Permissions* calculator in the portal only computes the number; the real permissions are granted by this link.
8. Check the channel: right-click the channel → **Edit Channel** → **Permissions** and make sure the bot has those permissions (in private channels you must add the bot by hand).
9. Copy the channel ID: **User Settings** → **Advanced** → turn on **Developer Mode**; then right-click the channel → **Copy Channel ID**.

## 4. Set up the script

Open `bot_relay.py` and edit **only** the `CONFIGURATION` block. Every option is a number (the token and the bot names are the only exceptions).

| Option | Values | What it does |
|---|---|---|
| `CHANNELS` | `[123456789012345678]` | Channel IDs (several: `[1, 2]`) |
| `LANGUAGE` | `0` to `5` | Language of the bot's texts: `0` Español, `1` English, `2` Português, `3` Français, `4` Deutsch, `5` Italiano |
| `PRIVACY_MODE` | `0` `1` `2` | `0` Anonymous, `1` Discreet, `2` Normal |
| `RELAY_OTHER_BOTS` | `0` `1` | `0` ignore other bots, `1` relay them too |
| `DELETE_ORIGINALS` | `1` `0` | `1` delete the original, `0` keep it (for testing) |
| `NOTICE_SECONDS` | number | Seconds a notice stays (`0` = it stays). Default `15` |
| `UPLOAD_LIMIT_MB` | number | Max MB per file. `0` = automatic from the server |
| `SHOW_PREVIEW` | `1` `0` | `1` shows a preview of the answered message, `0` hides it |
| `PREVIEW_MAX_CHARS` | `10` to `200` | Longest preview |
| `PREVIEW_LINK_TARGET` | `0` `1` | `0` labels (Image, GIF...) open the message, `1` open the file/link |
| `EMOJI_MODE` | `0` `1` | `0` real Discord emojis, `1` fixed-size image |
| `EMOJI_SIZE` | number | Emoji size in px in mode `1` (`48` by default) |
| `BOT_STATUS` | `0` `1` | `0` online, `1` shown as offline |
| `BOT_USERNAME` | text | Bot username, with or without the `#1234`. The script applies it (`""` = leave it alone) |
| `BOT_DISPLAY_NAME` | text | Display name. Only checked, change it in the portal (`""` = skip the check) |
| `BOT_PINGABLE` | `0` `1` | `0` mentions of the bot become plain text, `1` leave them as they are |
| `NOTIFY_REACTIONS` | `0` `1` | `0` off, `1` private message to the author when someone reacts to their file or embed (grouped) |
| `FIX_X_LINKS` | `0` `1` `2` | `0` leave links alone, `1` x.com/twitter.com to fixupx.com, `2` to fxtwitter.com |
| `DEBUG` | `0` `1` | `1` prints extra information in the console |
| `TOKEN` | n/a | Do **not** write it in the file: use the `DISCORD_TOKEN` environment variable (`.env` on your PC, *Variables* on Railway) |

If a value is invalid the bot does not start and tells you which one to fix.

### Bot names: username and display name

A bot has two names, kept in different places:

- **Username** (Developer Portal → *Bot* → *Username*, shown as `Name#1234`). The script **can** change it: with `BOT_USERNAME = "My Relay Bot"` it renames the bot at start-up if the names differ (Discord limits how often a bot can be renamed). The `#1234` is chosen by Discord, so if you write it, it is only checked.
- **Display name** (*General Information* → *Name*). Discord's API does not let a bot change it, so only the portal can. With `BOT_DISPLAY_NAME` the script only checks it and tells you what to fix.

At start-up the console prints both names and warns if the bot has a **server nickname**, which hides both names inside that server. If the names are right but Discord still shows the old one, reload the app (`Ctrl+R` on desktop; close and reopen the mobile app).

### Mentions of the bot

Discord has no switch that makes a member un-mentionable. With `BOT_PINGABLE = 0`, a mention of the bot inside a message is relayed as plain text. To keep the bot out of the `@` list in other channels, turn off **View Channels** in its role (Server Settings → Roles) and allow **View Channel** only on the relayed channels.

### Reaction notices

When someone reacts to a relayed message, Discord notifies the message's author, and that author is the bot (or its webhook), not the person who wrote it. A bot cannot send a notification without sending a message, so with `NOTIFY_REACTIONS = 1` the real author gets **one private message (DM)** when someone reacts to a relayed message with a **file or embed**. Nothing is posted in the channel.

- Reactions that arrive within 30 seconds are grouped in the same DM.
- Authors who closed their DMs are skipped.
- The bot only knows who wrote what since it started, so reactions to messages relayed before a restart are not announced.
- It is off by default (`0`).

## 5. Test it on your PC (Windows)

1. Install Python 3.15. If `py` says `No installed Python found!`, run this and then open a new PowerShell:

   ```powershell
   winget install 9NQ7512CXL7T
   py install 3.15
   ```

2. In PowerShell, go to the project folder:

   ```powershell
   cd C:\path\to\folder
   ```

3. Install the libraries:

   ```powershell
   py -m pip install -r requirements.txt
   ```

4. Create the `.env` file with your token (one line):

   ```powershell
   Set-Content -Path .env -Value "DISCORD_TOKEN=PASTE_YOUR_TOKEN" -Encoding ascii
   ```

5. Run it:

   ```powershell
   py main.py
   ```

   You should see `>> Connected as ...`. Write something in the channel.
6. To stop it, press `Ctrl` + `C` in that window.

## 6. Run it 24/7 on Railway

Railway runs the project from a GitHub repository (it can be private; see section [9](#9-private-github-repository)). Website: <https://railway.com>.

1. Push the project to a GitHub repository (section [9](#9-private-github-repository)). These must be in the **root**: `main.py`, `bot_relay.py`, `requirements.txt` and `.python-version`. **Never** upload `.env` or write the token in the code.
2. Go to <https://railway.com> and click **Login** → **Login with GitHub**. (The Free plan and the trial do not ask for a card.)
3. In the dashboard click **New Project** → **Deploy from GitHub repo**. If your private repo is not listed, click **Configure GitHub App**, give it access to that repository and come back. Pick the repository.
4. Railway builds it by itself (it detects Python from `requirements.txt` and starts `main.py`). The first attempt **fails** with `TOKEN is missing`: that is normal, the token is still missing.
5. Click the service → **Variables** tab → **New Variable**:

   ```text
   Name:  DISCORD_TOKEN
   Value: (your token)
   ```

   Add it and click **Deploy** to apply the change.
6. In the service's **Settings** tab:
   - **Restart Policy**: choose **Always** so it restarts if it crashes.
   - Do not generate any domain: the bot is not a website and needs no port.
   - (Optional) **Custom Start Command**: `python bot_relay.py`
   - Keep **Serverless** (App Sleeping) turned **off**.
7. Open **Deployments** → the latest deployment → **View Logs**. You should see `>> Connected as ...`. Test it in the channel.
8. To update: change the code, run `git push` and Railway redeploys by itself.

> [!NOTE]
> **Do you need a `keepalive.py`? No.** A Discord bot keeps a permanent connection to Discord and Railway counts that as activity. Automatic sleeping (*Serverless*) only happens if **you** turn it on. A keepalive is only useful on hosts that put web services to sleep when nobody visits them.

## 7. Railway costs and limits (checked December 2026)

- **Free plan**: USD 0/month with USD 5 of usage credit each month, up to 0.5 GB and 1 vCPU per service, no card.
- **Hobby**: USD 5/month (includes USD 5 of usage). Billed by usage (memory and CPU per second). Needs a card.
- If the credit runs out, deployments are stopped.
- A bot like this uses little memory and should fit in the credit, but watch the **Usage** tab in Railway.
- If your server has boosts (50-100 MB files), files pass through memory while being relayed: set `UPLOAD_LIMIT_MB = 25`.

> [!NOTE]
> Plans change: confirm at <https://railway.com/pricing>.

## 8. Update, stop, change the token

- **Update**: edit, `git push`. It redeploys by itself.
- **Stop**: in Railway, service → **Settings** → delete the service, or in **Deployments** use **Remove** on the active deployment.
- **Leaked token**: Developer Portal → **Bot** → **Reset Token**, and put the new one in *Variables* → `DISCORD_TOKEN` (or in `.env`).

## 9. Private GitHub repository

1. Install Git (`winget install Git.Git`) and, if you like, GitHub CLI (`winget install GitHub.cli`, then `gh auth login`).
2. In the project folder:

   ```powershell
   git init
   git add .
   git commit -m "Discord relay bot"
   git branch -M main
   gh repo create discord-relay-bot --private --source . --push
   ```

   Without GitHub CLI: create the **Private** repo on github.com and use `git remote add origin URL` and `git push -u origin main`.
3. Before pushing run `git status`: `.env` must **not** be in the list (the `.gitignore` file already excludes it). A private repository is not a safe place for tokens.

> [!CAUTION]
> A token committed once stays in the Git history even if you delete the file later. If that ever happens, reset the token in the Developer Portal right away, and change any other credential that was in the file.

## 10. Troubleshooting

| Problem | What to do |
|---|---|
| `Configuration errors` | Fix the values it lists (example channel, missing token, numbers out of range). |
| Connected but does nothing | *Message Content Intent* is off, the channel ID is wrong, or the bot lacks permissions in that channel. |
| `PrivilegedIntentsRequired` | Turn on *Message Content Intent* (step 5 of section [3](#3-create-and-set-up-the-bot-in-the-discord-developer-portal)). |
| `Improper token passed` | The token was copied wrong or reset. Generate a new one. |
| `403` / *Missing Permissions* | *Manage Messages* or *Manage Webhooks* is missing in the channel or in the bot's role. |
| The Discord logo shows instead of the photo | Webhook permissions are missing, or the script is an old version. |
| Does not start on Railway (`No start command`) | Make sure `main.py` is in the **root** of the repository, or set *Custom Start Command*. |
| `ModuleNotFoundError` | `requirements.txt` must be in the root. |
| The Railway build fails while installing Python | Python 3.15 is very new. In *Variables* add `RAILPACK_PYTHON_VERSION` = `3.14` (or write `3.14` in `.python-version`) and redeploy. |
| Maximum 15 webhooks per channel | The bot deletes the oldest by itself. |
| After a restart, replies to messages copied earlier show the name instead of the `@username` | The bot only remembers it while it is running. |
| It does not work in threads or forums | Only normal text channels are supported. |

---

<div align="center">

[⬆ Back to top](#discord-relay-bot)

[🇪🇸 Español](README.es.md) · **🇬🇧 English** · [🇧🇷 Português](README.pt.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · [🇮🇹 Italiano](README.it.md)

</div>
