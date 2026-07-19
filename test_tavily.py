from dotenv import load_dotenv
load_dotenv()

import os
from tavily import TavilyClient

client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

result = client.search(
    query="Latest AI news",
    max_results=2
)

print(result)