# osint-collection-workflow

A documented collection methodology: query-syntax library,
source-evaluation checklist, and a repeatable **capture-to-product**
workflow — with a runnable collector that enforces the documentation.

## The workflow (capture to product)

```
1. REQUIREMENT   one question, stated in writing
2. PLAN          pick queries from QUERY_LIBRARY.md — minimal footprint
3. CAPTURE       collect.py — rate-limited fetch + provenance sidecar per source
4. EVALUATE      rubric in SOURCE_EVALUATION.md, scored into each sidecar
5. PRODUCT       manifest + sidecars are the raw material for the report
6. RETAIN        archives + hashes; volatile pages snapshotted
```

## Files

| File | Role |
|---|---|
| `QUERY_LIBRARY.md` | Search syntax by category (web, social, infra, archives, code) |
| `SOURCE_EVALUATION.md` | 5-axis scoring rubric + product-handling guidance |
| `collect.py` | The capture step, made executable |
| `sources.example.json` | Source config with evaluation scores |
| `demo_site/` | Fictional fixtures so the demo runs fully offline |

## Run it

```bash
# offline demo (no network at all)
python3 collect.py --demo --out raw/demo/

# live: one target, one question
python3 collect.py --target example.com --sources sources.example.json --out raw/2026-08-16/

# every source leaves: content.bin + provenance.json (sha256, timestamp, rubric scores)
```

## Discipline notes

- Passive-first: DNS/CT/archives before direct contact; robots.txt respected
- Rate-limited: ≥1s between requests, size-capped, single documented UA
- Everything logged: manifest.json aggregates the run; sidecars carry hashes
- **Authorized targets only.** The demo target is fictional by construction.
