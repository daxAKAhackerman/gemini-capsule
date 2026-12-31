from sqlalchemy import ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import Mapped, mapped_column, relationship

Base = declarative_base()


class User(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(nullable=True, unique=True)
    chat_room_style: Mapped[str] = mapped_column(nullable=True)
    chat_room_order: Mapped[str] = mapped_column(nullable=True)

    messages: Mapped[list[ChatLog]] = relationship(back_populates="sender")


class ChatLog(Base):
    __tablename__ = "chatlog"

    id: Mapped[int] = mapped_column(autoincrement=True, primary_key=True)
    log: Mapped[str] = mapped_column(nullable=False)
    sender_id: Mapped[str | None] = mapped_column(
        ForeignKey(User.id, name="user_owns_chatlogs"), nullable=True
    )
    sent_at: Mapped[int] = mapped_column(nullable=False)

    sender: Mapped[User | None] = relationship(back_populates="messages")
