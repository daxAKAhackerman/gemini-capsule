import re
from datetime import UTC, datetime, timedelta
from typing import Annotated

from gemini_serpens import Router
from gemini_serpens.gemtext import Gemtext, HeadingLevel
from gemini_serpens.mimetype import Mimetype
from gemini_serpens.request import ClientTLSCertificate, UserInput
from gemini_serpens.response import (
    PermanentFailureResponse,
    PermanentFailureStatusCode,
    RedirectionResponse,
    SuccessResponse,
)

from gemini_capsule.database.database import db_session
from gemini_capsule.database.models import ChatLog
from gemini_capsule.database.utils import get_or_create_user
from gemini_capsule.endpoints.chat.utils import (
    SET_CHAT_STYLE_PROMPT,
    ChatOrder,
    ChatStyle,
    set_chat_order,
    set_chat_style,
)
from gemini_capsule.endpoints.settings.utils import SET_NAME_PROMPT, set_name
from gemini_capsule.utils import ENGLISH_GEMINI_MIMETYPE

router = Router()


@router.add("")
def chat(
    client_tls_certificate: Annotated[
        ClientTLSCertificate, "You need a client TLS certificate to access the chat!"
    ],
):
    body = Gemtext()

    body.add_heading(level=HeadingLevel.HEADING, text="dax's Retreat - Chat Room")

    with db_session() as session:
        user = get_or_create_user(
            session=session, user_id=client_tls_certificate.fingerprint
        )

        if user.name is None:
            body.add_quote(
                text="The chat log will remain read-only until you assign a username to this certificate using the link below."
            )
            body.add_link(url="chat/set-name", label="👤 Set username")

        body.add_quote(
            text="Don't be shy! Even if nobody is in the chat room at this very moment, somebody will eventually stumble upon your message and reply!"
        )

        if user.name is not None:
            body.add_link(url="chat/send", label="✉️ Send message")
        body.add_link(url="chat", label="🗘 Refresh")

        logs = session.query(ChatLog).order_by(ChatLog.sent_at.desc()).limit(100).all()
        formatted_logs: list[str] = []

        for log in logs if user.chat_room_order == ChatOrder.DESC else reversed(logs):
            sender_name = log.sender.name if log.sender else "[deleted user]"
            formatted_logs.append(
                f"[{datetime.fromtimestamp(log.sent_at, UTC).strftime('%Y-%m-%d %H:%M:%S')}Z] <{sender_name}> {log.log}"
            )
        if user.chat_room_style == ChatStyle.TEXT:
            body.add_text(
                text="\r\n".join([f"🗣️ {log}" for log in formatted_logs])
                or "Nothing to see yet!",
            )
        elif user.chat_room_style == ChatStyle.LIST:
            body.add_list(
                items=formatted_logs or ["Nothing to see yet!"],
            )
        elif user.chat_room_style == ChatStyle.QUOTE:
            body.add_text(
                text="\r\n".join([f"> 💬 {log}" for log in formatted_logs])
                or "> Nothing to see yet!",
            )
        else:
            body.add_pre_formatted_text(
                text="\r\n".join(formatted_logs) or "Nothing to see yet!",
                alt_text="Chat log",
            )

        if user.name is not None:
            body.add_link(url="chat/send", label="✉️ Send message")

        body.add_link(url="chat", label="🗘 Refresh")

        body.add_heading(
            level=HeadingLevel.SUB_HEADING, text="Users active in the last hour"
        )
        active_users: set[str] = {
            log.sender.name
            for log in logs
            if datetime.fromtimestamp(log.sent_at, UTC)
            >= datetime.now(UTC) - timedelta(hours=1)
            and log.sender
        }
        body.add_list(
            items=list(
                [f"👤 {active_user}" for active_user in active_users]
                if active_users
                else ["Ain't Nobody Here but Us Chickens"]
            )
        )

        body.add_heading(level=HeadingLevel.SUB_HEADING, text="Settings")
        body.add_link(
            url="chat/set-name",
            label="Set username"
            if user.name is None
            else f"Change username (currently: {user.name})",
        )

        if user.chat_room_style not in {ChatStyle.PREFORMATTED, None}:
            body.add_link(
                url=f"chat/set-chat-style?{ChatStyle.PREFORMATTED}",
                label="Set chat style: preformatted",
            )
        if user.chat_room_style != ChatStyle.TEXT:
            body.add_link(
                url=f"chat/set-chat-style?{ChatStyle.TEXT}",
                label="Set chat style: text",
            )
        if user.chat_room_style != ChatStyle.QUOTE:
            body.add_link(
                url=f"chat/set-chat-style?{ChatStyle.QUOTE}",
                label="Set chat style: quote",
            )
        if user.chat_room_style != ChatStyle.LIST:
            body.add_link(
                url=f"chat/set-chat-style?{ChatStyle.LIST}",
                label="Set chat style: list",
            )
        if user.chat_room_order == ChatOrder.DESC:
            body.add_link(
                url=f"chat/set-chat-ordering?{ChatOrder.ASC}",
                label="Set chat ordering: oldest to newest",
            )
        else:
            body.add_link(
                url=f"chat/set-chat-ordering?{ChatOrder.DESC}",
                label="Set chat ordering: newest to oldest",
            )

        body.add_heading(level=HeadingLevel.SUB_HEADING, text="Menu")
        body.add_link(
            url="chat/history",
            label="📜 Chat only shows the last 100 messages, click here to see the full history",
        )
        body.add_link(url="/", label="🏠 Go back home")

    return SuccessResponse(body=body, mimetype=ENGLISH_GEMINI_MIMETYPE)


