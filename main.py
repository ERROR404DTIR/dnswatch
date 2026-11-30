#!/usr/bin/env python3
"""Snapshot A/AAAA DNS answers and compare them with the previous observation."""
from __future__ import annotations
import argparse
import json
import socket
from datetime import datetime, timezone
from pathlib import Path

def resolve(host: str) -> dict[str, list[str]]:
    result = {"A": set(), "AAAA": set()}
    for family, kind in ((socket.AF_INET, "A"), (socket.AF_INET6, "AAAA")):
        try:
            for item in socket.getaddrinfo(host, None, family, socket.SOCK_STREAM):
                result[kind].add(item[4][0].split("%", 1)[0])
        except socket.gaierror:
            pass
    return {key: sorted(values) for key, values in result.items()}

def compare(old: dict, new: dict) -> dict:
    changes = {}
    for kind in ("A", "AAAA"):
        before, after = set(old.get("records", {}).get(kind, [])), set(new.get("records", {}).get(kind, []))
        if before != after:
            changes[kind] = {"added": sorted(after - before), "removed": sorted(before - after)}
    return changes

def observe(host: str, state_file: Path) -> tuple[dict, dict]:
    host = host.strip().rstrip(".").lower()
    if not host or "/" in host or " " in host:
        raise ValueError("Enter a valid hostname, not a URL or path.")
    current = {"host": host, "observed_at": datetime.now(timezone.utc).isoformat(), "records": resolve(host)}
    history = json.loads(state_file.read_text(encoding="utf-8")) if state_file.exists() else {}
    previous = history.get(host)
    changes = compare(previous, current) if previous else {}
    history[host] = current
    state_file.parent.mkdir(parents=True, exist_ok=True)
    state_file.write_text(json.dumps(history, indent=2), encoding="utf-8")
    return current, changes

def main() -> int:
    parser = argparse.ArgumentParser(description="Record DNS address changes locally.")
    parser.add_argument("host")
    parser.add_argument("--state", type=Path, default=Path("dns-history.json"))
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        current, changes = observe(args.host, args.state)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        parser.error(str(exc))
    result = {"current": current, "changes": changes}
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{current['host']} · {current['observed_at']}")
        for kind, addresses in current["records"].items():
            print(f"  {kind}: {', '.join(addresses) if addresses else '(no answer)'}")
        if changes:
            for kind, delta in changes.items():
                print(f"  {kind} changed · +{delta['added']} -{delta['removed']}")
        else:
            print("  No change detected (or first observation).")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
