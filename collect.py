#!/usr/bin/env python3
"""Documented OSINT collection CLI — the capture step of a
capture-to-product workflow. Passive, rate-limited, public data only.

Live mode:
  python3 collect.py --target example.com --sources sources.example.json --out raw/

Demo mode (no network — local fixture pages):
  python3 collect.py --demo --out raw/demo/
"""
import argparse
import hashlib
import json
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

UA = "osint-collection-workflow/1.0 (documented, rate-limited; contact via repo)"
MAX_BYTES = 1_000_000


def fetch(url, timeout=15):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = r.read(MAX_BYTES + 1)
        return {
            "url": url,
            "status": getattr(r, "status", 200),
            "content_type": r.headers.get("Content-Type", "") if hasattr(r, "headers") else "",
            "size": len(data),
            "truncated": len(data) > MAX_BYTES,
            "sha256": hashlib.sha256(data[:MAX_BYTES]).hexdigest(),
            "body": data[:MAX_BYTES],
        }


def evaluate(source, meta):
    """Fill the source-evaluation rubric (see SOURCE_EVALUATION.md)."""
    return {
        "provenance": source.get("provenance", 3),
        "authority": source.get("authority", 3),
        "currency": source.get("currency", 3),
        "corroboration": source.get("corroboration", 2),
        "motive": source.get("motive", 3),
        "score": round(sum([
            source.get("provenance", 3), source.get("authority", 3),
            source.get("currency", 3), source.get("corroboration", 2),
            source.get("motive", 3),
        ]) / 5, 1),
    }


def collect(target, sources, out_root, delay=1.0):
    out_root = Path(out_root)
    out_root.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H%M%SZ")
    manifest = {"target": target, "started": stamp, "sources": []}
    for i, src in enumerate(sources):
        url = src["url"].format(target=target)
        print(f"[{i + 1}/{len(sources)}] {url}")
        try:
            meta = fetch(url)
        except Exception as e:
            print(f"  FAILED: {e}")
            manifest["sources"].append({"url": url, "error": str(e)})
            continue
        tag = src.get("tag", f"source-{i}")
        d = out_root / tag
        d.mkdir(parents=True, exist_ok=True)
        (d / "content.bin").write_bytes(meta["body"])
        prov = {
            "tag": tag,
            "url": url,
            "fetched_at": datetime.now(timezone.utc).isoformat(),
            "status": meta["status"],
            "content_type": meta["content_type"],
            "sha256": meta["sha256"],
            "size": meta["size"],
            "truncated": meta["truncated"],
            "category": src.get("category"),
            "evaluation": evaluate(src, meta),
            "notes": src.get("notes", ""),
        }
        (d / "provenance.json").write_text(
            json.dumps(prov, ensure_ascii=False, indent=1), encoding="utf-8")
        manifest["sources"].append({"url": url, "tag": tag, "sha256": meta["sha256"],
                                    "evaluation": prov["evaluation"]["score"]})
        time.sleep(delay)
    (out_root / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"manifest -> {out_root / 'manifest.json'}")
    return manifest


DEMO_SOURCES = [
    {"tag": "company-index", "category": "web",
     "url": "{fixtures}/index.html",
     "provenance": 5, "authority": 3, "currency": 4, "corroboration": 2, "motive": 3,
     "notes": "primary corporate page"},
    {"tag": "company-about", "category": "web",
     "url": "{fixtures}/about.html",
     "provenance": 5, "authority": 3, "currency": 4, "corroboration": 2, "motive": 3},
    {"tag": "company-team", "category": "web",
     "url": "{fixtures}/team.html",
     "provenance": 5, "authority": 4, "currency": 3, "corroboration": 3, "motive": 3,
     "notes": "attribution: names + roles"},
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", default="demo-company")
    ap.add_argument("--sources")
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--out", required=True)
    ap.add_argument("--delay", type=float, default=1.0)
    args = ap.parse_args()

    if args.demo:
        fixtures = Path(__file__).parent / "demo_site"
        sources = []
        for s in DEMO_SOURCES:
            c = dict(s)
            c["url"] = c["url"].format(fixtures=fixtures.as_uri())
            sources.append(c)
        collect(args.target, sources, args.out, delay=0.0)
        return

    sources = json.loads(Path(args.sources).read_text(encoding="utf-8"))
    collect(args.target, sources, args.out, delay=args.delay)


if __name__ == "__main__":
    main()
