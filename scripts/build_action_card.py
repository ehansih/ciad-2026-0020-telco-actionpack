"""Build the CIAD-2026-0020 Telco Action Card PDF."""

import os
import shutil
from datetime import date
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak,
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER

VERSION = "1.0.0"
ISSUE_DATE = date.today().isoformat()

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RELEASE_DIR = os.path.join(REPO_ROOT, "releases")
DOWNLOADS = "/mnt/c/Users/havardha/Downloads"
FILENAME = f"CIAD-2026-0020_Telco_Action_Card_v{VERSION}.pdf"

NAVY = colors.HexColor("#0b2545")
ACCENT = colors.HexColor("#c1121f")
SOFT = colors.HexColor("#eef0f4")
AMBER = colors.HexColor("#e9c46a")


def styles():
    s = getSampleStyleSheet()
    s.add(ParagraphStyle("TitleBig", parent=s["Title"], fontName="Helvetica-Bold",
                         fontSize=18, leading=22, textColor=NAVY, alignment=TA_LEFT, spaceAfter=2))
    s.add(ParagraphStyle("SubT", parent=s["Normal"], fontName="Helvetica",
                         fontSize=9.5, leading=12, textColor=colors.grey, spaceAfter=8))
    s.add(ParagraphStyle("H2", parent=s["Heading2"], fontName="Helvetica-Bold",
                         fontSize=12, leading=15, textColor=NAVY, spaceBefore=8, spaceAfter=4))
    s.add(ParagraphStyle("Body", parent=s["Normal"], fontName="Helvetica",
                         fontSize=9, leading=12, spaceAfter=3))
    s.add(ParagraphStyle("Bul", parent=s["Normal"], fontName="Helvetica",
                         fontSize=8.8, leading=11, leftIndent=10, bulletIndent=2, spaceAfter=1))
    s.add(ParagraphStyle("Cell", parent=s["Normal"], fontName="Helvetica",
                         fontSize=8.2, leading=10))
    s.add(ParagraphStyle("CellBold", parent=s["Normal"], fontName="Helvetica-Bold",
                         fontSize=8.2, leading=10, textColor=colors.white))
    s.add(ParagraphStyle("Banner", parent=s["Normal"], fontName="Helvetica-Bold",
                         fontSize=10, leading=12, textColor=colors.white, alignment=TA_CENTER))
    return s


def banner(s):
    t = Table(
        [[Paragraph("CIAD-2026-0020 &nbsp;&bull;&nbsp; TELCO/CSP ACTION CARD &nbsp;&bull;&nbsp; SEVERITY: HIGH", s["Banner"])]],
        colWidths=[180 * mm],
    )
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), ACCENT),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t


def exec_summary(s):
    txt = (
        "<b>What:</b> CERT-In advisory dated 26-Apr-2026 warns that frontier AI now autonomously discovers "
        "vulnerabilities, plans multi-stage attacks, and runs end-to-end enterprise compromise simulations "
        "at machine speed. <b>Why telcos:</b> massive internet-facing surface (SBC, IMS, 4G/5G NFs, "
        "Diameter/SS7, OAM), legacy VPNs, vendor sprawl, roaming/IPX trust, and lawful-intercept data make "
        "CSPs high-value targets. <b>Stance:</b> assume attacker speed has increased 10-100x; collapse "
        "patch SLAs to hours, enforce ZTNA, segment OAM, and treat any new critical CVE as exploitable today."
    )
    return Paragraph(txt, s["Body"])


def std_table_style():
    return TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONT", (0, 0), (-1, 0), "Helvetica-Bold", 8.4),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, SOFT]),
        ("GRID", (0, 0), (-1, -1), 0.3, colors.lightgrey),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ])


def day1_table(s):
    head = [Paragraph(c, s["CellBold"]) for c in ["#", "Action (within 24 hours)", "Owner", "Evidence"]]
    rows = [
        ["1", "Issue internal 1-pager citing CIAD-2026-0020; brief CEO/COO/CTO.", "CISO office", "Signed PDF + email"],
        ["2", "Stand up AI Cyber War-Room - 30-min daily standup x 14 days.", "CISO", "Calendar + bridge"],
        ["3", "Freeze non-critical internet exposure; close unused ports on edge SBC/firewalls.", "Netops", "Port-scan diff"],
        ["4", "Force MFA re-verify on admin/jump-host accounts; revoke dormant sessions.", "IAM", "PAM audit log"],
        ["5", "Tag CERT-In + OpenCTI feeds as <b>CIAD-2026-0020</b>; push to SIEM.", "SOC", "Live correlation"],
        ["6", "Verify last-known-good backups (HSS/UDM, billing, OSS/BSS, OAM).", "DC ops", "Restore-test report"],
        ["7", "Customer/regulator reassurance note: aligned with CIAD-2026-0020.", "Comms + Reg", "Approved statement"],
    ]
    body = [head] + [[r[0], Paragraph(r[1], s["Cell"]), Paragraph(r[2], s["Cell"]), Paragraph(r[3], s["Cell"])] for r in rows]
    t = Table(body, colWidths=[8 * mm, 92 * mm, 35 * mm, 45 * mm], repeatRows=1)
    t.setStyle(std_table_style())
    return t


