Hybrid RAG Agent
Overview
The Hybrid RAG (Retrieval-Augmented Generation) Agent is an AI-powered question-answering system
that combines document retrieval with Large Language Models (LLMs) to generate accurate and
context-aware responses. The application allows users to upload PDF documents and ask questions
based on their content.
Features
Upload PDF documents
Extract and process text from PDFs
Create vector embeddings for document chunks
Store embeddings in a vector database
Retrieve relevant information using semantic search
Generate accurate answers using an LLM
User-friendly Streamlit interface
 Technologies Used
Python
Streamlit
LangChain
FAISS Vector Store
Hugging Face Embeddings
Google Gemini / OpenAI LLM
PyPDF2
Project Structure
RAG-AGENT/
│
├── app.py # Streamlit application
├── models.py # LLM and embedding configuration
├── data/ # PDF documents
├── vectorstore/ # Stored vector embeddings
├── requirements.txt # Required packages
├── README.md # Project documentation
└── .env # API keys

1
Installation
1. Clone the Repository
git clone https://github.com/your-username/RAG-AGENT.git
cd RAG-AGENT
2. Create Virtual Environment
python -m venv .venv
3. Activate Virtual Environment
Windows
.venv\Scripts\activate
Linux/Mac
source .venv/bin/activate
4. Install Dependencies
pip install -r requirements.txt
5. Configure API Key
Create a .env file and add:
GOOGLE_API_KEY=your_api_key
or
OPENAI_API_KEY=your_api_key
Run the Application
streamlit run app.py
The application will open in your browser at:
2
http://localhost:8501
How It Works
User uploads a PDF document.
Text is extracted and split into chunks.
Chunks are converted into vector embeddings.
Embeddings are stored in a vector database.
User asks a question.
Relevant document chunks are retrieved.
LLM generates an answer using retrieved context.
Final response is displayed to the user.
Use Cases
Document Question Answering
Research Assistance
Academic Projects
Knowledge Management
Enterprise Document Search
 Sample Query
Question:
What is Artificial Intelligence?
Answer:
Artificial Intelligence (AI) is the simulation of human intelligence by
machines that are programmed to think, learn, and solve problems.
Future Enhancements
Multi-PDF Support
Chat History
Voice Input
Advanced Retrieval Techniques
Cloud Deployment
Multiple LLM Integration
Author
Shivaganga Kubre
B.Tech Student | AI & Data Science Enthusiast

License
This project is developed for educational and learning purposes.
