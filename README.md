# agent-tool-permission-diff

Compare AI agent tool permission manifests and flag newly dangerous capabilities.

## Pain Point

AI agents, MCP servers, cost controls, release gates, and creator workflows are moving fast, but many teams still lack tiny local tools that can be dropped into CI or run from a terminal without shipping private data to another SaaS product.

## Why Now

June 2026 trend research showed strong momentum around MCP as the agent integration standard, CLI-first coding agents, verification bottlenecks, agent security controls, practical cost governance, and content automation. This project targets one of those high-signal operational gaps with a small auditable utility.

## Install

```bash
python -m venv .venv
. .venv/Scripts/activate  # Windows Git Bash
pip install -e .
```

No runtime dependencies are required beyond Python's standard library.

## Run

```bash
python -m agent_tool_permission_diff examples/old.json examples/new.json || true
python -m agent_tool_permission_diff examples/old.json examples/new.json --summary || true
```

Use `--summary` when CI needs compact JSON counts for changed tools, new/removed tools, and newly introduced risky permissions.

## Example Output

Run the commands above against files in `examples/` to see deterministic output suitable for demos, issue reports, and CI logs.

## Self Check

```bash
python -m unittest discover -s tests
```

## Roadmap

- Add richer machine-readable output for CI annotations.
- Add more real-world fixtures from popular agent and MCP workflows.
- Publish packaged binaries for users without Python environments.
- Add GitHub Action examples for pull-request automation.

## License

MIT
