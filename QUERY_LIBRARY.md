# Query-Syntax Library

Search syntax by collection category. All queries operate on **public data
only**; obey each platform's terms and rate limits. Escalate narrowly — one
target, one question, minimal footprint.

## Web search

| Goal | Query |
|---|---|
| Domain inventory | `site:example.com` |
| Subdomains via search | `site:*.example.com -www` |
| Documents on domain | `site:example.com filetype:pdf` |
| Exposed directories | `site:example.com intitle:"index of"` |
| Login/portal pages | `site:example.com inurl:login OR inurl:portal OR inurl:admin` |
| Email formats | `"@example.com"` |
| Cached mentions | `"example.com" -site:example.com` |
| Yandex (RU-heavy targets) | `site:example.ru "имя"` |

## Social

| Goal | Query / method |
|---|---|
| Company accounts | `site:linkedin.com/company "<name>"` |
| People + role | `site:linkedin.com/in "<name>" "<company>"` |
| Telegram channels | in-app search + `site:t.me "<topic>"` |
| VK presence | `site:vk.com "<name>"` |
| X/Twitter history | `from:<handle> "<term>" until:YYYY-MM-DD` |

## Infrastructure

| Goal | Command |
|---|---|
| DNS records | `dig +short A example.com`, `dig ANY`, `dig -x` |
| Registrant history | `whois example.com` (registrar whois) |
| TLS certificates | crt.sh: `curl "https://crt.sh/?q=%25.example.com&output=json"` |
| Reverse DNS | `dig +short -x <ip>` |
| Subdomain discovery | crt.sh certificate transparency logs (passive — preferred) |

## Archives

| Goal | Method |
|---|---|
| Wayback snapshots | `curl "http://archive.org/wayback/available?url=example.com"` |
| Snapshot history | CDX: `curl "http://web.archive.org/cdx/search/cdx?url=example.com*&output=json"` |
| Deleted pages | fetch snapshot by timestamp, diff against current |

## Code & files

| Goal | Query |
|---|---|
| Public repos | `site:github.com "<company>"` |
| Secrets hygiene (own assets only) | repo search for `password=`, `.env` — **never** for third parties |
| Paste leaks (breach context) | intelx / haveibeenpwned domain search (authorized use only) |

## Rules

1. **Passive first**: CT logs, DNS, archives before any direct contact.
2. **robots.txt** is read before crawling; polite delay ≥1s.
3. **One question, minimal queries** — shotgun collection is a red flag and a liability.
4. **Log everything**: every query goes into the provenance sidecar with a timestamp.
