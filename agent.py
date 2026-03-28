from rag import generate_answer, recommend_products, store_order

def agent_response(user_query):
    # store order
    store_order(user_query)

    # get base answer
    answer = generate_answer(user_query)

    # get recommendations
    recs = recommend_products(user_query)

    # combine intelligently
    if recs:
        return f"{answer}\n\n👉 Customers also liked: {', '.join(recs)}"

    return answer