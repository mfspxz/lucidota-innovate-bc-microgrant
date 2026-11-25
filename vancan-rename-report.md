# Canswer → VanCan rename — report

**Order:** Zack, Nov 18, 2026 — "VanCan", "not pariah tier".
**Date:** 2026-11-18. **Status: SOURCE + DOCS DONE. VERCEL REDEPLOY BLOCKED (see §5).**

## 1. Name-collision check (web search, Nov 18)

- **No "VanCan" bottle-return or recycling business found** in BC or Canada. No direct collision.
- **Flag (non-blocking):** the name "VanCan" is already used by several unrelated BC businesses, all in construction trades / food — VanCan Drywall & Steel Frames Ltd (Surrey, vancandrywall.ca), Vancan Development Ltd (Vancouver, licensed builder #36978), VanCan Electric Ltd (Langley, vancanelectric.ca), VanCan Contracting (Burnaby, vancancontracting.ca), VanCan Foods Inc (Vancouver), VanCan Mechanical Solutions Ltd. None is in recycling, pickup, or software. The name is shared, not unique — no trademark search was run.

## 2. App source — renamed

Source: `~/workspace/canswer/` (directory name unchanged — see §4).

**`web/index.html`** (the live Vercel surface; sha256 `99bfd386…`):
- Title → "VanCan — Vancouver bottle returns, picked up"
- Wordmark `<h1>Can<span>swer</span></h1>` → `<h1>Van<span>Can</span></h1>` (same two-tone split)
- Copy: "driver 26%, VanCan 5%"; debt-market heading + body "VanCan's receivable"; settings "Customer 69% / driver 26% / VanCan 5%"; receipts render "VanCan"
- Footer: "VanCan v2 — shipped 2026-10-26 (as Canswer), renamed 2026-11-18."
- Export filename `canswer-ledger.json` → `vancan-ledger.json`
- Verified: 69% copy intact (2×), split math 0.69/0.26 untouched (2 lines), no other code changed.

**`worker/worker.js`** (Cloudflare standby copy; sha256 `71c40d5f…`): same branding rename (title, wordmark, copy, footer, receipts); `/api/health` service name `canswer` → `vancan`; export filename renamed. Its embedded HTML still carries the OLD 80/10/10 demo split — pre-existing staleness, NOT changed (changing it would alter the worker's split behavior; the worker is standby with a disabled route).

**`worker/deploy.py`** (sha256 `ea697364…`): docstring updated; script id stays `canswer` (deployed Cloudflare script name).

**Repo docs:** `README.md` (sha256 `e6bdda3b…`, + new §v4 rename note), `SWOT.md` (`f2369daa…`), `DTES-CALENDAR.md` (`e0256641…`) — all product mentions renamed. All signed, `pl wsign verify OK`.

## 3. Grant package docs — renamed + re-signed

`~/workspace/innovate-bc-microgrant/` — "Canswer" → "VanCan" everywhere, with a "(formerly Canswer)" note at the first mention in each doc. All re-signed, `pl wsign verify OK`:

| Doc | sha256 | Notes |
|---|---|---|
| business-plan.md | `8dcb5c96…` | 27 VanCan; first mention "(VanCan, formerly Canswer, live)" |
| company-overview.md | `ee96a09a…` | 6 VanCan; first mention "then VanCan (formerly Canswer)" |
| application-draft-v2.md | `0815e32f…` | 5 VanCan; first mention "(VanCan, formerly Canswer)" |
| swot.md | `511f78f7…` | 4 VanCan; first mention "then VanCan (formerly Canswer)" |
| spend-plan.md | `e033ed22…` | 1 VanCan; "(VanCan, formerly Canswer, and Tricycles)" |
| requirements.md | — | 0 occurrences; untouched, no re-sign needed |

**Remaining "canswer" strings in the grant docs are deliberate:** the live URL `canswer-maroonedpilot-8906.vercel.app` (still the true live URL until the Vercel rename lands — see §5) and the filesystem paths `~/workspace/canswer/` (directory not renamed). After the redeploy, sweep `canswer-maroonedpilot-8906.vercel.app` → `vancan-maroonedpilot-8906.vercel.app` in these docs and re-sign.

## 4. Deliberately NOT changed

- **Rust backend** (`src/`, `Cargo.toml`, `tests/`): crate/struct `Canswer`, `canswer_margin_cents` receipt field, `CallContext::new("canswer")`, ledger filename. Renaming forks the sealed-receipt schema and the organelle host identity. Internal codename; not user-facing.
- **localStorage key `canswer-v2`** (web + worker): renaming orphans stored device data.
- **Receipt field `canswer_margin_cents`**: shared schema field between the web app and the Rust backend.
- **Demo ledgers** (`demo-work/`, `demo-work2/`): sealed historical records; editing breaks seals.
- **Cloudflare Worker script id `canswer`** + `canswer.cutecity.workers.dev` route (disabled) + `canswer.cutecity.cc` domain entry (pending, no CNAME). No DNS work done per the order (no `vancan.cutecity.cc`).
- **Workspace directory** `~/workspace/canswer/` — not renamed (would break evidence paths across the grant docs, memory, and ledger references).
- **Split 69/26/5, 10¢/container, Vancouver + UBC only, all flows** — unchanged.

## 5. Vercel — BLOCKED on team-scope authorization

**Live URL is still https://canswer-maroonedpilot-8906.vercel.app/ (old name, old branding). No redeploy happened.**

- Vercel connector status: `connected`, 177 tools including `update_project` (supports `requestBody.name` rename) and `create_deployment` (supports inline `files` + `target: production`).
- Every project-scoped call fails: `403 forbidden — Not authorized: Trying to access resource under scope "maroonedpilot-8906". You must re-authenticate to this scope or use a token with access to this scope.` Confirmed on `get_project` (with and without explicit `teamId`), `list_projects`. `list_teams` returns 0 teams.
- Team: `maroonedpilot-8906`, teamId `team_aVtJR5Z4Od4Wji1gFZBuYY4s`.
- The error's prescribed fix, `authorize_team_access`, is NOT among the 177 available tools. No Vercel token exists in `~/workspace/keys/`; no native Vercel CLI is installed.

**Exact unblock step for Zack:** re-authorize the Vercel connection so it includes the `maroonedpilot-8906` team scope (the OAuth grant must cover that team), then say the word and the rename + redeploy runs. If re-authorization is not possible from the connector side, the manual fallback is: Vercel dashboard → team maroonedpilot-8906 → project `canswer` → Settings → General → Project Name → `vancan`; then redeploy the new `web/index.html` via Vercel CLI (`vercel link` + `vercel --prod` from `~/workspace/canswer/web/`) — a dashboard Redeploy alone would ship the OLD file, because the project has no git connection.

**Post-unblock checklist:** (1) rename project to `vancan`; (2) `create_deployment` with `web/index.html`, `target: production`; (3) verify HTTP 200 + VanCan title at the new URL (expected `https://vancan-maroonedpilot-8906.vercel.app/`); (4) sweep the grant docs + README for the old vercel.app URL and re-sign; (5) confirm the SSO-protection setting (preview-only) survived the rename.

## 6. Files changed (all signed, key `d452a6b7bdefd1ac`)

- `~/workspace/canswer/web/index.html`, `worker/worker.js`, `worker/deploy.py`, `README.md`, `SWOT.md`, `DTES-CALENDAR.md`
- `~/workspace/innovate-bc-microgrant/business-plan.md`, `company-overview.md`, `application-draft-v2.md`, `swot.md`, `spend-plan.md`
- This report: `~/workspace/innovate-bc-microgrant/vancan-rename-report.md`
