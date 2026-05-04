# CIAD-2026-0020 Telco/CSP Action Pack

> A telco-tailored response pack for CERT-In Advisory **CIAD-2026-0020 — Defending Against Frontier AI Driven Cyber Risks** (issued 26-Apr-2026, Severity: HIGH).

This pack gives a CSP CISO four things they can drop on the table the same morning the advisory is read out:

1. **A 1-page Action Card** the CEO/COO/CTO can sign off in a meeting.
2. **STIX 2.1 detection bundle** for OpenCTI / SIEM (six telco-priority detections).
3. **TelcoSyslog War-Room dashboard** spec (Grafana JSON).
4. **Communications templates** for the regulator and for internal staff.

**Current version: 1.0.0** — see [CHANGELOG.md](CHANGELOG.md).

## Why this exists

Telco operators have legitimate reasons to be more worried than most sectors when a frontier-AI cyber advisory drops:

- Massive internet-facing surface — SBC, IMS, 4G/5G NFs, Diameter / SS7 / GTP, OAM jumphosts.
- Legacy VPNs and flat OAM segments — exactly what the advisory warns against.
- Vendor sprawl with weak SBOM / AIBOM / HBOM visibility.
- Roaming / IPX trust and lawful-intercept data make CSPs a national-asset target.
- Large multilingual frontline workforces — high-value targets for AI-generated phishing.

The pack assumes attacker speed has gone up by 10–100x and that critical vulns in internet-facing systems must be treated as exploitable in **hours, not weeks**.

## Contents

```
.
├── README.md                              # this file
├── CHANGELOG.md                           # version history
├── releases/
│   └── CIAD-2026-0020_Telco_Action_Card_v1.0.0.pdf
├── scripts/
│   └── build_action_card.py               # regenerate the PDF
├── stix/
│   ├── ciad-2026-0020-detections.json     # STIX 2.1 bundle, D-01..D-06
│   └── README.md                          # tuning notes
├── dashboard/
│   ├── telcosyslog_dashboard.json         # Grafana 10+ dashboard
│   └── dashboard_spec.md                  # data sources, KPI thresholds
└── templates/
    ├── regulator_letter.md                # to TRAI / DoT / sectoral CSIRT
    └── internal_advisory.md               # to staff
```

## Quick start

### 1. Hand the Action Card to leadership
The PDF is in `releases/`. It is also copied to `/mnt/c/Users/havardha/Downloads/` on the build host. Keep it under one print-out per leader.

### 2. Import detections into OpenCTI / SIEM
```bash
# OpenCTI worker import folder
cp stix/ciad-2026-0020-detections.json /opt/opencti/import/
```
The Sigma patterns inside each indicator can be converted to your SIEM with `sigmac` or vendor tooling.

### 3. Stand up the War-Room dashboard
```bash
curl -X POST "$GRAFANA_URL/api/dashboards/db" \
  -H "Authorization: Bearer $GRAFANA_TOKEN" \
  -H "Content-Type: application/json" \
  -d @dashboard/telcosyslog_dashboard.json
```

### 4. Send out the templates
Edit `templates/internal_advisory.md` with operator branding and send today.
Submit `templates/regulator_letter.md` to the regulator within 7 days.

## The six priority detections (D-01..D-06)

| ID | Detection | CIAD-2026-0020 capability |
|---|---|---|
| D-01 | GTP-C / Diameter CER burst from new origin | #3 Reconnaissance |
| D-02 | MFA bypass / impossible-travel admin login | #4 Credential harvest |
| D-03 | Previously silent east-west flow on OAM segment | #6 Lateral movement |
| D-04 | Service account performing interactive login | #4 / #6 |
| D-05 | Outbound to public AI endpoints from non-sanctioned host | Shadow-AI / exfiltration |
| D-06 | Spike in HLR/HSS MAP or 5G Nudm-SDM enumeration | #3 / #4 |

Full STIX bundle: [`stix/ciad-2026-0020-detections.json`](stix/ciad-2026-0020-detections.json).

## Day 1 → Day 30 → Day 90

| Phase | Focus |
|---|---|
| **Day 1** | Cool-down pack: war-room, exposure freeze, MFA re-verify, backup verify, comms |
| **Days 2–7** | Detection coverage, attack-surface scan, patch sprint, ZTNA for vendor remote |
| **Days 8–30** | Micro-segmentation, PAM with JIT, roaming hardening, AI governance, SBOM/AIBOM |
| **Days 30–90** | AI-aware playbooks, external AI red team, 5-incident tabletop, regulator letter |

Full breakdown: in the Action Card PDF.

## Regenerating the Action Card

```bash
pip install reportlab
python3 scripts/build_action_card.py
```
Output:
- `releases/CIAD-2026-0020_Telco_Action_Card_v{VERSION}.pdf`
- `/mnt/c/Users/havardha/Downloads/CIAD-2026-0020_Telco_Action_Card_v{VERSION}.pdf`

Bump `VERSION` at the top of the script when changing content; keep prior PDFs in `releases/` for traceability.

## Compliance pointer

The pack maps cleanly to **CERT-In Directions under Section 70B, IT Act 2000 (April 2022)**:

- 180-day log retention, NTP synchronisation, ICT inventory.
- 6-hour incident reporting to incident@cert-in.org.in.
- ICT POC published.

The dashboard's compliance row tracks patch-SLA adherence, MFA coverage and SBOM ingestion as ongoing evidence.

## References

- CERT-In CIAD-2026-0020 — [Defending Against Frontier AI Driven Cyber Risks](https://www.cert-in.org.in/) (26-Apr-2026)
- CERT-In CIAD-2025-0013 — Best Practices against vulnerabilities while using GenAI
- CERT-In CIAD-2023-0015 — Security Implications of AI language-based applications
- CERT-In Technical Guidelines on SBOM, QBOM, CBOM, AIBOM & HBOM v2.0
- UK AISI — Cyber Evaluation of Claude Mythos Preview
- NCSC — Impact of AI on cyber threat now to 2027

## License

Internal-use templates. Redistribute within your operator and partner CSIRTs only. No warranty.

## Author

[ehansih](https://github.com/ehansih)
