# Carrier integration protocol: asynchronous shipment submission

**Document ID:** CIP-201 · **Revision:** 1.0 · **Owner:** Carrier Integrations

> Provider integration reference for this checkout scenario. This section defines message handling; it does not supersede the charge schedule or change eligibility.

| Step | Integration contract |
|---|---|
| Accept the order | Preserve the accepted customer total and checkout acceptance time. A carrier acknowledgment is not acceptance of the shopper’s order. |
| Submit the shipment | Record the outbound request durably before dispatch so it can be processed independently of the shopper’s checkout. Carry the same merchant order reference, shipment reference, and idempotency key on each retry for the same submission. |
| Handle uncertainty | A timeout or missing acknowledgment is not proof that the carrier rejected the submission. Keep the handoff pending, check its status where available, then retry with the same key. Escalate unresolved or conflicting records to the owning team. |
| Confirm receipt | Correlate the carrier’s verified receipt event with the shipment. Preserve the carrier-confirmed event time separately from checkout acceptance, retry time, and callback delivery time. A duplicate event must not create a duplicate shipment or settlement entry. |
| Reconcile | Match the verified shipment and final invoice line. Apply the effective charge rule using its governing event. Record provider-side differences for merchant settlement review without reopening the shopper’s payment. |

An order accepted before a cutoff and received after it can still qualify for a late receipt charge. An asynchronous handoff makes that difference recoverable and visible; it does not retroactively change the carrier’s receipt time or waive a valid invoice charge.
