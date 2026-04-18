#!/usr/bin/env python3
"""
Idempotently add the `dev` MCP entry to Claude Desktop's config.

- Backs up the existing config to claude_desktop_config.json.bak-<timestamp>
- Preserves any other mcpServers entries
- Uses the venv's python so it works even if `dev-mcp` isn't on PATH
- Safe to run more than once (overwrites the `dev` entry each time)

Usage:
    python scripts/install_claude_config.py
"""
from __future__ import annotations

import json
import os
import platform
import shutil
import sys
from datetime import datetime
from pathlib import Path


def config_path() -> Path:
    system = platform.system()
    if system == "Darwin":
        return Path.home() / "Library/Application Support/Claude/claude_desktop_config.json"
    if system == "Windows":
        appdata = os.environ.get("APPDATA")
        if not appdata:
            raise RuntimeError("APPDATA not set; cannot locate Claude config")
        return Path(appdata) / "Claude" / "claude_desktop_config.json"
    # Linux / other — Claude Desktop isn't officially supported but people do it
    return Path.home() / ".config/Claude/claude_desktop_config.json"


def main() -> int:
    project_root = Path(__file__).resolve().parents[1]
    venv_python = project_root / ".venv/bin/python"
    mcp_cwd = project_root / "mcp_dev"

    if not venv_python.exists():
        # Windows layout
        alt = project_root / ".venv/Scripts/python.exe"
        if alt.exists():
            venv_python = alt
        else:
            print(
                f"ERROR: venv python not found at {venv_python}.\n"
                f"Run scripts/install.sh (or create a venv and pip install -e mcp_dev) first.",
                file=sys.stderr,
            )
            return 1

    cfg = config_path()
    cfg.parent.mkdir(parents=True, exist_ok=True)

    # Load existing config, or start fresh.
    if cfg.exists():
        try:
            data = json.loads(cfg.read_text())
        except json.JSONDecodeError as e:
            print(f"ERROR: existing config at {cfg} is not valid JSON: {e}", file=sys.stderr)
            return 1
        # Back it up.
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        backup = cfg.with_suffix(cfg.suffix + f".bak-{stamp}")
        shutil.copy2(cfg, backup)
        print(f"==> Backed up existing config to: {backup}")
    else:
        data = {}
        print(f"==> No existing config at {cfg}; creating fresh.")

    servers = data.setdefault("mcpServers", {})
    already = "dev" in servers
    servers["dev"] = {
        "command": str(venv_python),
        "args": ["-m", "src.server"],
        "cwd": str(mcp_cwd),
    }

    cfg.write_text(json.dumps(data, indent=2) + "\n")

    action = "Updated" if already else "Added"
    print(f"==> {action} `dev` MCP entry in: {cfg}")
    print()
    print("Current mcpServers in config:")
    for name in servers:
        marker = "  * " if name == "dev" else "    "
        print(f"{marker}{name}")
    print()
    print("Next: fully quit and relaunch Claude Desktop, then check the")
    print("tools menu for `dev` and the slash menu for /dev_broaden, etc.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