@router.add("history")
def chat_history(client_tls_certificate: ClientTLSCertificate):
    with db_session() as session:
        logs = session.query(ChatLog).order_by(ChatLog.sent_at.desc()).all()
        formatted_logs: list[str] = []
        for log in reversed(logs):
            sender_name = log.sender.name if log.sender else "[deleted user]"
            formatted_logs.append(
                f"[{datetime.fromtimestamp(log.sent_at, UTC).strftime('%Y-%m-%d %H:%M:%S')}Z] <{sender_name}> {log.log}"
            )

    return SuccessResponse(
        body="\r\n".join(formatted_logs),
        mimetype=Mimetype(type="text", subtype="plain"),
    )


@router.add("set-name")
def set_name_from_chat(
    client_tls_certificate: ClientTLSCertificate,
    username: Annotated[UserInput, SET_NAME_PROMPT],
):
    set_name(user_id=client_tls_certificate.fingerprint, username=username.data)

    return RedirectionResponse("/chat")


@router.add("set-chat-style")
def set_chat_style_from_chat(
    client_tls_certificate: ClientTLSCertificate,
    style: Annotated[UserInput, SET_CHAT_STYLE_PROMPT],
):
    set_chat_style(user_id=client_tls_certificate.fingerprint, style=style.data)

    return RedirectionResponse("/chat")


@router.add("set-chat-ordering")
def set_chat_ordering_from_chat(
    client_tls_certificate: ClientTLSCertificate,
    order: Annotated[
        UserInput,
        f"Choose the ordering of the chat log: [{ChatOrder.ASC}/{ChatOrder.DESC}]",
    ],
):
    set_chat_order(user_id=client_tls_certificate.fingerprint, order=order.data)

    return RedirectionResponse("/chat")


@router.add("send")
def send(client_tls_certificate: ClientTLSCertificate, message: UserInput):
    with db_session() as session:
        user = get_or_create_user(
            session=session, user_id=client_tls_certificate.fingerprint
        )

        if re.search("```", message.data):
            return PermanentFailureResponse(
                code=PermanentFailureStatusCode.BAD_REQUEST,
                error_msg="The character sequence ``` cannot be sent",
            )

        log = ChatLog(
            log=message.data,
            sent_at=int(datetime.now(UTC).timestamp()),
            sender_id=user.id,
        )
        session.add(log)
        session.commit()

    return RedirectionResponse("/chat")
