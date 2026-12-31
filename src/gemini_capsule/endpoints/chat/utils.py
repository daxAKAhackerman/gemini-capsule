from enum import StrEnum, auto

from gemini_serpens.request import ClientTLSCertificate, UserInput
from gemini_serpens.response import (
    GeminiException,
    PermanentFailureStatusCode,
)

from gemini_capsule.database.database import db_session
from gemini_capsule.database.utils import get_user


class ChatStyle(StrEnum):
    PREFORMATTED = auto()
    TEXT = auto()
    QUOTE = auto()
    LIST = auto()


def _set_chat_style(client_tls_certificate: ClientTLSCertificate, style: UserInput):
    if style.data not in ChatStyle:
        raise GeminiException(
            code=PermanentFailureStatusCode.BAD_REQUEST,
            error_msg=f"'{style.data}' is not a valid style",
        )

    with db_session() as session:
        user = get_user(session=session, client_tls_certificate=client_tls_certificate)
        user.chat_room_style = style.data
        session.commit()
