chat_history = []

while True:

    question = input("\nAsk Question: ")

    if question.lower() == "exit":
        break

    # your routing code here ...

    final_prompt = f"""
    Previous Conversation:
    {chat_history}

    Context:
    {context}

    Question:
    {question}

    Answer clearly.
    """

    answer = llm.invoke(final_prompt)

    print("\nAnswer:")
    print(answer.content)

    chat_history.append(
        f"User: {question}\nAssistant: {answer.content}"
    )