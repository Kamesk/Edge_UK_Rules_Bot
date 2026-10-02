from langchain.llms import CTransformers
from ..config.configuration import MODEL_PATH

def load_llm():
    return CTransformers(
        model=str(MODEL_PATH),
        model_type="llama",
        config={
            "max_new_tokens": 300,
            "temperature": 0.03,
            "context_length": 1000
        }
    )