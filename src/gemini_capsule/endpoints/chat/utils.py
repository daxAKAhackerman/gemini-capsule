from enum import StrEnum, auto

from gemini_serpens.response import (
    GeminiException,
    PermanentFailureStatusCode,
)

from gemini_capsule.database.database import db_session
from gemini_capsule.database.utils import get_or_create_user


class ChatStyle(StrEnum):
    PREFORMATTED = auto()
    TEXT = auto()
    QUOTE = auto()
    LIST = auto()


class ChatOrder(StrEnum):
    ASC = auto()
    DESC = auto()


SET_CHAT_STYLE_PROMPT = f"Choose your chat rendering style: [{ChatStyle.PREFORMATTED}/{ChatStyle.TEXT}/{ChatStyle.QUOTE}/{ChatStyle.LIST}]"


def set_chat_style(user_id: str, style: str) -> None:
    if style not in ChatStyle:
        raise GeminiException(
            code=PermanentFailureStatusCode.BAD_REQUEST,
            error_msg=f"'{style}' is not a valid style",
        )

    with db_session() as session:
        user = get_or_create_user(session=session, user_id=user_id)
        user.chat_room_style = style
        session.commit()


def set_chat_order(user_id: str, order: str) -> None:
    if order not in ChatOrder:
        raise GeminiException(
            code=PermanentFailureStatusCode.BAD_REQUEST,
            error_msg=f"'{order}' is not a valid order",
        )

    with db_session() as session:
        user = get_or_create_user(session=session, user_id=user_id)
        user.chat_room_order = order
        session.commit()
