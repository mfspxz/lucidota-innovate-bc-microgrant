# Cute City — Business Plan

**Date:** Nov 18, 2026. **Status:** DRAFT — prepared for the Innovate BC Commercialization and Investment Readiness Microgrant application (deadline Fri Nov 27, 2026).
**Rule:** every claim in this plan is grounded in workspace evidence (see Appendix A). Unknowns are marked UNKNOWN or bracketed [LIKE THIS] — never filled in. No revenue, user, traction, incorporation, or partnership figure appears here unless it is evidenced.

---

## 1. Executive summary

Cute City is a B.C.-based solo-founder software company building products in Vancouver. It ships production software: an end-to-end-encrypted notes app (Noter), a bottle-return pickup platform (VanCan, formerly Canswer, live), and a pedicab dispatch and location-graph system (Cute City Tricycles). All three products run on a shared technology platform the founder built: a deterministic Rust graph substrate with hash-chained, signed receipts.

The company is pre-revenue. The products are real and tested; what is missing is entirely the commercial shell around them — legal documents, privacy and cybersecurity readiness, IP position, investor materials, and a market-entry plan. That is the gap this plan addresses, and it is the gap the Innovate BC microgrant is designed to fund.

**Launch order — "Best First":** Noter first on cutecity.cc, then VanCan, then Tricycles. The readiness work funded by the microgrant (legal suite, IP filings, privacy package, investor materials, market-entry plan) is built once for Noter and transfers directly to the next two products.

**The ask:** up to $30,000 (75% of a $40,000 project) from the Innovate BC Commercialization and Investment Readiness Microgrant, matched by $10,000 in applicant cash, to complete the commercial-readiness work for Noter's launch in Jan–Mar 2027.

**Gates that must be resolved before filing:** incorporation status [UNKNOWN — hard gate], provider quotations [5 firms identified Nov 20, quotes due Nov 23–24], cash-match confirmation [Zack is raising the $10,000 — confirm before filing], product naming [DECIDED Nov 19: Noter].

---

## 2. Company overview

**Company:** Cute City. Solo founder: Zackary Cameron, Vancouver, B.C.
**Incorporation status:** UNKNOWN. Whether Cute City is incorporated (B.C. or federally) and in good standing is not established on file. This is a hard eligibility gate for the microgrant and must be confirmed before filing; if unincorporated, incorporation is the first step, not the grant.
**Headquarters:** B.C.-based (Vancouver area). Declared permanent address on file: 5490 Ash St, Vancouver BC V5Z 3G6. This is the founder's declared permanent address, not a verified tenancy or office. HQ address for the application form is [TO BE CONFIRMED].
**Employees:** none. **Outside financing raised:** none. **Revenue to date:** none.
**Stage:** early commercialization — finished products, no commercial infrastructure, no revenue. The microgrant FAQ confirms there is no revenue, profitability, or years-in-market threshold for the program.

**What the company does.** Cute City builds software products and the infrastructure they run on, all from one codebase family and one graph-based engineering approach:

- **Software products:** Noter (E2EE notes), VanCan (bottle-return pickup), and the Tricycles dispatch/location system.
- **Shared platform:** a deterministic Rust graph substrate (typed traits and triples, ternary proven/claimed/unknown state), a hash-chained proof ledger with Ed25519 signing, and a fixed receipt envelope (`lucidota-receipt/1`) used across products.
- **Launch site:** cutecity.cc is live (Cloudflare Worker + D1 + R2, health check ok, root 200, portfolio live including the Noter page at cutecity.cc/portfolio/noter). The site is the launch platform for all three products.

**Brand.** The consumer-facing brand is "Cute Shitty" — the company's own line, used on its zine and site ("shitty in the streets, cute in the spreadsheets"). The legal/commercial name for grant and contract purposes is Cute City.

**Founder's delivery record (evidenced):**

- Noter: Rust workspace, 14 crates, 150/150 tests green (full `cargo test --workspace` pass Nov 23, 2026, rc=0), MIT-licensed, public at github.com/mfspxz/lucidota-noter.
- Proof ledger: hash-chained, Ed25519-signed, 94/0 tests; receipt envelope `lucidota-receipt/1` is a fixed, tested transport.
- VanCan: built and launched in a single run, Oct 26, 2026, live at https://canswer-maroonedpilot-8906.vercel.app/.
- Shambhala: ~29-crate Rust GIS system (~348 tests, per resume-master).
- Event daemon (eventd): Rust tokio event bus, in production use on the founder's infrastructure.
- Wreck: deterministic agent change-governance protocol (119 tests per its README; latest CI run reported failing — re-check before citing).

