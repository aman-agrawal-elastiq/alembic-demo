from database import ReflectionBase
from sqlalchemy import Column, Integer, String, ForeignKey, Index, UniqueConstraint


class User(ReflectionBase):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)

    __table_args__ = (
        Index("ix_users_email", "email"),
        UniqueConstraint("email", name="uq_users_email"),
    )


class Post(ReflectionBase):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
    user_id = Column(Integer, ForeignKey(User.id, name="fk_posts_user_id_users"), nullable=False)