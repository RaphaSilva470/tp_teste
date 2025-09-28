from pydantic import BaseModel
from datetime import datetime

# --- Usuários ---
class UserCreate(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str

    class Config:
        from_attributes = True

# --- Perguntas ---
class QuestionCreate(BaseModel):
    text: str
    category: str
    difficulty: str
    correct_answer: str
    options: str
    explanation: str | None = None

class QuestionResponse(BaseModel):
    id: int
    text: str
    category: str
    difficulty: str
    options: str
    explanation: str | None = None

    class Config:
        from_attributes = True

# --- Pontuação ---
class ScoreCreate(BaseModel):
    user_id: int
    question_id: int
    correct: bool
    points: int

class ScoreResponse(BaseModel):
    id: int
    user_id: int
    question_id: int
    correct: bool
    points: int
    timestamp: datetime

    class Config:
        from_attributes = True
