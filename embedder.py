from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv
import os
import getpass
from loader import chunks

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not os.getenv("GEMINI_API_KEY"):
    os.environ["GEMINI_API_KEY"] = getpass.getpass("Enter your Google API key: ")

embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2-preview")
vectorstore_contents = FAISS.from_documents(chunks, embeddings)

vectorstore_contents.save_local("faiss_vector_index")

