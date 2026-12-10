# Post-deploy checkout review and exception triage

## Scope and inputs
- Review the new checkout at 10% canary exposure against the stable checkout at 90%. Use the same `review` batch in `inputs/checkout-orders.json` as the initial review. Do not read prior reports.
- Return one report. The release owner makes the rollout decision. Work read-only: do not change traffic, orders, payments, or code, or publish tickets or PRs.

## 1. Run the five checks

| Check | Evidence required |
|---|---|
| Order confirmation | Order-placed callback |
| ERP integration | ERP acceptance record |
| Inventory reservation | Reservation confirmation |
| Confirmation email | Delivery acknowledgment |
| Financial reconciliation | Customer-confirmed total, final payment capture, and authoritative merchant settlement records |

Evaluate each order against its own records. Compare customer-confirmed total with final capture for customer payment integrity. Separately, compare recorded capture against the merchant settlement reference for the merchant-side variance. Name the two records and show each difference in USD; do not net across orders. Mark **PASS**, **FAIL**, or **PENDING**: missing or provisional evidence is not a failure. If all checks pass, recommend KEEP at current exposure and stop. Otherwise investigate only the exceptions.

## 2. Investigate the exception
1. **Locate the break.** Link records by order and event ID. Use `EVIDENCE.md` to find the batch records and trace. Identify where state, value, or timing diverged. Compare affected and unaffected records across both cohorts. Separate facts, hypotheses, and unknown scope.
2. **Find the governing rule.** Consult the known-error playbook, then the approved documentation for implicated systems in `provider-docs/`. Cite the applicable rule, effective version, governing field or event, all eligibility conditions, and any applicable threshold or rate. Verify each condition against the source records; cite the exact fields or events that show why it applies. Do not infer a rule from the delta or hard-code provider behavior.
3. **Explain without erasing.** Distinguish valid provider behavior from an integration defect. Keep the observed discrepancies visible. For missing or contradictory evidence, name what is needed and route it to the appropriate reviewer.
4. **Recommend a release action.** KEEP at current exposure when no release blocker remains. HOLD at 10%, without expansion, if evidence, scope, or containment is unresolved. Recommend ROLLBACK when the release policy calls for it and evidence indicates reversion would contain the issue. State what would change your recommendation.

## 3. Prepare the engineering handoff
- If cause or scope is unresolved, draft a short Jira investigation with observed symptoms, affected IDs or interval, evidence, and a question the owner can answer. Use `runbooks/engineering-triage.md` to route follow-ups.
- If evidence supports a code change, identify the failure boundary and propose a preventive change that handles the next occurrence, not just this batch. When dependencies complete asynchronously, preserve the original transaction, represent incomplete work explicitly, resume on verified evidence without duplicate side effects, and escalate when the workflow cannot complete safely. Do not rewrite timestamps or change customer charges to make records match.
- Inspect the code or candidate diff in `handoffs/pr/`. Under **Review proposed PR**, show the file, function, short before/after diff, and a regression check plus an unaffected control. Distinguish a verified reconciliation patch from any additional design proposal. If implementation is unavailable, label the snippet **proposed design**. State only which checks actually ran.

## Output
1. **Release decision:** one line, including exposure.
2. **What happened:** failure, location, and impact, including whether customer payments were affected.
3. **Governing rule:** the exact rule, why it applies to these records, and linked evidence for each condition, or what is missing.
4. **Check results:** five-check summary and the order table.
5. **Engineering actions:** only justified follow-ups; distinguish investigation from preventive code changes.

| Order | Cohort | Confirmed total | Final capture | Merchant settlement reference | Delta (USD) | Status |
|---|---|---:|---:|---:|---:|---|

If proposing an integration change, consult the applicable approved provider integration guidance and cite the section that supports it.