def day7_block(s):
    items = [
        "Light up TelcoSyslog ingestion across SBC, P/I/S-CSCF, MME/AMF, SMF/UPF, DRA, STP, GGSN/PGW, BNG, peering edge, OAM jumphosts.",
        "Deploy 6 priority detections: GTP-C burst, MFA bypass, OAM east-west, service-acct interactive login, AI-endpoint egress, HSS/UDM enumeration.",
        "External attack-surface scan; close, geo-restrict, or move to ZTNA - in that order.",
        "Patch sprint: 24h SLA on internet-facing critical, 72h on OAM-reachable, 7d on internal. Pre-approved emergency CAB.",
        "Replace/restrict legacy SSL VPNs; enforce MFA + session recording for vendor remote access.",
        "Mandatory 30-min staff briefing on AI-augmented TTPs (deepfake voice, multilingual phishing, autonomous recon).",
        "Tabletop (2h): AI-driven roaming-partner breach + spear-phish of L2 SOC analyst, simultaneous.",
    ]
    flow = [Paragraph("Days 2-7 - Stabilise &amp; Detect", s["H2"])]
    for i in items:
        flow.append(Paragraph("&bull; " + i, s["Bul"]))
    return flow


def day30_table(s):
    head = [Paragraph(c, s["CellBold"]) for c in ["Workstream", "Days 8-30 outcome"]]
    rows = [
        ["ZTNA rollout", "All vendor remote access on ZTNA broker; per-session approval for NE OAM."],
        ["Micro-segmentation", "Signalling / OAM / charging / subscriber data planes separated at L3; default-deny east-west."],
        ["Privileged Access (PAM)", "JIT elevation, recorded sessions, weekly rotation of vendor break-glass creds."],
        ["Roaming hardening", "GTP firewall tightened; DEA topology hiding + anti-spoof; SS7 firewall categories 1-3 enforced."],
        ["AI-use governance", "Allow-list of sanctioned AI tools; DLP for source code/config/subscriber data to public AI."],
        ["SBOM / AIBOM / HBOM", "SBOM ingested from top 10 vendors; mapped to live CVE feed; AIBOM for in-house ML."],
        ["OpenCTI", "AI-attacker TTPs promoted to priority intel; sectoral CSIRT sharing."],
        ["DR test", "Live failover for one billing + one signalling component under 'core compromise' assumption."],
    ]
    body = [head] + [[Paragraph(r[0], s["Cell"]), Paragraph(r[1], s["Cell"])] for r in rows]
    t = Table(body, colWidths=[45 * mm, 135 * mm], repeatRows=1)
    t.setStyle(std_table_style())
    return t


def detections_table(s):
    head = [Paragraph(c, s["CellBold"]) for c in ["ID", "Detection", "Source", "CIAD capability"]]
    rows = [
        ["D-01", "GTP-C echo / Diameter CER burst from new origin", "DRA, GTP-FW, peering edge", "#3 Recon"],
        ["D-02", "MFA bypass / impossible-travel admin login", "IdP, PAM, jumphost", "#4 Cred harvest"],
        ["D-03", "Previously silent east-west flow on OAM segment", "Netflow, segmentation FW", "#6 Lateral movement"],
        ["D-04", "Service account performing interactive login", "AD/LDAP, jumphost shell", "#4 / #6"],
        ["D-05", "Outbound to public AI endpoints from non-sanctioned host", "DNS, proxy, NGFW", "Shadow-AI / data exfil"],
        ["D-06", "Spike in HLR/HSS MAP or Nudm-SDM enumeration", "HSS/UDM, SS7-FW", "#3 / #4"],
    ]
    body = [head] + [[Paragraph(c, s["Cell"]) for c in r] for r in rows]
    t = Table(body, colWidths=[14 * mm, 76 * mm, 50 * mm, 40 * mm], repeatRows=1)
    t.setStyle(std_table_style())
    return t


def control_matrix(s):
    head = [Paragraph(c, s["CellBold"]) for c in ["Domain", "Day 1", "Day 7", "Day 30"]]
    rows = [
        ["Signalling (SS7/Diameter/GTP)", "Edge ACL review", "GTP-FW + DEA tuning", "Anti-spoof + topology hide"],
        ["Core NFs (4G/5G)", "Patch inventory", "Critical CVE patched", "OAM micro-seg complete"],
        ["OAM / Jumphosts", "MFA re-verify", "PAM + JIT", "Recorded sessions"],
        ["IT / OSS-BSS", "Backup verify", "Phishing-aware filters", "DLP + AI allow-list"],
        ["Roaming / IPX", "Partner notify", "Trust review", "Per-partner ZTNA"],
        ["Vendors", "Access freeze on stale", "ZTNA broker", "SBOM ingestion"],
    ]
    body = [head] + [[Paragraph(c, s["Cell"]) for c in r] for r in rows]
    t = Table(body, colWidths=[45 * mm, 45 * mm, 45 * mm, 45 * mm], repeatRows=1)
    t.setStyle(std_table_style())
    return t


