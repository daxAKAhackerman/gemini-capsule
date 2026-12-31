from typing import Annotated

from gemini_serpens import Router, WorkerManager
from gemini_serpens.gemtext import Gemtext, HeadingLevel
from gemini_serpens.request import ClientTLSCertificate, UserInput
from gemini_serpens.response import (
    RedirectionResponse,
    SuccessResponse,
)

from gemini_capsule.database.database import db_session
from gemini_capsule.database.utils import get_or_create_user
from gemini_capsule.endpoints.chat.utils import (
    SET_CHAT_STYLE_PROMPT,
    ChatOrder,
    ChatStyle,
    set_chat_order,
    set_chat_style,
)
from gemini_capsule.endpoints.settings.utils import set_name

router = Router()


@router.add("")
def settings(
    client_tls_certificate: Annotated[
        ClientTLSCertificate,
        "You need a client TLS certificate to access identity settings!",
    ],
):
    gemtext = Gemtext()
    gemtext.add_heading(level=HeadingLevel.HEADING, text="dax's Retreat - Settings")

    gemtext.add_heading(level=HeadingLevel.SUB_HEADING, text="General")

    with db_session() as session:
        user = get_or_create_user(
            session=session, user_id=client_tls_certificate.fingerprint
        )
        gemtext.add_link(
            url="settings/set-name",
            label="Set username"
            if user.name is None
            else f"Change username (currently: {user.name})",
        )

        gemtext.add_heading(level=HeadingLevel.SUB_HEADING, text="Chat")

        if user.chat_room_style not in {ChatStyle.PREFORMATTED, None}:
            gemtext.add_link(
                url=f"settings/set-chat-style?{ChatStyle.PREFORMATTED}",
                label="Set chat style: preformatted",
            )
        if user.chat_room_style != ChatStyle.TEXT:
            gemtext.add_link(
                url=f"settings/set-chat-style?{ChatStyle.TEXT}",
                label="Set chat style: text",
            )
        if user.chat_room_style != ChatStyle.QUOTE:
            gemtext.add_link(
                url=f"settings/set-chat-style?{ChatStyle.QUOTE}",
                label="Set chat style: quote",
            )
        if user.chat_room_style != ChatStyle.LIST:
            gemtext.add_link(
                url=f"settings/set-chat-style?{ChatStyle.LIST}",
                label="Set chat style: list",
            )

        if user.chat_room_order == ChatOrder.DESC:
            gemtext.add_link(
                url=f"settings/set-chat-ordering?{ChatOrder.ASC}",
                label="Set chat ordering: oldest to newest",
            )
        else:
            gemtext.add_link(
                url=f"settings/set-chat-ordering?{ChatOrder.DESC}",
                label="Set chat ordering: newest to oldest",
            )

    gemtext.add_heading(level=HeadingLevel.SUB_HEADING, text="☠️ Danger zone")
    gemtext.add_link(
        url="settings/delete-data", label="⚠️ Delete all my data (cannot be undone)"
    )

    return SuccessResponse(body=gemtext)


@router.add("set-name")
def set_name_from_settings(
    client_tls_certificate: ClientTLSCertificate,
    username: Annotated[UserInput, r"Choose a username ([a-zA-Z\d]{2-32})"],
):
    set_name(user_id=client_tls_certificate.fingerprint, username=username.data)

    return RedirectionResponse("/settings")


@router.add("set-chat-style")
def set_chat_style_from_settings(
    client_tls_certificate: ClientTLSCertificate,
    style: Annotated[UserInput, SET_CHAT_STYLE_PROMPT],
):
    set_chat_style(user_id=client_tls_certificate.fingerprint, style=style.data)

    return RedirectionResponse("/settings")


@router.add("set-chat-ordering")
def set_chat_ordering_from_settings(
    client_tls_certificate: ClientTLSCertificate,
    order: Annotated[
        UserInput,
        f"Choose the ordering of the chat log: [{ChatOrder.ASC}/{ChatOrder.DESC}]",
    ],
):
    set_chat_order(user_id=client_tls_certificate.fingerprint, order=order.data)

    return RedirectionResponse("/settings")


@router.add("delete-data")
def delete_data(
    client_tls_certificate: ClientTLSCertificate,
    confirmation: Annotated[
        UserInput, "Are you sure you want to delete all your data? [y/N]"
    ],
):
    if confirmation.data.lower() == "y":
        WorkerManager().dispatch(
            "delete_data", kwargs={"user_id": client_tls_certificate.fingerprint}
        )

        return RedirectionResponse("/")

    return RedirectionResponse("/settings")
