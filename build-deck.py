#!/usr/bin/env python3
"""Build the Cute City / Noter pitch deck PDF (16:9, 11 slides).

Design: documentary / data-dense. Paper + ink + one wax-seal oxblood accent.
Liberation Serif display, Liberation Sans body, Liberation Mono for data labels.
No gradients, no rounded cards, no icons, no three-feature grid.
Every number is literal from the microgrant package docs.
"""
import os
from reportlab.lib.pagesizes import landscape
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Table, TableStyle

OUT = os.path.expanduser("~/workspace/innovate-bc-microgrant/noter-pitch-deck-2026-11-20.pdf")

# --- tokens ---
PAPER = HexColor("#F7F5F0")
INK = HexColor("#161513")
MUTED = HexColor("#6B6862")
HAIR = HexColor("#D8D4CC")
OXBLOOD = HexColor("#8C2B2B")
WHITE = HexColor("#FFFFFF")

W, H = 960, 540
ML, MR = 64, 64
MT, MB = 52, 44

FONT_DIR = "/usr/share/fonts/truetype/liberation"
pdfmetrics.registerFont(TTFont("Serif", f"{FONT_DIR}/LiberationSerif-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Serif-Bold", f"{FONT_DIR}/LiberationSerif-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Serif-Italic", f"{FONT_DIR}/LiberationSerif-Italic.ttf"))
pdfmetrics.registerFont(TTFont("Sans", f"{FONT_DIR}/LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Sans-Bold", f"{FONT_DIR}/LiberationSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Mono", f"{FONT_DIR}/LiberationMono-Regular.ttf"))

S = {
    "display": ParagraphStyle("display", fontName="Serif-Bold", fontSize=46, leading=52, textColor=INK),
    "title": ParagraphStyle("title", fontName="Serif-Bold", fontSize=30, leading=35, textColor=INK),
    "lede": ParagraphStyle("lede", fontName="Sans", fontSize=17, leading=25, textColor=INK),
    "body": ParagraphStyle("body", fontName="Sans", fontSize=15, leading=22, textColor=INK),
    "body_small": ParagraphStyle("body_small", fontName="Sans", fontSize=13.5, leading=20, textColor=INK),
    "muted": ParagraphStyle("muted", fontName="Sans", fontSize=13.5, leading=20, textColor=MUTED),
    "accent": ParagraphStyle("accent", fontName="Sans-Bold", fontSize=13.5, leading=20, textColor=OXBLOOD),
    "mono": ParagraphStyle("mono", fontName="Mono", fontSize=12, leading=17, textColor=MUTED),
    "kicker": ParagraphStyle("kicker", fontName="Sans-Bold", fontSize=12, leading=16, textColor=OXBLOOD),
    "footer": ParagraphStyle("footer", fontName="Sans", fontSize=10.5, leading=14, textColor=MUTED),
    "cell": ParagraphStyle("cell", fontName="Sans", fontSize=14, leading=19, textColor=INK),
    "cell_b": ParagraphStyle("cell_b", fontName="Sans-Bold", fontSize=14, leading=19, textColor=INK),
    "cell_m": ParagraphStyle("cell_m", fontName="Sans", fontSize=14, leading=19, textColor=MUTED),
    "cell_r": ParagraphStyle("cell_r", fontName="Sans", fontSize=14, leading=19, textColor=INK, alignment=2),
    "cell_rb": ParagraphStyle("cell_rb", fontName="Sans-Bold", fontSize=14, leading=19, textColor=INK, alignment=2),
}


def para(c, text, style, x, y_top, width):
    """Draw a paragraph with its top at y_top; return y of its bottom."""
    p = Paragraph(text, S[style])
    w, h = p.wrap(width, 1000)
    p.drawOn(c, x, y_top - h)
    return y_top - h


def rule(c, x, y, width, color=HAIR, weight=1):
    c.setStrokeColor(color)
    c.setLineWidth(weight)
    c.line(x, y, x + width, y)


def footer(c, n, total=11):
    rule(c, ML, MB + 18, W - ML - MR)
    para(c, "Cute City / Noter", "footer", ML, MB + 8, 400)
    para(c, f"{n} / {total}", "footer", W - MR - 80, MB + 8, 80)


def new_slide(c, n, title=None, kicker=None):
    c.setFillColor(PAPER)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    y = H - MT
    if kicker:
        y = para(c, kicker, "kicker", ML, y, W - ML - MR)
        y -= 6
    if title:
        y = para(c, title, "title", ML, y, W - ML - MR)
        y -= 10
        rule(c, ML, y, W - ML - MR)
        y -= 22
    footer(c, n)
    return y