No degree and no years-of-experience figure are claimed in this plan — none is on file.

---

## 3. Products

### 3.1 Noter — end-to-end-encrypted notes (FIRST — Best First launch)

**What it is.** Noter is an E2EE notes app. Rust workspace, 14 crates, 150/150 tests green, MIT-licensed, public at github.com/mfspxz/lucidota-noter, featured on cutecity.cc/portfolio/noter.

**Architecture (the differentiator).** Noter has no central server:

- Encryption: XChaCha20-Poly1305, X25519, Ed25519, Argon2id, BLAKE3. No custom cryptography — industry-standard primitives only.
- Storage: SQLCipher whole-file encryption + sealed payloads, tombstones, rekey.
- Sync: signed envelopes with version vectors, deterministic last-write-wins + conflict copies.
- Mesh: encrypted TCP sessions, transcript-bound identity attestation, LAN discovery. Devices sync peer-to-peer.
- Airgap: sealed bundles move as QR-sized frames (`NTR1/...`) with no network at all — sneakernet.
- Search: full-text index persisted as one sealed blob. Sharing: E2EE share packages (ECIES key wrap + signed).
- Mobile: offline-first field layer (sealed op queue, quick capture).
- Adversarial testing: a dedicated redteam crate runs a 13-attack battery with a written review; the audit-log crate (append-only JSONL security-event log) exists because a redteam finding demanded it.

**Status — honest limits, stated plainly:**

- **Reconstruction, not original bytes.** The original project was lost with the founder's devices in 2026. The current codebase was rebuilt Oct 7, 2026 from a technical recovery dossier and is fully tested, but it is not byte-identical to the lost original (`PRESERVATION.md`: "Epistemic status: RECONSTRUCTION, not the original bytes"). The founder is the author of the reconstruction. Confirming IP ownership and assignment (author → company) is part of the proposed readiness work — not a completed fact.
- **No distributable desktop/mobile binary.** The Tauri desktop shell is a scaffold; it cannot be built in this sandbox (no webkit2gtk). "Launch" today means tested source + public repo + site link. Building a distributable binary is engineering work the founder will do himself after the grant project; it is NOT grant-funded (software engineering is ineligible under the microgrant).
- **Naming decided Nov 19, 2026.** Noter is the app; Percyphon is a separate project (persona derivation), not a rename candidate. The portfolio page shows "Noter — field notebook."
- **No pricing, no users, no revenue.** Pricing and packaging are decided in the market-entry work (workstream D1 of the grant project), not claimed here.

**Why Noter first.** It is the most finished product, the most differentiated (no-server E2EE with mesh and airgap), and the one whose commercial shell — legal, IP, privacy — transfers directly to the next two products.

### 3.2 VanCan — bottle-return pickup (SECOND)

**What it is.** VanCan is the Uber of bottle returns: a customer requests a pickup, a driver claims it, the depot verifies the count, and a sealed receipt is issued. Built and launched in a single run, Oct 26, 2026, live at https://canswer-maroonedpilot-8906.vercel.app/ — request, driver claim, depot verify, sealed receipt, bundle, debt sale, and ledger export in the app.

**Economics (live):** B.C. ready-to-drink deposit is 10¢ per container. Revenue split: 69% customer / 26% driver / 5% VanCan. Cash is handed over at pickup and recorded on the receipt; Square is recorded in-app with a transaction ID, but the card transfer runs in the founder's own Square app (no card is charged inside the VanCan app).

**Launch scope:** Vancouver + UBC only. Richmond, Burnaby, New Westminster, and North Vancouver are refused and offered waitlist instead, marketed as waitlist-only expansion by demand.

**Status — honest limits:**

