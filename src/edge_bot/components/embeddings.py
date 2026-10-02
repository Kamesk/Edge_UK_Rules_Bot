from langchain_community.embeddings import HuggingFaceBgeEmbeddings

def load_embeddings():
    return HuggingFaceBgeEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={'device': 'cpu'},
        encode_kwargs={'normalize_embeddings': True}
    )