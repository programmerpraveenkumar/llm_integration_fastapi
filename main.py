from fastapi import FastAPI
from models import AskRequest,SampleRequest
from rag import rag_answer
import requests
app = FastAPI()

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/api/ask")
def ask_ai(data: SampleRequest):
    # /http://localhost:11434/api/tags

# calling the ollama model with prompt
    res = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model":"codellama:7b", 
            "prompt": data.prompt,
            "stream":False
        }
    )
    #response from ollama(tinylaama llm)
    res =res.json()['response']
    # print(res);
    return {"response":res}