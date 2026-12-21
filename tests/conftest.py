import os
import sys
import tempfile

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [RACINE, os.path.join(RACINE, "tp1")]  # rag/, evaluation/ et le code du TP1 (tp1/app)
os.environ.setdefault("BASE_SQLITE", tempfile.mktemp())
os.environ.setdefault("FICHIER_REGLAGES", tempfile.mktemp())
os.environ.setdefault("RAG_DSN", "postgresql://rag:rag@localhost:5433/rag")
