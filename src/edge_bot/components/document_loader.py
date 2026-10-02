from langchain_community.document_loaders import PyPDFDirectoryLoader
from ..config.configuration import ARTIFACTS_PATH

def load_documents():
    loader = PyPDFDirectoryLoader(str(ARTIFACTS_PATH))
    return loader.load()