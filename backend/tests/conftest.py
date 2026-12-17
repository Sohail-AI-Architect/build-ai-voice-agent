import os, sys
from pathlib import Path

# Ensure backend package root is importable
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

os.environ.setdefault("GROQ_API_KEY", "")
os.environ.setdefault("ELEVENLABS_API_KEY", "")
os.environ.setdefault("AUTH_SECRET", "test-secret")
os.environ.setdefault("PLANTAI_PERSISTENCE_ENABLED", "false")
