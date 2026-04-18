#!/usr/bin/env bash
# Install script for the dev MCP.
#
# Creates a local venv, installs the MCP in editable mode, and prints
# the next steps for wiring it into your Claude client.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
MCP_DIR="$PROJECT_ROOT/mcp_dev"
VENV_DIR="$PROJECT_ROOT/.venv"

echo "==> Project root: $PROJECT_ROOT"
echo "==> MCP dir:      $MCP_DIR"
echo "==> Venv dir:     $VENV_DIR"
echo

if [ ! -d "$VENV_DIR" ]; then
  echo "==> Creating venv at $VENV_DIR"
  python3 -m venv "$VENV_DIR"
fi

# shellcheck disable=SC1091
source "$VENV_DIR/bin/activate"

echo "==> Upgrading pip"
pip install --upgrade pip >/dev/null

echo "==> Installing dev MCP (editable)"
pip install -e "$MCP_DIR"

echo
echo "==> Done."
echo
echo "Next steps:"
echo
echo "  1. Verify the server starts:"
echo "       $VENV_DIR/bin/dev-mcp"
echo "     (it will wait for stdio input — Ctrl-C to exit)"
echo
echo "  2. Wire it into your Claude client. For Claude Desktop on macOS, edit:"
echo "       ~/Library/Application Support/Claude/claude_desktop_config.json"
echo "     and add the 'dev' entry from:"
echo "       $PROJECT_ROOT/config/claude_desktop_config.example.json"
echo
echo "     Because the venv is local, you'll want the explicit-python form:"
echo
cat <<JSON
       "dev": {
         "command": "$VENV_DIR/bin/python",
         "args": ["-m", "src.server"],
         "cwd": "$MCP_DIR"
       }
JSON
echo
echo "  3. Restart Claude Desktop, then try the /dev_broaden slash command."
