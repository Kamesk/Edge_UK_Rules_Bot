from langchain_community.vectorstores import FAISS
from langchain.text_splitter import RecursiveCharacterTextSplitter
from ..config.configuration import CHUNK_SIZE, CHUNK_OVERLAP

def build_vectorstore(documents, embeddings):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    split_docs = splitter.split_documents(documents)

    return FAISS.from_documents(split_docs, embeddings)