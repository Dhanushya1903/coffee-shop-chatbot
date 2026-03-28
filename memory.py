from firebase_config import db
from datetime import datetime
from google.cloud.firestore_v1 import Query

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
        .order_by("timestamp", direction=Query.DESCENDING)\
        .limit(limit).stream()

    history = []
    for doc in reversed(list(docs)):
        history.append(doc.to_dict())

    return history