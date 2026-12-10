def reconcile(order, invoice, rules, upsert):
    if not invoice.get("final"):
        return "HUMAN_REVIEW"
    if order["captured_total_cents"] != order["accepted_total_cents"]:
        return "PAYMENT_REVIEW"
    return "RECONCILED"
