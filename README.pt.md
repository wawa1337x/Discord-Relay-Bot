<div align="center">

<img src="assets/banner.svg" alt="Discord Relay Bot" width="760">

# Discord Relay Bot

Apaga cada mensagem publicada nos canais que você escolher e a publica de novo pelo app: anônimo, discreto ou normal.

<p>
  <img alt="Python 3.15" src="https://img.shields.io/badge/Python-3.15-3776AB?logo=python&amp;logoColor=white">
  <img alt="discord.py 2.5+" src="https://img.shields.io/badge/discord.py-2.5%2B-5865F2?logo=discord&amp;logoColor=white">
  <img alt="Railway" src="https://img.shields.io/badge/Hosting-Railway-0B0D0E?logo=railway&amp;logoColor=white">
</p>

[🇪🇸 Español](README.es.md) · [🇬🇧 English](README.md) · **🇧🇷 Português** · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · [🇮🇹 Italiano](README.it.md)

</div>

---

- 🔒 **Três modos de privacidade**: anônimo, discreto ou normal.
- 🧩 **Mantém tudo**: respostas, imagens, GIFs, arquivos, stickers e emojis do FakeNitro.
- 🌍 **Seis idiomas**, para os textos do bot e para este guia.
- 🚂 **Hospedagem 24/7 no Railway** (plano gratuito), explicada passo a passo.

## Conteúdo

