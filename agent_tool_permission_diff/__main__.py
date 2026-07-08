import argparse, json, sys
from pathlib import Path

RISKY = {"shell", "write_file", "network", "browser", "delete", "secrets", "deploy", "sudo"}

def load(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    tools = data.get("tools", data if isinstance(data, list) else [])
    result = {}
    for item in tools:
        name = item.get("name")
        perms = set(item.get("permissions", []))
        if name:
            result[name] = perms
    return result

def diff(old, new):
    rows = []
    for name in sorted(set(old) | set(new)):
        added = sorted(new.get(name, set()) - old.get(name, set()))
        removed = sorted(old.get(name, set()) - new.get(name, set()))
        risky = sorted(set(added) & RISKY)
        if added or removed or name not in old or name not in new:
            rows.append({"tool": name, "added": added, "removed": removed, "risky_added": risky, "status": "new" if name not in old else "removed" if name not in new else "changed"})
    return rows

def render(rows):
    lines = ["# Agent Tool Permission Diff", "", "| Tool | Status | Added | Removed | Risky added |", "|---|---:|---|---|---|"]
    for row in rows:
        lines.append(f"| {row['tool']} | {row['status']} | {', '.join(row['added']) or '-'} | {', '.join(row['removed']) or '-'} | {', '.join(row['risky_added']) or '-'} |")
    return "\n".join(lines) + "\n"

def summarize(rows):
    risky_permissions = sorted({permission for row in rows for permission in row["risky_added"]})
    return {
        "changed_tools": len(rows),
        "new_tools": sum(1 for row in rows if row["status"] == "new"),
        "removed_tools": sum(1 for row in rows if row["status"] == "removed"),
        "tools_with_risky_additions": sum(1 for row in rows if row["risky_added"]),
        "risky_permissions_added": risky_permissions,
    }

def main(argv=None):
    parser = argparse.ArgumentParser(description="Diff AI agent tool permission manifests")
    parser.add_argument("old")
    parser.add_argument("new")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--summary", action="store_true", help="output machine-readable aggregate counts")
    args = parser.parse_args(argv)
    rows = diff(load(args.old), load(args.new))
    if args.summary:
        print(json.dumps(summarize(rows), indent=2), end="\n")
    else:
        print(json.dumps(rows, indent=2) if args.json else render(rows), end="")
    return 2 if any(r["risky_added"] for r in rows) else 0

if __name__ == "__main__":
    raise SystemExit(main())
