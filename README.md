# ☕ AI-Powered Coffee Shop Chatbot

An intelligent coffee shop chatbot built using **RAG (Retrieval-Augmented Generation)**, **Pinecone**, **Gemini API**, and **Firebase**, enhanced with a **product recommendation system (Apriori algorithm)** and modular **agent-based architecture**.

---

## 🚀 Features

* 🤖 **AI Chatbot** powered by Gemini API
* 🔍 **RAG Architecture** using Pinecone vector database
* 🧠 **Semantic Search** with BGE embeddings
* 💾 **User Order Storage** using Firebase Firestore
* 📊 **Product Recommendation System** using Apriori algorithm
* 🧩 **Agent-based Design** for orchestration
* ⚡ **Modular & Scalable Architecture** (ready for FastAPI & WhatsApp integration)

---

## 🏗️ Architecture

```
User Input
   ↓
Agent (agent.py)
   ├── Store Orders (Firebase)
   ├── Recommend Products (Apriori)
   ├── Generate Answer (RAG + Gemini)
   ↓
Final Response
```

---

## 📂 Project Structure

```
Coffee_Shop_Chatbot/
│
├── rag.py                # Core logic (RAG + Firebase + Apriori)
├── agent.py             # Orchestration layer
├── main.py              # Entry point (chat interface)
├── menu.json            # Menu data
├── Marryway_data.json   # Detailed cafe data
├── firebase_key.json    # Firebase credentials (keep private)
├── config.py            # API keys (Pinecone, Gemini)
├── requirements.txt     # Dependencies
```

---

## ⚙️ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/coffee-shop-chatbot.git
cd coffee-shop-chatbot
```

---

### 2️⃣ Create virtual environment

```bash
python -m venv rag_env
rag_env\Scripts\activate   # Windows
```

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Configuration

Create a `config.py` file:

```python
PINECONE_API_KEY = "your_pinecone_api_key"
GEMINI_API_KEY = "your_gemini_api_key"
```

---

### 🔥 Firebase Setup

1. Go to Firebase Console
2. Create a project
3. Enable **Firestore Database**
4. Download service account key
5. Save as:

```text
firebase_key.json
```

---

## 📊 Load Data into Pinecone

Run once to upload documents:

```bash
python rag.py
```

---

## 💬 Run the Chatbot

```bash
python main.py
```

---

## 🧪 Example Queries

```
I want latte
Suggest something sweet and cold
I have a headache
What’s on your menu?
```

---

## 🧠 How It Works

### 🔹 RAG (Retrieval-Augmented Generation)

* Converts menu & cafe data into embeddings
* Stores them in Pinecone
* Retrieves relevant context for each query

---

### 🔹 Apriori Algorithm

* Uses stored user orders from Firebase
* Finds frequent item combinations
* Suggests:

```
Customers also liked: brownie
```

---

### 🔹 Agent System

* Acts as decision layer
* Combines:

  * AI response
  * Recommendations
  * Data storage

---

## 🚀 Future Enhancements

* 📱 WhatsApp integration (Meta Graph API)
* 🌐 FastAPI backend deployment
* 🧠 LangChain full agent integration
* 👤 Personalized recommendations
* 📊 Analytics dashboard

---

## 🛠️ Tech Stack

* **Python**
* **Pinecone (Vector DB)**
* **Sentence Transformers (BGE embeddings)**
* **Google Gemini API**
* **Firebase Firestore**
* **mlxtend (Apriori Algorithm)**
* **FastAPI (planned)**
* **LangChain (planned)**

---

## ⚠️ Notes

* Firebase key and API keys should NOT be pushed to GitHub
* Add them to `.gitignore`

---

## 📌 Author

👩‍💻 Dhanushya
MSc Decision & Computing Sciences
Aspiring Data Scientist 🚀

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
