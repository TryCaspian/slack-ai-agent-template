"""A Slack AI agent, in one handler.

Connects a Slack app to Caspian and answers every message with respond().
Swap the body of respond() for a call to your LLM or agent framework.
"""

import os

from caspian_sdk import CommClient


def respond(text: str) -> str:
    """Your agent's brain. Replace this with a call to your LLM or agent."""
    return f"You said: {text}"


def main() -> None:
    client = CommClient()

    connection = client.connect_slack(
        slack_client_id=os.environ["SLACK_CLIENT_ID"],
        slack_client_secret=os.environ["SLACK_CLIENT_SECRET"],
        slack_signing_secret=os.environ["SLACK_SIGNING_SECRET"],
    )
    print("Open this URL to add the agent to your workspace:")
    print(connection["authorize_url"])

    @client.on_message
    def handle(message):
        message.reply(respond(message.text))

    print("Listening for Slack messages (Ctrl+C to stop)...")
    client.listen()


if __name__ == "__main__":
    main()
