from settlement_workflow import reconcile

rules = {"carrier": {"v1": {"effective_event": "carrier_receipt", "timezone": "America/New_York", "cutoff": "18:00", "rate_bps": 230},
                     "v2": {"effective_event": "confirmed_handoff", "timezone": "UTC", "cutoff": "20:00", "rate_bps": 125}}}
order = dict(id="124", accepted_total_cents=21924, captured_total_cents=21924, captured_surcharge_cents=0)
invoice = dict(id="i124", final=True, order_id="124", shipment_id="s124", provider="carrier", rule_version="v1",
               assessable_cents=21924, surcharge_cents=504,
               events={"checkout_at": "2026-12-09T17:58:05-05:00", "carrier_receipt": "2026-12-09T18:02:00-05:00"})
rows = {}
run = lambda i, o=order: reconcile(o, i, rules, rows.__setitem__)
assert run(invoice) == "SETTLEMENT_REVIEW"
assert run(invoice) == "SETTLEMENT_REVIEW" and len(rows) == 1 and next(iter(rows.values()))["variance_cents"] == 504
assert run(dict(invoice, events={"carrier_receipt": "2026-12-09T22:59:59+00:00"}, surcharge_cents=0)) == "RECONCILED"
assert run(dict(invoice, events={"carrier_receipt": "2026-12-09T23:00:00+00:00"})) == "SETTLEMENT_REVIEW"
assert run(dict(invoice, final=False)) == "HUMAN_REVIEW"
assert run(dict(invoice, events={"carrier_receipt": "bad"})) == "HUMAN_REVIEW"
assert run(dict(invoice, surcharge_cents=500)) == "HUMAN_REVIEW"
assert run(dict(invoice, rule_version="v2", events={"confirmed_handoff": "2026-12-09T20:00:00+00:00"}, surcharge_cents=274)) == "SETTLEMENT_REVIEW"
assert run(dict(invoice, order_id="other")) == "HUMAN_REVIEW"
assert run(invoice, dict(order, captured_total_cents=21923)) == "PAYMENT_REVIEW"
assert order["captured_total_cents"] == 21924
print("Passed: cutoff, UTC conversion, retry, duplicate event, missing/malformed/conflicting evidence, alternate rule, mismatched order, untouched payment.")
