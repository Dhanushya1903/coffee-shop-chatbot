import firebase_admin
from firebase_admin import credentials, firestore

cred = credentials.Certificate("C:/Coffee_Shop_Chatbot/firebase_key.json")
firebase_admin.initialize_app(cred)

db = firestore.client()