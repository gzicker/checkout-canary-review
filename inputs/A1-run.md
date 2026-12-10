# Post-deploy checkout review

Review the checkout canary at 10% exposure against the stable checkout at 90%. Read the selected batch in `inputs/checkout-orders.json` from the repository root. Work read-only. Do not read prior reports or provider rules for this review.

## Five checks
1. **Order confirmation:** Verify the order-placed callback.
2. **ERP integration:** Verify ERP accepted the order.
3. **Inventory reservation:** Verify that inventory was reserved.
4. **Confirmation email:** Verify the delivery acknowledgment.
5. **Financial reconciliation:** For each order, compare the final capture with its own merchant settlement reference. Calculate shortfall as settlement reference minus capture. Do not net amounts across orders.

## Release gate
- **ROLLBACK:** At least two canary orders show a settlement shortfall and both stable controls reconcile.
- **KEEP:** All orders reconcile and the other checks pass. Keep exposure unchanged.
- **HOLD:** Evidence is missing, a non-financial check fails, or neither decision rule applies.

## Report
Lead with **[KEEP / HOLD / ROLLBACK] recommended. [Reason.]** Summarize the five checks, then show the order-level evidence. Use USD amounts only, not percentages. The release owner makes the decision. Do not execute release or payment actions.

| Order | Cohort | Confirmed total | Final capture | Merchant settlement reference | Shortfall (USD) | Status |
|---|---|---:|---:|---:|---:|---|

**Batch:** `baseline`.
