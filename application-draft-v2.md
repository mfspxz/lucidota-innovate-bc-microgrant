# Microgrant Application — DRAFT v2 (Nov 18, 2026)

**NOT SUBMITTED. Draft narrative for the Innovate BC Commercialization and Investment Readiness Microgrant online application.**
**Deadline: Fri Nov 27, 2026. Applicant: Cute City (Zack Cameron). Product: Noter — Best First launch profile.**
**Bracketed items [LIKE THIS] are unknowns that only Zack can answer. Do not file with brackets unfilled.**

**Update Nov 20, 2026:** providers identified (§7), pitch deck created (§8), product name decided (§2, §9). Incorporation, cash match, and HQ address still open.

---

## DRAFT NOTES — DO NOT SUBMIT THIS SECTION

**What changed from v1 (Nov 18, 2026):**
1. **Provisional patent corrected.** Canada has NO provisional patent system (CIPO). The filing is a **US provisional** at USPTO (fee $65 USD micro entity / $130 USD small entity) with Paris Convention priority into Canada within 12 months — or, alternatively, a Canadian "incomplete" application (CIPO fee $241.24 CAD small entity, 2026). See §4, Workstream A, and the spend plan for the full analysis. The v1 draft said "provisional" without specifying jurisdiction; v2 names the route, the fees, the 12-month grace-period clock (Noter public since Oct 2026 → grace expires ~Oct 2027), and the USPTO foreign-domiciled representation rule (a Canada-domiciled applicant needs a US-licensed practitioner for the US filing — verify with the IP provider).
2. **Trademark added.** CIPO 2026 online filing fee $491.06 CAD first class + ~$800 professional fee ≈ $1,300 per mark. One mark (Noter) in the primary budget; gated on the Noter/Percyphon naming decision.
3. **Budget now carries sourced planning ranges** for every line (spend-plan.md). Ranges are market evidence, NOT quotes — every line still needs a real provider quotation before filing.
4. **Barrier reframed as a causal chain** (was a list of missing items): tested product + zero commercial infrastructure = cannot sell, license, or raise. Quantified: the barrier is 100% commercial, 0% technical.
5. **Capacity section strengthened** (15% of adjudication): the project is designed so providers produce every deliverable; Zack's role is review and approval only. The solo-founder risk is named plainly with its mitigation, not hidden.
6. **Launch defined honestly:** launch = commercially launchable (legal suite, IP position, privacy package, investor materials, market-entry plan). A distributable desktop/mobile binary is post-grant engineering Zack does himself — it is NOT grant-funded (software engineering is ineligible) and v2 says so rather than implying the grant ships an app.
7. **Rubric map added** (Appendix): how each section scores against the five adjudication weights.
8. **CRM right-sized:** solo founder = 1 seat, HubSpot Starter + light implementation (~$1,700). A $6,000 partner setup is oversized for one user and would hurt the value-for-money score.
9. **SOC 2 explicitly out of scope:** a first SOC 2 Type II costs $28,000–$53,000 minimum external spend — it would eat the whole grant. The cyber workstream buys a gap assessment + policies + questionnaire pack, the correct pre-SOC 2 step.

---

## 1. Company background, stage, and B.C. operations

Cute City is a B.C.-based solo-founder company building software in Vancouver. [INCORPORATION STATUS: incorporated in BC/federally, or not yet — Zack to confirm. If unincorporated, this application cannot proceed.]
[HQ ADDRESS: Zack to confirm the headquarters address for the form. Declared permanent address on file: 5490 Ash St, Vancouver BC V5Z 3G6.]

The company ships production software. The founder is a Rust-first systems engineer whose shipped work includes a hash-chained proof ledger with Ed25519 signing (94/0 tests), a tokio event daemon, a ~29-crate Rust GIS system, and a full bottle-return platform (VanCan, formerly Canswer) built and launched in a single run in October 2026. The company has no employees and has raised no outside financing — it is squarely at the early commercialization stage this program targets: a finished product, no commercial infrastructure, no revenue yet.

**Capacity to complete this project:** the project is designed for a solo founder. Every deliverable is produced by a qualified external provider under a defined, fixed-scope engagement; the founder's role is review, approval, and launch execution — not production of the deliverables. The founder's delivery record (tested code shipped with its own verification, on schedule, under constrained conditions) is the evidence of capacity to act on the results. The project timeline (Jan–Mar 2027) fits inside the program window with no dependency on hiring.

