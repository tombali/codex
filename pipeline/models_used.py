"""Which AI models worked on the project, from Claude Code's session logs on this computer.

    python pipeline/models_used.py            adds what is new to data/manual/models_used.csv, rewrites the README table
    python pipeline/models_used.py --agents   lists every agent with its task and model (for the volume files)

Only dates, kinds of work, model names and numbers of replies are kept, never what was said. The logs may be
deleted in time, so rows already recorded stay. Work before the first log is not in the table.
"""
import argparse
import collections
import json
import re
import sys
from pathlib import Path

from manual import MANUAL, Table

ROOT = MANUAL.parent.parent
LOGS = Path.home() / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(ROOT))
README = ROOT / "README.md"
START, END = "<!-- models:start -->", "<!-- models:end -->"
KINDS = {"main": "main sessions", "charter-reader": "reading the charters (`charter-reader`)"}


def model_name(model):                                  # claude-opus-5-6 -> Claude Opus 5.6
    family, *version = re.sub(r"-\d{8}$", "", model).removeprefix("claude-").split("-")
    return f"Claude {family.title()} {'.'.join(version)}"


def replies(path):
    seen = {}
    with path.open(encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                r = json.loads(line)
            except ValueError:
                continue
            m = r.get("message")
            if r.get("type") == "assistant" and isinstance(m, dict) and str(m.get("model")).startswith("claude"):
                seen[m.get("id") or r.get("uuid")] = (r["timestamp"][:10], m["model"])
    return seen


def logs():
    """(path, kind of work, description, replies) of every log; kind is "main" or the agent's type."""
    for path in sorted(LOGS.rglob("*.jsonl")):
        kind, task = "main", ""
        if path.name.startswith("agent-"):
            meta = path.with_suffix(".meta.json")
            info = json.loads(meta.read_text(encoding="utf-8")) if meta.exists() else {}
            kind, task = info.get("agentType") or "agent", info.get("description") or ""
        yield path, kind, task, replies(path)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--agents", action="store_true")
    a = p.parse_args()
    found, agents = collections.Counter(), []
    for path, kind, task, seen in logs():
        for day, model in seen.values():
            found[day, kind, model] += 1
        if kind != "main" and seen:
            models = collections.Counter(model for _, model in seen.values())
            agents.append((min(s[0] for s in seen.values()), kind, task, dict(models)))
    if a.agents:
        for row in sorted(agents, key=lambda r: r[:3]):
            print(*row, sep=" | ")
        return
    table = Table("models_used")
    old = {(r["date"], r["work"], r["model"]): int(r["replies"]) for r in map(table.row, table.records) if r}
    for (day, kind, model), n in sorted(found.items()):
        if n > old.get((day, kind, model), 0):
            table.upsert({"date": day, "work": kind, "model": model, "replies": str(n)}, ["date", "work", "model"])
            old[day, kind, model] = n
    table.save()
    groups = collections.defaultdict(list)
    for (day, kind, model), n in old.items():
        groups[model, KINDS.get(kind, "other agents")].append((day, n))
    lines = ["| Model | Work | First – last day | Replies |", "|---|---|---|---|"]
    for (model, kind), days in sorted(groups.items(), key=lambda g: (g[0][1] != KINDS["main"], g[0][1], min(g[1]))):
        lines.append(f"| {model_name(model)} | {kind} | {min(days)[0]} – {max(days)[0]} | {sum(n for _, n in days):,} |")
    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        raise SystemExit("README.md has no models block")
    head, tail = text.split(START)[0], text.split(END)[1]
    README.write_text(head + START + "\n" + "\n".join(lines) + "\n" + END + tail, encoding="utf-8", newline="\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
