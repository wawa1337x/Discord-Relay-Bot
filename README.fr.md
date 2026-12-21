<div align="center">

<img src="assets/banner.svg" alt="Discord Relay Bot" width="760">

# Discord Relay Bot

Supprime chaque message publié dans les salons que vous choisissez et le republie via l'application : anonyme, discret ou normal.

<p>
  <img alt="Python 3.15" src="https://img.shields.io/badge/Python-3.15-3776AB?logo=python&amp;logoColor=white">
  <img alt="discord.py 2.5+" src="https://img.shields.io/badge/discord.py-2.5%2B-5865F2?logo=discord&amp;logoColor=white">
  <img alt="Railway" src="https://img.shields.io/badge/Hosting-Railway-0B0D0E?logo=railway&amp;logoColor=white">
</p>

[🇪🇸 Español](README.es.md) · [🇬🇧 English](README.md) · [🇧🇷 Português](README.pt.md) · **🇫🇷 Français** · [🇩🇪 Deutsch](README.de.md) · [🇮🇹 Italiano](README.it.md)

</div>

---

- 🔒 **Trois modes de confidentialité** : anonyme, discret ou normal.
- 🧩 **Tout est conservé** : réponses, images, GIFs, fichiers, stickers et émojis FakeNitro.
- 🌍 **Six langues**, pour les textes du bot et pour ce guide.
- 🚂 **Hébergement 24h/24 sur Railway** (offre gratuite), expliqué pas à pas.

## Sommaire

