.PHONY: install run test clean setup claude-config uninstall-config

# One-shot: install the MCP and register it with Claude Desktop.
setup: install claude-config
	@echo
	@echo "==> Setup complete. Fully quit and relaunch Claude Desktop."

install:
	bash scripts/install.sh

claude-config:
	.venv/bin/python scripts/install_claude_config.py

run:
	.venv/bin/dev-mcp

test:
	.venv/bin/python -m unittest discover tests/

clean:
	rm -rf .venv
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type d -name "*.egg-info" -exec rm -rf {} +

# Remove just the `dev` entry from the Claude Desktop config (backs up first).
uninstall-config:
	.venv/bin/python -c "import json, shutil, platform, os; \
from pathlib import Path; from datetime import datetime; \
p = Path.home()/'Library/Application Support/Claude/claude_desktop_config.json' if platform.system()=='Darwin' else Path(os.environ.get('APPDATA',''))/'Claude/claude_desktop_config.json' if platform.system()=='Windows' else Path.home()/'.config/Claude/claude_desktop_config.json'; \
d = json.loads(p.read_text()); \
shutil.copy2(p, p.with_suffix(p.suffix+'.bak-'+datetime.now().strftime('%Y%m%d-%H%M%S'))); \
d.get('mcpServers', {}).pop('dev', None); \
p.write_text(json.dumps(d, indent=2)+chr(10)); \
print('Removed dev MCP entry from', p)"
