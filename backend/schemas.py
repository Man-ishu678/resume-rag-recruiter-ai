from pydantic import BaseModel, EmailStr,Field

class RecruiterCreate(BaseModel):
    email: EmailStr
    password: str

class RecruiterLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str


class QuestionRequest(BaseModel):
    question: str = Field(..., min_length=1)