## 2. Market opportunity, target customer, and evidence of commercial readiness

**Product:** Noter — an end-to-end-encrypted notes app. Rust, 14 crates, 150/150 tests green, MIT-licensed, public at github.com/mfspxz/lucidota-noter, featured on the company site at cutecity.cc/portfolio/noter.

**What makes it different:** Noter has no central server. Notes are encrypted with XChaCha20-Poly1305 under keys derived via Argon2id; sync uses signed envelopes with version vectors; devices mesh directly over encrypted TCP with transcript-bound identity attestation; sealed bundles can move by QR-sized frames with no network at all (airgap sneakernet). Every primitive is industry-standard — no custom cryptography. A dedicated redteam crate runs a 13-attack battery against it, and the audit-log crate exists because a redteam finding demanded it.

**Market:** the privacy-notes market (Standard Notes, Notesnook, Joplin, Obsidian) proves demand for encrypted notes. Noter's differentiation is sovereignty: no account, no server, no vendor — notes that work offline, sync peer-to-peer, and survive the loss of any single device or provider. Target customers: privacy-conscious professionals, journalists, researchers, field workers, and anyone whose notes must not live on someone else's server. The market is domestic and international.

**Evidence of commercial readiness:** the code is done and tested (150/150). The repo is public. The site is live. The product is finished; what is missing is entirely the commercial shell around it, which is the subject of this application (see §3).

**Honest limits, stated plainly:**
- Noter as it exists today is a reconstruction. The original project was lost with the founder's devices in 2026; the current codebase was rebuilt in October 2026 from a technical recovery dossier and is fully tested, but it is not byte-identical to the lost original. The founder is the author of the reconstruction, and confirming IP ownership and assignment (author → company) is part of the proposed readiness work — not a completed fact.
- Noter has no distributable desktop/mobile binary today. The Tauri shell is a scaffold. Building a distributable binary is engineering work the founder will do himself after this project; it is NOT part of the grant-funded scope (software engineering is ineligible). This project's milestone is commercial launch-readiness: a tested product with a complete legal, IP, privacy, and investor package — not an app-store release.
- Product name decided Nov 19, 2026: Noter is the app; Percyphon is a separate project (persona derivation), not a rename candidate. The portfolio page shows "Noter — field notebook" with no Percyphon reference. (Ledger 15258/15270/15274; ~/workspace/noter/NAMING.md.)

## 3. The readiness barrier, why now, and the milestone it unlocks

**The barrier — one causal chain:** Noter is a finished, tested, public product that cannot be sold, licensed, or invested in today. The barrier is 100% commercial and 0% technical. No buyer, partner, or investor can engage with a product that has:

- No terms of service, privacy policy, or data-processing agreements — no legal basis to sell or license.
- No privacy impact assessment or documented data-governance position for an E2EE product — no answer to the first question any enterprise buyer or partner asks.
- No cybersecurity readiness package (no gap assessment, no incident-response policy, no enterprise security questionnaire answers) — despite the product itself being security-first. The product's security is proven in code; the company's security posture is undocumented.
- No IP position: no confirmed assignment of the author's rights to the company, no licensing strategy (MIT open source alongside commercial terms), no freedom-to-operate assessment, no patent filing, no trademark.
- No investor materials: no pitch deck, no financial model, no data room.
- No market-entry plan, no pricing/packaging decision, no CRM or pipeline.

Each missing piece blocks a different door — legal blocks sales, privacy blocks enterprise buyers, IP blocks investment, materials block fundraising. Together they block the launch entirely. The product sits public and unlaunched while incumbents advance.

**Why now — three clocks are running:**
1. **The patent grace clock.** Noter has been public since October 2026. Canada and the United States both give inventors a 12-month grace period after public disclosure to file a patent application. That window closes around October 2027. A provisional filing in the project window (Jan–Mar 2027) secures a priority date with months to spare; waiting past the next intake risks the window closing entirely.
2. **The product is finished now.** Every week without the commercial shell is a week a tested product sits unlaunched. The readiness work is the only thing between a finished product and a commercial launch.
3. **The launch profile is set.** "Best First" — Noter first on cutecity.cc, then VanCan, then the Tricycles/graph products. The founder is ready to launch; the infrastructure built for Noter (legal templates, CRM, data room, commercial processes) transfers directly to the next products.

