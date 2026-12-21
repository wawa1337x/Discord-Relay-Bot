"""
Discord relay bot
=================
Every message a user posts in the configured channels is deleted and re-posted by
the app, so it shows up with the APP tag. Replies, images, GIFs, files, stickers
and FakeNitro emojis are all carried over.

Setup
-----
  (Full guide in 6 languages, including free 24/7 hosting on Railway: README.md)
  1. pip install -r requirements.txt
  2. Developer Portal > your app > Bot > enable "Message Content Intent".
  3. Invite the bot with this link (replace YOUR_APPLICATION_ID):
     https://discord.com/oauth2/authorize?client_id=YOUR_APPLICATION_ID&scope=bot&permissions=137976212480
     (View Channels, Send Messages, Manage Messages, Embed Links, Attach Files,
      Read Message History, Use External Emojis, Use External Stickers, Manage Webhooks)
  4. Edit ONLY the CONFIGURATION block below, then run: py bot_relay.py
"""
from __future__ import annotations

import asyncio
import io
import os
import re
from collections import Counter, OrderedDict
from urllib.parse import parse_qs

import discord

try:  # optional: reads DISCORD_TOKEN from a .env file (this is how Katabump hosting works)
    from dotenv import load_dotenv
    load_dotenv(override=True)  # the .env file wins over a stray Windows variable
except ImportError:
    pass

# ======================================================================
#                             CONFIGURATION
#     Every option is a NUMBER (only the token and the bot names are text).
#     Edit only this block; the rest of the script does not need changes.
# ======================================================================

# --- Bot login ----------------------------------------------------------
# The token is read from the DISCORD_TOKEN variable (.env on your PC, Variables on Railway).
TOKEN = os.getenv("DISCORD_TOKEN", "")  # never write the real token here

# --- Channels -----------------------------------------------------------
# IDs (numbers) of the channels to relay. Several channels: [111, 222]
CHANNELS = [123456789012345678]

# --- Defined language ---------------------------------------------------
# Language of the texts the bot writes in the channel ("Replied to", notices...)
#   0 = Español    1 = English    2 = Português
#   3 = Français   4 = Deutsch    5 = Italiano
LANGUAGE = 1

# --- Privacy mode -------------------------------------------------------
#   0 = Anonymous  Every message appears as the bot itself (no names, no photos).
#                  Replies do not say who is being answered.
#   1 = Discreet   Messages appear with the sender's name and photo (webhook).
#                  Replies show the answered user's @username as plain text
#                  (e.g. @username). Nobody gets pinged.
#   2 = Normal     Same as Discreet, but replies mention the answered user,
#                  so that person DOES get a notification.
PRIVACY_MODE = 2

# --- Other bots ---------------------------------------------------------
#   0 = ignore messages from other bots     1 = relay them too
RELAY_OTHER_BOTS = 0

# --- Originals ----------------------------------------------------------
#   1 = delete the user's original message after relaying it
#   0 = keep it (useful while testing)
DELETE_ORIGINALS = 1

# --- Notices (file too big, file failed, relay failed) ------------------
# Seconds before a notice deletes itself. 0 = the notice stays.
NOTICE_SECONDS = 15

# --- Upload limit -------------------------------------------------------
# Biggest file (in MB) the bot will try to re-upload.
# 0 = automatic (the real limit of your server, which grows with boosts).
UPLOAD_LIMIT_MB = 50

# --- Reply line ("Replied to ...") --------------------------------------
#   SHOW_PREVIEW: 1 = also show a short preview of the answered message
#                     (text, Image, GIF...), 0 = only "Replied to"
#   PREVIEW_MAX_CHARS: longest preview, in characters (10 - 200)
#   PREVIEW_LINK_TARGET: where the clickable labels (Image, GIF, Video, File, Embed...)
#                        take you. Written text is never a link.
#                        0 = to the answered message (never expires)
#                        1 = to the file or link itself. Links, Tenor GIFs and embeds
#                            open directly; files use Discord's own file address, which
#                            Discord makes expire after about a day.
SHOW_PREVIEW = 1
PREVIEW_MAX_CHARS = 60
PREVIEW_LINK_TARGET = 0

# --- Emojis (FakeNitro and custom emojis) -------------------------------
#   EMOJI_MODE: 0 = convert emoji links to real emojis that Discord draws itself.
#                   Discord shows them big (48 px) when the message has ONLY
#                   emojis, and at text size when mixed with words. That rule
#                   is Discord's and cannot be changed from here.
#                   (Only emojis that Discord will really draw in that channel are converted.
#                   Any other stays as an image link, because Discord turns a real emoji it
#                   cannot draw into plain :name: text.)
#               1 = always keep them as image links of a fixed size (EMOJI_SIZE)
#   EMOJI_SIZE: size in px for image-link emojis (16, 32, 48, 64, 96, 128, 256...)
EMOJI_MODE = 0
EMOJI_SIZE = 48

# --- Bot status ---------------------------------------------------------
#   0 = the bot shows as online in the member list
#   1 = the bot shows as offline (it keeps working exactly the same)
BOT_STATUS = 0

# --- Bot names ----------------------------------------------------------
# A bot has two names, kept in different places:
#   USERNAME      Developer Portal > Bot > Username. Discord shows it as Name#1234.
#                 The script CAN change it. The #1234 is chosen by Discord and cannot be set:
#                 if you write it here it is only CHECKED (Discord may change it when the
#                 name changes; then copy what the console shows).
#   DISPLAY NAME  The name members see first. The script CANNOT change it: Discord only lets a
#                 bot edit its username, avatar and banner. Set it in the Developer Portal
#                 (General Information > Name); the script only CHECKS it and tells you what to fix.
# At start-up the script prints both, changes the username if it differs from BOT_USERNAME
# (once per start-up; Discord limits how often a bot can be renamed) and warns if the bot has a
# server nickname, which hides both names inside that server.
# Username rules: 2 to 32 characters, without the characters @ # : or three backticks.
# "" = do not change / do not check.
BOT_USERNAME = ""
BOT_DISPLAY_NAME = ""

