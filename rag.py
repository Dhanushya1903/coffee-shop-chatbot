import json
import requests
from pinecone import Pinecone
from config import *
from sentence_transformers import SentenceTransformer
from rapidfuzz import fuzz
from datetime import datetime

import firebase_admin
from firebase_admin import credentials, firestore

import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules
import warnings
warnings.filterwarnings("ignore")

cred = credentials.Certificate("firebase_key.json")
firebase_admin.initialize_app(cred)
db = firestore.client()

embed_model = SentenceTransformer("BAAI/bge-base-en-v1.5")

def get_embedding(text, is_query=False):
    prefix = "Represent this query for retrieving relevant documents: " if is_query else "Represent this document for retrieval: "
    return embed_model.encode(prefix + text).tolist()

pc = Pinecone(api_key=PINECONE_API_KEY)
index = pc.Index("coffee-shop-chatbot")



def save_message(user_id, role, text):
    db.collection("users").document(user_id)\
      .collection("messages").add({
          "role": role,
          "text": text,
          "timestamp": datetime.utcnow()
      })

def get_chat_history(user_id, limit=5):
    docs = db.collection("users").document(user_id)\
        .collection("messages")\
        .order_by("timestamp", direction=firestore.Query.DESCENDING)\
        .limit(limit).stream()

    history = []
    for doc in reversed(list(docs)):
        history.append(doc.to_dict())

    return history



def get_current_order(user_id):
    doc = db.collection("orders").document(user_id).get()
    return doc.to_dict() if doc.exists else None

def update_order(user_id, item=None, qty=None):
    ref = db.collection("orders").document(user_id)
    doc = ref.get()

    if doc.exists:
        data = doc.to_dict()
    else:
        data = {"item": None, "qty": 0}

    if item:
        data["item"] = item
        data["qty"] = qty if qty else 1

    if qty and not item:
        data["qty"] = qty

    ref.set(data)
    return data


menu_items = ["latte", "cappuccino", "espresso", "brownie", "scone", "cold brew", "tea"]

def detect_item(query):
    for item in menu_items:
        if item in query.lower():
            return item
    return None

def extract_quantity(query):
    words = query.split()
    for w in words:
        if w.isdigit():
            return int(w)
    return None

def is_update_query(query):
    return any(x in query.lower() for x in ["make it", "change", "update"])



def get_transactions():
    docs = db.collection("orders").stream()
    return [doc.to_dict().get("items", []) for doc in docs]

def run_apriori():
    transactions = get_transactions()
    if len(transactions) < 3:
        return None

    items = list(set(item for t in transactions for item in t))
    encoded = [{item: (item in t) for item in items} for t in transactions]

    df = pd.DataFrame(encoded)
    frequent = apriori(df, min_support=0.3, use_colnames=True)

    if frequent.empty:
        return None

    rules = association_rules(frequent, metric="confidence", min_threshold=0.6)
    return rules if not rules.empty else None

def recommend_products(query):
    rules = run_apriori()
    if rules is None:
        return []

    recs = []
    for _, row in rules.iterrows():
        for item in list(row["antecedents"]):
            if item in query.lower():
                recs.extend(list(row["consequents"]))

    return list(set(recs))

# =========================================================
# 🔥 RETRIEVE
# =========================================================

def retrieve(query):
    query_vec = get_embedding(query, True)
    results = index.query(vector=query_vec, top_k=5, include_metadata=True)
    return [m["metadata"]["text"] for m in results["matches"]]

# =========================================================
# 🔥 MAIN RESPONSE FUNCTION
# =========================================================

def agent_response(user_id, query):

    # ---------------- ORDER LOGIC ----------------
    item = detect_item(query)
    qty = extract_quantity(query)

    # NEW ORDER
    if item:
        order = update_order(user_id, item=item, qty=qty)
        response = f"✅ Added {order['qty']} {order['item']} to your order ☕"

        save_message(user_id, "user", query)
        save_message(user_id, "bot", response)

        return response

    # UPDATE ORDER
    if is_update_query(query) and qty:
        order = update_order(user_id, qty=qty)
        response = f"🔄 Updated your order to {order['qty']} {order['item']}"

        save_message(user_id, "user", query)
        save_message(user_id, "bot", response)

        return response

    # ASK CURRENT ORDER
    if "what did i order" in query.lower():
        order = get_current_order(user_id)

        if order:
            response = f"You ordered {order['qty']} {order['item']} ☕"
        else:
            response = "You haven't placed any order yet."

        save_message(user_id, "user", query)
        save_message(user_id, "bot", response)

        return response

    # ---------------- MEMORY + RAG ----------------
    history = get_chat_history(user_id)
    context = "\n".join([f"{h['role']}: {h['text']}" for h in history])

    retrieved = "\n".join(retrieve(query))

    prompt = f"""
You are a coffee shop assistant.

Conversation history:
{context}

Context:
{retrieved}

User:
{query}
"""

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent?key={GEMINI_API_KEY}"

    response = requests.post(url, headers={"Content-Type": "application/json"},
                             json={"contents":[{"parts":[{"text":prompt}]}]})

    result = response.json()
    final = result["candidates"][0]["content"]["parts"][0]["text"]

    # SAVE MEMORY
    save_message(user_id, "user", query)
    save_message(user_id, "bot", final)

    return final