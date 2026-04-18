"""
Entry point shim — lets you run `python main.py` from the project root
to start the dev MCP without needing the installed console script.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "mcp_dev"))

from src.server import main  # noqa: E402

if __name__ == "__main__":
    main()
