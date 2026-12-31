from gemini_serpens.request import ClientTLSCertificate, UserInput
from gemini_serpens.response import (
    GeminiException,
    PermanentFailureStatusCode,
)

from gemini_capsule.database.database import db_session
from gemini_capsule.database.models import User
from gemini_capsule.database.utils import get_user


def _set_name(
    client_tls_certificate: ClientTLSCertificate,
    username: UserInput,
):
    with db_session() as session:
        user = get_user(session=session, client_tls_certificate=client_tls_certificate)

        if session.query(User).filter_by(name=username.data).one_or_none() is not None:
            raise GeminiException(
                error_msg="Username is already taken",
            )

        if (
            not username.data.isalnum()
            or len(username.data) > 32
            or len(username.data) < 2
        ):
            raise GeminiException(
                code=PermanentFailureStatusCode.BAD_REQUEST,
                error_msg="Username must be only letters and numbers and between 2 and 32 characters",
            )

        user.name = username.data
        session.commit()
