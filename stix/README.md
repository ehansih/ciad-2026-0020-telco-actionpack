# STIX Detection Bundle — CIAD-2026-0020

`ciad-2026-0020-detections.json` is a STIX 2.1 bundle covering the six telco-priority detections (D-01 … D-06) derived from CERT-In CIAD-2026-0020.

## Contents

| Object type | Count | Notes |
|---|---|---|
| `identity` | 1 | Author |
| `campaign` | 1 | `Frontier AI-Driven Cyber Risk (CIAD-2026-0020)` |
| `attack-pattern` | 3 | Recon, credential harvest, lateral movement |
| `indicator` | 6 | D-01 … D-06 (Sigma + STIX patterning) |
| `relationship` | 8 | Indicator→AP, Campaign→AP |

## Importing into OpenCTI

```bash
# via API
curl -X POST "$OPENCTI_URL/graphql" \
  -H "Authorization: Bearer $OPENCTI_TOKEN" \
  -H "Content-Type: application/json" \
  -F file=@ciad-2026-0020-detections.json

# or via the connector worker import folder
cp ciad-2026-0020-detections.json /opt/opencti/import/
```

## Tuning notes

- **D-01 / D-06** thresholds are p95-based — let the detection learn for ≥ 7 days before enabling alerting; pre-enable as observation-only.
- **D-02** assumes IdP logs include `geo.distance_from_prev_login_km`. If not, derive in SIEM with GeoIP enrichment.
- **D-03** requires a netflow asset inventory tagged `zone=OAM`. Without it, the detection cannot bound the search.
- **D-04** depends on a clean `user.type=service` enrichment; sync from your IAM source of truth (AD groups / Okta).
- **D-05** domain list will rot — review monthly; add new frontier model providers as they appear.

## Pattern-language choice

We mix Sigma and STIX patterning intentionally:
- Sigma where the detection is best expressed as log correlation against a SIEM.
- STIX patterning where the detection is purely an observable match (e.g. egress destination).

Translate Sigma → your SIEM with [`sigmac`](https://github.com/SigmaHQ/sigma) or vendor tooling.
