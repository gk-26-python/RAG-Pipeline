import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")

_configured_directory = os.getenv("CHROMA_PERSIST_DIRECTORY") or "data/vector_store"
_persist_directory = Path(_configured_directory).expanduser()

CHROMA_PERSIST_DIRECTORY = (
    _persist_directory
    if _persist_directory.is_absolute()
    else PROJECT_ROOT / _persist_directory
).resolve()