**Milestone unlocked:** the Best First commercial launch of Noter — a launched product with a complete legal document suite, a filed provisional patent application (priority date secured), a trademark application, a confirmed IP position, a privacy impact assessment, a cybersecurity readiness package, investor materials (deck, financial model, data room), and a market-entry plan — plus investor-readiness for pre-seed conversations. The project also positions the company for larger commercialization funding in the next cycle: a completed microgrant project is itself evidence of "successful execution of a previously funded project" in future applications.

## 4. Proposed activities, deliverables, use of results, and benefits for B.C. operations

All engagements are defined, fixed-scope, time-limited projects with named deliverables. No open-ended retainers. Every line requires a real provider quotation before filing; the figures in §5 are sourced market ranges (see spend-plan.md), not quotes.

**Workstream A — Legal and IP readiness [PROVIDERS + QUOTES REQUIRED]**
- A1. Legal document suite: terms of service, privacy policy, privacy notices, data-processing agreements, software licensing terms (MIT open source alongside commercial licensing), standard customer and partner agreement templates.
- A2. IP assignment (author → company) + IP strategy memo (what to protect, what to keep open, licensing posture).
- A3. Patentability search + opinion on Noter's core mechanisms (mesh sync, signed envelopes, airgap bundles, transcript-bound attestation).
- A4. Provisional patent filing: US provisional application at USPTO (filing fee $65 USD micro entity / $130 USD small entity), drafted by a patent agent, securing a priority date claimable in Canada within 12 months under the Paris Convention. (Canada has no provisional system; the alternative is a Canadian "incomplete" application at the CIPO fee of $241.24 CAD small entity. The US provisional is the recommended route — lower government fee, standard startup practice. Note: a Canada-domiciled applicant needs a US-licensed practitioner for the US filing — the IP provider must confirm US counsel coordination.)
- A5. Freedom-to-operate assessment, scoped to Noter's core sync/mesh claims (simple-software scope, not a multi-jurisdiction opinion).
- A6. Trademark application: one mark (Noter), one class, filed online with CIPO.
- Deliverables: complete legal document suite; IP position memo + assignment; patentability opinion; filed provisional application (filing receipt + priority date); scoped FTO assessment; filed trademark application.

**Workstream B — Privacy and cybersecurity readiness [PROVIDER + QUOTE REQUIRED]**
- B1. Privacy impact assessment + data-governance documentation for an E2EE product under BC PIPA (the private-sector statute governing this B.C. company).
- B2. Cybersecurity gap assessment (building on the existing 13-attack redteam battery) + remediation plan + incident-response, access-control, and data-retention policies + enterprise security/privacy questionnaire readiness pack.
- Deliverable: a privacy + cybersecurity readiness package that answers enterprise due diligence. (A SOC 2 audit is deliberately NOT in scope: a first SOC 2 Type II costs $28,000–$53,000 minimum external spend and would consume the grant. The gap assessment + policies are the correct pre-SOC 2 step.)

**Workstream C — Investment readiness [PROVIDER + QUOTE REQUIRED]**
- C1. Defined fractional-CFO project (not a retainer): investor pitch deck, financial model (unit economics, pricing scenarios, runway), capitalization-table review, investor data room (structured, with the legal and technical evidence), pitch coaching + due-diligence preparation.
- Deliverable: a financing-ready investor package.

**Workstream D — Commercial strategy and systems [PROVIDER + QUOTE REQUIRED]**
- D1. Market-entry + pricing plan for Noter (target segments, pricing/packaging, channel) tied to the Best First launch.
- D2. CRM selection + implementation (HubSpot Starter, 1 seat, first-year licensing) with pipeline stages and reporting, sized for a solo founder.
- Deliverable: a market-entry plan + an operational CRM + launch-ready commercial materials.

**How results will be used:** the legal suite, IP position, provisional filing, trademark, privacy package, investor materials, and market-entry plan together constitute the commercial launch of Noter under the Best First profile. The founder will launch on cutecity.cc, open pre-seed investor conversations, and use the same infrastructure for the next products (VanCan, Tricycles).

**Benefits for B.C. operations:** the work is done in B.C. by B.C./Canadian providers, the company is B.C.-based, the launch is from Vancouver, and the commercial infrastructure stays in the province. A launched Noter creates a B.C. software product with international market potential and a path to revenue, hiring, and follow-on investment in B.C.

