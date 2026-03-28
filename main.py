from rag import agent_response   

print("☕ Coffee Shop Chatbot (type 'exit' to stop)\n")

USER_ID = "user123"   # 🔥 simulate user (later WhatsApp number)

while True:
    user_query = input("You: ").strip()

    if user_query.lower() in ["exit", "quit"]:
        print("Bot: Thank you! Visit again ☕")
        break

    response = agent_response(USER_ID, user_query)   # 🔥 pass user_id
    print("Bot:", response)