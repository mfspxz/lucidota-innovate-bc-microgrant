# Cute City — Company Overview

**Date:** Nov 18, 2026. **Prepared for:** Innovate BC Commercialization and Investment Readiness Microgrant application.
**Product in scope:** Noter — end-to-end-encrypted notes. **Launch profile:** Best First (Noter first, then VanCan (formerly Canswer), then Tricycles).

---

## The company

Cute City is a B.C.-based solo-founder software company building products in Vancouver. It ships production software from one Rust codebase family: an end-to-end-encrypted notes app (Noter), a bottle-return pickup platform (VanCan, live), and a pedicab dispatch and location-graph system (Cute City Tricycles). All three run on a shared platform the founder built — a deterministic graph substrate with hash-chained, signed receipts.

The company is pre-revenue and has raised no outside financing. It is at the early commercialization stage: finished products, no commercial infrastructure, no revenue yet. The launch site, cutecity.cc, is live.

**Founder:** Zackary Cameron — Rust-first systems engineer. Shipped work includes Noter (14 crates, 150/150 tests green), a hash-chained proof ledger with Ed25519 signing (94/0 tests), VanCan (built and launched in a single run, Oct 2026), a ~29-crate Rust GIS system, and a tokio event daemon. No employees; no board.

## The product: Noter

Noter is an end-to-end-encrypted notes app with no central server. Notes are encrypted with XChaCha20-Poly1305 under keys derived via Argon2id; devices sync peer-to-peer over encrypted TCP with transcript-bound identity attestation; sealed bundles can move by QR-sized frames with no network at all (airgap sneakernet). Every cryptographic primitive is industry-standard — no custom cryptography. A dedicated redteam crate runs a 13-attack battery against the codebase, and the audit-log crate exists because a redteam finding demanded it.

**Status:** Rust workspace, 14 crates, 150/150 tests green (full test pass Nov 23, 2026). MIT-licensed, public at github.com/mfspxz/lucidota-noter, featured at cutecity.cc/portfolio/noter.

**Honest limits:** the current codebase is a reconstruction — the original project was lost with the founder's devices in 2026 and rebuilt in October 2026 from a technical recovery dossier. It is fully tested, but it is not byte-identical to the lost original, and confirming IP ownership and assignment (author → company) is part of the proposed readiness work. There is no distributable desktop/mobile binary yet (the Tauri shell is a scaffold); building one is post-grant engineering by the founder, not grant-funded work. The product name is Noter (decided Nov 19, 2026; Percyphon is a separate project). The portfolio page shows "Noter — field notebook."

## Market

The privacy-notes market (Standard Notes, Notesnook, Joplin, Obsidian) proves demand for encrypted notes. Noter's differentiation is sovereignty: no account, no server, no vendor — notes that work offline, sync peer-to-peer, and survive the loss of any single device or provider. Target customers are privacy-conscious professionals, journalists, researchers, and field workers, in domestic and international markets.

**Other products (later launches):** VanCan is live at canswer-maroonedpilot-8906.vercel.app (Vancouver + UBC only; 69% customer / 26% driver / 5% VanCan at B.C.'s 10¢ deposit) — the app is live, the driver/depot network is not yet built. Cute City Tricycles is a pedicab operation in development; its Harbour Green (Coal Harbour) location plan is complete, with no lease, licence, or fleet yet. The readiness infrastructure built for Noter transfers directly to both.

## The barrier — and why now

Noter is a finished, tested, public product that cannot be sold, licensed, or invested in today. The barrier is 100% commercial and 0% technical: no terms of service, privacy policy, or data-processing agreements; no privacy impact assessment or documented data-governance position; no cybersecurity readiness package; no IP position (no confirmed assignment, no licensing strategy, no freedom-to-operate assessment, no patent filing, no trademark); no investor materials; no market-entry plan or pricing decision.

Three clocks are running. **The patent grace clock:** Noter has been public since October 2026, and the 12-month grace period after public disclosure closes around October 2027 — a provisional filing in Jan–Mar 2027 secures a priority date with months to spare. **The product is finished now:** every week without the commercial shell is a week a tested product sits unlaunched. **The launch profile is set:** Best First — Noter first, then VanCan, then Tricycles.

## The project

A focused commercial-readiness project, Jan–Mar 2027, delivered by qualified external providers under defined, fixed-scope engagements (no retainers). Four workstreams:

- **A — Legal + IP readiness:** legal document suite (ToS, privacy policy, DPAs, licensing terms); IP assignment + strategy; patentability search + opinion; U.S. provisional patent filing (priority date secured; Canada has no provisional system); scoped freedom-to-operate assessment; trademark application.
- **B — Privacy + cybersecurity readiness:** privacy impact assessment (BC PIPA); cybersecurity gap assessment + incident-response, access-control, and data-retention policies + enterprise questionnaire readiness pack.
- **C — Investment readiness:** defined fractional-CFO project — financial model, pitch deck, capitalization-table review, investor data room, pitch coaching + due-diligence preparation.
- **D — Commercial strategy + systems:** market-entry + pricing plan; CRM selection + implementation (HubSpot Starter, 1 seat), sized for a solo founder.

**Budget (primary option):** $40,000 total — $30,000 grant (75%, program maximum) + $10,000 applicant cash contribution (25%). A reduced $20,000 option ($15,000 grant + $5,000 match) keeps the legal + IP + privacy core. Every line item is supported by a provider quotation and scope of work (attached to the application); planning figures are sourced market ranges, not quotes.

**Milestone unlocked:** the Best First commercial launch of Noter — a launched product with a complete legal document suite, a filed provisional patent application, a trademark application, a confirmed IP position, a privacy impact assessment, a cybersecurity readiness package, investor materials, and a market-entry plan — plus investor-readiness for pre-seed conversations. The work is done in B.C. by B.C./Canadian providers; the company is B.C.-based and the launch is from Vancouver.

## What success looks like

By Mar 19, 2027: every deliverable above is complete and evidenced (filing receipts, documents, a configured CRM, a data room). Noter launches commercially on cutecity.cc. The founder opens pre-seed investor conversations with a financing-ready package. The same legal templates, CRM, and commercial processes carry directly to VanCan and Tricycles. A completed microgrant project also becomes evidence of funded-project delivery for the next commercialization funding cycle.

---

## Filing notes — INTERNAL, DO NOT SUBMIT THIS SECTION

This overview is submittable as written, but the application as a whole is blocked on four items that must be resolved before filing (see the filing checklist in application-draft-v2.md):

1. **Incorporation status** — must be confirmed (incorporated + in good standing in B.C. or federally). If unincorporated, do not file.
2. **Provider quotations + scopes + qualifications** — one per provider, required with the application. Five providers identified Nov 20 (providers.md); quote requests drafted, sends pending Zack's go-ahead; quotes due Nov 23–24.
3. **Cash match** — $10,000 (Option 1) or $5,000 (Option 2) in cash, confirmed before filing.
4. **Product name** — DECIDED Nov 19, 2026: Noter. (Was a gate; now closed.)

The budget figures in this overview are the planning allocation from spend-plan.md; the filed budget must be finalized from real provider quotations.
