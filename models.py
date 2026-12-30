from sqlalchemy import Integer, Text
from sqlalchemy.orm import Mapped, mapped_column

from db import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    username: Mapped[str] = mapped_column(Text, nullable=False, unique=True)
    # argon2 tallentaa saltin osaksi hash-merkkijonoa,
    # joten erillistä salt-saraketta ei tarvita
    hashed_password: Mapped[str] = mapped_column(Text, nullable=False)