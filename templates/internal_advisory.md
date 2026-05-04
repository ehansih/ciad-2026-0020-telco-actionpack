# INTERNAL ADVISORY — CIAD-2026-0020 Telco Response

**Classification:** Internal — Restricted
**Issued by:** Office of the CISO, [Operator Name]
**Date:** [DD-MMM-YYYY]
**Reference:** CERT-In Advisory CIAD-2026-0020, 26-Apr-2026, Severity HIGH

---

## What has happened

CERT-In has issued a HIGH-severity advisory warning that **frontier AI systems can now autonomously discover vulnerabilities, plan multi-stage attacks, and run end-to-end enterprise compromise simulations at machine speed**. The capability set previously required teams of skilled human attackers; it is now available to any actor with access to a frontier model.

## Why this matters to us

Telcos sit at the intersection of three high-value targets: subscriber data, signalling trust (SS7 / Diameter / GTP / 5G SBA), and roaming/IPX interconnect. The advisory explicitly flags:

1. Automated reconnaissance against internet-facing infrastructure, APIs and cloud services.
2. Credential harvesting at scale.
3. AI-generated multilingual phishing — particularly effective against large frontline workforces.
4. Autonomous multi-stage orchestration including privilege escalation and lateral movement.

Assume attacker speed has increased by a factor of 10–100. **Treat any new critical CVE in our internet-facing stack as exploitable today, not next week.**

## What you must do today

| Function | Action |
|---|---|
| All staff | Re-read the phishing playbook. Verify any unusual voice, video or text request via a second channel before acting. |
| NOC / SOC | Tag SIEM correlation rules with `CIAD-2026-0020`. Watch the war-room dashboard. |
| IT / IAM | Re-verify MFA on every admin and jump-host account. Revoke dormant admin sessions. |
| Netops | Close non-essential internet-exposed ports. Audit firewall edge ACLs. |
| Vendor managers | No new vendor remote access until ZTNA broker is in line. |
| Field engineers | Do not run any AI tool against production configuration files or subscriber data. |

## What you must not do

- Do not paste production configurations, subscriber data, or call-detail records into public AI tools.
- Do not bypass MFA "for convenience" during this period.
- Do not approve emergency vendor access without recorded session.

## War-Room

A 30-minute daily standup runs at [time] on [bridge / channel] for the next 14 days. Attendees: CISO, NOC head, SOC head, IT head, vendor leads. Anyone on call may join.

## Reporting

Suspicious activity, regardless of confidence level, goes to: `soc@[operator].com` or extension [xxxx]. **Reporting late is worse than reporting wrong.**

---

[Signature]
**Chief Information Security Officer**
[Operator Name]