- No drivers, no depot contract, no real payments yet. The app is live; the network is not.
- Receipts-as-debt (factoring of VanCan's receivable from the depot/fund, not customer debt — the customer is already paid out) is feasible with conditions: assignability, depot signature, and B.C. rules are all still uncontracted. A demo bundle sold at a 2% discount ($39.69 for $40.50 face). No competitor was found selling verified receipts as factored debt.
- In-memory state + stateless edge surface: the device ledger is the record until a depot registry exists. Square payout is manual (operator runs Square, pastes the transaction ID).

**Why VanCan second.** The app is shipped; what it needs is the network (drivers, depot contract) and the commercial infrastructure (legal templates, CRM, data room) that the Noter readiness project builds first.

### 3.3 Cute City Tricycles — pedicab dispatch and location graph (THIRD)

**What it is.** A pedicab operation for Vancouver, built on the company's graph platform: typed location graphs (site, lease, funding, community, legal gates), a dispatch system, and street-level safety mapping. The founder rides pedicabs himself (current outfit: Motus) and is building the operation he wants to run.

**Location work done — Harbour Green Park, Coal Harbour (run #1, Oct 26, 2026).** The company's OSINT location-acquisition workflow was run in full for Harbour Green Park, 1199 W Cordova (splash pad, washrooms, plaza). Findings on file:

- Restaurant tenant selected July 27, 2026 — Sanjay Pandey o/a TacoLoco/Charqui, 5yr + 2x5yr term, Spring 2027 target. Execution of the lease was NOT proven in the public record as of Oct 26, 2026. Cute City's plan is a complementary trike base / shop + lounge, not a duplicate bid for the 1,700 sq ft restaurant unit.
- Realtor of record: John Moody, VP Heller Murch Realty (private real-estate fallback — the base must not depend solely on park land).
- Legal gates identified (all requiring a live verify with the licensing office before budgeting): Vancouver Charter s.488(7) (no sale/fee service in a park without Park Board permission), s.490 (Park Board lease/licence power), Parks Control Bylaw s.4(a), pedicab licence (designated streets, equipment, plate, business licence — with a FLAG on a possible cap conflict: 30 in 2007, ~60 in an Oct 5 report), motor-assisted cycle 500W total cap vs proposed drivetrain, advertising limits on pedicabs (Bylaw 6066, reported).
- Influence graph: Mayor Pete Fry (Green, elected Oct 17, 2026), Cllr Sean Orr (COPE, top council vote-getter), Park Board swept all Green/COPE, inauguration Nov 2, 2026. Any claim that Fry or Orr supports Cute City is UNVERIFIED — no endorsement is claimed.
- Funding stack mapped (all honestly labelled by type and gate): Futurpreneur 18–39 up to $75K (loan), WeBC youth joint 19–39 up to $70K, WeBC $30–100K / up to $150K, WEOC up to $50K, PacifiCan Tourism Growth up to $250K repayable (INCORPORATED only — needs a decision, not a hope), BC Destination Events up to $150K / 10%, Destination BC Spark $3K, BC Employer Training Grant 80% to $10K/person, Canada Summer Jobs, BC Hydro BESI ~40% equipment.

**Fleet lead (unconfirmed):** Michel Letarte (PDG, Écobyke, Quebec) offered a complete fleet of pedicabs in good condition with canopies for $12,000 CAD (email July 21, 2026; Gmail id 19f866d6a323322d; contact info@ecobyke.ca). Mainstreet Pedicab (California) charges $7,000+ USD per unit. Whether the Écobyke fleet is still available is UNKNOWN (offer is 4 months old).

**Status — honest limits:** no signed lease, no Park Board permission, no pedicab licence, no fleet purchased, no revenue. The location graph and workflow are the assets; the operation is not yet open.

### 3.4 Shared platform (underlies all three products)

- **Graph substrate:** typed traits and triples (Thing does Thing / is done to Thing / touches Thing), ternary state (proven/claimed/unknown), 2D GeoJSON `[lon, lat]` plotting, time as a validity interval on every triple. Schema: `typed-traits.json`. First instantiation: Harbour Green.
- **Proof ledger:** hash-chained, Ed25519-signed receipts; the `lucidota-receipt/1` envelope is a fixed, tested transport used by VanCan's sealed receipts and the Wreck governor's decision records.
- **Deterministic governance:** Wreck (agent change-governance protocol) and the 95/5 doctrine — deterministic Rust machinery governs; models propose only. This is the engineering culture that produced the tested code above.

The platform is a genuine asset: it is what lets a solo founder ship three products from one codebase family. It is not a product with its own revenue line, and none is claimed for it.

---

## 4. Market

### 4.1 Noter — privacy notes

The privacy-notes market proves demand for encrypted notes. Incumbents: Standard Notes, Notesnook, Joplin (E2EE), Obsidian. Noter's differentiation is sovereignty: no account, no server, no vendor — notes that work offline, sync peer-to-peer, and survive the loss of any single device or provider. "Encrypted notes" alone is not a moat; mesh sync, airgap bundles, and zero-server architecture are the differentiators.

**Target customers:** privacy-conscious professionals, journalists, researchers, field workers, and anyone whose notes must not live on someone else's server. Domestic and international market.

**Market size:** NOT quantified in this plan. No market-size figure is on file, and none is invented here. Sizing the addressable market is part of the market-entry work (workstream D1 of the grant project).

### 4.2 VanCan — B.C. container returns

- **BC deposit:** 10¢ per ready-to-drink container (verified).
- **Direct model precedent — SkipTheDepot (Alberta, since 2018):** literally described as the "Uber for bottle and can recycling" — app, address, bag count, pickup, free pickup, user keeps 70%, SkipTheDepot keeps 30%, 100 million containers, 65,000+ customers in Calgary/Edmonton, $2.7M+ donated to charities. Alberta-only in the sources found — no B.C. service found. This is the model to beat and the proof it works at scale.
- **B.C. incumbent — Return-It Express:** drop-off only (unsorted bags, label, depot counts, refund to account within 10 business days), 400,000+ registered customers, 96 of 163 depots, 1 billion containers, 90% satisfied, Express & GO station at UBC (2465 Health Sciences Mall). Free, full refund. It is the convenience benchmark VanCan must beat on speed, not price.
- **Other:** BottleDrop (Oregon, 2019) is drop-off, not home pickup. United We Can (Vancouver) does free pickup of donated containers from local businesses — a donation/charity model, not a consumer paid-pickup app.
- **VanCan's edge:** instant cash/Square at pickup (vs Express's 10-day wait), a driver share (26%) that exceeds SkipTheDepot's total cut structure as a driver pitch, and sealed, sellable receipts (no competitor found selling verified receipts as factored debt).

**Market size:** NOT quantified in this plan beyond the figures above. B.C.-wide container-return volume and the Vancouver/UBC addressable segment are not on file and are not invented here.

### 4.3 Tricycles — Vancouver pedicab and tourism

- Vancouver is a walking, cycling, and tourism city with a seawall, parks, and cruise-ship foot traffic. The pedicab market is small and licence-capped (possible cap conflict: 30 in 2007 vs ~60 in an Oct 5 report — FLAG, unverified).
- The Harbour Green site sits in Coal Harbour with seawall access, a plaza, washrooms, and a restaurant unit — a natural trike base if Park Board permission and a licence are secured.
- Competition: existing pedicab outfits (the founder currently rides for Motus; formerly Tikki Tikki). No market-share or revenue figures for competitors are on file.

**Market size:** NOT quantified in this plan. The base-viability algebra is on file (V_day = rides × fare − fixed_day − variable_day) but no rides/day or fare figure is claimed — those are operating assumptions to be set from real operations, not invented here.

### 4.4 Competitive summary

| Product | Direct competitors on file | Cute City's differentiator (evidenced) |
|---|---|---|
| Noter | Standard Notes, Notesnook, Joplin, Obsidian | No central server; mesh sync; airgap QR bundles; tested in Rust |
| VanCan | SkipTheDepot (Alberta only), Return-It Express (drop-off only) | First pickup service in B.C. in sources found; instant cash; sealed, sellable receipts |
| Tricycles | Existing Vancouver pedicab outfits | Graph-based dispatch + location acquisition; street-level safety mapping |

---

## 5. Business model

**Noter — [PRICING NOT DECIDED].** No pricing model is claimed in this plan. Options to be decided in the market-entry work (D1): paid app / subscription, freemium with paid sync features, or open-core (MIT codebase + paid hosted/managed offering). The MIT licence means the code is open; the commercial terms are the question the readiness work answers. No revenue is projected here.

**VanCan — live split, no revenue yet.** 69% customer / 26% driver / 5% VanCan at 10¢ per container ($6.90 / $2.60 / $0.50 on 100 bottles). VanCan's 5% is the platform take; the receipts-factoring line (selling VanCan's receivable from the depot/fund at a discount — demo: 2% discount, $39.69 for $40.50 face) would cut the 5% margin to a ~3% net if used. No revenue has been collected: no drivers, no depot contract, no real payments yet. Unit economics at 10¢ are thin — a 20-bottle pickup is $2 gross — so minimum bag/order size and route density are operating requirements, not options.

