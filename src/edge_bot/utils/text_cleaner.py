import re
from langchain.schema import Document

def clean_text(text: str) -> str:
    text = text.replace('\n', ' ')
    text = text.replace('-', '')
    text = ' '.join(text.split())
    text = re.sub(r'\n+', ' ', text)
    return text

def clean_documents(documents):
    return [
        Document(
            page_content=clean_text(doc.page_content),
            metadata=doc.metadata
        )
        for doc in documents
    ]