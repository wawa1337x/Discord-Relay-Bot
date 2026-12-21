<div align="center">

<img src="assets/banner.svg" alt="Discord Relay Bot" width="760">

# Discord Relay Bot

Elimina ogni messaggio pubblicato nei canali che scegli e lo ripubblica tramite l'app: anonimo, discreto o normale.

<p>
  <img alt="Python 3.15" src="https://img.shields.io/badge/Python-3.15-3776AB?logo=python&amp;logoColor=white">
  <img alt="discord.py 2.5+" src="https://img.shields.io/badge/discord.py-2.5%2B-5865F2?logo=discord&amp;logoColor=white">
  <img alt="Railway" src="https://img.shields.io/badge/Hosting-Railway-0B0D0E?logo=railway&amp;logoColor=white">
</p>

[🇪🇸 Español](README.es.md) · [🇬🇧 English](README.md) · [🇧🇷 Português](README.pt.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · **🇮🇹 Italiano**

</div>

---

- 🔒 **Tre modalità di privacy**: anonima, discreta o normale.
- 🧩 **Mantiene tutto**: risposte, immagini, GIF, file, sticker ed emoji FakeNitro.
- 🌍 **Sei lingue**, per i testi del bot e per questa guida.
- 🚂 **Hosting 24/7 su Railway** (piano gratuito), spiegato passo passo.

## Indice

- [1. Cosa fa](#1-cosa-fa)
- [2. Modalità di privacy](#2-modalità-di-privacy)
- [3. Creare e configurare il bot nel Discord Developer Portal](#3-creare-e-configurare-il-bot-nel-discord-developer-portal)
- [4. Configurare lo script](#4-configurare-lo-script)
- [5. Provarlo sul tuo PC (Windows)](#5-provarlo-sul-tuo-pc-windows)
- [6. Tenerlo acceso 24/7 su Railway](#6-tenerlo-acceso-247-su-railway)
- [7. Costi e limiti di Railway (verificato a dicembre 2026)](#7-costi-e-limiti-di-railway-verificato-a-dicembre-2026)
- [8. Aggiornare, fermare, cambiare il token](#8-aggiornare-fermare-cambiare-il-token)
- [9. Repository GitHub privato](#9-repository-github-privato)
- [10. Problemi frequenti](#10-problemi-frequenti)

## File del progetto

| File | Cos'è |
|---|---|
| `main.py` | Avviatore (gli hosting come Railway riconoscono questo nome) |
| `bot_relay.py` | Il bot. Solo il suo blocco `CONFIGURATION` va modificato |
| `requirements.txt` | Librerie (`discord.py`, `python-dotenv`) |
| `.python-version` | Versione di Python per l'hosting (3.15) |
| `.gitignore` | Tiene i tuoi segreti fuori da GitHub |
| `README.md`, `README.*.md` | Questa guida, in sei lingue |
| `assets/banner.svg` | Il banner in cima a questa guida |
| `.env` | **Il tuo token**: solo sul tuo PC, non caricarlo mai |

## 1. Cosa fa

Ogni messaggio che un membro scrive nei canali scelti viene **eliminato e ripubblicato dall'app**, quindi appare con l'etichetta `APP`. Risposte, immagini, GIF, file, sticker ed emoji FakeNitro vengono mantenuti. Se il messaggio a cui si risponde è stato eliminato, la risposta dice *"Il messaggio originale è stato eliminato"*.

```mermaid
flowchart LR
    A["👤 Un membro scrive in un canale inoltrato"] --> B["🤖 Il bot legge il messaggio"]
    B --> C["🗑️ Elimina l'originale"]
    B --> D["📨 Lo ripubblica con l'etichetta APP"]
```

## 2. Modalità di privacy

Si sceglie con l'opzione `PRIVACY_MODE`:

| Modalità | Nome | Cosa vedono i membri |
|:---:|---|---|
| `0` | **Anonima** | Tutto appare con nome e foto del bot. Nessuno viene nominato. |
| `1` | **Discreta** | Appare con nome e foto di chi ha scritto (webhook). Le risposte mostrano il suo `@username` come testo, **senza notifica**. |
| `2` | **Normale** | Come la discreta, ma la risposta menziona la persona e **la notifica**. |

> [!IMPORTANT]
> Questo nasconde agli altri membri chi ha scritto cosa, ma **non** impedisce le segnalazioni. Chiunque può segnalare i messaggi dell'app e Discord vede comunque chi ha scritto l'originale e chi gestisce l'app. Rispetta i [Termini di Servizio](https://discord.com/tos) e le [Linee guida della community](https://discord.com/guidelines) di Discord.

## 3. Creare e configurare il bot nel Discord Developer Portal

Tutto si fa su <https://discord.com/developers/applications>.

> [!WARNING]
> Il **token** del bot è una password. Non condividerlo, non scriverlo nel codice e non caricare mai il tuo file `.env`.

1. Clicca **New Application**, dai un nome (non può contenere "discord"), accetta i termini e clicca **Create**.
2. In **General Information** copia l'**Application ID**. Ti servirà per il link di invito.
3. Apri la scheda **Bot**. Qui puoi cambiare nome e immagine: è ciò che si vede in modalità Anonima.
4. Sotto **Token** clicca **Reset Token**, conferma (può chiedere il codice 2FA) e copia il token. Viene mostrato **una** sola volta, quindi conservalo in un posto sicuro. Se trapela, ripeti questo passaggio: il vecchio smette di funzionare.
5. Sempre nella scheda **Bot**, scorri fino a **Privileged Gateway Intents**, attiva **Message Content Intent** e clicca **Save Changes**. Senza questo il bot non può leggere i messaggi. *Presence* e *Server Members* non servono.
6. Rendilo privato (così solo tu puoi aggiungerlo ai server), **in quest'ordine**:
   1. Scheda **Installation** → *Install Link* = **None** → salva.
   2. Scheda **Bot** → **disattiva** *Public Bot* → salva.

   Nell'ordine inverso compare l'errore *"Private application cannot have a default authorization link"*. Lascia *Requires OAuth2 Code Grant* **disattivato**.
7. Invitalo nel tuo server aprendo questo link (sostituisci `TUO_APPLICATION_ID`):

   ```text
   https://discord.com/oauth2/authorize?client_id=TUO_APPLICATION_ID&scope=bot&permissions=137976212480
   ```

   Scegli il server (serve **Gestisci server**) e clicca **Autorizza**. Quel numero include già i permessi: Visualizza canali, Invia messaggi, Gestisci messaggi, Incorpora link, Allega file, Leggi la cronologia, Usa emoji esterne, Usa sticker esterni e Gestisci webhook. Nota: il calcolatore *Bot Permissions* del portale calcola solo il numero; i permessi reali li dà questo link.
8. Controlla il canale: clic destro sul canale → **Modifica canale** → **Permessi** e verifica che il bot abbia quei permessi (nei canali privati devi aggiungere il bot a mano).
9. Copia l'ID del canale: **Impostazioni utente** → **Avanzate** → attiva **Modalità sviluppatore**; poi clic destro sul canale → **Copia ID canale**.

## 4. Configurare lo script

Apri `bot_relay.py` e modifica **solo** il blocco `CONFIGURATION`. Tutte le opzioni sono numeri (il token e i nomi del bot sono le uniche eccezioni).

| Opzione | Valori | Cosa fa |
|---|---|---|
| `CHANNELS` | `[123456789012345678]` | ID dei canali (più canali: `[1, 2]`) |
| `LANGUAGE` | da `0` a `5` | Lingua dei testi del bot: `0` Español, `1` English, `2` Português, `3` Français, `4` Deutsch, `5` Italiano |
| `PRIVACY_MODE` | `0` `1` `2` | `0` Anonima, `1` Discreta, `2` Normale |
| `RELAY_OTHER_BOTS` | `0` `1` | `0` ignora gli altri bot, `1` inoltrali anche |
| `DELETE_ORIGINALS` | `1` `0` | `1` elimina l'originale, `0` conservalo (per i test) |
| `NOTICE_SECONDS` | numero | Secondi di durata di un avviso (`0` = resta). Default `15` |
| `UPLOAD_LIMIT_MB` | numero | MB massimi per file. `0` = automatico dal server |
| `SHOW_PREVIEW` | `1` `0` | `1` mostra l'anteprima del messaggio citato, `0` no |
| `PREVIEW_MAX_CHARS` | da `10` a `200` | Lunghezza massima dell'anteprima |
| `PREVIEW_LINK_TARGET` | `0` `1` | `0` le etichette (Immagine, GIF...) aprono il messaggio, `1` file/link |
| `EMOJI_MODE` | `0` `1` | `0` emoji vere di Discord, `1` immagine a dimensione fissa |
| `EMOJI_SIZE` | numero | Dimensione in px delle emoji in modalità `1` (`48` default) |
| `BOT_STATUS` | `0` `1` | `0` online, `1` mostrato come offline |
| `BOT_USERNAME` | testo | Nome utente del bot, con o senza il `#1234`. Lo script lo applica (`""` = non toccarlo) |
| `BOT_DISPLAY_NAME` | testo | Nome visualizzato. Solo verificato, si cambia nel portale (`""` = non verificare) |
| `BOT_PINGABLE` | `0` `1` | `0` le menzioni al bot diventano testo semplice, `1` le lascia come sono |
| `NOTIFY_REACTIONS` | `0` `1` | `0` disattivato, `1` messaggio privato all'autore quando reagiscono al suo file o embed (raggruppato) |
| `FIX_X_LINKS` | `0` `1` `2` | `0` non toccare i link, `1` x.com/twitter.com a fixupx.com, `2` a fxtwitter.com |
| `DEBUG` | `0` `1` | `1` mostra informazioni extra nella console |
| `TOKEN` | n/a | **Non** scriverlo nel file: usa la variabile d'ambiente `DISCORD_TOKEN` (`.env` sul tuo PC, *Variables* su Railway) |

Se un valore non è valido, il bot non parte e ti dice quale correggere.

### Nomi del bot: nome utente e nome visualizzato

Un bot ha due nomi, conservati in posti diversi:

- **Nome utente** (Developer Portal → *Bot* → *Username*, mostrato come `Nome#1234`). Lo script **può** cambiarlo: con `BOT_USERNAME = "Il Mio Bot Relay"` rinomina il bot all'avvio se i nomi sono diversi (Discord limita la frequenza con cui un bot può essere rinominato). Il `#1234` lo sceglie Discord, quindi se lo scrivi viene solo verificato.
- **Nome visualizzato** (*General Information* → *Name*). L'API di Discord non permette a un bot di cambiarlo, quindi si fa solo dal portale. Con `BOT_DISPLAY_NAME` lo script si limita a verificarlo e ti dice cosa correggere.

All'avvio la console mostra entrambi i nomi e avvisa se il bot ha un **nickname del server**, che nasconde entrambi i nomi dentro quel server. Se i nomi sono giusti ma Discord mostra ancora quello vecchio, ricarica l'app (`Ctrl+R` su desktop; chiudi e riapri l'app su mobile).

### Menzioni al bot

Discord non ha un'opzione per rendere un membro non menzionabile. Con `BOT_PINGABLE = 0`, una menzione al bot dentro un messaggio viene inoltrata come testo semplice. Per toglierlo dall'elenco delle `@` negli altri canali, disattiva **Visualizza canali** nel suo ruolo (Impostazioni server → Ruoli) e consenti **Visualizza canale** solo nei canali inoltrati.

### Avvisi di reazioni

Quando qualcuno reagisce a un messaggio inoltrato, Discord avvisa l'autore di quel messaggio, e quell'autore è il bot (o il suo webhook), non la persona che lo ha scritto. Un bot non può inviare una notifica senza inviare un messaggio, quindi con `NOTIFY_REACTIONS = 1` l'autore reale riceve **un messaggio privato (DM)** quando qualcuno reagisce a un messaggio inoltrato con **file o embed**. Nel canale non viene pubblicato nulla.

- Le reazioni che arrivano entro 30 secondi vengono raggruppate nello stesso DM.
- Gli autori che hanno chiuso i DM vengono saltati.
- Il bot sa chi ha scritto cosa solo da quando è partito, quindi le reazioni a messaggi inoltrati prima di un riavvio non vengono segnalate.
- È disattivato di default (`0`).

## 5. Provarlo sul tuo PC (Windows)

1. Installa Python 3.15. Se `py` risponde `No installed Python found!`, esegui questo e apri un nuovo PowerShell:

   ```powershell
   winget install 9NQ7512CXL7T
   py install 3.15
   ```

2. In PowerShell, vai nella cartella del progetto:

   ```powershell
   cd C:\percorso\della\cartella
   ```

3. Installa le librerie:

   ```powershell
   py -m pip install -r requirements.txt
   ```

4. Crea il file `.env` con il tuo token (una sola riga):

   ```powershell
   Set-Content -Path .env -Value "DISCORD_TOKEN=INCOLLA_IL_TOKEN" -Encoding ascii
   ```

5. Avvialo:

   ```powershell
   py main.py
   ```

   Deve comparire `>> Connected as ...`. Scrivi qualcosa nel canale.
6. Per fermarlo, premi `Ctrl` + `C` in quella finestra.

## 6. Tenerlo acceso 24/7 su Railway

Railway esegue il progetto da un repository GitHub (può essere privato; vedi la sezione [9](#9-repository-github-privato)). Sito: <https://railway.com>.

1. Carica il progetto in un repository GitHub (sezione [9](#9-repository-github-privato)). Nella **radice** devono esserci: `main.py`, `bot_relay.py`, `requirements.txt` e `.python-version`. **Non** caricare **mai** il `.env` e non scrivere il token nel codice.
2. Vai su <https://railway.com> e clicca **Login** → **Login with GitHub**. (Il piano gratuito e la prova non chiedono la carta.)
3. Nel pannello clicca **New Project** → **Deploy from GitHub repo**. Se il tuo repo privato non compare, clicca **Configure GitHub App**, dai accesso a quel repository e torna. Scegli il repository.
4. Railway lo costruisce da solo (rileva Python da `requirements.txt` e avvia `main.py`). Il primo tentativo **fallisce** con `TOKEN is missing`: è normale, manca ancora il token.
5. Clicca il servizio → scheda **Variables** → **New Variable**:

   ```text
   Nome:   DISCORD_TOKEN
   Valore: (il tuo token)
   ```

   Aggiungila e clicca **Deploy** per applicare la modifica.
6. Nella scheda **Settings** del servizio:
   - **Restart Policy**: scegli **Always** per riavviarlo se si blocca.
   - Non generare alcun dominio: il bot non è un sito web e non ha bisogno di una porta.
   - (Facoltativo) **Custom Start Command**: `python bot_relay.py`
   - Lascia **Serverless** (App Sleeping) **disattivato**.
7. Apri **Deployments** → l'ultimo deploy → **View Logs**. Deve comparire `>> Connected as ...`. Prova nel canale.
8. Per aggiornare: modifica il codice, fai `git push` e Railway rifà il deploy da solo.

> [!NOTE]
> **Serve un `keepalive.py`? No.** Un bot Discord mantiene una connessione permanente con Discord e Railway la conta come attività. La sospensione automatica (*Serverless*) avviene solo se la attivi **tu**. Un keepalive serve solo sugli hosting che mettono a dormire i servizi web senza visite.

## 7. Costi e limiti di Railway (verificato a dicembre 2026)

- **Piano Free**: 0 USD/mese con 5 USD di credito d'uso al mese, fino a 0,5 GB e 1 vCPU per servizio, senza carta.
- **Hobby**: 5 USD/mese (include 5 USD d'uso). Fatturazione a consumo (memoria e CPU al secondo). Richiede la carta.
- Se il credito finisce, i deploy vengono fermati.
- Un bot così usa poca memoria e dovrebbe starci nel credito, ma controlla la scheda **Usage** di Railway.
- Se il tuo server ha boost (file da 50-100 MB), i file passano dalla memoria durante l'inoltro: imposta `UPLOAD_LIMIT_MB = 25`.

> [!NOTE]
> I piani cambiano: verifica su <https://railway.com/pricing>.

## 8. Aggiornare, fermare, cambiare il token

- **Aggiornare**: modifica, `git push`. Il deploy è automatico.
- **Fermare**: in Railway, servizio → **Settings** → elimina il servizio, oppure in **Deployments** usa **Remove** sul deploy attivo.
- **Token trapelato**: Developer Portal → **Bot** → **Reset Token**, e metti il nuovo in *Variables* → `DISCORD_TOKEN` (o nel `.env`).

## 9. Repository GitHub privato

1. Installa Git (`winget install Git.Git`) e, se vuoi, GitHub CLI (`winget install GitHub.cli`, poi `gh auth login`).
2. Nella cartella del progetto:

   ```powershell
   git init
   git add .
   git commit -m "Discord relay bot"
   git branch -M main
   gh repo create discord-relay-bot --private --source . --push
   ```

   Senza GitHub CLI: crea il repo **Private** su github.com e usa `git remote add origin URL` e `git push -u origin main`.
3. Prima di caricare, esegui `git status`: il `.env` **non** deve comparire (il file `.gitignore` lo esclude già). Un repository privato non è un posto sicuro per i token.

> [!CAUTION]
> Un token caricato una volta resta nella cronologia di Git anche se poi elimini il file. Se succede, reimposta subito il token nel Developer Portal e cambia ogni altra credenziale che era nel file.

## 10. Problemi frequenti

| Problema | Cosa fare |
|---|---|
| `Configuration errors` | Correggi i valori elencati (canale d'esempio, token mancante, numeri fuori intervallo). |
| Connesso ma non fa nulla | Manca *Message Content Intent*, l'ID del canale è sbagliato o il bot non ha permessi in quel canale. |
| `PrivilegedIntentsRequired` | Attiva *Message Content Intent* (passaggio 5 della sezione [3](#3-creare-e-configurare-il-bot-nel-discord-developer-portal)). |
| `Improper token passed` | Token copiato male o reimpostato. Generane un altro. |
| `403` / *Missing Permissions* | Mancano *Gestisci messaggi* o *Gestisci webhook* nel canale o nel ruolo del bot. |
| Compare il logo di Discord invece della foto | Mancano i permessi webhook o lo script è una versione vecchia. |
| Non parte su Railway (`No start command`) | Verifica che `main.py` sia nella **radice** del repository, oppure imposta *Custom Start Command*. |
| `ModuleNotFoundError` | `requirements.txt` deve essere nella radice. |
| La build di Railway fallisce installando Python | Python 3.15 è molto recente. In *Variables* aggiungi `RAILPACK_PYTHON_VERSION` = `3.14` (oppure scrivi `3.14` in `.python-version`) e rifai il deploy. |
| Massimo 15 webhook per canale | Il bot elimina da solo il più vecchio. |
| Dopo un riavvio, le risposte a messaggi copiati prima mostrano il nome invece dell'`@username` | Il bot lo ricorda solo mentre è acceso. |
| Non funziona nei thread né nei forum | Solo nei normali canali di testo. |

---

<div align="center">

[⬆ Torna su](#discord-relay-bot)

[🇪🇸 Español](README.es.md) · [🇬🇧 English](README.md) · [🇧🇷 Português](README.pt.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · **🇮🇹 Italiano**

</div>