**Tricycles — fare-based, not yet operating.** Revenue model: rides × fare, minus fixed and variable daily costs (V_day = rides × fare − fixed_day − variable_day). No fare, rides/day, or cost figure is claimed — the operation is not open and no operating data exists.

**Platform — no separate revenue line.** The graph substrate and proof ledger are infrastructure shared across products, not a standalone revenue stream. No platform revenue is claimed.

**Summary:** the company is pre-revenue across all three products. The business model for each product is defined in structure (split, fare, pricing-to-be-decided) but unproven in operation. This plan does not project revenue, users, or growth — those projections are a deliverable of the fractional-CFO engagement (workstream C1 of the grant project), not claims made here.

---

## 6. Go-to-market — Best First launch profile

**Launch order:** Noter first on cutecity.cc, then VanCan, then Tricycles. The order is set by readiness: Noter is the most finished product; VanCan's app is live but its network is not; Tricycles needs permits and a fleet before it can operate.

**Phase 1 — Noter (grant project window, Jan–Mar 2027).**
The microgrant funds the commercial shell: legal document suite, IP assignment + strategy, patentability search, US provisional patent filing (priority date secured), scoped freedom-to-operate assessment, trademark application, privacy impact assessment (BC PIPA), cybersecurity gap assessment + policies + enterprise questionnaire pack, fractional-CFO project (financial model, pitch deck, data room, coaching), market-entry + pricing plan, and CRM (HubSpot Starter, 1 seat). Milestone: Best First commercial launch of Noter — a launched product with a complete legal, IP, privacy, and investor package — plus investor-readiness for pre-seed conversations.

