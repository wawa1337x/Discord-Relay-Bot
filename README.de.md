<div align="center">

<img src="assets/banner.svg" alt="Discord Relay Bot" width="760">

# Discord Relay Bot

Löscht jede Nachricht, die in den gewählten Kanälen gepostet wird, und postet sie über die App neu: anonym, diskret oder normal.

<p>
  <img alt="Python 3.15" src="https://img.shields.io/badge/Python-3.15-3776AB?logo=python&amp;logoColor=white">
  <img alt="discord.py 2.5+" src="https://img.shields.io/badge/discord.py-2.5%2B-5865F2?logo=discord&amp;logoColor=white">
  <img alt="Railway" src="https://img.shields.io/badge/Hosting-Railway-0B0D0E?logo=railway&amp;logoColor=white">
</p>

[🇪🇸 Español](README.es.md) · [🇬🇧 English](README.md) · [🇧🇷 Português](README.pt.md) · [🇫🇷 Français](README.fr.md) · **🇩🇪 Deutsch** · [🇮🇹 Italiano](README.it.md)

</div>

---

- 🔒 **Drei Privatsphäre-Modi**: anonym, diskret oder normal.
- 🧩 **Alles bleibt erhalten**: Antworten, Bilder, GIFs, Dateien, Sticker und FakeNitro-Emojis.
- 🌍 **Sechs Sprachen**, für die Texte des Bots und für diese Anleitung.
- 🚂 **24/7-Betrieb auf Railway** (kostenloser Tarif), Schritt für Schritt erklärt.

## Inhalt