# --- Mentions of the bot ------------------------------------------------
# The bot has no commands, so nobody has a reason to mention it.
#   0 = a mention of the bot inside a user's message is relayed as plain text
#       (no clickable @mention)
#   1 = leave mentions of the bot as they are
# Discord has no switch that makes a member un-mentionable. To also keep the bot out of the
# @ list of other channels: Server Settings > Roles > the bot's role > turn OFF "View
# Channels", then allow "View Channel" only on the relayed channels (channel > Permissions).
BOT_PINGABLE = 0

# --- Reaction notices ---------------------------------------------------
# When someone reacts to a relayed message, Discord notifies the message's author, and that is
# the bot (or its webhook), not the person who wrote it. A bot cannot trigger a notification
# without sending a message, so the closest quiet option is a private message (DM) to the real
# author. Nothing is posted in the channel.
#   0 = off
#   1 = when someone reacts to a relayed message that has a FILE or an EMBED, its author gets
#       one DM with the reactions and a link to the message. Reactions that arrive within 30
#       seconds of each other share the same DM, and authors who closed their DMs are skipped.
#       The bot only knows who wrote what since it started, so reactions to messages relayed
#       before a restart are not announced.
NOTIFY_REACTIONS = 0

# --- Links from X (Twitter) ---------------------------------------------
# Rewrites x.com and twitter.com links so Discord shows a preview of the post.
#   0 = leave links untouched
#   1 = rewrite them to fixupx.com
#   2 = rewrite them to fxtwitter.com
FIX_X_LINKS = 1

# --- Debug --------------------------------------------------------------
#   1 = print extra information in the console
DEBUG = 0

# ======================================================================
#                          END OF CONFIGURATION
# ======================================================================

ANONYMOUS, DISCREET, NORMAL = 0, 1, 2

TEXTS: dict[int, dict[str, str]] = {
    0: dict(  # Español
        replied_to="Respondió a", image="Imagen", gif="GIF", video="Vídeo", audio="Audio",
        file="Archivo", sticker="Sticker", link="Enlace", embed="Embed", message="un mensaje",
        original_deleted="El mensaje original fue eliminado",
        too_big_one="⚠️ El archivo es demasiado grande para enviarse (máx. {mb} MB).",
        too_big_many="⚠️ {n} archivos son demasiado grandes para enviarse (máx. {mb} MB).",
        file_failed="⚠️ No se pudo enviar un archivo.",
        relay_failed="⚠️ No se pudo reenviar un mensaje.",
        reaction_dm="Reaccionaron a tu mensaje en {channel}: {emojis}\n[Ver mensaje](<{link}>)",
    ),
    1: dict(  # English
        replied_to="Replied to", image="Image", gif="GIF", video="Video", audio="Audio",
        file="File", sticker="Sticker", link="Link", embed="Embed", message="a message",
        original_deleted="The original message was deleted",
        too_big_one="⚠️ The file is too big to be sent (max {mb} MB).",
        too_big_many="⚠️ {n} files are too big to be sent (max {mb} MB).",
        file_failed="⚠️ A file could not be sent.",
        relay_failed="⚠️ A message could not be relayed.",
        reaction_dm="Someone reacted to your message in {channel}: {emojis}\n[View message](<{link}>)",
    ),
    2: dict(  # Português
        replied_to="Respondeu a", image="Imagem", gif="GIF", video="Vídeo", audio="Áudio",
        file="Arquivo", sticker="Sticker", link="Link", embed="Embed", message="uma mensagem",
        original_deleted="A mensagem original foi excluída",
        too_big_one="⚠️ O arquivo é grande demais para ser enviado (máx. {mb} MB).",
        too_big_many="⚠️ {n} arquivos são grandes demais para serem enviados (máx. {mb} MB).",
        file_failed="⚠️ Não foi possível enviar um arquivo.",
        relay_failed="⚠️ Não foi possível reenviar uma mensagem.",
        reaction_dm="Reagiram à sua mensagem em {channel}: {emojis}\n[Ver mensagem](<{link}>)",
    ),
    3: dict(  # Français
        replied_to="Réponse à", image="Image", gif="GIF", video="Vidéo", audio="Audio",
        file="Fichier", sticker="Sticker", link="Lien", embed="Embed", message="un message",
        original_deleted="Le message d'origine a été supprimé",
        too_big_one="⚠️ Le fichier est trop volumineux pour être envoyé (max. {mb} Mo).",
        too_big_many="⚠️ {n} fichiers sont trop volumineux pour être envoyés (max. {mb} Mo).",
        file_failed="⚠️ Impossible d'envoyer un fichier.",
        relay_failed="⚠️ Impossible de relayer un message.",
        reaction_dm="On a réagi à votre message dans {channel} : {emojis}\n[Voir le message](<{link}>)",
    ),
    4: dict(  # Deutsch
        replied_to="Antwort an", image="Bild", gif="GIF", video="Video", audio="Audio",
        file="Datei", sticker="Sticker", link="Link", embed="Embed", message="eine Nachricht",
        original_deleted="Die ursprüngliche Nachricht wurde gelöscht",
        too_big_one="⚠️ Die Datei ist zu groß zum Senden (max. {mb} MB).",
        too_big_many="⚠️ {n} Dateien sind zu groß zum Senden (max. {mb} MB).",
        file_failed="⚠️ Eine Datei konnte nicht gesendet werden.",
        relay_failed="⚠️ Eine Nachricht konnte nicht weitergeleitet werden.",
        reaction_dm="Jemand hat auf deine Nachricht in {channel} reagiert: {emojis}\n[Nachricht ansehen](<{link}>)",
    ),
    5: dict(  # Italiano
        replied_to="Risposta a", image="Immagine", gif="GIF", video="Video", audio="Audio",
        file="File", sticker="Sticker", link="Link", embed="Embed", message="un messaggio",
        original_deleted="Il messaggio originale è stato eliminato",
        too_big_one="⚠️ Il file è troppo grande per essere inviato (max {mb} MB).",
        too_big_many="⚠️ {n} file sono troppo grandi per essere inviati (max {mb} MB).",
        file_failed="⚠️ Impossibile inviare un file.",
        relay_failed="⚠️ Impossibile inoltrare un messaggio.",
        reaction_dm="Hanno reagito al tuo messaggio in {channel}: {emojis}\n[Vedi il messaggio](<{link}>)",
    ),
}

