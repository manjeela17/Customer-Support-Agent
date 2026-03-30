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

