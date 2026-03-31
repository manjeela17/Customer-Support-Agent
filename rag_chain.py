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


prompt = ChatPromptTemplate.from_template("""
You are a Banking Assistant.
Use the following context to answer the question.
If the answer is not in the context, say 'I don't have information on that.'.

Context: {context}
Question: {question}
Answer:                                                                         
""")

retriever = vector_db.as_retriever(search_type="similarity", search_kwargs = {"k":3})
#retriever | format_docs prompt | llm | output_parser

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | prompt
    | llm
    | StrOutputParser()
)

print(rag_chain.invoke("What is the current USD to NPR exchange rate?"))






