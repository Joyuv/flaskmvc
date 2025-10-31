from flask_login import UserMixin
from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase
from sqlalchemy import String


class Base(DeclarativeBase):
    pass


class User(UserMixin, Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(30), nullable=False)
    email: Mapped[str] = mapped_column(
        String(256), unique=True, nullable=False)
    senha: Mapped[str] = mapped_column(String(256), nullable=False)
