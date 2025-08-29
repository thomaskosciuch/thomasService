from typing import TypedDict, List, Literal


class BotProfileIcons(TypedDict):
    image_36: str
    image_48: str
    image_72: str


class BotProfile(TypedDict):
    id: str
    app_id: str
    user_id: str
    name: str
    icons: BotProfileIcons
    deleted: bool
    updated: int
    team_id: str


class RichTextElementText(TypedDict):
    type: Literal["text"]
    text: str


class RichTextSection(TypedDict):
    type: Literal["rich_text_section"]
    elements: List[RichTextElementText]


class RichTextBlock(TypedDict):
    type: Literal["rich_text"]
    block_id: str
    elements: List[RichTextSection]


class SlackMessage(TypedDict):
    user: str
    type: Literal["message"]
    ts: str
    bot_id: str
    app_id: str
    text: str
    team: str
    bot_profile: BotProfile
    blocks: List[RichTextBlock]


class SlackResponse(TypedDict):
    ok: bool
    channel: str
    ts: str
    message: SlackMessage