T = TEXTS.get(LANGUAGE, TEXTS[1])
WEBHOOK_MODE = PRIVACY_MODE != ANONYMOUS
NO_MENTIONS = discord.AllowedMentions.none()  # never re-ping @everyone, roles or users
MAX_TEXT = 2000          # text limit of a bot / webhook message
MAX_FILES = 10           # files per message
MB = 1024 * 1024
REMEMBER_LIMIT = 20_000  # relayed messages whose real author is remembered (RAM only)
REACTION_GROUP_SECONDS = 30  # NOTIFY_REACTIONS: reactions to one message wait this long to share one DM
REPLY_PREFIX = "-# ↪"    # every reply line starts with this

# FakeNitro sends emojis as image links: https://cdn.discordapp.com/emojis/ID.webp?size=48&name=NAME
# and, when its hyperlink option is on, hides them behind a label: [NAME](link). The query part
# stops at ")" so the closing parenthesis of that hyperlink is never swallowed.
_EMOJI_CDN = r"https?://(?:cdn|media)\.discordapp\.(?:com|net)/emojis/(\d+)\.(\w+)(?:\?([^\s<>)]*))?"
EMOJI_URL_RE = re.compile(r"<?" + _EMOJI_CDN + r">?")                            # id, extension, query
EMOJI_LINK_RE = re.compile(r"\[([^\]\n]*)\]\(\s*<?" + _EMOJI_CDN + r">?\s*\)")  # label, id, extension, query
CUSTOM_EMOJI_RE = re.compile(r"<(a?):(\w{2,32}):(\d+)>")  # <:name:id> and <a:name:id>
# All three in one pass, so nothing is converted twice. Groups: 1-4 hyperlink, 5-7 link, 8-10 token
EMOJI_ANY_RE = re.compile("|".join(r.pattern for r in (EMOJI_LINK_RE, EMOJI_URL_RE, CUSTOM_EMOJI_RE)))

# x.com / twitter.com links (also www. and mobile.). The lookahead stops it from touching
# other hosts such as x.com.example.org or box.com.
X_LINK_RE = re.compile(r"(?i)(https?://)(?:www\.|mobile\.)?(?:x|twitter)\.com(?=[/?#\s>)]|$)")
X_PREVIEW_HOSTS = {1: "fixupx.com", 2: "fxtwitter.com"}


def fix_x_links(text: str) -> str:
    """Rewrite X / Twitter links to the preview host chosen in FIX_X_LINKS."""
    if FIX_X_LINKS == 0:
        return text
    host = X_PREVIEW_HOSTS[FIX_X_LINKS]
    return X_LINK_RE.sub(lambda m: m.group(1) + host, text)



def split_tag(value: str) -> tuple[str, str | None]:
    """'Name#1234' -> ('Name', '1234'); 'Name' -> ('Name', None). Extra spaces are collapsed, as
    Discord does. The #1234 is chosen by Discord, so it is only ever checked, never sent."""
    match = re.fullmatch(r"(.*?)\s*#(\d{1,4})", value.strip())
    name, tag = (match.group(1), match.group(2)) if match else (value, None)
    return " ".join(name.split()), tag


