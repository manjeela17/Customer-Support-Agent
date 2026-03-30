from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

loader = TextLoader(r"FAQ.txt") #class created with filepath
documents = loader.load()  #document loading

text_splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=50) 

chunks = text_splitter.split_documents(documents)






