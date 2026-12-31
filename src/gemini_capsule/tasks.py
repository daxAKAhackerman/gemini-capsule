from gemini_serpens import TaskRegistry

from gemini_capsule.database.database import db_session
from gemini_capsule.database.models import User

task_registry = TaskRegistry()


@task_registry.register_task("delete_data")
def delete_data(*args: tuple, **kwargs: dict) -> None:
    user_id = kwargs["user_id"]

    with db_session() as session:
        user = session.query(User).filter_by(id=user_id).one_or_none()

        if user is None:
            return

        for log in user.messages:
            log.log = "[deleted message]"
            log.sender_id = None

        session.delete(user)
        session.commit()
