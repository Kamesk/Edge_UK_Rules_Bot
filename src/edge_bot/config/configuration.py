from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[3]

ARTIFACTS_PATH = ROOT_DIR / "artifacts"
MODEL_PATH = ROOT_DIR / "model" / "tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf"
DB_PATH = ROOT_DIR / "chat_history.db"

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 100
TOP_K = 2