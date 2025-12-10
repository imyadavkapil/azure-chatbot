from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI
import os
from openai import AzureOpenAI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel


app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str


FOUNDARY_ENDPOINT = os.getenv("AZURE_ENDPOINT", "").rstrip("/")
FOUNDARY_API_KEY = os.getenv("AZURE_API_KEY")
FOUNDARY_MODEL = os.getenv("AZURE_DEPLOYMENT_NAME", "gpt-5-mini")
FOUNDARY_API_VERSION = os.getenv("AZURE_API_VERSION", "2025-04-01-preview")

model_name = "gpt-5-mini"
deployment = "gpt-5-mini"

if not (FOUNDARY_ENDPOINT and FOUNDARY_API_KEY and FOUNDARY_API_VERSION):
    print("Environment variables are missing")

client = AzureOpenAI(
    api_version=FOUNDARY_API_VERSION,
    azure_endpoint=FOUNDARY_ENDPOINT,
    api_key=FOUNDARY_API_KEY,
)


@app.post("/chat")
def chat(req: ChatRequest):
    response = client.chat.completions.create(
        model="gpt-5-mini",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": req.message}
        ],
        max_completion_tokens=2048
    )

    reply = response.choices[0].message.content
    return {"response": reply}

