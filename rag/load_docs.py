import os
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

def build_vector_db():
    load_dotenv()
    loader = TextLoader("data/docs/chennai_strike.txt")
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=700, chunk_overlap=100)
    chunks = splitter.split_documents(docs)

    embeddings = OpenAIEmbeddings()
    vectordb = Chroma.from_documents(chunks, embeddings, persist_directory="chroma_db")
    vectordb.persist()
    print(f"✅ Vector DB built at ./chroma_db with {len(chunks)} chunks")

if __name__ == "__main__":
    build_vector_db()
