import os
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

from slack_types import SlackResponse

client = WebClient(token=os.environ['SLACK_BOT_TOKEN'])


def send_message(channel_id: str, text: str):
    blocks = [
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": f"*{text}* :tada:"  # bold text with emoji
            }
        },
        {
            "type": "divider"  # adds a nice line separator
        },
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": "This is a beautiful block-based Slack message!"
            }
        }
    ]

    try:
        response = client.chat_postMessage(
            channel=channel_id,
            text=text,  # fallback for clients that don’t render blocks
            blocks=blocks
        )
        return response
    except SlackApiError as e:
        print(f"Error sending message: {e.response['error']}")


def send_reply(channel_id: str, thread_ts: str, text: str):
    blocks = [
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": f":speech_balloon: {text}"
            }
        }
    ]

    try:
        response = client.chat_postMessage(
            channel=channel_id,
            text=text,
            thread_ts=thread_ts,
            blocks=blocks
        )
        return response
    except SlackApiError as e:
        print(f"Error sending reply: {e.response['error']}")


if __name__ == "__main__":
    channel_id = os.environ['THOMAS_CHANNEL']  # Replace with your channel ID
    message_text = "Hello from Thomas number 2!"
    # thread_ts = "the_ts_of_the_message_to_reply_to"

    response: SlackResponse = send_message(channel_id, message_text)

    thread_ts = response['ts']

    send_reply(channel_id, thread_ts, "YAY I REPLIED TO THE THREAD!")
