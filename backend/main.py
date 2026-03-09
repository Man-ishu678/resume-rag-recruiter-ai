from fastapi import FastAPI, UploadFile, File, Form, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import shutil
import os

from database import SessionLocal, engine, Base
from models import Recruiter
from schemas import RecruiterCreate, RecruiterLogin
from auth import hash_password, verify_password, create_access_token
from rag_pipeline import process_resume, ask_question
from schemas import QuestionRequest
from auth import get_current_user

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Resume Q&A API with Auth")

# Cross Origin Resourse Sharing Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# registeration endpoint
@app.post("/register")
def register(user: RecruiterCreate, db: Session = Depends(get_db)):
    existing = db.query(Recruiter).filter(Recruiter.email == user.email).first()
    if existing:
        raise HTTPException(status_code=409, detail="Email already registered")

    new_user = Recruiter(
        email=user.email,
        hashed_password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "Recruiter registered successfully"}


# Login endpoint
@app.post("/login")
def login(user: RecruiterLogin, db: Session = Depends(get_db)):
    recruiter = db.query(Recruiter).filter(Recruiter.email == user.email).first()

    if not recruiter or not verify_password(user.password, recruiter.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"sub": recruiter.email})
    return {"access_token": token, "token_type": "bearer"}


# Upload Resume endpoint
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "resume.pdf")

@app.post("/upload_resume")
async def upload_resume(file: UploadFile = File(...)):
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)

    with open(DATA_PATH, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    process_resume(DATA_PATH)
    return {"message": "Resume processed successfully"}


# ask endpoint (protected)
@app.post("/ask")
def ask_question_endpoint(
    request: QuestionRequest,
    current_user: Recruiter = Depends(get_current_user)
):
    answer = ask_question(request.question)
    return {"answer": answer}