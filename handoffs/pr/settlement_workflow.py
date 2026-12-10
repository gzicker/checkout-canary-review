from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def reconcile(order, invoice, rules, upsert):
    if order["captured_total_cents"] != order["accepted_total_cents"]:
        return "PAYMENT_REVIEW"
    if (not invoice.get("final") or invoice.get("order_id") != order["id"]
            or not invoice.get("id") or not invoice.get("shipment_id")):
        return "HUMAN_REVIEW"

    try:
        rule = rules[invoice["provider"]][invoice["rule_version"]]
        ts = datetime.fromisoformat(invoice["events"][rule["effective_event"]])
        if ts.tzinfo is None:
            return "HUMAN_REVIEW"
        local = ts.astimezone(ZoneInfo(rule["timezone"])).time()
        cutoff = datetime.strptime(rule["cutoff"], "%H:%M").time()
        basis = invoice["assessable_cents"]
        rate = rule["rate_bps"]
        if type(basis) is not int or type(rate) is not int or min(basis, rate) < 0:
            return "HUMAN_REVIEW"
        expected = (basis * rate + 5000) // 10000 if local >= cutoff else 0
        billed = invoice["surcharge_cents"]
        captured = order["captured_surcharge_cents"]
        if type(billed) is not int or type(captured) is not int or captured < 0 or billed != expected:
            return "HUMAN_REVIEW"
    except (KeyError, ValueError, TypeError, ZoneInfoNotFoundError):
        return "HUMAN_REVIEW"

    variance = billed - captured
    if variance == 0:
        return "RECONCILED"

    # The adapter must enforce uniqueness for this key on write.
    key = (invoice["provider"], invoice["id"], invoice["shipment_id"], order["id"])
    upsert(key, {"variance_cents": variance, "rule_version": invoice["rule_version"]})
    return "SETTLEMENT_REVIEW"