# ----------------------------------------------------------------------
# Configuration check
# ----------------------------------------------------------------------
def validate_config() -> None:
    errors: list[str] = []

    def number(name: str, value, low: int, high: int, meaning: str) -> None:
        ok = isinstance(value, int) and not isinstance(value, bool) and low <= value <= high
        if not ok:
            errors.append(f"{name} = {value!r} is not valid. Use a number: {meaning}")

    number("LANGUAGE", LANGUAGE, 0, len(TEXTS) - 1, "0 Español, 1 English, 2 Português, 3 Français, 4 Deutsch, 5 Italiano")
    number("PRIVACY_MODE", PRIVACY_MODE, 0, 2, "0 Anonymous, 1 Discreet, 2 Normal")
    number("RELAY_OTHER_BOTS", RELAY_OTHER_BOTS, 0, 1, "0 or 1")
    number("DELETE_ORIGINALS", DELETE_ORIGINALS, 0, 1, "0 or 1")
    number("NOTICE_SECONDS", NOTICE_SECONDS, 0, 3600, "0 (never delete) to 3600")
    number("UPLOAD_LIMIT_MB", UPLOAD_LIMIT_MB, 0, 500, "0 (automatic) to 500")
    number("SHOW_PREVIEW", SHOW_PREVIEW, 0, 1, "0 or 1")
    number("PREVIEW_MAX_CHARS", PREVIEW_MAX_CHARS, 10, 200, "10 to 200")
    number("PREVIEW_LINK_TARGET", PREVIEW_LINK_TARGET, 0, 1, "0 or 1")
    number("EMOJI_MODE", EMOJI_MODE, 0, 1, "0 or 1")
    number("EMOJI_SIZE", EMOJI_SIZE, 16, 4096, "16 to 4096")
    number("BOT_STATUS", BOT_STATUS, 0, 1, "0 online, 1 offline")
    if not isinstance(BOT_USERNAME, str):
        errors.append('BOT_USERNAME must be text, like "My Relay Bot" or "My Relay Bot#1234", '
                      'or "" to leave it alone')
    elif BOT_USERNAME.strip():
        uname, _tag = split_tag(BOT_USERNAME)
        if not 2 <= len(uname) <= 32 or any(bad in uname for bad in ("@", "#", ":", "```")):
            errors.append(f"BOT_USERNAME = {BOT_USERNAME!r} is not valid. The name needs 2 to 32 "
                          "characters and cannot contain @ # : or three backticks. "
                          "A #1234 at the end is allowed")
    if not isinstance(BOT_DISPLAY_NAME, str) or (
            BOT_DISPLAY_NAME.strip() and not 2 <= len(" ".join(BOT_DISPLAY_NAME.split())) <= 32):
        errors.append(f'BOT_DISPLAY_NAME = {BOT_DISPLAY_NAME!r} is not valid. Use text of 2 to 32 '
                      'characters, or "" to skip the check')
    number("BOT_PINGABLE", BOT_PINGABLE, 0, 1, "0 mentions of the bot become plain text, 1 leave them")
    number("NOTIFY_REACTIONS", NOTIFY_REACTIONS, 0, 1, "0 off, 1 private message to the author")
    number("FIX_X_LINKS", FIX_X_LINKS, 0, 2, "0 off, 1 fixupx.com, 2 fxtwitter.com")
    number("DEBUG", DEBUG, 0, 1, "0 or 1")

    ids_ok = (isinstance(CHANNELS, (list, tuple, set)) and len(CHANNELS) > 0
              and all(isinstance(c, int) and not isinstance(c, bool) for c in CHANNELS))
    if not ids_ok:
        errors.append("CHANNELS must be a list of channel IDs (numbers), e.g. [123456789012345678]")
    elif 123456789012345678 in CHANNELS:
        errors.append("CHANNELS still has the example ID. Put your real channel ID.")
    if not isinstance(TOKEN, str) or not TOKEN or TOKEN.startswith("PUT-YOUR"):
        errors.append("TOKEN is missing. Put your bot token in TOKEN or in the DISCORD_TOKEN variable.")
        similar = sorted(k for k in os.environ if "DISCORD" in k.upper() or "TOKEN" in k.upper())
        if similar:  # only names and lengths are shown, never the values
            errors.append("Variables with a similar name reached this program (check spelling, spaces "
                          "and that the value is not empty): "
                          + ", ".join(f"{k!r} (length {len(os.environ[k])})" for k in similar))
        else:
            errors.append("No variable named DISCORD_TOKEN reached this program. On Railway: open the "
                          "service > Variables, check it is in THIS service and environment, then press Deploy.")

    if errors:
        raise SystemExit("Configuration errors:\n  - " + "\n  - ".join(errors))


# ----------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------
def split_text(text: str) -> list[str]:
    """Split long text into pieces of at most 2000 characters (at line breaks or spaces)."""
    pieces = []
    while len(text) > MAX_TEXT:
        cut = text.rfind("\n", 0, MAX_TEXT)
        if cut <= 0:
            cut = text.rfind(" ", 0, MAX_TEXT)
        if cut <= 0:
            cut = MAX_TEXT
        pieces.append(text[:cut])
        text = text[cut:].lstrip()
    if text.strip():
        pieces.append(text)
    return pieces


def webhook_username(name: str) -> str:
    """Discord rejects webhook names that contain 'discord' or 'clyde'."""
    name = re.sub(r"(?i)discord", "Disc0rd", name)
    name = re.sub(r"(?i)clyde", "Clyd3", name)
    return name[:80] or "User"


def emoji_from_url(match: re.Match, first: int = 1, label: str = "") -> tuple[int, str, bool]:
    """(emoji id, name, animated) from a FakeNitro emoji link. `first` is the number of the regex
    group that holds the emoji id (its extension and query come right after it); `label` is the
    text of a [label](link) hyperlink, used as the name when the link carries none."""
    emoji_id = int(match.group(first))
    extension = match.group(first + 1).lower()
    query = parse_qs(match.group(first + 2) or "")
    name = re.sub(r"[^A-Za-z0-9_]", "", (query.get("name") or [label or "emoji"])[0])[:32]
    if len(name) < 2:
        name = "emoji"
    animated = extension == "gif" or (query.get("animated") or [""])[0].lower() == "true"
    return emoji_id, name, animated


