from gemini_serpens.response import (
    GeminiException,
    PermanentFailureStatusCode,
)

from gemini_capsule.database.database import db_session
from gemini_capsule.database.models import User
from gemini_capsule.database.utils import get_or_create_user

SET_NAME_PROMPT = r"Choose a username ([a-zA-Z\d]{2-32})"


def set_name(
    user_id: str,
    username: str,
) -> None:
    with db_session() as session:
        user = get_or_create_user(session=session, user_id=user_id)

        if session.query(User).filter_by(name=username).one_or_none() is not None:
            raise GeminiException(
                error_msg="Username is already taken",
            )

        if not username.isalnum() or len(username) > 32 or len(username) < 2:
            raise GeminiException(
                code=PermanentFailureStatusCode.BAD_REQUEST,
                error_msg="Username must be only letters and numbers and between 2 and 32 characters",
            )

        user.name = username
        session.commit()
