"""Root-level Vercel Flask entrypoint forwarding to backend/app.py."""
import importlib.util
import sys
from pathlib import Path

_backend_dir = Path(__file__).resolve().parent / "backend"
sys.path.insert(0, str(_backend_dir))

_spec = importlib.util.spec_from_file_location("valkyrie_backend_app", _backend_dir / "app.py")
_mod = importlib.util.module_from_spec(_spec)
assert _spec and _spec.loader
_spec.loader.exec_module(_mod)
app = _mod.app
