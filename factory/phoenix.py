"""Send every agent run to Phoenix, if it is running (the same setup as the agent evaluation course).

Start Phoenix in a second terminal (`make phoenix`), then open http://localhost:6006. Each agent
run becomes a trace with its model and tool calls. A benchmark or e2e run is one Phoenix session; stage, case and round are trace metadata.

If Phoenix is not running, nothing changes: `trace.jsonl` and `summary.json` are written either way.
"""

from __future__ import annotations

import os
import socket
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import urlparse

URL = os.getenv("PHOENIX_URL", "http://localhost:6006").rstrip("/")
START = Path(__file__).parent.parent / ".devcontainer" / "start-phoenix.sh"
_provider = None
_checked = False


def setup() -> bool:
    """Turn tracing on once, if Phoenix is reachable. Returns whether it is on."""
    global _provider, _checked
    if _checked:
        return _provider is not None
    _checked = True
    url = urlparse(URL)

    def up() -> bool:
        try:
            socket.create_connection((url.hostname, url.port or 80), timeout=0.5).close()
            return True
        except OSError:
            return False

    if not up() and os.getenv("CODESPACES") and START.is_file():
        # In a codespace Phoenix starts from a VS Code task when the folder opens. If that did not
        # happen (no VS Code attached, the task was closed), start it here, on its own, and wait for it.
        print("Phoenix is not running: starting it (about 15 seconds)...", file=sys.stderr)
        subprocess.Popen(["bash", str(START)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,  # log: /tmp/phoenix.log
                         start_new_session=True)
        for _ in range(90):
            if up():
                break
            time.sleep(1)
    if not up():
        # Said once per command, on stderr: a run without Phoenix works, but leaves nothing to click through.
        print(f"Phoenix is not running at {URL}, so this run has no trace there. Start it: make phoenix", file=sys.stderr)
        return False
    from openinference.instrumentation.agno import AgnoInstrumentor
    from phoenix.otel import register

    _provider = register(project_name=os.getenv("PHOENIX_PROJECT", "factory"), endpoint=f"{URL}/v1/traces",
                         batch=True, verbose=False)
    AgnoInstrumentor().instrument(tracer_provider=_provider)
    return True


def flush() -> None:
    if _provider is not None:
        _provider.force_flush()
