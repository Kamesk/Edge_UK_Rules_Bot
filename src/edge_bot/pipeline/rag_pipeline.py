from functools import lru_cache
from langchain.prompts import PromptTemplate
from langchain.chains import RetrievalQA
from ..components.document_loader import load_documents
from ..components.embeddings import load_embeddings
from ..components.vectorstore import build_vectorstore
from ..components.llm_loader import load_llm
from ..components.sqlite_logger import SQLiteLogger
from ..utils.text_cleaner import clean_documents
from ..config.configuration import TOP_K


@lru_cache(maxsize=1)
def initialize_pipeline():

    docs = load_documents()
    docs = clean_documents(docs)

    embeddings = load_embeddings()
    vectorstore = build_vectorstore(docs, embeddings)
    retriever = vectorstore.as_retriever(search_kwargs={"k": TOP_K})

    llm = load_llm()

    template = """
Only answer using provided context.
If not found, respond exactly: not sure

Context:
{context}

Question:
{question}

Answer:
"""

    prompt = PromptTemplate(
        template=template,
        input_variables=["context", "question"]
    )

    chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        chain_type_kwargs={"prompt": prompt}
    )

    logger = SQLiteLogger()

    return chain, logger


def ask_question(user_input: str) -> str:
    chain, logger = initialize_pipeline()
    result = chain({"query": user_input})
    answer = result["result"]

    logger.log(user_input, answer)

    return answer