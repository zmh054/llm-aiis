from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "chroma_db"
COLLECTION_NAME = "ccar25"
MODEL_NAME = "BAAI/bge-small-zh-v1.5"