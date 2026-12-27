#!/usr/bin/env python3
"""Validate AMV Lyrics Studio timing JSON using only Python's standard library."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Timing JSON file")
    args = parser.parse_args()

    try:
        data = json.loads(args.input.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Cannot read JSON: {exc}", file=sys.stderr)
        return 2

    errors = []
    warnings = []
    events = data.get("events")
    if not isinstance(events, list):
        print("ERROR: 'events' must be a list.")
        return 2

    previous_start = -1.0
    for i, event in enumerate(events, 1):
        if not isinstance(event, dict):
            errors.append(f"Event {i}: expected an object.")
            continue
        try:
            start = float(event["start"])
            end = float(event["end"])
            text = str(event["text"])
        except (KeyError, TypeError, ValueError):
            errors.append(f"Event {i}: requires numeric start/end and text.")
            continue

        if start < 0 or end <= start:
            errors.append(f"Event {i}: invalid interval {start}–{end}.")
        if not text.strip():
            errors.append(f"Event {i}: text is empty.")
        if start < previous_start:
            warnings.append(f"Event {i}: events are not sorted by start time.")
        previous_start = start

        words = event.get("words", [])
        if words:
            last_word_start = -1.0
            for j, word in enumerate(words, 1):
                try:
                    ws, we = float(word["start"]), float(word["end"])
                    wt = str(word["text"])
                except (KeyError, TypeError, ValueError):
                    errors.append(f"Event {i}, word {j}: requires start/end/text.")
                    continue
                if ws < start or we > end or we <= ws:
                    errors.append(f"Event {i}, word {j}: interval must fit inside its phrase.")
                if ws < last_word_start:
                    warnings.append(f"Event {i}: word timings are not sorted.")
                if not wt.strip():
                    errors.append(f"Event {i}, word {j}: text is empty.")
                last_word_start = ws

    for i, event in enumerate(events):
        if not isinstance(event, dict):
            continue
        try:
            end = float(event["end"])
            for later in events[i + 1:]:
                if isinstance(later, dict) and float(later.get("start", -1)) < end:
                    warnings.append(f"Events {i + 1} and {events.index(later) + 1} overlap.")
        except (KeyError, TypeError, ValueError):
            pass

    for message in errors:
        print("ERROR:", message)
    for message in warnings:
        print("WARNING:", message)
    if errors:
        print(f"Validation failed: {len(errors)} error(s), {len(warnings)} warning(s).")
        return 1
    print(f"Validation passed: {len(events)} event(s), {len(warnings)} warning(s).")
    print("Validation checks structure only; it does not verify lyrics or audio synchronization.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
