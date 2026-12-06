from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from main import system_message, client
import os


app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=[os.getenv("FRONTEND_URL")], allow_methods=["*"], allow_headers=["*"])

class chatRequest(BaseModel):
  question: str

@app.post("/chat")
def chat(body: chatRequest):
  response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
      system_message,
      {
        "role": "user",
        "content": body.question
      }
    ]
  )
  return {
    "answer": response.choices[0].message.content
  }



