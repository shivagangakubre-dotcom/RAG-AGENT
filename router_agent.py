from dotenv import load_dotenv
load_dotenv()

import os

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from tavily import TavilyClient

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = Chroma(
    persist_directory="db",
    embedding_function=embeddings
)

retriever = db.as_retriever(search_kwargs={"k": 3})

tavily = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

while True:

    question = input("\nAsk Question: ")

    if question.lower() == "exit":
        break

    routing_prompt = f"""
    Decide whether this question needs:

    PDF
    or
    WEB

    Question:
    {question}

    Reply with only PDF or WEB.
    """

    route = llm.invoke(routing_prompt).content.strip().upper()

    print(f"\nRoute Selected: {route}")

    if "PDF" in route:

        docs = retriever.invoke(question)

        context = "\n".join(
            [doc.page_content for doc in docs]
        )

    else:

        result = tavily.search(
            query=question,
            max_results=3
        )

        context = str(result)

    final_prompt = f"""
    Context:
    {context}

    Question:
    {question}

    Answer clearly.
    """

    answer = llm.invoke(final_prompt)

    print("\nAnswer:")
    print(answer.content)