- [1. Ce que ça fait](#1-ce-que-ça-fait)
- [2. Modes de confidentialité](#2-modes-de-confidentialité)
- [3. Créer et configurer le bot dans le Discord Developer Portal](#3-créer-et-configurer-le-bot-dans-le-discord-developer-portal)
- [4. Configurer le script](#4-configurer-le-script)
- [5. L'essayer sur votre PC (Windows)](#5-lessayer-sur-votre-pc-windows)
- [6. Le faire tourner 24h/24 sur Railway](#6-le-faire-tourner-24h24-sur-railway)
- [7. Coûts et limites de Railway (vérifié en décembre 2026)](#7-coûts-et-limites-de-railway-vérifié-en-décembre-2026)
- [8. Mettre à jour, arrêter, changer le token](#8-mettre-à-jour-arrêter-changer-le-token)
- [9. Dépôt GitHub privé](#9-dépôt-github-privé)
- [10. Problèmes fréquents](#10-problèmes-fréquents)

## Fichiers du projet

| Fichier | Rôle |
|---|---|
| `main.py` | Lanceur (les hébergeurs comme Railway détectent ce nom) |
| `bot_relay.py` | Le bot. Son bloc `CONFIGURATION` est la seule chose à modifier |
| `requirements.txt` | Bibliothèques (`discord.py`, `python-dotenv`) |
| `.python-version` | Version de Python pour l'hébergeur (3.15) |
| `.gitignore` | Garde vos secrets hors de GitHub |
| `README.md`, `README.*.md` | Ce guide, en six langues |
| `assets/banner.svg` | La bannière en haut de ce guide |
| `.env` | **Votre token** : uniquement sur votre PC, ne l'envoyez jamais |

## 1. Ce que ça fait

Chaque message qu'un membre écrit dans les salons choisis est **supprimé puis republié par l'application**, il apparaît donc avec l'étiquette `APP`. Les réponses, images, GIFs, fichiers, stickers et émojis FakeNitro sont conservés. Si le message auquel on répond a été supprimé, la réponse indique *« Le message d'origine a été supprimé »*.

```mermaid
flowchart LR
    A["👤 Un membre écrit dans un salon relayé"] --> B["🤖 Le bot lit le message"]
    B --> C["🗑️ Il supprime l'original"]
    B --> D["📨 Il le republie avec l'étiquette APP"]
```

## 2. Modes de confidentialité

Se choisit avec l'option `PRIVACY_MODE` :

| Mode | Nom | Ce que voient les membres |
|:---:|---|---|
| `0` | **Anonyme** | Tout apparaît avec le nom et la photo du bot. Personne n'est nommé. |
| `1` | **Discret** | Apparaît avec le nom et la photo de l'auteur (webhook). Les réponses affichent son `@username` en texte, **sans notification**. |
| `2` | **Normal** | Comme Discret, mais la réponse mentionne la personne et **la notifie**. |

> [!IMPORTANT]
> Cela cache aux autres membres qui a écrit quoi, mais **n'empêche pas** les signalements. Tout le monde peut signaler les messages de l'application, et Discord voit toujours qui a écrit l'original et qui gère l'application. Respectez les [Conditions d'utilisation](https://discord.com/tos) et les [Règles de la communauté](https://discord.com/guidelines) de Discord.

## 3. Créer et configurer le bot dans le Discord Developer Portal

Tout se fait sur <https://discord.com/developers/applications>.

> [!WARNING]
> Le **token** du bot est un mot de passe. Ne le partagez pas, ne l'écrivez pas dans le code et n'envoyez jamais votre fichier `.env`.

1. Cliquez sur **New Application**, donnez un nom (il ne peut pas contenir « discord »), acceptez les conditions et cliquez sur **Create**.
2. Dans **General Information**, copiez l'**Application ID**. Il servira pour le lien d'invitation.
3. Ouvrez l'onglet **Bot**. Vous pouvez y changer le nom et l'image : c'est ce qu'on voit en mode Anonyme.
4. Sous **Token**, cliquez sur **Reset Token**, confirmez (le code 2FA peut être demandé) et copiez le token. Il n'apparaît qu'**une** fois, gardez-le donc en lieu sûr. S'il fuite, refaites cette étape : l'ancien ne marche plus.
5. Toujours dans **Bot**, descendez à **Privileged Gateway Intents**, activez **Message Content Intent** et cliquez sur **Save Changes**. Sans cela le bot ne peut pas lire les messages. *Presence* et *Server Members* ne sont pas nécessaires.
6. Rendez-le privé (pour être seul à pouvoir l'ajouter à des serveurs), **dans cet ordre** :
   1. Onglet **Installation** → *Install Link* = **None** → enregistrez.
   2. Onglet **Bot** → **désactivez** *Public Bot* → enregistrez.

   Dans l'ordre inverse : erreur *« Private application cannot have a default authorization link »*. Laissez *Requires OAuth2 Code Grant* **désactivé**.
7. Invitez-le sur votre serveur en ouvrant ce lien (remplacez `VOTRE_APPLICATION_ID`) :

   ```text
   https://discord.com/oauth2/authorize?client_id=VOTRE_APPLICATION_ID&scope=bot&permissions=137976212480
   ```

   Choisissez le serveur (il faut **Gérer le serveur**) et cliquez sur **Autoriser**. Ce nombre contient déjà les permissions : Voir les salons, Envoyer des messages, Gérer les messages, Intégrer des liens, Joindre des fichiers, Voir l'historique, Utiliser des émojis externes, Utiliser des stickers externes et Gérer les webhooks. Remarque : le calculateur *Bot Permissions* du portail ne fait que calculer le nombre ; les vraies permissions sont données par ce lien.
8. Vérifiez le salon : clic droit sur le salon → **Modifier le salon** → **Permissions**, et contrôlez que le bot a ces permissions (dans un salon privé, il faut ajouter le bot à la main).
9. Copiez l'ID du salon : **Paramètres utilisateur** → **Avancés** → activez le **Mode développeur** ; puis clic droit sur le salon → **Copier l'identifiant du salon**.

## 4. Configurer le script

Ouvrez `bot_relay.py` et modifiez **uniquement** le bloc `CONFIGURATION`. Toutes les options sont des nombres (le token et les noms du bot sont les seules exceptions).

| Option | Valeurs | Ce qu'elle fait |
|---|---|---|
| `CHANNELS` | `[123456789012345678]` | ID des salons (plusieurs : `[1, 2]`) |
| `LANGUAGE` | `0` à `5` | Langue des textes du bot : `0` Español, `1` English, `2` Português, `3` Français, `4` Deutsch, `5` Italiano |
| `PRIVACY_MODE` | `0` `1` `2` | `0` Anonyme, `1` Discret, `2` Normal |
| `RELAY_OTHER_BOTS` | `0` `1` | `0` ignorer les autres bots, `1` les relayer aussi |
| `DELETE_ORIGINALS` | `1` `0` | `1` supprimer l'original, `0` le garder (pour tester) |
| `NOTICE_SECONDS` | nombre | Secondes avant qu'un avis disparaisse (`0` = reste). Défaut `15` |
| `UPLOAD_LIMIT_MB` | nombre | Mo max par fichier. `0` = automatique selon le serveur |
| `SHOW_PREVIEW` | `1` `0` | `1` affiche un aperçu du message cité, `0` non |
| `PREVIEW_MAX_CHARS` | `10` à `200` | Longueur max de l'aperçu |
| `PREVIEW_LINK_TARGET` | `0` `1` | `0` les libellés (Image, GIF...) ouvrent le message, `1` le fichier/lien |
| `EMOJI_MODE` | `0` `1` | `0` vrais émojis Discord, `1` image de taille fixe |
| `EMOJI_SIZE` | nombre | Taille en px des émojis en mode `1` (`48` par défaut) |
| `BOT_STATUS` | `0` `1` | `0` en ligne, `1` affiché hors ligne |
| `BOT_USERNAME` | texte | Nom d'utilisateur du bot, avec ou sans le `#1234`. Le script l'applique (`""` = ne pas y toucher) |
| `BOT_DISPLAY_NAME` | texte | Nom d'affichage. Seulement vérifié, à changer dans le portail (`""` = ne pas vérifier) |
| `BOT_PINGABLE` | `0` `1` | `0` les mentions du bot deviennent du texte simple, `1` les laisse telles quelles |
| `NOTIFY_REACTIONS` | `0` `1` | `0` désactivé, `1` message privé à l'auteur quand on réagit à son fichier ou embed (groupé) |
| `FIX_X_LINKS` | `0` `1` `2` | `0` ne pas toucher aux liens, `1` x.com/twitter.com vers fixupx.com, `2` vers fxtwitter.com |
| `DEBUG` | `0` `1` | `1` affiche des informations en plus dans la console |
| `TOKEN` | n/a | **Ne l'écrivez pas** dans le fichier : utilisez la variable d'environnement `DISCORD_TOKEN` (`.env` sur votre PC, *Variables* sur Railway) |

Si une valeur est invalide, le bot ne démarre pas et indique laquelle corriger.

### Noms du bot : nom d'utilisateur et nom d'affichage

Un bot a deux noms, stockés à des endroits différents :

- **Nom d'utilisateur** (Developer Portal → *Bot* → *Username*, affiché comme `Nom#1234`). Le script **peut** le changer : avec `BOT_USERNAME = "Mon Bot Relais"`, il renomme le bot au démarrage si les noms diffèrent (Discord limite la fréquence des changements de nom d'un bot). Le `#1234` est choisi par Discord ; si vous l'écrivez, il est seulement vérifié.
- **Nom d'affichage** (*General Information* → *Name*). L'API de Discord ne permet pas à un bot de le modifier ; seul le portail le peut. Avec `BOT_DISPLAY_NAME`, le script se contente de le vérifier et vous dit quoi corriger.

Au démarrage, la console affiche les deux noms et avertit si le bot a un **pseudo de serveur**, qui masque les deux noms dans ce serveur. Si les noms sont corrects mais que Discord affiche encore l'ancien, rechargez l'application (`Ctrl+R` sur ordinateur ; fermez et rouvrez l'application sur mobile).

### Mentions du bot

Discord n'a aucun réglage pour rendre un membre non mentionnable. Avec `BOT_PINGABLE = 0`, une mention du bot dans un message est relayée en texte simple. Pour retirer le bot de la liste des `@` dans les autres salons, désactivez **Voir les salons** dans son rôle (Paramètres du serveur → Rôles) et autorisez **Voir le salon** uniquement sur les salons relayés.

### Avis de réactions

Quand quelqu'un réagit à un message relayé, Discord prévient l'auteur de ce message, et cet auteur est le bot (ou son webhook), pas la personne qui l'a écrit. Un bot ne peut pas envoyer de notification sans envoyer de message ; avec `NOTIFY_REACTIONS = 1`, le vrai auteur reçoit donc **un message privé (MP)** quand quelqu'un réagit à un message relayé contenant un **fichier ou un embed**. Rien n'est publié dans le salon.

- Les réactions qui arrivent dans les 30 secondes sont regroupées dans le même MP.
- Les auteurs qui ont fermé leurs MP sont ignorés.
- Le bot ne sait qui a écrit quoi que depuis son démarrage : les réactions à des messages relayés avant un redémarrage ne sont pas signalées.
- C'est désactivé par défaut (`0`).

## 5. L'essayer sur votre PC (Windows)

1. Installez Python 3.15. Si `py` répond `No installed Python found!`, lancez ceci puis ouvrez un nouveau PowerShell :

   ```powershell
   winget install 9NQ7512CXL7T
   py install 3.15
   ```

2. Dans PowerShell, allez dans le dossier du projet :

   ```powershell
   cd C:\chemin\du\dossier
   ```

3. Installez les bibliothèques :

   ```powershell
   py -m pip install -r requirements.txt
   ```

4. Créez le fichier `.env` avec votre token (une seule ligne) :

   ```powershell
   Set-Content -Path .env -Value "DISCORD_TOKEN=COLLEZ_VOTRE_TOKEN" -Encoding ascii
   ```

5. Lancez :

   ```powershell
   py main.py
   ```

   Vous devez voir `>> Connected as ...`. Écrivez dans le salon.
6. Pour l'arrêter, appuyez sur `Ctrl` + `C` dans cette fenêtre.

## 6. Le faire tourner 24h/24 sur Railway

Railway exécute le projet depuis un dépôt GitHub (il peut être privé ; voir la section [9](#9-dépôt-github-privé)). Site : <https://railway.com>.

1. Poussez le projet dans un dépôt GitHub (section [9](#9-dépôt-github-privé)). À la **racine** il faut : `main.py`, `bot_relay.py`, `requirements.txt` et `.python-version`. N'envoyez **jamais** `.env` et n'écrivez pas le token dans le code.
2. Allez sur <https://railway.com> et cliquez sur **Login** → **Login with GitHub**. (L'offre gratuite et l'essai ne demandent pas de carte.)
3. Dans le tableau de bord, **New Project** → **Deploy from GitHub repo**. Si votre dépôt privé n'apparaît pas, cliquez sur **Configure GitHub App**, donnez l'accès à ce dépôt et revenez. Choisissez le dépôt.
4. Railway le construit seul (il détecte Python via `requirements.txt` et lance `main.py`). Le premier essai **échoue** avec `TOKEN is missing` : c'est normal, le token manque encore.
5. Cliquez sur le service → onglet **Variables** → **New Variable** :

   ```text
   Nom:    DISCORD_TOKEN
   Valeur: (votre token)
   ```

   Ajoutez-la puis cliquez sur **Deploy** pour appliquer le changement.
6. Dans l'onglet **Settings** du service :
   - **Restart Policy** : choisissez **Always** pour redémarrer en cas de plantage.
   - Ne générez aucun domaine : le bot n'est pas un site web, il n'a pas besoin de port.
   - (Facultatif) **Custom Start Command** : `python bot_relay.py`
   - Laissez **Serverless** (App Sleeping) **désactivé**.
7. Ouvrez **Deployments** → le dernier déploiement → **View Logs**. Vous devez voir `>> Connected as ...`. Testez dans le salon.
8. Pour mettre à jour : modifiez le code, faites `git push` et Railway redéploie seul.

> [!NOTE]
> **Faut-il un `keepalive.py` ? Non.** Un bot Discord garde une connexion permanente avec Discord et Railway la compte comme de l'activité. La mise en veille automatique (*Serverless*) n'a lieu que si **vous** l'activez. Un keepalive ne sert que sur les hébergeurs qui endorment les services web sans visite.

## 7. Coûts et limites de Railway (vérifié en décembre 2026)

- **Offre Free** : 0 USD/mois avec 5 USD de crédit d'utilisation par mois, jusqu'à 0,5 Go et 1 vCPU par service, sans carte.
- **Hobby** : 5 USD/mois (5 USD d'utilisation inclus). Facturation à l'usage (mémoire et CPU par seconde). Carte requise.
- Si le crédit est épuisé, les déploiements sont arrêtés.
- Un tel bot utilise peu de mémoire et devrait tenir dans le crédit, mais surveillez l'onglet **Usage** de Railway.
- Si votre serveur a des boosts (fichiers de 50-100 Mo), les fichiers passent par la mémoire pendant le relais : mettez `UPLOAD_LIMIT_MB = 25`.

> [!NOTE]
> Les offres changent : vérifiez sur <https://railway.com/pricing>.

## 8. Mettre à jour, arrêter, changer le token

- **Mettre à jour** : modifiez, `git push`. Redéploiement automatique.
- **Arrêter** : dans Railway, service → **Settings** → supprimez le service, ou dans **Deployments** utilisez **Remove** sur le déploiement actif.
- **Token divulgué** : Developer Portal → **Bot** → **Reset Token**, puis mettez le nouveau dans *Variables* → `DISCORD_TOKEN` (ou dans `.env`).

## 9. Dépôt GitHub privé

1. Installez Git (`winget install Git.Git`) et, si vous voulez, GitHub CLI (`winget install GitHub.cli`, puis `gh auth login`).
2. Dans le dossier du projet :

   ```powershell
   git init
   git add .
   git commit -m "Discord relay bot"
   git branch -M main
   gh repo create discord-relay-bot --private --source . --push
   ```

   Sans GitHub CLI : créez le dépôt **Private** sur github.com puis `git remote add origin URL` et `git push -u origin main`.
3. Avant de pousser, lancez `git status` : `.env` ne doit **pas** apparaître (le fichier `.gitignore` l'exclut déjà). Un dépôt privé n'est pas un endroit sûr pour des tokens.

> [!CAUTION]
> Un token envoyé une fois reste dans l'historique Git même si vous supprimez le fichier ensuite. Si cela arrive, réinitialisez immédiatement le token dans le Developer Portal et changez tout autre identifiant qui se trouvait dans le fichier.

## 10. Problèmes fréquents

| Problème | Que faire |
|---|---|
| `Configuration errors` | Corrigez les valeurs listées (salon d'exemple, token absent, nombres hors limites). |
| Connecté mais ne fait rien | *Message Content Intent* désactivé, ID du salon faux, ou le bot n'a pas les permissions dans ce salon. |
| `PrivilegedIntentsRequired` | Activez *Message Content Intent* (étape 5 de la section [3](#3-créer-et-configurer-le-bot-dans-le-discord-developer-portal)). |
| `Improper token passed` | Token mal copié ou réinitialisé. Générez-en un autre. |
| `403` / *Missing Permissions* | Il manque *Gérer les messages* ou *Gérer les webhooks* dans le salon ou dans le rôle du bot. |
| Le logo Discord s'affiche au lieu de la photo | Permissions de webhook manquantes ou ancienne version du script. |
| Ne démarre pas sur Railway (`No start command`) | Vérifiez que `main.py` est à la **racine** du dépôt, ou définissez *Custom Start Command*. |
| `ModuleNotFoundError` | `requirements.txt` doit être à la racine. |
| Le build de Railway échoue à l'installation de Python | Python 3.15 est très récent. Dans *Variables* ajoutez `RAILPACK_PYTHON_VERSION` = `3.14` (ou écrivez `3.14` dans `.python-version`) puis redéployez. |
| Maximum 15 webhooks par salon | Le bot supprime le plus ancien seul. |
| Après un redémarrage, les réponses à des messages copiés avant affichent le nom au lieu du `@username` | Le bot ne s'en souvient que tant qu'il tourne. |
| Ne fonctionne pas dans les fils ni les forums | Seulement les salons textuels classiques. |

---

<div align="center">

[⬆ Retour en haut](#discord-relay-bot)

[🇪🇸 Español](README.es.md) · [🇬🇧 English](README.md) · [🇧🇷 Português](README.pt.md) · **🇫🇷 Français** · [🇩🇪 Deutsch](README.de.md) · [🇮🇹 Italiano](README.it.md)

</div>
