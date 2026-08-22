#!/usr/bin/env python3
"""Hermetic `claude -p` adapter for the benchmark generators.

Hermetic matters more than it sounds. The point of an arm is to measure ONE
style body against a bare model, so anything else that reaches the system prompt
is contamination: the user's own CLAUDE.md, project settings, MCP servers, and
the tools that let a reply go do something instead of answering. Hence
`--setting-sources ""`, `--strict-mcp-config`, and a disallowed tool list.

The style body is passed via --append-system-prompt, which is where Claude Code
puts an output style. `style_body=None` is the unstyled control arm.
"""
import os
import subprocess

MODEL = os.environ.get("BENCH_MODEL", "claude-sonnet-5")
TIMEOUT = int(os.environ.get("BENCH_TIMEOUT", "180"))

# An arm must answer, not act. Without this a style that reasons about the task
# can go read a file or search, and the reply stops being a writing sample.
_DISALLOWED = "Bash,Read,Write,Edit,Glob,Grep,WebFetch,WebSearch,Task,NotebookEdit"


def generate(prompt, style_body=None, model=None, retries=2):
    cmd = [
        "claude", "-p", prompt,
        "--model", model or MODEL,
        "--setting-sources", "",
        "--strict-mcp-config",
        "--disallowedTools", _DISALLOWED,
    ]
    if style_body:
        cmd += ["--append-system-prompt", style_body]

    last = ""
    for attempt in range(retries + 1):
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=TIMEOUT)
        except subprocess.TimeoutExpired:
            last = "<timeout>"
            continue
        out = r.stdout.strip()
        if out:
            return out
        last = (r.stderr or "").strip()[:200] or "<empty>"
    return f"<generation failed: {last}>"
