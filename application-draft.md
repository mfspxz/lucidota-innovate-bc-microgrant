# Microgrant Application — DRAFT (Nov 18, 2026)

**NOT SUBMITTED. Draft narrative for the Innovate BC Commercialization and Investment Readiness Microgrant online application.**
**Deadline: Fri Nov 27, 2026. Applicant: Cute City (Zack Cameron). Product: Noter — Best First launch profile.**
**Bracketed items [LIKE THIS] are unknowns that only Zack can answer. Do not file with brackets unfilled.**

---

## 1. Company background, stage, and B.C. operations

Cute City is a B.C.-based solo-founder company building software and field operations in Vancouver. [INCORPORATION STATUS: incorporated in BC/federally, or not yet — Zack to confirm. If unincorporated, this application cannot proceed.]
[HQ ADDRESS: Zack to confirm the headquarters address for the form. Declared permanent address on file: 5490 Ash St, Vancouver BC V5Z 3G6.]

The company ships production software: a hash-chained proof ledger with Ed25519 signing (94/0 tests), a tokio event daemon, a ~29-crate Rust GIS system, and a full bottle-return platform (Canswer) built and launched in a single run in October 2026. The founder is a Rust-first systems engineer working from Vancouver; the company has no employees and has raised no outside financing — it is squarely at the early commercialization stage this program targets.

## 2. Market opportunity, target customer, and evidence of commercial readiness

**Product:** Noter — an end-to-end-encrypted notes app. Rust, 13 crates, 133/133 tests green, MIT-licensed, public at github.com/mfspxz/lucidota-noter, featured on the company site at cutecity.cc/portfolio/noter.

**What makes it different:** Noter has no central server. Notes are encrypted with XChaCha20-Poly1305 under keys derived via Argon2id; sync uses signed envelopes with version vectors; devices mesh directly over encrypted TCP with transcript-bound identity attestation; sealed bundles can move by QR-sized frames with no network at all (airgap sneakernet). Every primitive is industry-standard — no custom cryptography. A dedicated redteam crate runs a 13-attack battery against it.

**Market:** the privacy-notes market (Standard Notes, Notesnook, Joplin, Obsidian) proves demand for encrypted notes. Noter's differentiation is sovereignty: no account, no server, no vendor — notes that work offline, sync peer-to-peer, and survive the loss of any single device or provider. Target customers: privacy-conscious professionals, journalists, researchers, field workers, and anyone whose notes must not live on someone else's server. The market is domestic and international; the product ships as source today and as a desktop/mobile app at launch.

**Evidence of commercial readiness:** the code is done and tested (133/133). The repo is public. The site is live. What is missing is not engineering — it is the commercial shell around the product, which is the subject of this application (see §3).

**Honest limit:** Noter as it exists today is a reconstruction. The original project was lost with the founder's devices in 2026; the current codebase was rebuilt in October 2026 from a technical recovery dossier and is fully tested, but it is not byte-identical to the lost original. The founder is the author of the reconstruction, and confirming IP ownership and assignment is part of the proposed readiness work.

## 3. The readiness barrier, why now, and the milestone it unlocks

**The barrier:** Noter cannot be sold, licensed, or invested in today — not because the software is unfinished, but because the company has none of the commercial infrastructure a buyer, partner, or investor requires:

- No terms of service, privacy policy, or data-processing agreements.
- No privacy impact assessment or documented data-governance position for an E2EE product.
- No cybersecurity readiness package (no gap assessment, no incident-response policy, no enterprise security questionnaire answers) — despite the product itself being security-first.
- No IP strategy: no confirmed assignment of the author's rights to the company, no licensing strategy (MIT open source alongside commercial terms), no freedom-to-operate assessment.
- No investor materials: no pitch deck, no financial model, no data room.
- No market-entry plan, no pricing/packaging decision, no CRM or pipeline.

**Why now:** the product is finished and public. Every week without the commercial shell is a week the product sits unlaunched while incumbents advance. The founder is ready to launch — the launch profile ("Best First": Noter first on cutecity.cc, then Canswer, then the Tricycles/graph products) is set. The readiness work is the only thing between a tested product and a commercial launch.

**Milestone unlocked:** the Best First commercial launch of Noter — a launched product with legal docs, a privacy/cybersecurity readiness package, a confirmed IP position, investor materials, and a market-entry plan — plus investor-readiness for pre-seed conversations. The work also positions the company for larger commercialization funding in the next cycle.

## 4. Proposed activities, deliverables, use of results, and benefits for B.C. operations

**Workstream A — Legal and commercial readiness [PROVIDER + QUOTE REQUIRED]**
- Terms of service, privacy policy, privacy notices, data-processing agreements.
- Software licensing terms (MIT open source alongside commercial licensing).
- IP assignment (author → company), IP strategy, freedom-to-operate assessment.
- Standard customer and partner agreement templates.
- Deliverable: a complete legal document suite + IP position memo.

**Workstream B — Privacy and cybersecurity readiness [PROVIDER + QUOTE REQUIRED]**
- Privacy impact assessment + data-governance documentation for an E2EE product.
- Cybersecurity gap assessment (building on the existing 13-attack redteam battery) + remediation plan.
- Incident-response, access-control, and data-retention policies.
- Enterprise security/privacy questionnaire readiness pack.
- Deliverable: a privacy + cybersecurity readiness package that answers enterprise due diligence.

