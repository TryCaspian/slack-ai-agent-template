# Slack AI Agent Template (Python)

Give your AI agent a Slack presence with one message handler. This template wires a Slack app to [Caspian](https://github.com/TryCaspian/caspian-sdk) so every message routes into a single `respond()` function — drop in your LLM or agent framework and reply.

One handler in, threading, signature verification, and Slack's OAuth install flow handled for you.

## Quickstart

**1. Get the code and install dependencies**

```bash
pip install -r requirements.txt
cp .env.example .env
```

**2. Get a Caspian API key**

Set `CASPIAN_API_KEY` (and `CASPIAN_BASE_URL`, which defaults to `https://api.trycaspianai.com`) in your `.env`.

**3. Create a Slack app**

1. Go to [api.slack.com/apps](https://api.slack.com/apps) and click **Create New App** → **From scratch**. Name it and pick your workspace.
2. Open **OAuth & Permissions** and add these **Bot Token Scopes**:
   - `chat:write`
   - `chat:write.customize`
   - `channels:history`
   - `im:history`
   - `app_mentions:read`
3. Open **Basic Information** → **App Credentials** and copy the **Client ID**, **Client Secret**, and **Signing Secret** into `.env` as `SLACK_CLIENT_ID`, `SLACK_CLIENT_SECRET`, and `SLACK_SIGNING_SECRET`.

Caspian's gateway hosts the OAuth callback and the inbound Events endpoint for your app — you don't run a server. Configure your Slack app's **Redirect URL** and **Event Subscriptions Request URL** to point at your Caspian gateway (the hosted gateway at `api.trycaspianai.com` provides both); see the gateway docs for the exact URLs.

**4. Run it**

```bash
python main.py
```

The app prints an authorize link. Open it, pick your workspace, and approve the install. Once it's active, message the bot in Slack and it replies.

## How it works

```python
client = CommClient()

connection = client.connect_slack(
    slack_client_id=os.environ["SLACK_CLIENT_ID"],
    slack_client_secret=os.environ["SLACK_CLIENT_SECRET"],
    slack_signing_secret=os.environ["SLACK_SIGNING_SECRET"],
)
print(connection["authorize_url"])  # workspace owner clicks this to install

@client.on_message
def handle(message):
    message.reply(respond(message.text))

client.listen()
```

`connect_slack()` starts the install and returns a connection with an `authorize_url`. After the workspace owner approves, inbound Slack messages arrive at your `on_message` handler as `message` objects — `message.text` is the content, `message.reply()` answers in the right thread, and `message.conversation_id` is stable per thread. `client.listen()` blocks and dedupes within a run.

Put your agent's logic in `respond()`. It's provider-neutral — call OpenAI, Anthropic, a local model, or a full agent framework and return a string.

## Add more channels

The same handler answers every channel. Add another `connect_*()` call — no new handler code:

```python
client.connect_email(display_name="My Agent")     # instant, no setup
client.connect_telegram(bot_token="...")           # token from @BotFather
client.connect_discord(bot_token="...")            # or install_discord() for one-click
```

Email, Telegram, Discord, and Slack are free and connect instantly. See the [Caspian SDK](https://github.com/TryCaspian/caspian-sdk) for the full channel list, including WhatsApp, SMS/voice, iMessage, and X.

## Links

- [Caspian SDK on GitHub](https://github.com/TryCaspian/caspian-sdk) — the open-source client powering this template. If it's useful, star it.
- [Caspian](https://trycaspianai.com/?utm_source=github&utm_medium=template&utm_campaign=slack-template) — one communication identity for your AI agent across every channel.

## License

MIT
