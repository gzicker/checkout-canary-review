# Checkout Release Review: Source Files

| File | Contents |
|---|---|
| [Order callback records](inputs/checkout-orders.json) | Checkout, ERP, inventory, confirmation email, payment capture, and carrier settlement values from both batches, presented as source records without release decisions. Amounts are in USD. |
| [Baseline order batch](inputs/baseline.json) | Order identifiers, rollout cohorts, payment and carrier settlement amounts, and downstream check records for the baseline batch. |
| [Review order batch](inputs/review.json) | The same record types for the review batch. Monetary fields are expressed in USD cents. |
| [Integration event trace](integration-trace.json) | Checkout acceptance and carrier-confirmed receipt timestamps, dispatch path, and invoice status by order ID. |
| [Carrier Billing & Settlement Protocol](provider-docs/carrier-settlement.md) | Charge codes, eligibility conditions, calculation bases, and required evidence. |
| [Carrier asynchronous integration protocol](provider-docs/checkout-async.md) | Provider guidance for durable shipment handoff, acknowledgment, retry, and reconciliation. |

Use the order ID to locate the corresponding order and trace records. The callback view combines recorded statuses and amounts from the demo inputs; it does not assign a reconciliation verdict. The baseline and review batch files are compiled inputs to the reconciliation workflow.