**Timeline:** contracting ~4–6 weeks after award (Dec 2026–Jan 2027); project execution Jan–Mar 2027; all costs incurred and final report submitted by Mar 19, 2027.

## 5. Project budget, applicant contribution, and timeline

**No figures below are quotes. Every line item requires a real provider quotation before filing. Figures are sourced market planning ranges — see spend-plan.md for the source of each range.**

Two sizes, same 75/25 split:

| | Option 1 — full scope (PRIMARY) | Option 2 — reduced scope (FALLBACK) |
|---|---|---|
| Total project cost | $40,000 | $20,000 |
| Grant requested (75%) | $30,000 (program max) | $15,000 |
| Applicant cash contribution (25%) | $10,000 | $5,000 |

**Option 1 budget — planning allocation (all CAD unless marked USD; all QUOTE REQUIRED):**

| Line | Item | Planning figure |
|---|---|---|
| A1 | Legal document suite | $6,000 |
| A2 | IP assignment + IP strategy memo | $2,500 |
| A3 | Patentability search + opinion | $2,500 |
| A4 | US provisional patent — drafting + USPTO filing | $4,500 |
| A5 | Freedom-to-operate assessment (scoped) | $3,000 |
| A6 | Trademark application ×1 (Noter, 1 class) | $1,300 |
| B1 | Privacy impact assessment (BC PIPA) | $3,500 |
| B2 | Cybersecurity gap assessment + policies + questionnaire pack | $5,000 |
| C1 | Fractional-CFO project (model + deck + data room + coaching) | $6,000 |
| D1 | Market-entry + pricing plan | $4,000 |
| D2 | CRM (HubSpot Starter, 1 seat + implementation) | $1,700 |
| **Total** | | **$40,000** |

**Option 2 budget — planning allocation (legal + IP + privacy core; FTO, trademark, cyber gap assessment, market-entry plan, and CRM paid tier deferred):**

| Line | Item | Planning figure |
|---|---|---|
| A1 | Legal document suite (lean — ToS + privacy + DPAs) | $5,000 |
| A2 | IP assignment + IP strategy memo | $2,000 |
| A3 | Patentability search + opinion | $2,000 |
| A4 | US provisional patent — drafting + USPTO filing | $4,500 |
| B1 | Privacy impact assessment (BC PIPA) | $3,500 |
| C1 | Financial model (standalone) | $3,000 |
| **Total** | | **$20,000** |

A smaller total is also possible at the same 75/25 split (e.g., $13,333 total → $10,000 grant + $3,333 match) if the cash match requires it.

**Applicant contribution:** [CASH MATCH — Zack to confirm the amount he can commit in cash: $10,000 (Option 1) or $5,000 (Option 2). Internal time and in-kind contributions cannot count. Zack has stated he is drumming up the full $10,000 for Option 1 — confirm before filing.]

**Timeline:** Dec 15, 2026 award decisions → ~4–6 weeks contracting → execution Jan–Mar 2027 → all costs incurred + final report by Mar 19, 2027.

## 6. Other confirmed or anticipated public funding for the same activities

None. The company has not received public funding for these activities. (Note: the company enquired about the Early-Stage Demonstration Call in Sep–Oct 2026 but did not apply; no application was filed and no funding was received. That call covered a different project scope — a field-operations demonstration — not this readiness work.)

## 7. Service providers [IDENTIFIED NOV 20 — QUOTES PENDING, DUE NOV 23–24]

For EACH provider, the application needs: a supporting quotation, a scope of work, and a brief description of qualifications + relevant experience. Providers should be arm's length; any non-arm's-length relationship must be disclosed and approved.

| Workstream | Provider | Quote | Scope of work | Qualifications |
|---|---|---|---|---|
| A1 — Legal suite (+ B1 PIA ask) | Pax Law Corporation, North Vancouver (info@paxlaw.ca) | Drafted Nov 20, send pending go-ahead (due Nov 23–24) | Requested in same email | Requested in same email |
| A2–A6 — IP (assignment, strategy, patentability, provisional, FTO, trademark) | Alphabetica Law, Vancouver — Edmund Xie, USPTO + CIPO patent agent (Edmund@AlphabeticaLaw.com) | Drafted Nov 20, send pending go-ahead (due Nov 23–24) | Requested in same email | Requested in same email |
| B1–B2 — Privacy + cybersecurity | TrazTech Inc., Toronto — Jacob Masse (hello@traztech.ca) | Drafted Nov 20, send pending go-ahead (due Nov 23–24) | Requested in same email | Requested in same email |
| C1 — Investment readiness | Arbutus Management Consulting — Patrick Hone, MBA (patrickh@arbutusmc.com) | Drafted Nov 20, send pending go-ahead (due Nov 23–24) | Requested in same email | Requested in same email |
| D1–D2 — Commercial strategy + CRM | Kasm Consulting, Saskatoon — Kira Kelsie (kira@kasmconsulting.com) | Drafted Nov 20, send pending go-ahead (due Nov 23–24) | Requested in same email | Requested in same email |

