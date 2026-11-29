# CoupeFab shared rules (every agent)

- Site: https://coupefab.ca, French-first Quebec hub. Repo Thyliacine/coupefab, static `build.py`.
- Verify every outbound link in a real browser to the exact item. Empty search = broken.
- Keep the 12 Vercel functions. No CSS class/id starting with `ad-`. Keep the CSP; no new inline scripts.
- Do not deploy to production. Do not contact anyone. Do not invent prices or facts.
- Large JSON is split into parts under 900 KB.
- Report in plain language: what changed, counts before/after, anything Michaël must decide.