def regulator_box(s):
    txt = (
        "<b>CERT-In Directions 2022 alignment:</b> log retention 180 days; report cyber incidents within 6 hours; "
        "synchronised time (NTP); maintain ICT inventory. <b>This advisory:</b> heightens monitoring posture, "
        "treats new critical vulns as exploitable in <b>hours not weeks</b>, mandates ZTNA + MFA, and pushes "
        "SBOM/QBOM/CBOM/AIBOM/HBOM tracking. Regulator-facing letter template included in repo."
    )
    inner = Paragraph(txt, s["Cell"])
    t = Table([[inner]], colWidths=[180 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#fff4e0")),
        ("BOX", (0, 0), (-1, -1), 0.6, AMBER),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    return t


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(colors.grey)
    canvas.drawString(15 * mm, 10 * mm,
                      f"CIAD-2026-0020 Telco Action Card  |  v{VERSION}  |  Issued {ISSUE_DATE}  "
                      f"|  Prepared by ehansih  |  Internal use")
    canvas.drawRightString(195 * mm, 10 * mm, f"Page {doc.page}")
    canvas.restoreState()


def build():
    os.makedirs(RELEASE_DIR, exist_ok=True)
    out_path = os.path.join(RELEASE_DIR, FILENAME)
    doc = SimpleDocTemplate(
        out_path, pagesize=A4,
        leftMargin=15 * mm, rightMargin=15 * mm,
        topMargin=12 * mm, bottomMargin=15 * mm,
        title="CIAD-2026-0020 Telco Action Card",
        author="ehansih",
    )
    s = styles()
    story = []

    story.append(banner(s))
    story.append(Spacer(1, 4))
    story.append(Paragraph("Defending Against Frontier AI-Driven Cyber Risks", s["TitleBig"]))
    story.append(Paragraph(
        f"CERT-In Advisory CIAD-2026-0020 (issued 26-Apr-2026, severity HIGH) - telco/CSP-tailored response. "
        f"Card v{VERSION} &bull; {ISSUE_DATE}",
        s["SubT"]))

    story.append(exec_summary(s))
    story.append(Spacer(1, 6))

    story.append(Paragraph("Day 1 - Cool-Down Pack (within 24 hours)", s["H2"]))
    story.append(day1_table(s))
    story.append(Spacer(1, 6))

    story.extend(day7_block(s))
    story.append(Spacer(1, 4))

    story.append(Paragraph("Days 8-30 - Architectural Lift", s["H2"]))
    story.append(day30_table(s))
    story.append(Spacer(1, 6))

    story.append(PageBreak())
    story.append(Paragraph("Six Priority Detections (TelcoSyslog + SIEM)", s["H2"]))
    story.append(detections_table(s))
    story.append(Spacer(1, 6))

    story.append(Paragraph("Telco Control Matrix", s["H2"]))
    story.append(control_matrix(s))
    story.append(Spacer(1, 6))

    story.append(Paragraph("30-90 Days - Strategic", s["H2"]))
    for line in [
        "Rewrite top-20 SOC playbooks for autonomous-attacker speed; reduce human-in-loop containment steps.",
        "External AI red team (black-box, no creds, no source) against perimeter + roaming partners.",
        "Five-incident tabletop: signalling + IT + roaming + DDoS + insider, simultaneous.",
        "Regulator letter to TRAI/DoT confirming CIAD-2026-0020 controls + CERT-In Directions 2022 logging.",
        "Pilot defensive AI: SOC log copilots, automated triage, deepfake-call detection on customer-care lines.",
        "CI/CD-integrated SBOM/AIBOM/HBOM; vendor contractual clauses for external supply chain.",
    ]:
        story.append(Paragraph("&bull; " + line, s["Bul"]))
    story.append(Spacer(1, 6))

    story.append(Paragraph("Compliance Pointer", s["H2"]))
    story.append(regulator_box(s))
    story.append(Spacer(1, 6))

    story.append(Paragraph("References", s["H2"]))
    for line in [
        "CERT-In CIAD-2026-0020 - Defending Against Frontier AI Driven Cyber Risks (26-Apr-2026)",
        "CERT-In CIAD-2025-0013 - Best Practices against vulnerabilities while using GenAI",
        "CERT-In CIAD-2023-0015 - Security Implications of AI language-based applications",
        "CERT-In Technical Guidelines on SBOM, QBOM, CBOM, AIBOM &amp; HBOM v2.0",
        "UK AISI - Cyber Evaluation of Claude Mythos Preview",
        "NCSC - Impact of AI on cyber threat now to 2027",
    ]:
        story.append(Paragraph("&bull; " + line, s["Bul"]))

    doc.build(story, onFirstPage=footer, onLaterPages=footer)

    os.makedirs(DOWNLOADS, exist_ok=True)
    dl_path = os.path.join(DOWNLOADS, FILENAME)
    shutil.copy2(out_path, dl_path)
    print(f"Wrote: {out_path}")
    print(f"Copied: {dl_path}")


if __name__ == "__main__":
    build()
