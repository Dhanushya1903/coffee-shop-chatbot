from firebase_config import db

def get_current_order(user_id):
    doc = db.collection("orders").document(user_id).get()
    return doc.to_dict() if doc.exists else None


def update_order(user_id, item=None, qty=None):
    order_ref = db.collection("orders").document(user_id)

    current = order_ref.get()
    if current.exists:
        data = current.to_dict()
    else:
        data = {"item": None, "qty": 0}

    if item:
        data["item"] = item

    if qty:
        data["qty"] = qty

    order_ref.set(data)
    return data


def clear_order(user_id):
    db.collection("orders").document(user_id).delete()