def build_preview(ref: discord.Message) -> tuple[str, bool, str | None]:
    """Summary of the answered message: (label, is_text, direct_url).
    Written text is the only thing shown as plain text (is_text=True). Everything else
    (Image, GIF, Video, File, Embed, Link...) comes back with is_text=False so that it can
    be shown as a clickable hyperlink; direct_url is the media itself when it has one."""
    lines = [ln for ln in ref.content.splitlines() if not ln.startswith(REPLY_PREFIX)]
    raw = " ".join(" ".join(lines).split())
    # Emojis become :name: and mentions are hidden (they would show who is who)
    # (emoji names are held aside so that remove_markdown cannot eat their underscores)
    names: list[str] = []

    def hold(name: str) -> str:
        names.append(name)
        return f"{len(names) - 1}"

    raw = EMOJI_LINK_RE.sub(lambda m: hold(emoji_from_url(m, 2, m.group(1))[1]), raw)
    raw = EMOJI_URL_RE.sub(lambda m: hold(emoji_from_url(m)[1]), raw)
    raw = CUSTOM_EMOJI_RE.sub(lambda m: hold(m.group(2)), raw)
    raw = re.sub(r"<@[!&]?\d+>", "@…", raw)
    raw = re.sub(r"<#\d+>", "#…", raw)

    low = raw.lower()
    is_url = re.fullmatch(r"<?https?://\S+>?", raw) is not None
    url = raw.strip("<>") if is_url else None

    def attachment(prefix: str):
        return next((a for a in ref.attachments if (a.content_type or "").startswith(prefix)), None)

    # GIF: .gif file, Tenor / Giphy link, or an animated embed
    gif_file = attachment("image/gif")
    gif_embed = next((e for e in ref.embeds if e.type == "gifv"), None)
    if (gif_file or gif_embed
            or (is_url and (re.search(r"tenor\.com|giphy\.com", low)
                            or re.search(r"\.gif(\?|>|$)", low)))):
        direct = gif_file.url if gif_file else ((gif_embed.url if gif_embed else None) or url)
        return "🎞️ " + T["gif"], False, direct
    if is_url:  # a bare link is summarised instead of shown in full
        if re.search(r"\.(png|jpe?g|webp)(\?|>|$)", low):
            return "🖼️ " + T["image"], False, url
        if re.search(r"\.(mp4|webm|mov)(\?|>|$)", low):
            return "🎞️ " + T["video"], False, url
        return "🔗 " + T["link"], False, url

    # Written text: the exception, it stays plain text
    text = re.sub(r"<?https?://\S+", "🔗", raw)  # links inside text become 🔗
    text = " ".join(discord.utils.remove_markdown(text).split())
    text = re.sub("(\\d+)", lambda m: f":{names[int(m.group(1))]}:", text)
    if text:
        if len(text) > PREVIEW_MAX_CHARS:
            text = text[:PREVIEW_MAX_CHARS - 1].rstrip() + "…"
        return discord.utils.escape_markdown(text), True, None

    # No text: files, stickers, embeds
    for prefix, icon, key in (("image/", "🖼️ ", "image"), ("video/", "🎞️ ", "video"),
                              ("audio/", "🔊 ", "audio")):
        found = attachment(prefix)
        if found:
            return icon + T[key], False, found.url
    if ref.attachments:
        return "📎 " + T["file"], False, ref.attachments[0].url
    if ref.stickers:
        return T["sticker"], False, getattr(ref.stickers[0], "url", None)
    if ref.embeds:
        return "🔗 " + T["embed"], False, ref.embeds[0].url or None
    return T["message"], False, None


