from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, crud, database

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

# Dependência para obter o banco de dados
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Usuários ---
@app.post("/register", response_model=schemas.UserResponse)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = crud.get_user(db, user.username)
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    return crud.create_user(db, user)

# --- Perguntas ---
@app.get("/questions", response_model=list[schemas.QuestionResponse])
def list_questions(db: Session = Depends(get_db)):
    return crud.get_questions(db)

@app.post("/questions", response_model=schemas.QuestionResponse)
def add_question(question: schemas.QuestionCreate, db: Session = Depends(get_db)):
    return crud.create_question(db, question)

# --- Pontuação ---
@app.post("/score/", response_model=schemas.ScoreResponse)
def submit_answer(score: schemas.ScoreCreate, db: Session = Depends(get_db)):
    return crud.create_score(db, score)

@app.get("/score/{user_id}", response_model=list[schemas.ScoreResponse])
def read_scores(user_id: int, db: Session = Depends(get_db)):
    return crud.get_user_scores(db, user_id)

# --- Ranking ---
@app.get("/ranking/")
def ranking(db: Session = Depends(get_db)):
    return crud.get_ranking(db)
