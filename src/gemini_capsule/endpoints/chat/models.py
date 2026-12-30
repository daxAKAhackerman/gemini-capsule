from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import Mapped, mapped_column

from gemini_capsule.endpoints.chat.database import engine

Base = declarative_base()


class User(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(nullable=True, unique=True)
    chat_room_style: Mapped[str] = mapped_column(nullable=True)

    # messages: Mapped[list[ChatLog]] = relationship(back_populates="sender")


class ChatLog(Base):
    __tablename__ = "chatlog"

    id: Mapped[int] = mapped_column(autoincrement=True, primary_key=True)
    log: Mapped[str] = mapped_column(nullable=False)
    sent_by: Mapped[str] = mapped_column(nullable=False)
    sender_id: Mapped[str] = mapped_column(nullable=True)
    # sender_id: Mapped[str] = mapped_column(ForeignKey(User.id), nullable=False)
    sent_at: Mapped[int] = mapped_column(nullable=False)

    # sender: Mapped[User] = relationship(back_populates="messages")


Base.metadata.create_all(engine)