**Workstream C — Investment readiness [PROVIDER + QUOTE REQUIRED]**
- Investor pitch deck, financial model (unit economics, pricing scenarios), capitalization-table review.
- Investor data room (structured, with the legal and technical evidence).
- Pitch coaching + due-diligence preparation.
- Deliverable: a financing-ready investor package.

**Workstream D — Commercial strategy and systems [PROVIDER + QUOTE REQUIRED]**
- Market-entry plan for Noter (target segments, pricing/packaging, channel).
- CRM selection + implementation (first-year licensing where integral) with pipeline stages and reporting.
- Review/refinement of customer-facing commercial materials for the launch.
- Deliverable: a market-entry plan + an operational CRM + launch-ready commercial materials.

**How results will be used:** the legal suite, privacy package, IP position, investor materials, and market-entry plan together constitute the commercial launch of Noter under the Best First profile. The founder will launch on cutecity.cc, open pre-seed investor conversations, and use the same infrastructure for the next products (Canswer, Tricycles).

**Benefits for B.C. operations:** the work is done in B.C., the company is B.C.-based, the launch is from Vancouver, and the commercial infrastructure stays in the province. A launched Noter creates a B.C. software product with international market potential and a path to revenue, hiring, and follow-on investment in B.C.

**Timeline:** contracting ~4–6 weeks after award (Dec 2026–Jan 2027); project execution Jan–Mar 2027; all costs incurred and final report submitted by Mar 19, 2027.

## 5. Project budget, applicant contribution, and timeline

**No figures below are quotes. Every line item requires a real provider quotation before filing.**

Two sizes, same 75/25 split:

| | Option 1 — full scope | Option 2 — reduced scope |
|---|---|---|
| Total project cost | $40,000 | $20,000 |
| Grant requested (75%) | $30,000 (program max) | $15,000 |
| Applicant cash contribution (25%) | $10,000 | $5,000 |

**Budget structure (quotes required for every line):**

| Workstream | Scope | Estimated range — NOT A QUOTE |
|---|---|---|
| A — Legal + commercial | ToS, privacy policy, DPAs, licensing, IP assignment + strategy, FTO, agreement templates | [QUOTE REQUIRED] |
| B — Privacy + cybersecurity | PIA, data governance, gap assessment, policies, questionnaire pack | [QUOTE REQUIRED] |
| C — Investment readiness | Deck, financial model, cap table, data room, coaching | [QUOTE REQUIRED] |
| D — Commercial strategy + systems | Market-entry plan, CRM implementation + first-year licensing | [QUOTE REQUIRED] |
| **Total** | | **[SUM OF QUOTES — must fit the chosen option]** |

**Applicant contribution:** [CASH MATCH — Zack to confirm the amount he can commit in cash. Internal time and in-kind contributions cannot count. If $10,000 is not available, Option 2 ($5,000) or a smaller total applies.]

**Timeline:** Dec 15, 2026 award decisions → ~4–6 weeks contracting → execution Jan–Mar 2027 → all costs incurred + final report by Mar 19, 2027.

## 6. Other confirmed or anticipated public funding for the same activities

None. The company has not received public funding for these activities. (Note: the company enquired about the Early-Stage Demonstration Call in Sep–Oct 2026 but did not apply; no application was filed and no funding was received. That call covered a different project scope — a field-operations demonstration — not this readiness work.)

## 7. Service providers [ALL TBD — REQUIRED BEFORE FILING]

For EACH provider, the application needs: a supporting quotation, a scope of work, and a brief description of qualifications + relevant experience. Providers should be arm's length; any non-arm's-length relationship must be disclosed and approved.

| Workstream | Provider | Quote | Scope of work | Qualifications |
|---|---|---|---|---|
| A — Legal + commercial | [TBD] | [REQUIRED] | [REQUIRED] | [REQUIRED] |
| B — Privacy + cybersecurity | [TBD] | [REQUIRED] | [REQUIRED] | [REQUIRED] |
| C — Investment readiness | [TBD] | [REQUIRED] | [REQUIRED] | [REQUIRED] |
| D — Commercial strategy + systems | [TBD] | [REQUIRED] | [REQUIRED] | [REQUIRED] |

One firm may cover multiple workstreams if qualified — that reduces the number of quotes needed. Zack to identify/engage providers, or authorize outreach in his name.

## 8. Pitch deck / company overview [TO BE CREATED]

The application requires a current investor pitch deck, customer deck, or concise company overview. None exists on file. A concise company overview will be drafted from this narrative (product, market, barrier, project, team) and attached. [DRAFT PENDING — to be written once the provider/budget picture is set.]

## 9. Filing checklist (all must be true before submitting)

- [ ] Incorporation confirmed: incorporated + in good standing in BC or federally [ZACK]
- [ ] HQ address confirmed for the form [ZACK]
- [ ] Cash match confirmed: $10,000 (Option 1) or $5,000 (Option 2) in cash [ZACK]
- [ ] Provider(s) identified, quotes + scopes + qualifications in hand [ZACK + outreach]
- [ ] Budget finalized from real quotes; totals match the chosen option
- [ ] Company overview / pitch deck drafted and attached
- [ ] Narrative reviewed against the adjudication weights (barrier 20%, design 25%, readiness gain 25%, capacity 15%, provider/budget 15%)
- [ ] Zack has read and approved the exact submission text
- [ ] Submitted by Thu Nov 26, 2026 (one day before the Fri Nov 27 deadline)