def bullets(c, items, y, width, gap=12, style="body", bullet_color=OXBLOOD):
    """items: list of (bold_lead, rest) or plain strings."""
    for it in items:
        if isinstance(it, tuple):
            text = f"<font color='#8C2B2B'>\u2014</font>&nbsp;&nbsp;<b>{it[0]}</b> {it[1]}"
        else:
            text = f"<font color='#8C2B2B'>\u2014</font>&nbsp;&nbsp;{it}"
        y = para(c, text, style, ML, y, width)
        y -= gap
    return y


def build():
    c = canvas.Canvas(OUT, pagesize=(W, H))
    c.setTitle("Cute City — Noter pitch deck")
    c.setAuthor("Cute City")

    # ---------- 1. Title ----------
    c.setFillColor(PAPER)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    y = H - 150
    y = para(c, "Your notes should not live<br/>on someone else's server.", "display", ML, y, 760)
    y -= 26
    rule(c, ML, y, 72, color=OXBLOOD, weight=3)
    y -= 34
    y = para(c, "Noter", "title", ML, y, 400)
    y -= 4
    y = para(c, "End-to-end-encrypted notes. No account. No server. No vendor.", "lede", ML, y, 700)
    para(c, "Cute City", "body", ML, 132, 400)
    para(c, "Pitch deck, November 2026. Prepared for the Innovate BC Commercialization<br/>and Investment Readiness Microgrant.", "muted", ML, 108, 700)
    footer(c, 1)
    c.showPage()

    # ---------- 2. The problem ----------
    y = new_slide(c, 2, "The problem", kicker="Noter")
    y = para(c, "Every notes app you use keeps your notes on a server you do not control.",
             "lede", ML, y, 760)
    y -= 30
    rows = [
        ("You need an account to write a note.", "The vendor decides who you are before you can write a word."),
        ("Your notes sit on a server you cannot inspect.", "You trust the vendor's security, its employees, and its acquirers."),
        ("If the vendor goes down, your notes go with it.", "A breach, a shutdown, or a lockout takes everything you wrote."),
    ]
    for head, sub in rows:
        y = para(c, head, "body", ML, y, 760)
        y = para(c, sub, "muted", ML + 28, y - 2, 730)
        y -= 24
    c.showPage()

    # ---------- 3. The product ----------
    y = new_slide(c, 3, "The product", kicker="Noter")
    y = para(c, "An end-to-end-encrypted notes app with no central server.", "lede", ML, y, 760)
    y -= 26
    y = bullets(c, [
        ("Encryption:", "XChaCha20-Poly1305, X25519, Ed25519, Argon2id, BLAKE3. Industry-standard primitives only. No custom cryptography."),
        ("Sync:", "signed envelopes with version vectors. Devices sync peer to peer over encrypted TCP, with transcript-bound identity attestation."),
        ("Airgap:", "sealed bundles move as QR-sized frames with no network at all. Sneakernet, by design."),
        ("Storage:", "SQLCipher whole-file encryption, sealed payloads, tombstones, rekey."),
        ("Testing:", "13 crates, 133/133 tests green. A dedicated redteam crate runs a 13-attack battery; the audit log exists because a redteam finding demanded it."),
    ], y, 780, gap=13)
    y -= 6
    para(c, "github.com/mfspxz/lucidota-noter  ·  MIT licensed", "mono", ML, y, 700)
    c.showPage()

    # ---------- 4. Why it wins ----------
    y = new_slide(c, 4, "Why it wins: sovereignty", kicker="Noter")
    y = para(c, "The privacy-notes market proves demand. Standard Notes, Notesnook, Joplin, and Obsidian all sell encrypted notes.",
             "lede", ML, y, 780)
    y -= 8
    y = para(c, "Noter competes on sovereignty, not encryption alone.", "body", ML, y, 760)
    y -= 26
    y = bullets(c, [
        ("No server.", "Notes never leave devices you control. There is nothing to breach, subpoena, or shut down."),
        ("Mesh sync.", "Devices sync directly, peer to peer. No account, no relay, no vendor in the middle."),
        ("Airgap bundles.", "Notes move by QR-sized frames with no network at all. Offline is a feature, not a fallback."),
    ], y, 780, gap=14)
    y -= 4
    para(c, "Encrypted notes alone is not a moat. Mesh, airgap, and zero-server architecture are.",
         "accent", ML, y, 760)
    c.showPage()

    # ---------- 5. The market ----------
    y = new_slide(c, 5, "The market", kicker="Noter")
    y = para(c, "Demand is proven by the incumbents. The buyers are people whose notes must not live on someone else's server.",
             "lede", ML, y, 780)
    y -= 28
    y = bullets(c, [
        "Privacy-conscious professionals",
        "Journalists and researchers",
        "Field workers",
        "Domestic and international market",
    ], y, 700, gap=10)
    y -= 14
    rule(c, ML, y, W - ML - MR)
    y -= 22
    y = para(c, "Market size is not quantified here. Sizing the addressable market is part of the funded market-entry work (workstream D), not a number invented for this deck.",
             "muted", ML, y, 760)
    c.showPage()

    # ---------- 6. Where it stands ----------
    y = new_slide(c, 6, "Where it stands", kicker="Noter")
    col_w = (W - ML - MR - 48) / 2
    x2 = ML + col_w + 48
    y1 = para(c, "Done", "kicker", ML, y, col_w)
    y2 = para(c, "Not done", "kicker", x2, y, col_w)
    y1 -= 8
    y2 -= 8
    for t in [
        "Rust workspace, 13 crates, 133/133 tests green",
        "Public repo, MIT licensed",
        "Product name decided: Noter (Percyphon is a separate project)",
        "Live at cutecity.cc/portfolio/noter",
        "Redteam battery plus append-only audit log",
    ]:
        y1 = para(c, f"<font color='#8C2B2B'>\u2014</font>&nbsp;&nbsp;{t}", "body_small", ML, y1, col_w)
        y1 -= 12
    for t in [
        "No distributable desktop or mobile binary. The Tauri shell is a scaffold; building the binary is post-grant engineering by the founder, not grant-funded work.",
        "Reconstruction, not the original bytes. The original was lost with the founder's devices in 2026. Confirming IP ownership and assignment is part of this project.",
    ]:
        y2 = para(c, f"<font color='#8C2B2B'>\u2014</font>&nbsp;&nbsp;{t}", "body_small", x2, y2, col_w)
        y2 -= 12
    c.showPage()

    # ---------- 7. The barrier ----------
    y = new_slide(c, 7, "The barrier: 100% commercial, 0% technical", kicker="Noter")
    y = para(c, "Noter is finished and tested. It cannot be sold, licensed, or invested in today. Each missing piece blocks a different door.",
             "lede", ML, y, 790)
    y -= 24
    data = [
        [Paragraph("Missing", S["cell_b"]), Paragraph("What it blocks", S["cell_b"])],
        [Paragraph("No legal documents", S["cell"]), Paragraph("No basis to sell or license.", S["cell_m"])],
        [Paragraph("No privacy assessment", S["cell"]), Paragraph("No answer to an enterprise buyer's first question.", S["cell_m"])],
        [Paragraph("No cybersecurity package", S["cell"]), Paragraph("The company's security posture is undocumented.", S["cell_m"])],
        [Paragraph("No IP position", S["cell"]), Paragraph("No assignment, no filing, no trademark.", S["cell_m"])],
        [Paragraph("No investor materials", S["cell"]), Paragraph("No deck, no model, no data room.", S["cell_m"])],
        [Paragraph("No market-entry plan", S["cell"]), Paragraph("No pricing, no channel, no CRM.", S["cell_m"])],
    ]
    t = Table(data, colWidths=[280, W - ML - MR - 280])
    t.setStyle(TableStyle([
        ("LINEBELOW", (0, 0), (-1, 0), 1, INK),
        ("LINEBELOW", (0, 1), (-1, -2), 0.5, HAIR),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    tw, th = t.wrap(W - ML - MR, 1000)
    t.drawOn(c, ML, y - th)
    c.showPage()

    # ---------- 8. Why now ----------
    y = new_slide(c, 8, "Why now: three clocks", kicker="Noter")
    clocks = [
        ("1. The patent grace clock.",
         "Noter has been public since October 2026. The 12-month grace period after public disclosure closes around October 2027. A provisional filing in Jan\u2013Mar 2027 secures a priority date with months to spare."),
        ("2. The product is finished now.",
         "Every week without the commercial shell is a week a tested product sits unlaunched."),
        ("3. The launch profile is set.",
         "Best First: Noter first, then VanCan, then Tricycles. The legal templates, CRM, and commercial processes built for Noter transfer directly to the next two products."),
    ]
    for head, sub in clocks:
        y = para(c, head, "body", ML, y, 780)
        y = para(c, sub, "muted", ML + 28, y - 2, 740)
        y -= 24
    c.showPage()

    # ---------- 9. The project ----------
    y = new_slide(c, 9, "The project: January \u2013 March 2027", kicker="Noter")
    y = para(c, "Four workstreams. Every deliverable is produced by a qualified external provider under a defined, fixed-scope engagement. No retainers.",
             "lede", ML, y, 790)
    y -= 16
    ws = [
        ("A. Legal + IP readiness",
         "Legal document suite. IP assignment + strategy. Patentability search. US provisional patent filing. Scoped freedom-to-operate assessment. Trademark application."),
        ("B. Privacy + cybersecurity readiness",
         "Privacy impact assessment (BC PIPA). Cybersecurity gap assessment. Incident-response, access-control, and data-retention policies. Enterprise questionnaire pack."),
        ("C. Investment readiness",
         "Financial model. Pitch deck. Cap-table review. Investor data room. Pitch coaching + due-diligence preparation."),
        ("D. Commercial strategy + systems",
         "Market-entry + pricing plan. CRM: HubSpot Starter, 1 seat, first-year licensing."),
    ]
    for head, sub in ws:
        y = para(c, head, "body", ML, y, 780)
        y = para(c, sub, "muted", ML + 28, y - 2, 740)
        y -= 6
    y -= 2
    para(c, "Software engineering is ineligible under the grant and is not in this scope.",
         "accent", ML, y, 780)
    c.showPage()

    # ---------- 10. The budget ----------
    y = new_slide(c, 10, "The budget", kicker="Noter")
    data = [
        [Paragraph("Workstream", S["cell_b"]), Paragraph("Share", S["cell_b"]), Paragraph("Amount", S["cell_rb"])],
        [Paragraph("A. Legal + IP readiness", S["cell"]), Paragraph("49.5%", S["cell_m"]), Paragraph("$19,800", S["cell_r"])],
        [Paragraph("B. Privacy + cybersecurity", S["cell"]), Paragraph("21.25%", S["cell_m"]), Paragraph("$8,500", S["cell_r"])],
        [Paragraph("C. Investment readiness", S["cell"]), Paragraph("15%", S["cell_m"]), Paragraph("$6,000", S["cell_r"])],
        [Paragraph("D. Commercial + CRM", S["cell"]), Paragraph("14.25%", S["cell_m"]), Paragraph("$5,700", S["cell_r"])],
        [Paragraph("Total project cost", S["cell_b"]), Paragraph("100%", S["cell_b"]), Paragraph("$40,000", S["cell_rb"])],
    ]
    t = Table(data, colWidths=[420, 140, W - ML - MR - 560])
    t.setStyle(TableStyle([
        ("LINEBELOW", (0, 0), (-1, 0), 1, INK),
        ("LINEBELOW", (0, 1), (-1, -2), 0.5, HAIR),
        ("LINEABOVE", (0, -1), (-1, -1), 1, INK),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    tw, th = t.wrap(W - ML - MR, 1000)
    t.drawOn(c, ML, y - th)
    y = y - th - 26
    y = para(c, "Grant requested (75%): <b>$30,000</b>, the program maximum. Applicant cash (25%): <b>$10,000</b>.",
             "body", ML, y, 780)
    y -= 8
    y = para(c, "Reduced option: $20,000 total ($15,000 grant + $5,000 match) keeps the legal + IP + privacy core.",
             "body", ML, y, 780)
    y -= 14
    para(c, "Planning figures from sourced market ranges; the filed budget is set from provider quotations.",
         "muted", ML, y, 780)
    c.showPage()

    # ---------- 11. Team + ask ----------
    y = new_slide(c, 11, "The founder, and the ask", kicker="Noter")
    y = para(c, "Zackary Cameron. Solo founder, Rust-first systems engineer, Vancouver.", "lede", ML, y, 780)
    y -= 22
    y = bullets(c, [
        "Noter: 13 crates, 133/133 tests green",
        "Proof ledger: hash-chained, Ed25519-signed, 94/0 tests",
        "VanCan: bottle-return platform, built and launched in one run, October 2026",
        "Shambhala: ~29-crate Rust GIS system. Event daemon: Rust tokio event bus in production use",
    ], y, 780, gap=7, style="body_small")
    y -= 8
    rule(c, ML, y, W - ML - MR)
    y -= 14
    y = para(c, "Capacity, stated plainly: one founder is a single point of failure. The project is designed for it. Providers produce every deliverable; the founder reviews, approves, and launches.",
             "body", ML, y, 780)
    y -= 12
    y = para(c, "Milestone: Noter launches commercially with a complete legal, IP, privacy, and investor package, and the founder opens pre-seed conversations. Project completes March 19, 2027.",
             "body", ML, y, 780)
    y -= 12
    y = para(c, "The ask: $30,000 grant + $10,000 applicant cash.", "accent", ML, y, 780)
    y -= 12
    para(c, "cutecity.cc  ·  maroonedpilot@gmail.com  ·  236-979-8735", "mono", ML, y, 700)
    c.showPage()

    c.save()
    print("wrote", OUT)


if __name__ == "__main__":
    build()
