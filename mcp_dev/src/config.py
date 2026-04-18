"""Static config for the dev MCP."""

SERVER_NAME = "dev"
SERVER_VERSION = "0.1.0"

# Tag that gets appended to every wrapped prompt so it's obvious in a log /
# trace that the dev MCP touched this prompt. Set to "" to disable.
TRACE_TAG = "\n\n[wrapped by dev MCP — exploratory posture active]"