**Phase 2 — VanCan (after Noter launch).**
Reuse the legal templates, CRM, and data room built for Noter. Open the network: recruit drivers, sign a depot contract, run Vancouver + UBC routes to density, then expand by waitlist demand (Burnaby, Richmond, New Westminster, North Vancouver, in that order). The receipts-factoring line opens only if a depot/fund will assign receivables — uncontracted today.

**Phase 3 — Tricycles (after VanCan is operating).**
Run the location-acquisition workflow for the next site (same 10 steps as Harbour Green). Secure Park Board permission and a pedicab licence, acquire a fleet (Écobyke lead to be re-confirmed, or another source), open the Harbour Green base as a complementary trike base / shop + lounge alongside the restaurant tenant.

**Channels (all three products):** cutecity.cc is the launch platform. No paid advertising is planned (and paid advertising is ineligible under the microgrant). Distribution is direct: the site, the app stores (post-grant, for Noter's binary), and on-street presence (Tricycles). No partnership, distribution, or reseller agreement exists — none is claimed.

---

## 7. Team

**Founder: Zackary Cameron — solo founder, Rust-first systems engineer.**

Shipped work (evidenced in §2): Noter (14 crates, 150/150 tests), proof ledger (94/0 tests), VanCan (built and launched in one run), Shambhala (~29-crate Rust GIS system), eventd (tokio event daemon), Wreck (agent change-governance protocol). The founder writes production Rust systems daily and red-teams AI-generated code adversarially — the same discipline that produced Noter's 13-attack redteam battery.

**Advisors / employees:** none. **Board:** none.

**Capacity risk — named plainly.** The founder is a single point of failure for project execution Dec 2026–Mar 2027. Mitigation in the grant project design: every deliverable is produced by a qualified external provider under a defined, fixed-scope engagement; the founder's role is review, approval, and launch execution — not production of the deliverables. The founder's delivery record (tested code shipped with its own verification, on schedule, under constrained conditions) is the evidence of capacity to act on the results. Housing instability and repeated device loss are real constraints on the founder's working conditions; they are disclosed in the grant application, not hidden.

**Hiring plan:** none. The grant project has no dependency on hiring, and salaries/hiring are ineligible under the microgrant. Any future hiring follows revenue or follow-on funding — no headcount is projected here.

---

## 8. Financials

**Current position — pre-revenue, bootstrapped, no outside financing.**

- Revenue to date: $0. No product has collected a payment.
- Outside financing raised: $0. No grants, loans, or equity on file.
- Cash on hand: NOT stated in this plan — the founder's cash position is not documented here and no figure is invented. The cash-match capacity for the microgrant is a separate question answered in the application (see §9, gate 3).
- Assets: the software (Noter codebase, VanCan app, Tricycles graph system, proof ledger, cutecity.cc), the public repos, and the domain. No valuation is claimed for any asset.
- Liabilities: NOT stated in this plan. Known obligations on file (Rogers $434.96 final bill, past due; other bills) are personal financial matters handled outside this plan and are not represented here as company liabilities.

**The grant project — the only funded work in this plan.**

| | Option 1 — full scope (PRIMARY) | Option 2 — reduced scope (FALLBACK) |
|---|---|---|
| Total project cost | $40,000 | $20,000 |
| Grant requested (75%) | $30,000 (program max) | $15,000 |
| Applicant cash contribution (25%) | $10,000 | $5,000 |

Option 1 allocation (planning figures — all QUOTE REQUIRED, sourced market ranges, see spend-plan.md): Legal + IP $19,800 (49.5%) · Privacy + cyber $8,500 (21.25%) · Investment readiness $6,000 (15%) · Commercial + CRM $5,700 (14.25%). Option 2 keeps the legal + IP + privacy core; FTO, trademark, cyber gap assessment, market-entry plan, and CRM paid tier are deferred. A smaller total is possible at the same 75/25 split (e.g., $13,333 → $10,000 grant + $3,333 match).

**What the grant funds:** professional services only — legal, IP, privacy, cybersecurity, investment readiness, commercial strategy, CRM implementation. **What it does NOT fund:** product development / software engineering (building Noter further is expressly ineligible), salaries, advertising, travel, incorporation costs, ongoing IP prosecution/maintenance, or general working capital. The grant funds readiness work, not operations. The founder's post-grant engineering (Noter's distributable binary) is his own work, unfunded by the grant.

