# Carrier Billing & Settlement Protocol

**Document ID:** CBR-104 · **Revision:** 1.4 · **Owner:** Carrier Billing Operations  
**Effective:** December 1, 2026 · **Scope:** US domestic shipments settled in USD

> Synthetic carrier documentation for the checkout review scenario. Not a real carrier integration specification.

## Shipment profile

The merchant sells e-bikes online. Verify two separate shipment attributes: the carrier’s dangerous-goods classification for batteries, and the shipment’s packed dimensions for handling. Neither attribute establishes the other.

## 1. Records and authority

| Record | Authoritative for | Not authoritative for |
|---|---|---|
| Carrier service agreement and effective rate schedule | Eligibility, charge code, calculation basis, and exclusions | Proof that a charge was invoiced |
| Carrier operational event feed | Confirmed receipt, measured dimensions, and completed service events | Final amount due |
| Final carrier invoice and posted adjustments | Carrier charges actually billed | Customer authorization or captured amount |
| Checkout and payment records | Accepted customer total and resulting payment capture | Carrier receipt or invoice status |

Join on carrier account and shipment ID, and map the shipment back to the order. Store the invoice ID and line ID with each decision. If an order has multiple shipments, reconcile by shipment before totaling the order. A quote or preliminary invoice is not final settlement evidence.

## 2. Charge schedule

Assess each invoiced charge line against the applicable rule. Do not infer a charge from a similar dollar amount. Where a rule depends on a service schedule, use the version effective for the shipment and the applicable service and route.

**Schedule reference:** The amounts below illustrate the listed service or tier. For settlement, use only the applicable effective schedule and eligible final invoice lines. Do not add a charge simply because it appears in this table.

| Code | Charge | Eligibility and basis | Required evidence | Reference rate (USD) |
|---|---|---|---|---|
| BASE | Base transportation | Apply the contracted lane and service rate for the billable weight. Use the greater of actual or dimensional weight when the service schedule requires it. | Booked service, origin and destination zone, verified weights, effective rate card | $18.40 per shipment (Zone 2, Ground, 6–10 lb) |
| FUEL | Fuel adjustment | Apply the effective fuel index to eligible base transportation charges only. Exclude taxes, credits, and other surcharges unless the agreement explicitly includes them. | Applicable fuel bulletin and base freight line | 8.75% of eligible base freight |
| RES | Residential delivery | Applies when the carrier classifies the delivery destination as residential and the booked service does not already include the charge. | Destination classification and booked service | $5.35 per shipment |
| WKND | Weekend service | Applies when booked weekend service is performed on a Saturday or Sunday at the destination. A Friday booking by itself does not qualify. | Service code, completion event, destination timezone | $16.50 per completed service |
| OVS | Oversize handling | Applies when verified dimensions exceed the limit for the booked service. Use the contracted handling tier. For shipments containing more than two e-bikes, check the carrier’s packed measurements; the unit count is a review trigger, not proof that a fee applies. | Carrier measurement and service schedule | $24.00 per package (Tier 1) |
| LHR | Late-hours receipt surcharge | Applies only to shipments the carrier classifies as dangerous goods (hazmat). Eligible e-bikes with installed lithium-ion batteries qualify when classified as dangerous goods in the carrier record. If confirmed receipt occurs at or after **18:00 America/New_York**, charge **2.3% of the provider’s assessable amount before this surcharge**. Round once to USD cents, half up. | Carrier dangerous-goods classification, carrier-confirmed receipt timestamp, assessable amount, and final invoice line | 2.3% of the assessable amount |
| RDEL | Redelivery | Applies to a documented additional delivery attempt outside the number included in the service agreement. Duplicate event deliveries do not count as additional attempts. | Distinct carrier attempt IDs and outcomes | $12.75 per billable attempt |
| ADJ | Credit or correction | Apply a signed adjustment to the original invoice line. A credit does not reopen or change the customer capture. | Posted adjustment ID, original invoice and line IDs, reason code | −$12.75 for a reversed redelivery charge |

LHR requires both a positive carrier dangerous-goods classification and confirmed receipt at or after the cutoff. A non-hazmat shipment does not qualify just because it arrives late. A lithium-ion battery or product name alone does not establish eligibility; use the carrier’s classification record. If that record is missing or conflicts with the invoice, refer the line to Billing Operations. For timing, use the carrier's confirmed receipt. Checkout acceptance, dispatch, retry, and ingestion timestamps can explain a delay but cannot substitute for that event. Where the rate card bundles a service into BASE, do not count the corresponding charge a second time.

## 3. Review and disposition

1. Confirm the invoice is final and resolve the governing schedule. Break the invoice into charge lines and link each relevant line to its eligibility evidence.
2. Recompute the applicable charge and compare it with the final invoiced line. If the invoice disagrees with the governing rule, or required records are missing or conflicting, route to human review rather than guessing.
3. Reconcile the supported carrier surcharge against the corresponding surcharge in the customer capture. In this reconciliation view, the merchant settlement target is the captured order total less the captured delivery surcharge plus the final carrier surcharge. The accepted customer total remains binding.
4. Route an unexplained or confirmed settlement variance to Payments Review, with the evidence and rule used. Do not automatically authorize, capture, refund, or reprice a customer order. Use invoice and line identities to avoid counting a retransmission twice.

For submission, retry, and acknowledgment behavior, see the [asynchronous shipment integration protocol](checkout-async.md). This billing protocol remains authoritative for charge eligibility.
