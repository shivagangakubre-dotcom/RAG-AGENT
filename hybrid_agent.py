from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from tavily import TavilyClient

# Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

# Chroma DB
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = Chroma(
    persist_directory="db",
    embedding_function=embeddings
)

retriever = db.as_retriever(search_kwargs={"k": 3})

import os

tavily = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

while True:

    query = input("\nAsk Question: ")

    if query.lower() == "exit":
        break

    choice = input(
        "\n1. PDF Search\n2. Web Search\nChoose (1/2): "
    )

    if choice == "1":

        docs = retriever.invoke(query)

        context = "\n".join(
            [doc.page_content for doc in docs]
        )

    else:

        result = tavily.search(
            query=query,
            max_results=3
        )

        context = str(result)

    prompt = f"""
    Context:
    {context}

    Question:
    {query}

    Answer clearly.
    """

    response = llm.invoke(prompt)

    print("\nAnswer:")
    print(response.content)