**Projections:** NONE in this plan. No revenue, user, or growth projection is claimed. Financial modelling (unit economics, pricing scenarios, runway) is a deliverable of the fractional-CFO engagement (workstream C1) — it will be produced by a qualified provider during the project, not invented here.

**Use of funds after the grant (2027–2028):** the non-provisional patent conversion (~$12,000–$20,000 CAD to draft and file, early 2028) is NOT grant-funded and falls outside the project window. It will be funded from revenue, follow-on funding, or the founder's own money — no source is committed here.

---

## 9. Risks

| Risk | Severity | Evidence / mitigation |
|---|---|---|
| **Incorporation status UNKNOWN** — if unincorporated, the microgrant application is ineligible | HIGH (blocks filing) | Confirm before filing. If unincorporated, incorporate now (~$381 DIY) and hit the next intake with a complete file. Do not file blind. |
| **Cash match may be unattainable** — 25% cash required ($10K Option 1 / $5K Option 2) | HIGH (blocks funding) | Zack is raising the $10,000 — confirm before filing. Smaller total ($13,333 → $10K grant + $3,333 match) is an option. Do not file a budget whose 25% is uncommitted. |
| **Provider quotes in 9 days** — 5 providers identified Nov 20; quotes due Nov 23–24 | HIGH | Quote requests drafted Nov 20; sends pending Zack's go-ahead. A missing quote still means an incomplete application. |
| **800+ applications last intake** — highly competitive; incomplete applications may not be considered | MEDIUM | File complete, focused, and on time (submit Nov 26, one day early). |
| **Solo-founder execution risk** (Dec 2026–Mar 2027) | MEDIUM | Providers produce every deliverable; founder reviews/approves. No hiring dependency. Risk is disclosed, not hidden. |
| **Noter has no GUI binary** — launch means tested source + repo + site, not an app-store release | MEDIUM | Defined honestly in the application. Binary build is post-grant founder engineering. |
| **E2EE notes incumbents** (Standard Notes, Notesnook, Joplin, Obsidian) | MEDIUM | Differentiate on mesh/airgap/sovereignty — "encrypted notes" alone is not a moat. |
| **SkipTheDepot expands to B.C.** — it has the playbook, app, and 100M-container proof | MEDIUM (VanCan) | Race: get Vancouver routes dense and a depot signature before the gap closes. |
| **Return-It adds home pickup** or undercuts on price (free, full refund, 10-day wait) | MEDIUM (VanCan) | VanCan's edge is instant cash, not price. |
| **VanCan receipts-factoring unproven** — assignability, depot signature, B.C. rules uncontracted; fraud/miscount kills the debt paper | MEDIUM (VanCan) | Feasible with conditions; do not rely on factoring revenue until contracted. |
| **Pedicab licence cap conflict** (30 in 2007 vs ~60 in Oct 5 report) | MEDIUM (Tricycles) | Verify live with the licensing office before budgeting. |
| **Park Board permission not secured** (Charter s.488(7)) | MEDIUM (Tricycles) | No sale/fee service in a park without permission. Permission is a gate, not an assumption. |
| **Écobyke fleet may be gone** (offer 4 months old) | LOW–MEDIUM (Tricycles) | Re-confirm availability before budgeting; fleet is not assumed. |
| **Patent grace clock** — Noter public since Oct 2026; 12-month window closes ~Oct 2027 | MEDIUM | Provisional filing Jan–Mar 2027 is safely inside. Missing the next intake would put the window at risk. |
| **US provisional needs US-licensed practitioner** (USPTO rule from July 20, 2026, single source) | LOW–MEDIUM | IP provider must confirm US counsel coordination; Canadian incomplete-application route is the fallback. |
| **Noter naming** | CLOSED | Decided Nov 19, 2026: Noter. Percyphon is a separate project. |
| **If rejected, the readiness work still needs doing** | LOW | The grant is the cheapest path, not the only path. |

