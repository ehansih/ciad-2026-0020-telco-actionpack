# TelcoSyslog War-Room Dashboard — Spec

This dashboard is the visible heartbeat for the CIAD-2026-0020 response. It runs on the existing TelcoSyslog ingestion pipeline + the SIEM/IdP/PAM/Netflow data sources already in the CSP estate.

## Layout

| Row | Panels | Purpose |
|---|---|---|
| **Posture Strap** | 6 stat tiles | One glance: exposure, unpatched criticals, MFA gap, backups, active alerts, ZTNA coverage |
| **D-01..D-06** | 6 panels (timeseries + tables) | Live view of the six priority detections |
| **Domain Health Heatmap** | 1 heatmap | Alerts × domain × hour — spot lateralisation patterns |
| **Compliance Posture** | 3 bar gauges | Patch SLA, MFA coverage, SBOM ingestion progress |

Refresh: 30s. Default range: last 24h.

## Required data sources

| Source | Used by panels | Notes |
|---|---|---|
| Prometheus / VictoriaMetrics | Most stat + timeseries | Metric naming follows `telco_*`, `iam_*`, `egress_*` |
| ClickHouse / Postgres (Netflow) | D-03, D-04 | Netflow asset must carry `zone` label |
| SIEM (Splunk / Elastic / OpenSearch) | Heatmap | Tag: `CIAD-2026-0020` |
| IdP (Okta / Azure AD / Keycloak) | D-02 | Needs geo + MFA factor metadata |

## KPI thresholds (tune per operator)

| KPI | Green | Amber | Red |
|---|---|---|---|
| Exposed ports | ≤ 50 | 50–200 | > 200 |
| Critical CVEs > 24h unpatched | 0 | 1–2 | ≥ 3 |
| MFA gap (admin) | 0 | 1–5 | > 5 |
| Backups verified < 24h | ≥ 95% | 80–95% | < 80% |
| ZTNA coverage (vendor remote) | ≥ 90% | 60–90% | < 60% |
| Patch SLA adherence | ≥ 95% | 85–95% | < 85% |

## Detection-to-panel mapping

| Panel | Detection | STIX indicator |
|---|---|---|
| Panel 11 | D-01 GTP-C / Diameter CER burst | `indicator--d01-gtpc-burst` |
| Panel 12 | D-02 MFA bypass / impossible-travel | `indicator--d02-mfa-bypass` |
| Panel 13 | D-03 Novel OAM east-west flow | `indicator--d03-oam-east-west` |
| Panel 14 | D-04 Service-acct interactive login | `indicator--d04-svcacct-interactive` |
| Panel 15 | D-05 Outbound to AI endpoints | `indicator--d05-ai-egress` |
| Panel 16 | D-06 HSS / UDM enumeration | `indicator--d06-hss-enum` |

## Importing

```bash
# Grafana 10+
curl -X POST "$GRAFANA_URL/api/dashboards/db" \
  -H "Authorization: Bearer $GRAFANA_TOKEN" \
  -H "Content-Type: application/json" \
  -d @dashboard/telcosyslog_dashboard.json
```

## Annotations

Drop a `tabletop` or `drill` annotation when running an exercise — the dashboard renders a vertical band so the war-room can correlate detection movement against scripted scenarios.