- [1. O que faz](#1-o-que-faz)
- [2. Modos de privacidade](#2-modos-de-privacidade)
- [3. Criar e configurar o bot no Discord Developer Portal](#3-criar-e-configurar-o-bot-no-discord-developer-portal)
- [4. Configurar o script](#4-configurar-o-script)
- [5. Testar no seu PC (Windows)](#5-testar-no-seu-pc-windows)
- [6. Manter 24/7 no Railway](#6-manter-247-no-railway)
- [7. Custos e limites do Railway (verificado em dezembro de 2026)](#7-custos-e-limites-do-railway-verificado-em-dezembro-de-2026)
- [8. Atualizar, desligar, trocar o token](#8-atualizar-desligar-trocar-o-token)
- [9. Repositório privado no GitHub](#9-repositório-privado-no-github)
- [10. Problemas comuns](#10-problemas-comuns)

## Arquivos do projeto

| Arquivo | O que é |
|---|---|
| `main.py` | Inicializador (hospedagens como o Railway detectam este nome) |
| `bot_relay.py` | O bot. O bloco `CONFIGURATION` é a única coisa que você edita |
| `requirements.txt` | Bibliotecas (`discord.py`, `python-dotenv`) |
| `.python-version` | Versão do Python para a hospedagem (3.15) |
| `.gitignore` | Mantém seus segredos fora do GitHub |
| `README.md`, `README.*.md` | Este guia, em seis idiomas |
| `assets/banner.svg` | O banner no topo deste guia |
| `.env` | **Seu token**: só no seu PC, nunca o envie |

## 1. O que faz

Toda mensagem que um membro escreve nos canais escolhidos é **apagada e publicada de novo pelo app**, por isso aparece com a etiqueta `APP`. Respostas, imagens, GIFs, arquivos, stickers e emojis do FakeNitro são mantidos. Se a mensagem respondida foi excluída, a resposta diz *"A mensagem original foi excluída"*.

```mermaid
flowchart LR
    A["👤 Um membro escreve em um canal com relay"] --> B["🤖 O bot lê a mensagem"]
    B --> C["🗑️ Apaga o original"]
    B --> D["📨 Publica de novo com a etiqueta APP"]
```

## 2. Modos de privacidade

Escolhido com a opção `PRIVACY_MODE`:

| Modo | Nome | O que os membros veem |
|:---:|---|---|
| `0` | **Anônimo** | Tudo aparece com o nome e a foto do bot. Ninguém é citado. |
| `1` | **Discreto** | Aparece com o nome e a foto de quem escreveu (webhook). As respostas mostram o `@username` como texto, **sem menção**. |
| `2` | **Normal** | Como o discreto, mas a resposta menciona a pessoa e **a notifica**. |

> [!IMPORTANT]
> Isso esconde dos outros membros quem escreveu cada coisa, mas **não** impede denúncias. Qualquer pessoa pode denunciar as mensagens do app e o Discord ainda vê quem escreveu o original e quem administra o app. Respeite os [Termos de Serviço](https://discord.com/tos) e as [Diretrizes da Comunidade](https://discord.com/guidelines) do Discord.

## 3. Criar e configurar o bot no Discord Developer Portal

Tudo é feito em <https://discord.com/developers/applications>.

> [!WARNING]
> O **token** do bot é uma senha. Não o compartilhe, não o escreva no código e nunca envie o seu arquivo `.env`.

1. Clique em **New Application**, dê um nome (não pode conter "discord"), aceite os termos e clique em **Create**.
2. Em **General Information** copie o **Application ID**. Você vai usá-lo no link de convite.
3. Abra a aba **Bot**. Aqui você muda o nome e a foto: é o que aparece no modo Anônimo.
4. Em **Token** clique em **Reset Token**, confirme (pode pedir o código 2FA) e copie o token. Ele aparece **uma** vez, então guarde em lugar seguro. Se vazar, repita este passo: o token antigo deixa de funcionar.
5. Ainda na aba **Bot**, role até **Privileged Gateway Intents**, ative **Message Content Intent** e clique em **Save Changes**. Sem isso o bot não lê as mensagens. *Presence* e *Server Members* não são necessários.
6. Torne-o privado (para só você poder adicioná-lo a servidores), **nesta ordem**:
   1. Aba **Installation** → *Install Link* = **None** → salve.
   2. Aba **Bot** → **desative** *Public Bot* → salve.

   Na ordem contrária aparece o erro *"Private application cannot have a default authorization link"*. Deixe *Requires OAuth2 Code Grant* **desativado**.
7. Convide-o para o seu servidor abrindo este link (troque `SEU_APPLICATION_ID`):

   ```text
   https://discord.com/oauth2/authorize?client_id=SEU_APPLICATION_ID&scope=bot&permissions=137976212480
   ```

   Escolha o servidor (precisa de **Gerenciar servidor**) e clique em **Autorizar**. Esse número já inclui as permissões: Ver canais, Enviar mensagens, Gerenciar mensagens, Incorporar links, Anexar arquivos, Ver histórico de mensagens, Usar emojis externos, Usar stickers externos e Gerenciar webhooks. Obs.: a calculadora *Bot Permissions* do portal só calcula o número; as permissões reais são dadas por este link.
8. Confira o canal: clique com o botão direito no canal → **Editar canal** → **Permissões** e veja se o bot tem essas permissões (em canais privados é preciso adicionar o bot manualmente).
9. Copie o ID do canal: **Configurações de usuário** → **Avançado** → ative **Modo desenvolvedor**; depois clique com o botão direito no canal → **Copiar ID do canal**.

## 4. Configurar o script

Abra `bot_relay.py` e edite **só** o bloco `CONFIGURATION`. Todas as opções são números (o token e os nomes do bot são as únicas exceções).

| Opção | Valores | O que faz |
|---|---|---|
| `CHANNELS` | `[123456789012345678]` | IDs dos canais (vários: `[1, 2]`) |
| `LANGUAGE` | `0` a `5` | Idioma dos textos do bot: `0` Español, `1` English, `2` Português, `3` Français, `4` Deutsch, `5` Italiano |
| `PRIVACY_MODE` | `0` `1` `2` | `0` Anônimo, `1` Discreto, `2` Normal |
| `RELAY_OTHER_BOTS` | `0` `1` | `0` ignorar outros bots, `1` reenviá-los também |
| `DELETE_ORIGINALS` | `1` `0` | `1` apagar o original, `0` mantê-lo (para testes) |
| `NOTICE_SECONDS` | número | Segundos que um aviso dura (`0` = fica). Padrão `15` |
| `UPLOAD_LIMIT_MB` | número | MB máximos por arquivo. `0` = automático pelo servidor |
| `SHOW_PREVIEW` | `1` `0` | `1` mostra prévia da mensagem respondida, `0` não |
| `PREVIEW_MAX_CHARS` | `10` a `200` | Tamanho máximo da prévia |
| `PREVIEW_LINK_TARGET` | `0` `1` | `0` rótulos (Imagem, GIF...) abrem a mensagem, `1` o arquivo/link |
| `EMOJI_MODE` | `0` `1` | `0` emojis reais do Discord, `1` imagem de tamanho fixo |
| `EMOJI_SIZE` | número | Tamanho em px dos emojis no modo `1` (`48` por padrão) |
| `BOT_STATUS` | `0` `1` | `0` online, `1` aparece como offline |
| `BOT_USERNAME` | texto | Usuário do bot, com ou sem o `#1234`. O script o aplica (`""` = não mexer) |
| `BOT_DISPLAY_NAME` | texto | Nome de exibição. Só é verificado, mude no portal (`""` = não verificar) |
| `BOT_PINGABLE` | `0` `1` | `0` menções ao bot viram texto simples, `1` deixa como estão |
| `NOTIFY_REACTIONS` | `0` `1` | `0` desligado, `1` mensagem privada ao autor quando reagem ao arquivo ou embed dele (agrupado) |
| `FIX_X_LINKS` | `0` `1` `2` | `0` não alterar links, `1` x.com/twitter.com para fixupx.com, `2` para fxtwitter.com |
| `DEBUG` | `0` `1` | `1` mostra informações extras no console |
| `TOKEN` | n/a | **Não** escreva no arquivo: use a variável de ambiente `DISCORD_TOKEN` (`.env` no seu PC, *Variables* no Railway) |

Se um valor for inválido, o bot não inicia e diz qual corrigir.

### Nomes do bot: usuário e nome de exibição

Um bot tem dois nomes, guardados em lugares diferentes:

- **Usuário** (Developer Portal → *Bot* → *Username*, mostrado como `Nome#1234`). O script **pode** mudá-lo: com `BOT_USERNAME = "Meu Bot Relay"` ele renomeia o bot ao iniciar se os nomes forem diferentes (o Discord limita a frequência com que um bot pode ser renomeado). O `#1234` é escolhido pelo Discord, então, se você o escrever, ele só é verificado.
- **Nome de exibição** (*General Information* → *Name*). A API do Discord não permite que um bot o altere, então só o portal pode. Com `BOT_DISPLAY_NAME` o script apenas o verifica e diz o que corrigir.

Ao iniciar, o console mostra os dois nomes e avisa se o bot tem um **apelido no servidor**, que esconde os dois nomes dentro desse servidor. Se os nomes estão certos mas o Discord ainda mostra o antigo, recarregue o app (`Ctrl+R` no desktop; feche e reabra o app no celular).

### Menções ao bot

O Discord não tem nenhuma opção para tornar um membro "não mencionável". Com `BOT_PINGABLE = 0`, uma menção ao bot dentro de uma mensagem é reenviada como texto simples. Para tirá-lo da lista de `@` nos outros canais, desative **Ver canais** no cargo dele (Configurações do servidor → Cargos) e permita **Ver canal** só nos canais com relay.

### Avisos de reações

Quando alguém reage a uma mensagem reenviada, o Discord avisa o autor dessa mensagem, e esse autor é o bot (ou o webhook dele), não a pessoa que a escreveu. Um bot não consegue enviar uma notificação sem enviar uma mensagem, então com `NOTIFY_REACTIONS = 1` o autor real recebe **uma mensagem privada (DM)** quando alguém reage a uma mensagem reenviada com **arquivo ou embed**. Nada é publicado no canal.

- As reações que chegam em até 30 segundos são agrupadas na mesma DM.
- Autores que fecharam as DMs são ignorados.
- O bot só sabe quem escreveu o quê desde que iniciou, então reações a mensagens reenviadas antes de um reinício não são avisadas.
- Vem desligado (`0`).

## 5. Testar no seu PC (Windows)

1. Instale o Python 3.15. Se `py` disser `No installed Python found!`, execute isto e abra um PowerShell novo:

   ```powershell
   winget install 9NQ7512CXL7T
   py install 3.15
   ```

2. No PowerShell, entre na pasta do projeto:

   ```powershell
   cd C:\caminho\da\pasta
   ```

3. Instale as bibliotecas:

   ```powershell
   py -m pip install -r requirements.txt
   ```

4. Crie o arquivo `.env` com seu token (uma linha):

   ```powershell
   Set-Content -Path .env -Value "DISCORD_TOKEN=COLE_SEU_TOKEN" -Encoding ascii
   ```

5. Execute:

   ```powershell
   py main.py
   ```

   Deve aparecer `>> Connected as ...`. Escreva algo no canal.
6. Para desligar, pressione `Ctrl` + `C` nessa janela.

## 6. Manter 24/7 no Railway

O Railway executa o projeto a partir de um repositório do GitHub (pode ser privado; veja a seção [9](#9-repositório-privado-no-github)). Site: <https://railway.com>.

1. Envie o projeto para um repositório do GitHub (seção [9](#9-repositório-privado-no-github)). Na **raiz** devem estar: `main.py`, `bot_relay.py`, `requirements.txt` e `.python-version`. **Nunca** envie o `.env` nem escreva o token no código.
2. Acesse <https://railway.com> e clique em **Login** → **Login with GitHub**. (O plano gratuito e o período de teste não pedem cartão.)
3. No painel clique em **New Project** → **Deploy from GitHub repo**. Se o seu repositório privado não aparecer, clique em **Configure GitHub App**, dê acesso a esse repositório e volte. Escolha o repositório.
4. O Railway compila sozinho (detecta Python pelo `requirements.txt` e inicia o `main.py`). A primeira tentativa **falha** com `TOKEN is missing`: é normal, o token ainda não foi definido.
5. Clique no serviço → aba **Variables** → **New Variable**:

   ```text
   Nome:  DISCORD_TOKEN
   Valor: (seu token)
   ```

   Adicione e clique em **Deploy** para aplicar a mudança.
6. Na aba **Settings** do serviço:
   - **Restart Policy**: escolha **Always** para reiniciar se cair.
   - Não gere nenhum domínio: o bot não é um site e não precisa de porta.
   - (Opcional) **Custom Start Command**: `python bot_relay.py`
   - Deixe **Serverless** (App Sleeping) **desativado**.
7. Abra **Deployments** → o último deploy → **View Logs**. Deve aparecer `>> Connected as ...`. Teste no canal.
8. Para atualizar: mude o código, faça `git push` e o Railway faz o deploy sozinho.

> [!NOTE]
> **Precisa de `keepalive.py`? Não.** Um bot do Discord mantém uma conexão permanente com o Discord e o Railway conta isso como atividade. A suspensão automática (*Serverless*) só acontece se **você** a ativar. Um keepalive só serve em hospedagens que colocam sites para dormir quando ninguém os visita.

## 7. Custos e limites do Railway (verificado em dezembro de 2026)

- **Plano Free**: USD 0/mês com USD 5 de crédito de uso por mês, até 0,5 GB e 1 vCPU por serviço, sem cartão.
- **Hobby**: USD 5/mês (inclui USD 5 de uso). Cobrança por uso (memória e CPU por segundo). Exige cartão.
- Se o crédito acabar, os deploys são interrompidos.
- Um bot assim usa pouca memória e deve caber no crédito, mas acompanhe a aba **Usage** do Railway.
- Se o seu servidor tem boosts (arquivos de 50-100 MB), os arquivos passam pela memória enquanto são reenviados: use `UPLOAD_LIMIT_MB = 25`.

> [!NOTE]
> Os planos mudam: confirme em <https://railway.com/pricing>.

## 8. Atualizar, desligar, trocar o token

- **Atualizar**: edite e faça `git push`. O deploy é automático.
- **Desligar**: no Railway, serviço → **Settings** → exclua o serviço, ou em **Deployments** use **Remove** no deploy ativo.
- **Token vazado**: Developer Portal → **Bot** → **Reset Token**, e coloque o novo em *Variables* → `DISCORD_TOKEN` (ou no `.env`).

## 9. Repositório privado no GitHub

1. Instale o Git (`winget install Git.Git`) e, se quiser, o GitHub CLI (`winget install GitHub.cli`, depois `gh auth login`).
2. Na pasta do projeto:

   ```powershell
   git init
   git add .
   git commit -m "Discord relay bot"
   git branch -M main
   gh repo create discord-relay-bot --private --source . --push
   ```

   Sem o GitHub CLI: crie o repositório **Private** no github.com e use `git remote add origin URL` e `git push -u origin main`.
3. Antes de enviar, rode `git status`: o `.env` **não** deve aparecer na lista (o `.gitignore` já o exclui). Um repositório privado não é lugar seguro para tokens.

> [!CAUTION]
> Um token que foi enviado uma vez continua no histórico do Git mesmo que você apague o arquivo depois. Se isso acontecer, redefina o token no Developer Portal imediatamente e troque qualquer outra credencial que estivesse no arquivo.

## 10. Problemas comuns

| Problema | O que fazer |
|---|---|
| `Configuration errors` | Corrija os valores listados (canal de exemplo, token ausente, números fora do intervalo). |
| Conectado mas não faz nada | Falta *Message Content Intent*, o ID do canal está errado ou o bot não tem permissões nesse canal. |
| `PrivilegedIntentsRequired` | Ative *Message Content Intent* (passo 5 da seção [3](#3-criar-e-configurar-o-bot-no-discord-developer-portal)). |
| `Improper token passed` | Token copiado errado ou redefinido. Gere outro. |
| `403` / *Missing Permissions* | Falta *Gerenciar mensagens* ou *Gerenciar webhooks* no canal ou no cargo do bot. |
| Aparece o logo do Discord em vez da foto | Faltam permissões de webhook ou o script é uma versão antiga. |
| Não inicia no Railway (`No start command`) | Confirme que o `main.py` está na **raiz** do repositório, ou defina o *Custom Start Command*. |
| `ModuleNotFoundError` | O `requirements.txt` deve estar na raiz. |
| O build do Railway falha ao instalar o Python | O Python 3.15 é muito recente. Em *Variables* adicione `RAILPACK_PYTHON_VERSION` = `3.14` (ou escreva `3.14` no `.python-version`) e faça o deploy de novo. |
| Máximo de 15 webhooks por canal | O bot apaga o mais antigo sozinho. |
| Depois de reiniciar, respostas a mensagens copiadas antes mostram o nome em vez do `@username` | O bot só lembra enquanto está ligado. |
| Não funciona em tópicos nem fóruns | Só funciona em canais de texto normais. |

---

<div align="center">

[⬆ Voltar ao topo](#discord-relay-bot)

[🇪🇸 Español](README.es.md) · [🇬🇧 English](README.md) · **🇧🇷 Português** · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · [🇮🇹 Italiano](README.it.md)

</div>
