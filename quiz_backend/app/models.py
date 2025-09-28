from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from .database import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    profile = relationship("UserProfile", back_populates="user", uselist=False)
    scores = relationship("Score", back_populates="user")

class UserProfile(Base):
    __tablename__ = "user_profiles"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    avatar = Column(String, nullable=True)
    bio = Column(String, nullable=True)
    user = relationship("User", back_populates="profile")

class Question(Base):
    __tablename__ = "questions"
    id = Column(Integer, primary_key=True, index=True)
    category = Column(String, index=True)
    difficulty = Column(String)
    text = Column(String)
    correct_answer = Column(String)
    options = Column(String)  # CSV ou JSON
    explanation = Column(String, nullable=True)  # feedback imediato

class Score(Base):
    __tablename__ = "scores"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    question_id = Column(Integer, ForeignKey("questions.id"))
    correct = Column(Integer)  # 1 se acertou, 0 se errou
    points = Column(Integer)
    timestamp = Column(DateTime, default=datetime.utcnow)
    user = relationship("User", back_populates="scores")
    question = relationship("Question")
