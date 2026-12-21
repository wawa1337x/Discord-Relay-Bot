<div align="center">

<img src="assets/banner.svg" alt="Discord Relay Bot" width="760">

# Discord Relay Bot

Borra cada mensaje publicado en los canales que elijas y lo vuelve a publicar a través de la app: anónimo, discreto o normal.

<p>
  <img alt="Python 3.15" src="https://img.shields.io/badge/Python-3.15-3776AB?logo=python&amp;logoColor=white">
  <img alt="discord.py 2.5+" src="https://img.shields.io/badge/discord.py-2.5%2B-5865F2?logo=discord&amp;logoColor=white">
  <img alt="Railway" src="https://img.shields.io/badge/Hosting-Railway-0B0D0E?logo=railway&amp;logoColor=white">
</p>

**🇪🇸 Español** · [🇬🇧 English](README.md) · [🇧🇷 Português](README.pt.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · [🇮🇹 Italiano](README.it.md)

</div>

---

- 🔒 **Tres modos de privacidad**: anónimo, discreto o normal.
- 🧩 **Conserva todo**: respuestas, imágenes, GIFs, archivos, stickers y emojis de FakeNitro.
- 🌍 **Seis idiomas**, para los textos del bot y para esta guía.
- 🚂 **Alojamiento 24/7 en Railway** (plan gratuito), explicado paso a paso.

## Contenido

- [1. Qué hace](#1-qué-hace)
- [2. Modos de privacidad](#2-modos-de-privacidad)
- [3. Crear y configurar el bot en el Developer Portal de Discord](#3-crear-y-configurar-el-bot-en-el-developer-portal-de-discord)
- [4. Configurar el script](#4-configurar-el-script)
- [5. Probarlo en tu PC (Windows)](#5-probarlo-en-tu-pc-windows)
- [6. Tenerlo 24/7 en Railway](#6-tenerlo-247-en-railway)
- [7. Costos y límites de Railway (revisado en diciembre de 2026)](#7-costos-y-límites-de-railway-revisado-en-diciembre-de-2026)
- [8. Actualizar, apagar, cambiar el token](#8-actualizar-apagar-cambiar-el-token)
- [9. Repositorio privado en GitHub](#9-repositorio-privado-en-github)
- [10. Problemas frecuentes](#10-problemas-frecuentes)

## Archivos del proyecto

| Archivo | Qué es |
|---|---|
| `main.py` | Lanzador (hostings como Railway detectan este nombre) |
| `bot_relay.py` | El bot. Su bloque `CONFIGURATION` es lo único que se edita |
| `requirements.txt` | Librerías (`discord.py`, `python-dotenv`) |
| `.python-version` | Versión de Python para el hosting (3.15) |
| `.gitignore` | Evita que tus secretos lleguen a GitHub |
| `README.md`, `README.*.md` | Esta guía, en seis idiomas |
| `assets/banner.svg` | El banner de la parte superior de esta guía |
| `.env` | **Tu token**: solo en tu PC, nunca lo subas |

## 1. Qué hace

Todo mensaje que un miembro escribe en los canales elegidos se **borra y lo vuelve a publicar la app**, así que aparece con la etiqueta `APP`. Se conservan respuestas, imágenes, GIFs, archivos, stickers y emojis de FakeNitro. Si el mensaje al que se responde fue eliminado, la respuesta dice *"El mensaje original fue eliminado"*.

```mermaid
flowchart LR
    A["👤 Un miembro escribe en un canal con relay"] --> B["🤖 El bot lee el mensaje"]
    B --> C["🗑️ Borra el original"]
    B --> D["📨 Lo vuelve a publicar con la etiqueta APP"]
```

## 2. Modos de privacidad

Se elige con la opción `PRIVACY_MODE`:

| Modo | Nombre | Qué ven los miembros |
|:---:|---|---|
| `0` | **Anónimo** | Todo sale con el nombre y la foto del bot. No se nombra a nadie. |
| `1` | **Discreto** | Sale con el nombre y la foto de quien escribió (webhook). Las respuestas muestran su `@username` como texto, **sin ping**. |
| `2` | **Normal** | Como el discreto, pero la respuesta menciona a la persona y **sí** la notifica. |

> [!IMPORTANT]
> Esto oculta a los demás miembros quién escribió cada cosa, pero **no** evita los reportes. Cualquiera puede reportar los mensajes de la app y Discord puede ver quién escribió el original y quién maneja la app. Respeta los [Términos de Servicio](https://discord.com/tos) y las [Normas de la Comunidad](https://discord.com/guidelines) de Discord.

## 3. Crear y configurar el bot en el Developer Portal de Discord

Todo se hace en <https://discord.com/developers/applications>.

> [!WARNING]
> El **token** del bot es una contraseña. No lo compartas, no lo escribas en el código y nunca subas tu archivo `.env`.

1. Pulsa **New Application**, ponle un nombre (no puede incluir "discord"), acepta los términos y pulsa **Create**.
2. En **General Information** copia el **Application ID**. Lo usarás en el enlace de invitación.
3. Abre la pestaña **Bot**. Ahí puedes cambiar el nombre y la foto: es lo que se ve en el modo Anónimo.
4. En **Token** pulsa **Reset Token**, confirma (puede pedir tu código 2FA) y copia el token. Solo se muestra **una** vez, así que guárdalo en un lugar seguro. Si alguna vez se filtra, repite este paso: el token viejo deja de servir.
5. En la misma pestaña **Bot**, baja a **Privileged Gateway Intents**, activa **Message Content Intent** y pulsa **Save Changes**. Sin esto el bot no puede leer los mensajes. *Presence* y *Server Members* no hacen falta.
6. Hazlo privado (para que solo tú puedas añadirlo a servidores), **en este orden**:
   1. Pestaña **Installation** → *Install Link* = **None** → guarda.
   2. Pestaña **Bot** → **desactiva** *Public Bot* → guarda.

   Si lo haces al revés sale el error *"Private application cannot have a default authorization link"*. Deja *Requires OAuth2 Code Grant* **desactivado**.
7. Invítalo a tu servidor abriendo este enlace (cambia `TU_APPLICATION_ID`):

   ```text
   https://discord.com/oauth2/authorize?client_id=TU_APPLICATION_ID&scope=bot&permissions=137976212480
   ```

   Elige el servidor (necesitas el permiso **Gestionar servidor**) y pulsa **Autorizar**. Ese número ya incluye los permisos: Ver canales, Enviar mensajes, Gestionar mensajes, Insertar enlaces, Adjuntar archivos, Leer el historial, Usar emojis externos, Usar stickers externos y Gestionar webhooks. Nota: la calculadora de *Bot Permissions* del portal solo calcula el número; los permisos reales se dan con este enlace.
8. Revisa el canal: clic derecho en el canal → **Editar canal** → **Permisos** y comprueba que el bot tenga esos permisos (en canales privados hay que añadir el bot a mano).
9. Copia el ID del canal: **Ajustes de usuario** → **Avanzado** → activa **Modo desarrollador**; luego clic derecho en el canal → **Copiar ID del canal**.

## 4. Configurar el script

Abre `bot_relay.py` y edita **solo** el bloque `CONFIGURATION`. Todas las opciones son números (el token y los nombres del bot son lo único que no).

| Opción | Valores | Qué hace |
|---|---|---|
| `CHANNELS` | `[123456789012345678]` | IDs de los canales (varios: `[1, 2]`) |
| `LANGUAGE` | `0` a `5` | Idioma de los textos del bot: `0` Español, `1` English, `2` Português, `3` Français, `4` Deutsch, `5` Italiano |
| `PRIVACY_MODE` | `0` `1` `2` | `0` Anónimo, `1` Discreto, `2` Normal |
| `RELAY_OTHER_BOTS` | `0` `1` | `0` ignorar otros bots, `1` reenviarlos también |
| `DELETE_ORIGINALS` | `1` `0` | `1` borrar el original, `0` conservarlo (para pruebas) |
| `NOTICE_SECONDS` | número | Segundos que dura un aviso (`0` = no se borra). Por defecto `15` |
| `UPLOAD_LIMIT_MB` | número | MB máximos por archivo. `0` = automático según el servidor |
| `SHOW_PREVIEW` | `1` `0` | `1` muestra vista previa del mensaje respondido, `0` no |
| `PREVIEW_MAX_CHARS` | `10` a `200` | Largo máximo de la vista previa |
| `PREVIEW_LINK_TARGET` | `0` `1` | `0` las etiquetas (Imagen, GIF...) llevan al mensaje, `1` al archivo/enlace |
| `EMOJI_MODE` | `0` `1` | `0` emojis reales de Discord, `1` imagen de tamaño fijo |
| `EMOJI_SIZE` | número | Tamaño en px de los emojis en modo `1` (`48` por defecto) |
| `BOT_STATUS` | `0` `1` | `0` en línea, `1` se muestra como desconectado |
| `BOT_USERNAME` | texto | Usuario del bot, con o sin el `#1234`. El script lo aplica (`""` = no tocarlo) |
| `BOT_DISPLAY_NAME` | texto | Nombre para mostrar. Solo se comprueba, se cambia en el portal (`""` = no comprobar) |
| `BOT_PINGABLE` | `0` `1` | `0` las menciones al bot salen como texto plano, `1` se dejan tal cual |
| `NOTIFY_REACTIONS` | `0` `1` | `0` desactivado, `1` mensaje privado al autor cuando reaccionan a su archivo o embed (agrupado) |
| `FIX_X_LINKS` | `0` `1` `2` | `0` no tocar enlaces, `1` x.com/twitter.com a fixupx.com, `2` a fxtwitter.com |
| `DEBUG` | `0` `1` | `1` muestra información extra en la consola |
| `TOKEN` | n/a | **No** lo escribas en el archivo: usa la variable de entorno `DISCORD_TOKEN` (`.env` en tu PC, *Variables* en Railway) |

Si pones un valor inválido, el bot no arranca y te dice cuál corregir.

### Nombres del bot: usuario y nombre para mostrar

Un bot tiene dos nombres, guardados en sitios distintos:

- **Usuario** (Developer Portal → *Bot* → *Username*, se muestra como `Nombre#1234`). El script **sí** puede cambiarlo: con `BOT_USERNAME = "Mi Bot Relay"` renombra el bot al arrancar si los nombres difieren (Discord limita cada cuánto se puede renombrar un bot). El `#1234` lo elige Discord, así que si lo escribes solo se comprueba.
- **Nombre para mostrar** (*General Information* → *Name*). La API de Discord no permite que un bot lo cambie, así que solo se hace en el portal. Con `BOT_DISPLAY_NAME` el script solo lo comprueba y te dice qué corregir.

Al arrancar, la consola imprime ambos nombres y avisa si el bot tiene un **apodo de servidor**, que tapa ambos nombres dentro de ese servidor. Si los nombres son correctos pero Discord sigue mostrando el viejo, recarga la app (`Ctrl+R` en escritorio; cierra y reabre la app en móvil).

### Menciones al bot

Discord no tiene ningún interruptor para que un miembro no sea mencionable. Con `BOT_PINGABLE = 0`, una mención al bot dentro de un mensaje sale como texto plano. Para sacarlo de la lista de `@` en los demás canales, desactiva **Ver canales** en su rol (Ajustes del servidor → Roles) y permite **Ver canal** solo en los canales con relay.

### Avisos de reacciones

Cuando alguien reacciona a un mensaje reenviado, Discord avisa al autor de ese mensaje, y ese autor es el bot (o su webhook), no la persona que lo escribió. Un bot no puede enviar una notificación sin enviar un mensaje, así que con `NOTIFY_REACTIONS = 1` el autor real recibe **un mensaje privado (DM)** cuando alguien reacciona a un mensaje reenviado con **archivo o embed**. En el canal no se publica nada.

- Las reacciones que llegan en 30 segundos se agrupan en el mismo DM.
- Se omite a los autores que cerraron sus DMs.
- El bot solo sabe quién escribió qué desde que arrancó, así que las reacciones a mensajes reenviados antes de un reinicio no se avisan.
- Viene desactivado (`0`).

## 5. Probarlo en tu PC (Windows)

1. Instala Python 3.15. Si `py` dice `No installed Python found!`, ejecuta esto y abre un PowerShell nuevo:

   ```powershell
   winget install 9NQ7512CXL7T
   py install 3.15
   ```

2. En PowerShell, entra a la carpeta del proyecto:

   ```powershell
   cd C:\ruta\a\la\carpeta
   ```

3. Instala las librerías:

   ```powershell
   py -m pip install -r requirements.txt
   ```

4. Crea el archivo `.env` con tu token (una sola línea):

   ```powershell
   Set-Content -Path .env -Value "DISCORD_TOKEN=PEGA_TU_TOKEN" -Encoding ascii
   ```

5. Ejecútalo:

   ```powershell
   py main.py
   ```

   Debe aparecer `>> Connected as ...`. Escribe algo en el canal.
6. Para apagarlo, pulsa `Ctrl` + `C` en esa ventana.

## 6. Tenerlo 24/7 en Railway

Railway ejecuta el proyecto desde un repositorio de GitHub (puede ser privado; ver sección [9](#9-repositorio-privado-en-github)). Sitio web: <https://railway.com>.

1. Sube el proyecto a un repositorio de GitHub (sección [9](#9-repositorio-privado-en-github)). Tienen que estar en la **raíz**: `main.py`, `bot_relay.py`, `requirements.txt` y `.python-version`. **Nunca** subas `.env` ni escribas el token en el código.
2. Entra a <https://railway.com> y pulsa **Login** → **Login with GitHub**. (El plan gratuito y la prueba no piden tarjeta.)
3. En el panel pulsa **New Project** → **Deploy from GitHub repo**. Si tu repo privado no aparece, pulsa **Configure GitHub App**, dale acceso a ese repositorio y vuelve. Elige el repositorio.
4. Railway lo construye solo (detecta Python por `requirements.txt` y arranca `main.py`). El primer intento **falla** con `TOKEN is missing`: es normal, todavía falta el token.
5. Haz clic en el servicio → pestaña **Variables** → **New Variable**:

   ```text
   Nombre: DISCORD_TOKEN
   Valor:  (tu token)
   ```

   Añádela y pulsa **Deploy** para aplicar el cambio.
6. En la pestaña **Settings** del servicio:
   - **Restart Policy**: elige **Always** para que se reinicie solo si se cae.
   - No generes ningún dominio: el bot no es una web, no necesita puerto.
   - (Opcional) **Custom Start Command**: `python bot_relay.py`
   - Deja **Serverless** (App Sleeping) **desactivado**.
7. Abre **Deployments** → el último despliegue → **View Logs**. Debe aparecer `>> Connected as ...`. Prueba en el canal.
8. Para actualizar: cambia el código, haz `git push` y Railway lo despliega solo.

> [!NOTE]
> **¿Hace falta un `keepalive.py`? No.** Un bot de Discord mantiene una conexión permanente con Discord y Railway la cuenta como actividad. La suspensión automática (*Serverless*) solo ocurre si **tú** la activas. Un keepalive solo sirve en hostings que duermen servicios web por falta de visitas.

## 7. Costos y límites de Railway (revisado en diciembre de 2026)

- **Plan Free**: 0 USD/mes con 5 USD de crédito de uso cada mes, hasta 0,5 GB y 1 vCPU por servicio, sin tarjeta.
- **Hobby**: 5 USD/mes (incluye 5 USD de uso). Se cobra por uso (memoria y CPU por segundo). Pide tarjeta.
- Si se acaba el crédito, los despliegues se detienen.
- Un bot como este usa poca memoria y debería caber en el crédito, pero mira el consumo en la pestaña **Usage** de Railway.
- Si tu servidor tiene boosts (archivos de 50-100 MB), los archivos pasan por la memoria mientras se reenvían: pon `UPLOAD_LIMIT_MB = 25`.

> [!NOTE]
> Los planes cambian: confirma en <https://railway.com/pricing>.

## 8. Actualizar, apagar, cambiar el token

- **Actualizar**: edita, `git push`. Se redespliega solo.
- **Apagar**: en Railway, servicio → **Settings** → elimina el servicio, o en **Deployments** usa **Remove** en el despliegue activo.
- **Token filtrado**: Developer Portal → **Bot** → **Reset Token**, y pon el nuevo en *Variables* → `DISCORD_TOKEN` (o en `.env`).

## 9. Repositorio privado en GitHub

1. Instala Git (`winget install Git.Git`) y, si quieres, GitHub CLI (`winget install GitHub.cli`, luego `gh auth login`).
2. En la carpeta del proyecto:

   ```powershell
   git init
   git add .
   git commit -m "Discord relay bot"
   git branch -M main
   gh repo create discord-relay-bot --private --source . --push
   ```

   Sin GitHub CLI: crea el repo **Private** en github.com y usa `git remote add origin URL` y `git push -u origin main`.
3. Antes de subir ejecuta `git status`: `.env` **no** debe aparecer en la lista (el archivo `.gitignore` ya lo excluye). Un repositorio privado no es un lugar seguro para tokens.

> [!CAUTION]
> Un token que se subió una vez queda en el historial de Git aunque borres el archivo después. Si alguna vez pasa, restablece el token en el Developer Portal de inmediato y cambia cualquier otra credencial que estuviera en el archivo.

## 10. Problemas frecuentes

| Problema | Qué hacer |
|---|---|
| `Configuration errors` | Corrige los valores que lista (canal de ejemplo, token faltante, números fuera de rango). |
| Está conectado pero no hace nada | Falta *Message Content Intent*, el ID del canal es incorrecto o el bot no tiene permisos en ese canal. |
| `PrivilegedIntentsRequired` | Activa *Message Content Intent* (paso 5 de la sección [3](#3-crear-y-configurar-el-bot-en-el-developer-portal-de-discord)). |
| `Improper token passed` | Token mal copiado o reiniciado. Genera otro. |
| `403` / *Missing Permissions* | Faltan *Gestionar mensajes* o *Gestionar webhooks* en el canal o en el rol del bot. |
| Sale el logo de Discord en lugar de la foto | Faltan permisos de webhooks o es una versión vieja del script. |
| No arranca en Railway (`No start command`) | Comprueba que `main.py` esté en la **raíz** del repositorio, o pon *Custom Start Command*. |
| `ModuleNotFoundError` | `requirements.txt` debe estar en la raíz. |
| El build de Railway falla al instalar Python | Python 3.15 es muy reciente. En *Variables* añade `RAILPACK_PYTHON_VERSION` = `3.14` (o escribe `3.14` en `.python-version`) y vuelve a desplegar. |
| Máximo 15 webhooks por canal | El bot borra el más antiguo solo. |
| Tras reiniciar, las respuestas a mensajes copiados antes muestran el nombre en vez del `@username` | El bot solo lo recuerda mientras está encendido. |
| No funciona en hilos ni foros | Solo funciona en canales de texto normales. |

---

<div align="center">

[⬆ Volver arriba](#discord-relay-bot)

**🇪🇸 Español** · [🇬🇧 English](README.md) · [🇧🇷 Português](README.pt.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · [🇮🇹 Italiano](README.it.md)

</div>