---

## 10. Milestones

### To the grant deadline

| Date | Milestone |
|---|---|
| Nov 18, 2026 | Business plan + company overview drafted (this document). Requirements, SWOT, application draft v2, spend plan, calendar plan complete and signed. |
| Nov 18–19, 2026 | Zack answers the three gates: incorporation status, cash match ($10K / $5K), provider identification or outreach authorization. |
| Nov 19, 2026 | If unincorporated: start B.C. incorporation immediately. Begin provider outreach (quotes + scopes + qualifications, Nov 24 deadline). |
| Nov 20, 2026 | Provider follow-up; company overview finalized; budget option confirmed. |
| Nov 21–22, 2026 | Quotes chased; incorporation status confirmed or on track. |
| Nov 23, 2026 | Budget locked from real quotes; every bracket in the application filled. |
| Nov 24, 2026 | Full application assembled and reviewed against the adjudication weights. |
| Nov 25, 2026 | Zack reads and approves the exact submission text. |
| **Nov 26, 2026** | **SUBMIT — one day before the deadline (buffer for portal issues).** |
| **Nov 27, 2026** | **Deadline — intake closes.** Buffer day only. |

### After submission

| Date | Milestone |
|---|---|
| Dec 15, 2026 | Award decisions shared. |
| Dec 2026 – Jan 2027 | Contracting (~4–6 weeks). No costs eligible until Notice of Award + written approval + executed Funding Agreement. |
| Jan–Mar 2027 | Project execution: Workstreams A–D (legal + IP, privacy + cyber, investment readiness, commercial + CRM). |
| Mar 19, 2027 | All project costs incurred + post-project report submitted. |
| Mar 20, 2027 | All funded activities completed. |
| Q2 2027 | Best First commercial launch of Noter (legal suite, filed provisional, trademark application, IP position, PIA, cyber package, investor materials, market-entry plan). Pre-seed investor conversations open. |
| 2027 | VanCan network launch (drivers, depot contract, Vancouver + UBC routes to density). |
| ~Oct 2027 | Patent grace-period window closes — provisional already filed (Jan–Mar 2027), priority date secured. |
| Early 2028 | Non-provisional patent conversion due (~$12,000–$20,000 CAD, NOT grant-funded). |
| Mar 20, 2028 | Results reporting on first year of traction follow-up (per program). |
| 2027–2028 | Tricycles: Park Board permission + pedicab licence + fleet → Harbour Green base opens. |

**Kill criteria (do not file blind):** if incorporation is missing AND cannot be completed + in good standing by Nov 27 → do not file; incorporate now and hit the next intake. If no provider quotes are in hand by Nov 24 → the application is incomplete; do not file without them. If the cash match cannot be committed → do not file at a size whose 25% is uncommitted.

