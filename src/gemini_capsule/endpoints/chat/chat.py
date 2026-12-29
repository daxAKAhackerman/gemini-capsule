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
from sqlalchemy.orm import Session

from gemini_capsule.endpoints.chat.database import db_session
from gemini_capsule.endpoints.chat.models import ChatLog, User
from gemini_capsule.utils import ENGLISH_GEMINI_MIMETYPE

chat_router = Router()


@chat_router.add("")
def chat(
    client_tls_certificate: Annotated[
        ClientTLSCertificate, "You need a client TLS certificate to access the chat!"
    ],
):
    body = Gemtext()

    body.add_heading(level=HeadingLevel.HEADING, text="Chat room")

    with db_session() as session:
        user = get_user(session=session, client_tls_certificate=client_tls_certificate)

        if user.name is None:
            body.add_quote(
                text="The chat log will remain read-only until you assign a username to this certificate using the link below."
            )

        body.add_link(
            url="chat/register-name",
            label="👤 Set username"
            if user.name is None
            else f"👤 Change username (currently: {user.name})",
        )

        body.add_quote(
            text="Don't be shy! Even if nobody is in the chat room at this very moment, somebody will eventually stumble upon your message and reply!"
        )

        body.add_link(url="chat", label="🗘 Refresh")
        if user.name is not None:
            body.add_link(url="chat/send", label="✉️ Send message")

        logs = session.query(ChatLog).order_by(ChatLog.sent_at.desc()).limit(100).all()
        formatted_logs: list[str] = []
        for log in reversed(logs):
            formatted_logs.append(
                f"[{datetime.fromtimestamp(log.sent_at, UTC).strftime('%Y-%m-%d %H:%M:%S')}Z] <{log.sent_by}> {log.log}"
            )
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
            log.sent_by
            for log in logs
            if datetime.fromtimestamp(log.sent_at, UTC)
            >= datetime.now(UTC) - timedelta(hours=1)
        }
        body.add_list(
            items=list(
                [f"👤 {active_user}" for active_user in active_users]
                if active_users
                else ["Ain't Nobody Here but Us Chickens"]
            )
        )

        body.add_link(
            url="chat/history",
            label="📜 Chat only shows the last 100 messages, click here to see the full history",
        )
        body.add_link(url="/", label="🏠 Go back home")

    return SuccessResponse(body=body, mimetype=ENGLISH_GEMINI_MIMETYPE)


@chat_router.add("history")
def chat_history(client_tls_certificate: ClientTLSCertificate):
    with db_session() as session:
        logs = session.query(ChatLog).order_by(ChatLog.sent_at.desc()).all()
        formatted_logs: list[str] = []
        for log in reversed(logs):
            formatted_logs.append(
                f"[{datetime.fromtimestamp(log.sent_at, UTC).strftime('%Y-%m-%d %H:%M:%S')}Z] <{log.sent_by}> {log.log}"
            )

    return SuccessResponse(
        body="\r\n".join(formatted_logs),
        mimetype=Mimetype(type="text", subtype="plain"),
    )


@chat_router.add("register-name")
def register_name(
    client_tls_certificate: ClientTLSCertificate,
    username: Annotated[UserInput, r"Choose a username ([a-zA-Z\d]{2-32})"],
):
    with db_session() as session:
        user = get_user(session=session, client_tls_certificate=client_tls_certificate)

        if session.query(User).filter_by(name=username.data).one_or_none() is not None:
            return PermanentFailureResponse(
                error_msg="Username is already taken",
            )

        if (
            not username.data.isalnum()
            or len(username.data) > 32
            or len(username.data) < 2
        ):
            return PermanentFailureResponse(
                code=PermanentFailureStatusCode.BAD_REQUEST,
                error_msg="Username must be only letters and numbers and between 2 and 32 characters",
            )

        user.name = username.data
        session.commit()

    return RedirectionResponse("../chat")


@chat_router.add("send")
def send(client_tls_certificate: ClientTLSCertificate, message: UserInput):
    with db_session() as session:
        user = get_user(session=session, client_tls_certificate=client_tls_certificate)

        if re.search("```", message.data):
            return PermanentFailureResponse(
                code=PermanentFailureStatusCode.BAD_REQUEST,
                error_msg="The character sequence ``` cannot be sent",
            )

        log = ChatLog(
            log=message.data,
            sent_by=user.name,
            sent_at=int(datetime.now(UTC).timestamp()),
        )
        session.add(log)
        session.commit()

    return RedirectionResponse("../chat")


def get_user(session: Session, client_tls_certificate: ClientTLSCertificate) -> User:
    user = (
        session.query(User)
        .filter_by(id=client_tls_certificate.fingerprint)
        .one_or_none()
    )
    if user is None:
        user = User(id=client_tls_certificate.fingerprint)
        session.add(user)
        session.commit()

    return user
