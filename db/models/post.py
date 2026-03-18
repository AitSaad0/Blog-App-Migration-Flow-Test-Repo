# db/models/post.py
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, ForeignKey
from db.base import Base

class Post(Base):
    __tablename__ = "posts"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))