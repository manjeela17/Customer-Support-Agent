#### BANK CUSTOMER SUPPORT AGENT
11:45 --- 2026-03-30

-learnt about the system, the control flow of the project

## general outline of the system

-load the data with TextLoader(langchain)
-embed chunks of FAQ docs with GoogleGenerativeAIEmbeddings(langchain-google-genai)
-store embedded vectors in faiss-cpu
-get user query
-embed user query
-search and retrieve similar chunks from faiss database with RetrievalQAChain
-send chunks + query to LLM 
-give the answer

# LOGS
13:11
-got api key
-stored api_key in .env, created .gitignore
-created virtual environment
-added .env and myenv. to .gitignore

13:42
-got the setup ready, installed necessary libraries
-generate FAQ.txt with the help of chatgpt
-importing TextLoader took a long time so now switching to .ipynb

15:27
-FAQ.txt loaded with TextLoader
-for text_splitting chunk_size = 300 & chunk_overlap = 50

18:20
-figured out chunk is a list of documents
-calculate the lenght of charaters of chunks and compared it with the document which were close enough
    i.e len(chunks) = 1980  and len(FAQ.txt) = 1994

19:13
-initialized embeddings model using api_key from .env
-output dimensionality has to be same for two models to work

19:40
-chunks and embeddings were passed to FAISS using FAISS.from_documents() and stored in vector_store_contents

19:48
-stored the vector_contents locally in "faiss_vector_index" using save_local()


