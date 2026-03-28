from fastapi import FastAPI
from pydantic import BaseModel

# 🔥 import your existing functions
from rag import generate_answer, handle_basic_intents, store_order

app = FastAPI()

# request format
class Query(BaseModel):
    message: str

# test route
@app.get("/")
def home():
    return {"message": "Coffee Shop Chatbot API running ☕"}

# main chatbot route
@app.post("/chat")
def chat(query: Query):
    user_query = query.message

    # 🔥 store order in Firebase
    store_order(user_query)

    # 🔥 check intent
    intent = handle_basic_intents(user_query)
    if intent:
        return {"response": intent}

    # 🔥 RAG response
    answer = generate_answer(user_query)
    return {"response": answer}