Consolidation strategy: one IP firm covers A2–A6 (a single patent agent handles the search, provisional, FTO, and trademark); the law firm and the cyber firm were both asked about B1 (PIA) so it lands with whoever can do it. Providers identified and quote requests drafted Nov 20, 2026 (Zack's authorization — "automate that"); sends pending his go-ahead. Full provider record: providers.md.

## 8. Pitch deck / company overview [DONE NOV 20]

Pitch deck created Nov 20, 2026: noter-pitch-deck-2026-11-20.pdf (11 slides, 16:9, signed) — problem, product, sovereignty, market, status, barrier, why now, project, budget, founder + ask. The concise company overview (company-overview.md) is also on file. Both attach to the application.

## 9. Filing checklist (all must be true before submitting)

- [ ] Incorporation confirmed: incorporated + in good standing in BC or federally [ZACK — hard gate; if unincorporated, do not file]
- [ ] HQ address confirmed for the form [ZACK]
- [ ] Cash match confirmed: $10,000 (Option 1) or $5,000 (Option 2) in cash [ZACK]
- [x] Product name confirmed: Noter (decided Nov 19, 2026; Percyphon is a separate project)
- [~] Provider(s) identified Nov 20 (5 firms, providers.md); quote requests drafted, sends pending Zack's go-ahead; quotes due Nov 23–24
- [ ] IP provider confirms US counsel coordination for the US provisional filing [PROVIDER]
- [ ] Budget finalized from real quotes; totals match the chosen option
- [x] Pitch deck created Nov 20 (noter-pitch-deck-2026-11-20.pdf, 11 slides, signed); company overview on file
- [ ] Narrative reviewed against the adjudication weights (barrier 20%, design 25%, readiness gain 25%, capacity 15%, provider/budget 15%)
- [ ] Zack has read and approved the exact submission text
- [ ] Submitted by Thu Nov 26, 2026 (one day before the Fri Nov 27 deadline)

---

## Appendix — Adjudication rubric map (DRAFT NOTES — DO NOT SUBMIT)

| Weight | Criterion | Where the application scores it | Honest assessment |
|---|---|---|---|
| 20% | Barrier materiality | §3: one causal chain (finished product + zero commercial shell = cannot sell/license/raise); three running clocks incl. the patent grace window closing ~Oct 2027 | Strong. The barrier is specific, evidenced, and time-bound. |
| 25% | Project design + tangible deliverables | §4: 11 named line items across 4 workstreams, each with a defined deliverable (filed provisional with receipt, filed trademark, legal suite, PIA, gap assessment, model, deck, data room, market-entry plan, CRM) | Strong. Every deliverable is verifiable (a filing receipt, a document, a configured system). No vague "advisory" scope. |
| 25% | Expected readiness gain | §3 milestone: Best First commercial launch + pre-seed readiness; §4 "how results will be used" (infrastructure transfers to VanCan + Tricycles) | Strong on the launch milestone; honest that the binary build is post-grant. |
| 15% | Applicant capacity | §1: provider-produced deliverables, founder as reviewer/approver; delivery record cited (150/150 tests, VanCan shipped in one run) | Adequate, honestly framed. Solo-founder risk is named with its mitigation (providers do the work). No revenue / no accelerator history remains a gap — cannot be fixed in 9 days, so it is disclosed, not hidden. |
| 15% | Provider quality, budget realism, value for money | §5: every line carries a sourced market range (spend-plan.md); CRM right-sized for one user; SOC 2 deliberately excluded as oversized; no retainers | Depends on the quotes. The budget is realistic against market rates; provider quality is TBD until firms are engaged. This is the weakest section until quotes land — it is also the section most in Zack's control in the next 9 days. |
