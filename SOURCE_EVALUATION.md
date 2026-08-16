# Source-Evaluation Checklist

Scored 1–5 per axis at collection time (see `collect.py` sidecars). Score ≤2
on any axis → treat as **unconfirmed** in the product; corroborate before use.

| Axis | Question | 5 | 1 |
|---|---|---|---|
| **Provenance** | Can I trace where the data came from? | Original document, verifiable chain | Anonymous repost, no chain |
| **Authority** | Does the source own the claim? | Primary actor / official record | Unattributed blog, bot account |
| **Currency** | Is it current for my question? | Updated this week, dated | Undated, possibly years old |
| **Corroboration** | Do independent sources agree? | 2+ unrelated sources agree | Sole source, no overlap |
| **Motive** | Why does this source publish? | Regulatory/legal obligation | Financial incentive to shape narrative |

## Product guidance

| Average score | Handling |
|---|---|
| 4.0–5.0 | Reportable as assessed fact, cite source |
| 3.0–3.9 | Reportable with stated confidence level |
| 2.0–2.9 | Reportable only as unconfirmed lead |
| <2.0 | Do not report; log and re-collect |

## Checklist (before the source enters a product)

- [ ] URL + fetch timestamp + SHA-256 in the sidecar
- [ ] Evaluation rubric filled, score recorded
- [ ] Cross-checked against ≥1 unrelated source when corroboration <4
- [ ] Archive snapshot taken (Wayback) for volatile pages
- [ ] Collection was authorized, passive, and logged
