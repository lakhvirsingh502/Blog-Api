from sqlalchemy import Column, Integer, ForeignKey,String
from sqlalchemy.orm import relationship, declarative_base
Base = declarative_base()
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    password = Column(String)
    posts = relationship("Post", back_populates="users")

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    post = Column(String)
    user_id = Column(Integer, ForeignKey("users.id"))
    users = relationship("User", back_populates="posts")