from sqlalchemy.orm import Session
from app import database, crud, schemas

db = database.SessionLocal()

# Lista de perguntas (use o campo correto 'question')
questions = [
    {
        "text": "Qual a capital do Brasil?",
        "category": "Geografia",
        "difficulty": "Fácil",
        "correct_answer": "Brasília",
        "options": "Brasília,Rio de Janeiro,São Paulo,Belo Horizonte"
    },
    {
        "text": "A água ferve a 100°C?",
        "category": "Ciência",
        "difficulty": "Fácil",
        "correct_answer": "Verdadeiro",
        "options": "Verdadeiro,Falso"
    },
    {
        "text": "Quem pintou a Mona Lisa?",
        "category": "Arte",
        "difficulty": "Médio",
        "correct_answer": "Leonardo da Vinci",
        "options": "Leonardo da Vinci,Michelangelo,Rafael,Donatello"
    },
]


# Inserir perguntas
for q in questions:
    crud.create_question(db, schemas.QuestionCreate(**q))

db.close()
print("Banco populado com sucesso!")