- [1. Was es macht](#1-was-es-macht)
- [2. Privatsphäre-Modi](#2-privatsphäre-modi)
- [3. Den Bot im Discord Developer Portal erstellen und einrichten](#3-den-bot-im-discord-developer-portal-erstellen-und-einrichten)
- [4. Das Skript einrichten](#4-das-skript-einrichten)
- [5. Auf deinem PC testen (Windows)](#5-auf-deinem-pc-testen-windows)
- [6. 24/7 auf Railway betreiben](#6-247-auf-railway-betreiben)
- [7. Kosten und Limits von Railway (geprüft im Dezember 2026)](#7-kosten-und-limits-von-railway-geprüft-im-dezember-2026)
- [8. Aktualisieren, stoppen, Token wechseln](#8-aktualisieren-stoppen-token-wechseln)
- [9. Privates GitHub-Repository](#9-privates-github-repository)
- [10. Häufige Probleme](#10-häufige-probleme)

## Projektdateien

| Datei | Wozu |
|---|---|
| `main.py` | Starter (Hoster wie Railway erkennen diesen Namen) |
| `bot_relay.py` | Der Bot. Nur sein Block `CONFIGURATION` wird bearbeitet |
| `requirements.txt` | Bibliotheken (`discord.py`, `python-dotenv`) |
| `.python-version` | Python-Version für den Hoster (3.15) |
| `.gitignore` | Hält deine Geheimnisse aus GitHub heraus |
| `README.md`, `README.*.md` | Diese Anleitung, in sechs Sprachen |
| `assets/banner.svg` | Das Banner oben in dieser Anleitung |
| `.env` | **Dein Token**: nur auf deinem PC, niemals hochladen |

## 1. Was es macht

Jede Nachricht, die ein Mitglied in den gewählten Kanälen schreibt, wird **gelöscht und von der App neu gepostet**, erscheint also mit dem `APP`-Tag. Antworten, Bilder, GIFs, Dateien, Sticker und FakeNitro-Emojis bleiben erhalten. Wurde die beantwortete Nachricht gelöscht, steht in der Antwort *"Die ursprüngliche Nachricht wurde gelöscht"*.

```mermaid
flowchart LR
    A["👤 Ein Mitglied schreibt in einem weitergeleiteten Kanal"] --> B["🤖 Der Bot liest die Nachricht"]
    B --> C["🗑️ Er löscht das Original"]
    B --> D["📨 Er postet sie mit dem APP-Tag neu"]
```

## 2. Privatsphäre-Modi

Wird mit der Option `PRIVACY_MODE` gewählt:

| Modus | Name | Was Mitglieder sehen |
|:---:|---|---|
| `0` | **Anonym** | Alles erscheint mit Namen und Bild des Bots. Niemand wird genannt. |
| `1` | **Diskret** | Erscheint mit Namen und Bild des Absenders (Webhook). Antworten zeigen den `@username` als Text, **ohne Benachrichtigung**. |
| `2` | **Normal** | Wie Diskret, aber die Antwort erwähnt die Person und **benachrichtigt** sie. |

> [!IMPORTANT]
> Das verbirgt vor anderen Mitgliedern, wer was geschrieben hat, verhindert aber **keine** Meldungen. Jeder kann Nachrichten der App melden, und Discord sieht weiterhin, wer das Original geschrieben hat und wer die App betreibt. Halte dich an die [Nutzungsbedingungen](https://discord.com/tos) und die [Community-Richtlinien](https://discord.com/guidelines) von Discord.

## 3. Den Bot im Discord Developer Portal erstellen und einrichten

Alles geschieht auf <https://discord.com/developers/applications>.

> [!WARNING]
> Der **Token** des Bots ist ein Passwort. Gib ihn nie weiter, schreibe ihn nie in den Code und lade deine `.env`-Datei nie hoch.

1. Klicke auf **New Application**, vergib einen Namen (er darf nicht "discord" enthalten), akzeptiere die Bedingungen und klicke **Create**.
2. Kopiere unter **General Information** die **Application ID**. Du brauchst sie für den Einladungslink.
3. Öffne den Tab **Bot**. Hier kannst du Namen und Bild ändern: Das sieht man im anonymen Modus.
4. Klicke unter **Token** auf **Reset Token**, bestätige (evtl. wird der 2FA-Code verlangt) und kopiere den Token. Er wird nur **einmal** angezeigt, bewahre ihn also sicher auf. Falls er je durchsickert, wiederhole diesen Schritt: Der alte Token funktioniert dann nicht mehr.
5. Scrolle im Tab **Bot** zu **Privileged Gateway Intents**, aktiviere **Message Content Intent** und klicke **Save Changes**. Ohne das kann der Bot keine Nachrichten lesen. *Presence* und *Server Members* sind nicht nötig.
6. Mache ihn privat (damit nur du ihn zu Servern hinzufügen kannst), **in dieser Reihenfolge**:
   1. Tab **Installation** → *Install Link* = **None** → speichern.
   2. Tab **Bot** → *Public Bot* **ausschalten** → speichern.

   In umgekehrter Reihenfolge erscheint der Fehler *"Private application cannot have a default authorization link"*. *Requires OAuth2 Code Grant* bleibt **aus**.
7. Lade ihn auf deinen Server ein, indem du diesen Link öffnest (ersetze `DEINE_APPLICATION_ID`):

   ```text
   https://discord.com/oauth2/authorize?client_id=DEINE_APPLICATION_ID&scope=bot&permissions=137976212480
   ```

   Wähle den Server (du brauchst **Server verwalten**) und klicke **Autorisieren**. Die Zahl enthält bereits die Berechtigungen: Kanäle ansehen, Nachrichten senden, Nachrichten verwalten, Links einbetten, Dateien anhängen, Nachrichtenverlauf anzeigen, Externe Emojis nutzen, Externe Sticker nutzen und Webhooks verwalten. Hinweis: Der *Bot Permissions*-Rechner im Portal berechnet nur die Zahl; die echten Berechtigungen vergibt dieser Link.
8. Prüfe den Kanal: Rechtsklick auf den Kanal → **Kanal bearbeiten** → **Berechtigungen** und kontrolliere, dass der Bot diese Rechte hat (in privaten Kanälen musst du den Bot von Hand hinzufügen).
9. Kopiere die Kanal-ID: **Benutzereinstellungen** → **Erweitert** → **Entwicklermodus** aktivieren; dann Rechtsklick auf den Kanal → **Kanal-ID kopieren**.

## 4. Das Skript einrichten

Öffne `bot_relay.py` und ändere **nur** den Block `CONFIGURATION`. Alle Optionen sind Zahlen (nur der Token und die Bot-Namen sind Ausnahmen).

| Option | Werte | Was sie tut |
|---|---|---|
| `CHANNELS` | `[123456789012345678]` | Kanal-IDs (mehrere: `[1, 2]`) |
| `LANGUAGE` | `0` bis `5` | Sprache der Bot-Texte: `0` Español, `1` English, `2` Português, `3` Français, `4` Deutsch, `5` Italiano |
| `PRIVACY_MODE` | `0` `1` `2` | `0` Anonym, `1` Diskret, `2` Normal |
| `RELAY_OTHER_BOTS` | `0` `1` | `0` andere Bots ignorieren, `1` auch sie weiterleiten |
| `DELETE_ORIGINALS` | `1` `0` | `1` Original löschen, `0` behalten (zum Testen) |
| `NOTICE_SECONDS` | Zahl | Sekunden, die ein Hinweis bleibt (`0` = bleibt). Standard `15` |
| `UPLOAD_LIMIT_MB` | Zahl | Max. MB pro Datei. `0` = automatisch laut Server |
| `SHOW_PREVIEW` | `1` `0` | `1` zeigt Vorschau der beantworteten Nachricht, `0` nicht |
| `PREVIEW_MAX_CHARS` | `10` bis `200` | Maximale Länge der Vorschau |
| `PREVIEW_LINK_TARGET` | `0` `1` | `0` Bezeichnungen (Bild, GIF...) öffnen die Nachricht, `1` Datei/Link |
| `EMOJI_MODE` | `0` `1` | `0` echte Discord-Emojis, `1` Bild fester Größe |
| `EMOJI_SIZE` | Zahl | Emoji-Größe in px im Modus `1` (Standard `48`) |
| `BOT_STATUS` | `0` `1` | `0` online, `1` als offline angezeigt |
| `BOT_USERNAME` | Text | Benutzername des Bots, mit oder ohne `#1234`. Das Skript wendet ihn an (`""` = nicht ändern) |
| `BOT_DISPLAY_NAME` | Text | Anzeigename. Wird nur geprüft, im Portal ändern (`""` = nicht prüfen) |
| `BOT_PINGABLE` | `0` `1` | `0` Erwähnungen des Bots werden zu einfachem Text, `1` unverändert lassen |
| `NOTIFY_REACTIONS` | `0` `1` | `0` aus, `1` Privatnachricht an den Autor, wenn jemand auf seine Datei oder sein Embed reagiert (gebündelt) |
| `FIX_X_LINKS` | `0` `1` `2` | `0` Links nicht ändern, `1` x.com/twitter.com zu fixupx.com, `2` zu fxtwitter.com |
| `DEBUG` | `0` `1` | `1` gibt zusätzliche Infos in der Konsole aus |
| `TOKEN` | n/a | **Nicht** in die Datei schreiben: nutze die Umgebungsvariable `DISCORD_TOKEN` (`.env` auf deinem PC, *Variables* auf Railway) |

Bei einem ungültigen Wert startet der Bot nicht und nennt dir den Fehler.

### Bot-Namen: Benutzername und Anzeigename

Ein Bot hat zwei Namen, die an verschiedenen Stellen gespeichert sind:

- **Benutzername** (Developer Portal → *Bot* → *Username*, angezeigt als `Name#1234`). Das Skript **kann** ihn ändern: Mit `BOT_USERNAME = "Mein Relay-Bot"` benennt es den Bot beim Start um, wenn die Namen abweichen (Discord begrenzt, wie oft ein Bot umbenannt werden darf). Die `#1234` wählt Discord aus; schreibst du sie hin, wird sie nur geprüft.
- **Anzeigename** (*General Information* → *Name*). Die Discord-API erlaubt einem Bot nicht, ihn zu ändern, das geht nur im Portal. Mit `BOT_DISPLAY_NAME` prüft das Skript ihn nur und sagt dir, was zu korrigieren ist.

Beim Start gibt die Konsole beide Namen aus und warnt, wenn der Bot einen **Server-Spitznamen** hat, der beide Namen innerhalb dieses Servers verdeckt. Stimmen die Namen, aber Discord zeigt noch den alten, lade die App neu (`Strg+R` am Desktop; am Handy die App schließen und neu öffnen).

### Erwähnungen des Bots

Discord hat keinen Schalter, der ein Mitglied unerwähnbar macht. Mit `BOT_PINGABLE = 0` wird eine Erwähnung des Bots in einer Nachricht als einfacher Text weitergeleitet. Um den Bot in anderen Kanälen aus der `@`-Liste zu nehmen, schalte in seiner Rolle **Kanäle ansehen** aus (Servereinstellungen → Rollen) und erlaube **Kanal ansehen** nur in den weitergeleiteten Kanälen.

### Hinweise bei Reaktionen

Wenn jemand auf eine weitergeleitete Nachricht reagiert, benachrichtigt Discord den Autor dieser Nachricht, und dieser Autor ist der Bot (oder sein Webhook), nicht die Person, die sie geschrieben hat. Ein Bot kann keine Benachrichtigung senden, ohne eine Nachricht zu senden. Mit `NOTIFY_REACTIONS = 1` erhält der echte Autor daher **eine Privatnachricht (DM)**, wenn jemand auf eine weitergeleitete Nachricht mit **Datei oder Embed** reagiert. Im Kanal wird nichts gepostet.

- Reaktionen, die innerhalb von 30 Sekunden eintreffen, werden in derselben DM gebündelt.
- Autoren, die ihre DMs geschlossen haben, werden übersprungen.
- Der Bot weiß erst seit seinem Start, wer was geschrieben hat; Reaktionen auf vor einem Neustart weitergeleitete Nachrichten werden nicht gemeldet.
- Standardmäßig ist es aus (`0`).

## 5. Auf deinem PC testen (Windows)

1. Installiere Python 3.15. Wenn `py` `No installed Python found!` meldet, führe dies aus und öffne eine neue PowerShell:

   ```powershell
   winget install 9NQ7512CXL7T
   py install 3.15
   ```

2. Wechsle in PowerShell in den Projektordner:

   ```powershell
   cd C:\Pfad\zum\Ordner
   ```

3. Installiere die Bibliotheken:

   ```powershell
   py -m pip install -r requirements.txt
   ```

4. Erstelle die Datei `.env` mit deinem Token (eine Zeile):

   ```powershell
   Set-Content -Path .env -Value "DISCORD_TOKEN=TOKEN_EINFUEGEN" -Encoding ascii
   ```

5. Starte:

   ```powershell
   py main.py
   ```

   Es sollte `>> Connected as ...` erscheinen. Schreibe etwas im Kanal.
6. Zum Beenden drücke `Strg` + `C` in diesem Fenster.

## 6. 24/7 auf Railway betreiben

Railway führt das Projekt aus einem GitHub-Repository aus (es kann privat sein; siehe Abschnitt [9](#9-privates-github-repository)). Website: <https://railway.com>.

1. Lade das Projekt in ein GitHub-Repository hoch (Abschnitt [9](#9-privates-github-repository)). Im **Hauptverzeichnis** müssen liegen: `main.py`, `bot_relay.py`, `requirements.txt` und `.python-version`. Lade **nie** die `.env` hoch und schreibe den Token nicht in den Code.
2. Gehe zu <https://railway.com> und klicke **Login** → **Login with GitHub**. (Der Free-Tarif und die Testphase verlangen keine Karte.)
3. Klicke im Dashboard **New Project** → **Deploy from GitHub repo**. Wenn dein privates Repo fehlt, klicke **Configure GitHub App**, gib Zugriff auf dieses Repository und komm zurück. Wähle das Repository.
4. Railway baut es selbst (erkennt Python über `requirements.txt` und startet `main.py`). Der erste Versuch **schlägt** mit `TOKEN is missing` **fehl**: Das ist normal, der Token fehlt noch.
5. Klicke den Service → Tab **Variables** → **New Variable**:

   ```text
   Name: DISCORD_TOKEN
   Wert: (dein Token)
   ```

   Füge sie hinzu und klicke **Deploy**, um die Änderung anzuwenden.
6. Im Tab **Settings** des Service:
   - **Restart Policy**: wähle **Always**, damit er nach einem Absturz neu startet.
   - Erzeuge keine Domain: Der Bot ist keine Website und braucht keinen Port.
   - (Optional) **Custom Start Command**: `python bot_relay.py`
   - Lass **Serverless** (App Sleeping) **ausgeschaltet**.
7. Öffne **Deployments** → das neueste Deployment → **View Logs**. Es sollte `>> Connected as ...` erscheinen. Teste im Kanal.
8. Zum Aktualisieren: Code ändern, `git push`, und Railway deployt selbst.

> [!NOTE]
> **Brauchst du eine `keepalive.py`? Nein.** Ein Discord-Bot hält eine dauerhafte Verbindung zu Discord, und Railway zählt das als Aktivität. Automatisches Schlafen (*Serverless*) passiert nur, wenn **du** es einschaltest. Ein Keepalive nützt nur bei Hostern, die Webdienste ohne Besucher schlafen legen.

## 7. Kosten und Limits von Railway (geprüft im Dezember 2026)

- **Free-Tarif**: 0 USD/Monat mit 5 USD Nutzungsguthaben pro Monat, bis zu 0,5 GB und 1 vCPU pro Service, ohne Karte.
- **Hobby**: 5 USD/Monat (inkl. 5 USD Nutzung). Abrechnung nach Verbrauch (Speicher und CPU pro Sekunde). Karte nötig.
- Ist das Guthaben aufgebraucht, werden Deployments gestoppt.
- Ein solcher Bot braucht wenig Speicher und sollte ins Guthaben passen, beobachte aber den Tab **Usage** bei Railway.
- Hat dein Server Boosts (Dateien mit 50-100 MB), laufen Dateien beim Weiterleiten durch den Speicher: setze `UPLOAD_LIMIT_MB = 25`.

> [!NOTE]
> Tarife ändern sich: prüfe auf <https://railway.com/pricing>.

## 8. Aktualisieren, stoppen, Token wechseln

- **Aktualisieren**: ändern, `git push`. Es wird automatisch neu deployt.
- **Stoppen**: in Railway Service → **Settings** → Service löschen, oder unter **Deployments** beim aktiven Deployment **Remove** nutzen.
- **Token geleakt**: Developer Portal → **Bot** → **Reset Token** und den neuen in *Variables* → `DISCORD_TOKEN` (oder in die `.env`) eintragen.

## 9. Privates GitHub-Repository

1. Installiere Git (`winget install Git.Git`) und, wenn du magst, die GitHub CLI (`winget install GitHub.cli`, dann `gh auth login`).
2. Im Projektordner:

   ```powershell
   git init
   git add .
   git commit -m "Discord relay bot"
   git branch -M main
   gh repo create discord-relay-bot --private --source . --push
   ```

   Ohne GitHub CLI: das **Private**-Repo auf github.com anlegen und `git remote add origin URL` und `git push -u origin main` nutzen.
3. Führe vor dem Push `git status` aus: `.env` darf **nicht** in der Liste stehen (die `.gitignore` schließt sie bereits aus). Ein privates Repository ist kein sicherer Ort für Tokens.

> [!CAUTION]
> Ein Token, der einmal committet wurde, bleibt in der Git-Historie, auch wenn du die Datei später löschst. Passiert das, setze den Token sofort im Developer Portal zurück und ändere auch alle anderen Zugangsdaten, die in der Datei standen.

## 10. Häufige Probleme

| Problem | Was tun |
|---|---|
| `Configuration errors` | Korrigiere die genannten Werte (Beispielkanal, fehlender Token, Zahlen außerhalb des Bereichs). |
| Verbunden, tut aber nichts | *Message Content Intent* ist aus, die Kanal-ID ist falsch oder der Bot hat in dem Kanal keine Rechte. |
| `PrivilegedIntentsRequired` | *Message Content Intent* aktivieren (Schritt 5 von Abschnitt [3](#3-den-bot-im-discord-developer-portal-erstellen-und-einrichten)). |
| `Improper token passed` | Token falsch kopiert oder zurückgesetzt. Erzeuge einen neuen. |
| `403` / *Missing Permissions* | *Nachrichten verwalten* oder *Webhooks verwalten* fehlt im Kanal oder in der Rolle des Bots. |
| Statt des Fotos erscheint das Discord-Logo | Webhook-Rechte fehlen oder das Skript ist eine alte Version. |
| Startet auf Railway nicht (`No start command`) | `main.py` muss im **Hauptverzeichnis** des Repositorys liegen, oder setze *Custom Start Command*. |
| `ModuleNotFoundError` | `requirements.txt` muss im Hauptverzeichnis liegen. |
| Der Railway-Build scheitert bei der Python-Installation | Python 3.15 ist sehr neu. Trage in *Variables* `RAILPACK_PYTHON_VERSION` = `3.14` ein (oder schreibe `3.14` in `.python-version`) und deploye neu. |
| Maximal 15 Webhooks pro Kanal | Der Bot löscht den ältesten selbst. |
| Nach einem Neustart zeigen Antworten auf früher kopierte Nachrichten den Namen statt des `@username` | Der Bot merkt ihn sich nur, solange er läuft. |
| Funktioniert nicht in Threads oder Foren | Nur in normalen Textkanälen. |

---

<div align="center">

[⬆ Nach oben](#discord-relay-bot)

[🇪🇸 Español](README.es.md) · [🇬🇧 English](README.md) · [🇧🇷 Português](README.pt.md) · [🇫🇷 Français](README.fr.md) · **🇩🇪 Deutsch** · [🇮🇹 Italiano](README.it.md)

</div>
