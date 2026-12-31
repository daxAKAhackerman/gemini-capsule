from sqlalchemy.orm import Session

from gemini_capsule.database.models import User


def get_or_create_user(session: Session, user_id: str) -> User:
    user = session.query(User).filter_by(id=user_id).one_or_none()
    if user is None:
        user = User(id=user_id)
        session.add(user)
        session.commit()

    return user
