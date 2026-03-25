"""Conftest for superagent tests — isolates sys.path so root __init__.py is not loaded."""
import sys
import os

# Add the agent-system root to sys.path so `superagent` package is importable
# without triggering the root __init__.py (which requires crewai)
_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if _root not in sys.path:
    sys.path.insert(0, _root)
