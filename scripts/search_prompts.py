#!/usr/bin/env python3
"""Small offline lexical search over the bundled GPT Image 2 case catalog."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "references" / "prompt-catalog.json"

def terms(text: str) -> list[str]:
    return re.findall(r"[\u4e00-\u9fff]|[a-z0-9]+", text.lower())

def score(query: set[str], item: dict, category: str | None) -> int:
    if category and item.get("category") != category:
        return -1
    haystack = " ".join([
        item.get("title", ""), item.get("category", ""), item.get("summary", ""),
        " ".join(item.get("tags", [])), item.get("pattern", "")
    ])
    item_terms = set(terms(haystack))
    value = len(query & item_terms) * 3
    value += sum(1 for tag in item.get("tags", []) if set(terms(tag)) & query) * 2
    return value

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query")
    parser.add_argument("--category", choices=["ecommerce", "storyboard", "general"])
    parser.add_argument("--top", type=int, default=5)
    args = parser.parse_args()
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    query = set(terms(args.query))
    ranked = sorted(
        ((score(query, item, args.category), item) for item in data["cases"]),
        key=lambda pair: pair[0], reverse=True,
    )
    matches = [(value, item) for value, item in ranked if value > 0][: max(args.top, 1)]
    if not matches:
        print("No matching cases. Try broader terms or omit --category.")
        return 0
    for index, (value, item) in enumerate(matches, 1):
        print(f"{index}. [{item['category']}] {item['title']} (score={value})")
        print(f"   {item['summary']}")
        print(f"   Pattern: {item['pattern']}")
        print(f"   Tags: {', '.join(item.get('tags', []))}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
