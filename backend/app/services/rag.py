import os
import google.generativeai as genai
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.document_loaders import DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS_DIR = os.path.join(BASE_DIR, "..", "data", "docs")
CHROMA_DIR = os.path.join(BASE_DIR, "..", "data", "chroma")

genai.configure(api_key=os.getenv("AIzaSyB1g9bm7hdz-HE6TGw6qmMpuf7BO0dsn5o"))

def build_vectorstore():
    loader = DirectoryLoader(DOCS_DIR, glob="**/*.md")
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    chunks = splitter.split_documents(docs)

    embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")

    vs = Chroma.from_documents(
        chunks,
        embedding=embeddings,
        persist_directory=CHROMA_DIR
    )
    vs.persist()
    return vs

def get_retriever():
    embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    vs = Chroma(
        persist_directory=CHROMA_DIR,
        embedding_function=embeddings
    )
    return vs.as_retriever(search_kwargs={"k": 4})