# ----------------------------------------------------------------------
# Bot
# ----------------------------------------------------------------------
class Relay(discord.Client):
    def __init__(self) -> None:
        intents = discord.Intents.default()
        intents.message_content = True
        status = discord.Status.invisible if BOT_STATUS == 1 else discord.Status.online
        # allowed_mentions: anything sent without its own setting can never ping anyone
        super().__init__(intents=intents, status=status, allowed_mentions=NO_MENTIONS)
        self._identity_checked = False
        self.channel_ids = set(CHANNELS)
        self.queue: asyncio.Queue[discord.Message] | None = None
        self.webhooks: dict[int, dict[str, discord.Webhook]] = {}   # channel -> {name: webhook}
        self.photos: dict[tuple[int, int], str] = {}                # (channel, user) -> uploaded photo
        # relayed message id -> (real author id, real author username). RAM only.
        self.authors: OrderedDict[int, tuple[int, str]] = OrderedDict()
        # NOTIFY_REACTIONS: relayed message id -> reactions waiting to be announced to its author
        self.reaction_batches: dict[int, dict] = {}
        self.closed_dms: set[int] = set()  # authors whose DMs are closed: not tried again
        self._reaction_tasks: set[asyncio.Task] = set()  # kept so they are not garbage collected

    async def setup_hook(self) -> None:
        # One queue: messages are re-posted in the same order they arrived
        self.queue = asyncio.Queue()
        self._worker_task = asyncio.create_task(self.worker())  # kept so it is not garbage collected

    async def on_ready(self) -> None:
        if not self._identity_checked:  # on_ready can fire again after a reconnect
            self._identity_checked = True
            try:
                await self.sync_names()
            except Exception as err:  # the names are a nicety: never stop the relay because of them
                print(f"[WARN] could not check the bot names: {err!r}")
        modes = {ANONYMOUS: "anonymous", DISCREET: "discreet", NORMAL: "normal"}
        print(f">> Connected as {self.user} | privacy: {modes[PRIVACY_MODE]} | "
              f"language: {LANGUAGE} | channels: {sorted(self.channel_ids)}")

    async def sync_names(self) -> None:
        """Show the bot's USERNAME and DISPLAY NAME as Discord has them, apply BOT_USERNAME and
        warn about whatever still does not match.
        The username (Developer Portal > Bot > Username) is the one name the script can change:
        Discord only lets a bot edit its username, avatar and banner. The display name, and the
        server nickname that hides both names inside its server, are only checked."""
        want_name, want_tag = split_tag(BOT_USERNAME)
        if want_name and self.user.name != want_name:
            old = str(self.user)
            try:
                await self.user.edit(username=want_name)  # the #1234 part is never sent
            except discord.HTTPException as err:
                print(f"[WARN] could not change the username to {want_name!r}: {err.text or err!r}")
            else:
                print(f">> Username changed: {old} -> {self.user}. Discord clients can keep showing the "
                      "old name until they reload (Ctrl+R on desktop; close and reopen the mobile app).")
        user = self.user
        print(f">> Username    : {user}")
        if want_tag is not None:
            if int(user.discriminator or 0) == 0:
                print(f"[INFO] Discord shows this bot without a #number, so BOT_USERNAME can drop the #{want_tag}.")
            elif int(user.discriminator) != int(want_tag):
                print(f"[WARN] BOT_USERNAME expects #{want_tag} but Discord shows {user}. Discord chooses "
                      "the #number and may change it when the name changes: copy what it shows now.")

        try:
            app_name = (await self.application_info()).name
        except discord.HTTPException:
            app_name = None
        shown = user.display_name
        print(f">> Display name: {shown!r} | application name: {app_name!r}")
        want = " ".join(BOT_DISPLAY_NAME.split())
        if want and app_name is not None and app_name != want:
            print(f"[WARN] The application is called {app_name!r} in the Developer Portal, not {want!r}. "
                  "The script cannot change the display name: set it in General Information > Name.")
        elif want and shown != want:
            print(f"[WARN] Discord shows {shown!r} as the display name, not {want!r}. The script cannot "
                  "change it; if the application name in the portal is already right, it can take a "
                  "while to update: restart the bot later and check again.")

        for guild in self.guilds:
            me = guild.me
            if me is not None and me.nick:
                print(f"[WARN] In {guild.name!r} the bot has the server nickname {me.nick!r}, which hides "
                      "its real names there. An admin can clear it: right-click the bot > Change Nickname.")

    async def on_message(self, msg: discord.Message) -> None:
        if msg.guild is None or msg.channel.id not in self.channel_ids:
            return
        if msg.webhook_id is not None or msg.author.id == self.user.id:  # avoids loops
            return
        if msg.author.bot and not RELAY_OTHER_BOTS:
            return
        if msg.type not in (discord.MessageType.default, discord.MessageType.reply):
            return  # pins, boosts, welcome messages...
        await self.queue.put(msg)

    async def worker(self) -> None:
        while True:
            msg = await self.queue.get()
            try:
                await self.relay(msg)
            except Exception as err:
                print(f"[ERROR] message {msg.id}: {err!r}")
                await self.notify(msg.channel, T["relay_failed"])
            finally:
                self.queue.task_done()

    # ------------------------------------------------------------------
    async def notify(self, channel: discord.abc.Messageable, text: str) -> None:
        """Short notice that deletes itself and never mentions anyone."""
        try:
            await channel.send(text, allowed_mentions=NO_MENTIONS,
                               delete_after=NOTICE_SECONDS or None)
        except discord.HTTPException as err:
            print(f"[WARN] could not send a notice: {err!r}")

    def remember(self, sent: discord.Message | None, author: discord.abc.User) -> None:
        if sent is None:
            return
        self.authors[sent.id] = (author.id, author.name)
        while len(self.authors) > REMEMBER_LIMIT:
            self.authors.popitem(last=False)

    async def on_raw_reaction_add(self, payload: discord.RawReactionActionEvent) -> None:
        """NOTIFY_REACTIONS = 1: gather the reactions to a relayed message for a moment, then
        tell its real author once (see announce_reactions)."""
        if not NOTIFY_REACTIONS or payload.channel_id not in self.channel_ids:
            return
        known = self.authors.get(payload.message_id)
        if known is None or known[0] in self.closed_dms:
            return  # not a relayed message (or relayed before the last restart), or DMs closed
        author_id = known[0]
        if payload.user_id in (author_id, self.user.id) or (payload.member is not None and payload.member.bot):
            return  # the author's own reaction, this bot's, or another bot's
        batch = self.reaction_batches.get(payload.message_id)
        if batch is None:
            batch = {"author": author_id, "channel": payload.channel_id, "emojis": Counter()}
            self.reaction_batches[payload.message_id] = batch
            task = asyncio.create_task(self.announce_reactions(payload.message_id))
            self._reaction_tasks.add(task)
            task.add_done_callback(self._reaction_tasks.discard)
        batch["emojis"][str(payload.emoji)] += 1

    async def announce_reactions(self, message_id: int) -> None:
        """Wait a moment so reactions can pile up, then send the author ONE private message.
        Only messages with a file or an embed are announced; nothing is posted in the channel."""
        await asyncio.sleep(REACTION_GROUP_SECONDS)
        batch = self.reaction_batches.pop(message_id, None)
        if batch is None or batch["author"] in self.closed_dms:
            return
        try:
            channel = self.get_channel(batch["channel"]) or await self.fetch_channel(batch["channel"])
            message = await channel.fetch_message(message_id)  # fresh: link embeds appear a moment after sending
        except discord.HTTPException:
            return  # the relayed message was deleted in the meantime
        if not (message.attachments or message.embeds):
            return
        emojis = " ".join(f"{emoji} ×{count}" if count > 1 else emoji for emoji, count in batch["emojis"].items())
        text = T["reaction_dm"].format(channel=f"<#{batch['channel']}>", emojis=emojis, link=message.jump_url)
        try:
            dm = await self.create_dm(discord.Object(id=batch["author"]))
            await dm.send(text, allowed_mentions=NO_MENTIONS)
        except discord.Forbidden:
            self.closed_dms.add(batch["author"])  # DMs closed: do not try again until the next start
        except discord.HTTPException as err:
            if DEBUG:
                print(f"[DEBUG] could not send the reaction notice to {batch['author']}: {err!r}")

    def upload_limit(self, guild: discord.Guild) -> int:
        return UPLOAD_LIMIT_MB * MB if UPLOAD_LIMIT_MB else guild.filesize_limit

    # ------------------------------------------------------------------
    def emoji_usable(self, emoji_id: int, channel) -> bool:
        """Will Discord really draw <:name:id> in this channel? When the poster may not use an
        emoji, Discord silently turns it into plain :name: text, so a real emoji is only used
        when it will work. A webhook posts with the permissions of the @everyone role."""
        emoji = self.get_emoji(emoji_id)  # only emojis of the servers this bot is in
        guild = getattr(channel, "guild", None)
        if emoji is None or guild is None or not emoji.available or emoji.roles:
            return False
        if emoji.guild_id == guild.id:
            return True  # the server's own emojis
        poster = guild.default_role if WEBHOOK_MODE else guild.me
        return bool(channel.permissions_for(poster).external_emojis)  # emojis from another server

    def convert_emojis(self, text: str, channel) -> str:
        """FakeNitro links and [name](link) hyperlinks, and real emojis Discord would not draw ->
        real emojis (EMOJI_MODE = 0, only where they will really be drawn) or fixed-size images."""
        def image_link(emoji_id: int, name: str, animated: bool) -> str:
            ext = "gif" if animated else "webp"
            return f"https://cdn.discordapp.com/emojis/{emoji_id}.{ext}?size={EMOJI_SIZE}&name={name}"

        def real_emoji(emoji_id: int, name: str, animated: bool) -> str | None:
            if EMOJI_MODE == 0 and self.emoji_usable(emoji_id, channel):
                return f"<{'a' if animated else ''}:{name}:{emoji_id}>"
            return None

        def convert(m: re.Match) -> str:
            if m.group(2):  # [label](link): the whole hyperlink is replaced, never just a piece of it
                emoji_id, name, animated = emoji_from_url(m, 2, m.group(1))
                return real_emoji(emoji_id, name, animated) or \
                    f"[{m.group(1) or name}]({image_link(emoji_id, name, animated)})"
            if m.group(5):  # bare link
                emoji_id, name, animated = emoji_from_url(m, 5)
            else:  # <:name:id> / <a:name:id>
                animated, name, emoji_id = bool(m.group(8)), m.group(9), int(m.group(10))
            return real_emoji(emoji_id, name, animated) or image_link(emoji_id, name, animated)

        return EMOJI_ANY_RE.sub(convert, text)

    def defuse_bot_mentions(self, text: str) -> str:
        """BOT_PINGABLE = 0: a mention of this bot (<@id> or <@!id>) becomes plain text in the
        copy, so it does not show as a clickable @mention."""
        if BOT_PINGABLE:
            return text
        plain = "@" + discord.utils.escape_markdown(self.user.display_name)
        return re.sub(rf"<@!?{self.user.id}>", lambda _m: plain, text)

    # ------------------------------------------------------------------
    async def build_reply(self, msg: discord.Message):
        """Returns (reply line, allowed mentions, native reference)."""
        if msg.type != discord.MessageType.reply or not msg.reference or not msg.reference.message_id:
            return None, NO_MENTIONS, None

        reference = None
        if not WEBHOOK_MODE:
            # Anonymous mode: also use Discord's native reply (without pinging the bot)
            reference = discord.MessageReference(
                message_id=msg.reference.message_id,
                channel_id=msg.reference.channel_id,
                guild_id=msg.reference.guild_id,
                fail_if_not_exists=False,
            )

        ref = msg.reference.resolved
        if ref is None:
            try:
                ref = await msg.channel.fetch_message(msg.reference.message_id)
            except discord.HTTPException:
                ref = None
        if not isinstance(ref, discord.Message):
            # The answered message no longer exists. Copies belong to the bot, so only the bot or
            # a member with Manage Messages could have deleted it. "Replied to" is dropped.
            return f"{REPLY_PREFIX} {T['original_deleted']}", NO_MENTIONS, None

        # Who really wrote the answered message?
        author_id = handle = display = None
        known = self.authors.get(ref.id)
        if known:
            author_id, handle = known
        elif ref.webhook_id is None and not ref.author.bot:
            author_id, handle = ref.author.id, ref.author.name   # a person who never went through the bot
        else:
            display = ref.author.display_name                    # a relayed copy from before a restart

        who = None
        mentions = NO_MENTIONS
        if PRIVACY_MODE == DISCREET:
            # Plain text, so nobody is pinged: "@username"
            if handle:
                who = "@" + discord.utils.escape_markdown(handle)
            elif display:
                who = discord.utils.escape_markdown(display)
        elif PRIVACY_MODE == NORMAL:
            if author_id:
                who = f"<@{author_id}>"
                if author_id != msg.author.id:  # replying to yourself does not ping you
                    mentions = discord.AllowedMentions(
                        everyone=False, roles=False, replied_user=False,
                        users=[discord.Object(id=author_id)],  # only that one person
                    )
            elif display:
                who = discord.utils.escape_markdown(display)
        # ANONYMOUS: nobody is named

        # "Replied to" is the hyperlink. The <> stop Discord from turning it into a channel chip.
        line = f"{REPLY_PREFIX} [{T['replied_to']}](<{ref.jump_url}>)"
        preview = None
        if SHOW_PREVIEW:
            label, is_text, direct = build_preview(ref)
            if is_text:
                preview = label                      # written text: plain, no link
            else:                                    # Image, GIF, Video, File, Embed...: hyperlink
                target = direct if (PREVIEW_LINK_TARGET == 1 and direct) else ref.jump_url
                preview = f"[{label}](<{target}>)"
        extra = " · ".join(p for p in (who, preview) if p)
        if extra:
            line += " " + extra
        return line, mentions, reference

    # ------------------------------------------------------------------
    async def relay(self, msg: discord.Message) -> None:
        text = msg.content
        attachments = list(msg.attachments)

        # Forwarded messages: take the content of the original
        for snap in getattr(msg, "message_snapshots", None) or []:
            if snap.content:
                text = f"{text}\n{snap.content}".strip()
            attachments.extend(snap.attachments)

        # Files above the limit cannot be uploaded: they are reported afterwards
        limit = self.upload_limit(msg.guild)
        too_big = sum(1 for a in attachments if a.size > limit)
        attachments = [a for a in attachments if a.size <= limit]

        # Download everything BEFORE deleting (links stop working once the message is gone)
        failed = 0
        files: list[tuple[discord.Attachment, bytes]] = []
        results = await asyncio.gather(*(a.read() for a in attachments), return_exceptions=True)
        for attachment, data in zip(attachments, results):
            if isinstance(data, BaseException):
                print(f"[WARN] could not download {attachment.filename}: {data!r}")
                failed += 1
            else:
                files.append((attachment, data))

        stickers = list(msg.stickers)
        if WEBHOOK_MODE and stickers:
            # Webhooks cannot send stickers: send the sticker image link instead
            text = "\n".join([text, *(s.url for s in stickers)]).strip()
            stickers = []

        text = fix_x_links(self.convert_emojis(text, msg.channel))
        text = self.defuse_bot_mentions(text)
        line, mentions, reference = await self.build_reply(msg)

        has_content = bool(text.strip() or files or stickers)
        if not has_content and not (too_big or failed):
            return  # nothing to relay (poll, empty message...): leave it as it is
        if line:
            text = f"{line}\n{text}" if text.strip() else line

        # Build the messages: text in pieces of 2000, files in groups of 10
        parts: list[dict] = [{"text": piece} for piece in split_text(text)]
        groups = [files[i:i + MAX_FILES] for i in range(0, len(files), MAX_FILES)]
        if groups and parts:
            parts[-1]["files"] = groups.pop(0)
        parts.extend({"files": g} for g in groups)

        first = True
        for part in parts:
            ref = reference if first else None
            allowed = mentions if first else NO_MENTIONS
            content, group = part.get("text"), part.get("files", [])
            try:
                self.remember(await self.send_one(msg, content, group, ref, allowed), msg.author)
            except discord.HTTPException as err:
                if err.status != 413 or not group:
                    raise
                # Discord refused the package for its size: send text and files one by one
                if content:
                    self.remember(await self.send_one(msg, content, [], ref, allowed), msg.author)
                    ref, allowed = None, NO_MENTIONS
                for pair in group:
                    try:
                        self.remember(await self.send_one(msg, None, [pair], ref, allowed), msg.author)
                        ref, allowed = None, NO_MENTIONS
                    except discord.HTTPException as err2:
                        if err2.status != 413:
                            raise
                        too_big += 1
            first = False

        if stickers:  # only reached in Anonymous mode
            ref = reference if first else None
            try:
                sent = await msg.channel.send(stickers=stickers, reference=ref,
                                              mention_author=False, allowed_mentions=NO_MENTIONS)
            except discord.HTTPException:
                # Sticker from a server the bot cannot use: send its image instead
                sent = await msg.channel.send("\n".join(s.url for s in stickers), reference=ref,
                                              mention_author=False, allowed_mentions=NO_MENTIONS)
            self.remember(sent, msg.author)

        # Delete the original, even if some file could not be re-uploaded
        if DELETE_ORIGINALS:
            try:
                await msg.delete()
            except discord.NotFound:
                pass  # already deleted by the user

        # Notices (no mentions, they delete themselves)
        notices = []
        if too_big:
            template = T["too_big_one"] if too_big == 1 else T["too_big_many"]
            notices.append(template.format(n=too_big, mb=limit // MB))
        if failed:
            notices.append(T["file_failed"])
        if notices:
            await self.notify(msg.channel, "\n".join(notices))

    # ------------------------------------------------------------------
    async def get_webhook(self, channel: discord.TextChannel,
                          author: discord.abc.User) -> discord.Webhook:
        """One webhook per person and channel. The photo is UPLOADED to the webhook as its own
        image (not passed as a link), which is the way Discord always displays correctly."""
        if channel.id not in self.webhooks:
            self.webhooks[channel.id] = {
                w.name: w for w in await channel.webhooks()
                if w.user and w.user.id == self.user.id and w.token and w.name.startswith("relay-")
            }
        mine = self.webhooks[channel.id]          # name -> webhook, oldest first
        name = f"relay-{author.id}"
        key = (channel.id, author.id)
        photo = author.display_avatar.replace(size=256, format="png")
        webhook = mine.get(name)

        if webhook is not None and self.photos.get(key) == photo.key:
            mine[name] = mine.pop(name)           # mark as most recently used
            return webhook

        data = await photo.read()
        if DEBUG:
            print(f"[DEBUG] uploading photo of {author.display_name} ({len(data)} bytes)")
        if webhook is None:
            if len(mine) >= 14:                   # Discord allows 15 webhooks per channel
                oldest = next(iter(mine))
                await mine.pop(oldest).delete()
            webhook = await channel.create_webhook(name=name, avatar=data)
        else:
            webhook = await webhook.edit(avatar=data)
            mine.pop(name, None)
        mine[name] = webhook
        self.photos[key] = photo.key
        return webhook

    async def send_one(self, msg: discord.Message, content: str | None, files: list,
                       reference: discord.MessageReference | None,
                       allowed: discord.AllowedMentions) -> discord.Message:
        def kwargs() -> dict:
            # Files are rebuilt on every attempt from the downloaded bytes
            k = {"allowed_mentions": allowed}
            if content:
                k["content"] = content
            if files:
                k["files"] = [
                    discord.File(io.BytesIO(data), filename=a.filename,
                                 spoiler=a.is_spoiler(), description=a.description)
                    for a, data in files
                ]
            return k

        if WEBHOOK_MODE:
            for _ in range(2):
                webhook = await self.get_webhook(msg.channel, msg.author)
                try:
                    return await webhook.send(
                        username=webhook_username(msg.author.display_name),
                        wait=True,
                        **kwargs(),
                    )
                except discord.NotFound:
                    # Someone deleted the webhook: reload the list and try again
                    self.webhooks.pop(msg.channel.id, None)
                    self.photos.pop((msg.channel.id, msg.author.id), None)
            raise RuntimeError("could not post with the webhook")

        return await msg.channel.send(reference=reference, mention_author=False, **kwargs())


if __name__ == "__main__":
    validate_config()
    Relay().run(TOKEN)