---

## Appendix A — Evidence index

Every material claim in this plan traces to one of these sources. Claims without a source are marked UNKNOWN or bracketed in the text.

| Claim | Evidence |
|---|---|
| Noter: 14 crates, 150/150 tests green (Nov 23, 2026) | `~/workspace/noter/README.md`, `~/workspace/noter/Cargo.toml` |
| Noter: E2EE architecture (XChaCha20-Poly1305, mesh, airgap, redteam battery) | `~/workspace/noter/README.md` (crate table noter-001..noter-013), `~/workspace/noter/SPREE-REDTEAM-A2.md` |
| Noter: reconstruction, not original bytes | `~/workspace/noter/PRESERVATION.md` |
| Noter: public repo, MIT | github.com/mfspxz/lucidota-noter |
| Noter: no GUI binary (Tauri scaffold, no webkit2gtk) | `~/workspace/noter/README.md` |
| Noter: naming "Noter / Percyphon" on site | `~/workspace/cutecity/staging/portfolio/noter.md` |
| VanCan: live Oct 26, 2026, features, 69/26/5 split, Vancouver + UBC only | `~/workspace/canswer/README.md`, `~/workspace/canswer/SWOT.md`; live at https://canswer-maroonedpilot-8906.vercel.app/ |
| VanCan: no drivers/depot/payments; factoring feasible-with-conditions | `~/workspace/canswer/SWOT.md`, `~/workspace/canswer/README.md` |
| VanCan competitors (SkipTheDepot, Return-It, BottleDrop, United We Can) | `~/workspace/canswer/SWOT.md` (Oct 26, 2026) |
| Tricycles: Harbour Green run #1, site, tenant, realtor, legal gates, funding stack | `~/workspace/coal-harbour-cute-city/osint-location-acquisition-workflow.md`, `harbour-green-graph.json` |
| Tricycles: Écobyke fleet offer $12,000 CAD (July 21, 2026) | Gmail id `19f866d6a323322d`; `~/workspace/inbox-zero-2026-11-18/report-agent-4.md` |
| Proof ledger: hash-chained, Ed25519, 94/0 tests; `lucidota-receipt/1` | `~/workspace/proof-ledger/`, `~/workspace/proof-ledger/RECEIPT-ENVELOPE.md` |
| cutecity.cc live (Worker + D1 + R2, health ok, 29/29 routes) | `~/workspace/cutecity/SHIP-REPORT-2026-10-07.md`, `~/workspace/cutecity/staging/portfolio/cute-city.md` |
| Graph substrate: typed traits, triples, ternary state | `~/workspace/coal-harbour-cute-city/typed-traits.json` |
| Grant: $30K max, 75/25, deadline Nov 27, 2026, dates, eligibility, adjudication | `~/workspace/innovate-bc-microgrant/requirements.md` (Call Guide, read in full Nov 18, 2026) |
| Grant: SWOT, application narrative, spend plan with 35 sources | `~/workspace/innovate-bc-microgrant/swot.md`, `application-draft-v2.md`, `spend-plan.md` |
| Founder delivery record (Shambhala, eventd, Wreck) | `~/workspace/job-hunt-100/resume-master.txt` (Shambhala ~29 crates / ~348 tests); `~/workspace/wreck/README.md` (119 tests; CI failing — re-check) |
| Incorporation gap (Oct 29 five-gates record) | `~/workspace/innovate-bc-microgrant/swot.md` § Weaknesses 1 |

## Appendix B — Open questions (only Zack can answer)

1. **Incorporation status** — is Cute City incorporated (B.C. or federal) and in good standing? If not, can it be done by Nov 27?
2. **Cash match** — how much cash can be committed: $10,000 (Option 1) or $5,000 (Option 2)? (Zack has stated he is drumming up the full $10,000 — confirm before filing.)
3. **Providers** — which firms for the four workstreams, and are quotes in hand? Or authorize outreach in his name?
4. **HQ address** for the form (declared permanent address is 5490 Ash St, Vancouver — needs his confirmation as the headquarters address).
5. **Noter naming** — DECIDED Nov 19, 2026: Noter. (Closed.)
6. **Écobyke fleet** — re-confirm whether the $12,000 CAD fleet is still available (offer is 4 months old).
7. **Noter pricing model** — to be decided in the market-entry work (D1), not claimed here.
