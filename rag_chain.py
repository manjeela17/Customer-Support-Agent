from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

from embedder import api_key

GEMINI_API_KEY = api_key

#prompt template 
prompt = ChatPromptTemplate.from_template(
    "Give me simple report about {topic}"
)


#model initialization
llm = ChatGoogleGenerativeAI(model = "gemini-2.5-flash",
                            temperature=0, # Crucial for banking!
                            max_tokens=None,
                            timeout=None,
                            max_retries=2, )

#loading FAISS into vector_db
folder_path = "faiss_vector_index"
embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2-preview")

vector_db = None
try:
    vector_db = FAISS.load_local(folder_path,
                                 embeddings=embeddings,
                                 allow_dangerous_deserialization=True )#because this is own file
except Exception as e:
    print(f"could not load FAISS: {e}")





