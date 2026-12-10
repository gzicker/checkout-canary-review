# PR for review: reconcile final provider charges after asynchronous delivery

**Scope.** Fix the settlement workflow that ended after verifying the customer capture. The capture can be correct while the merchant's final provider charge differs. This change does not claim to fix or prevent the upstream timeout.

**Precondition.** This candidate assumes that eligibility for the invoice charge line has already been verified. It does not classify dangerous goods or implement the upstream eligibility check.

**Change.** Require final provider evidence and matching order and shipment context. Resolve the provider's versioned settlement rule, use the rule's governing event time, and compare invoice surcharge with captured surcharge. Route missing or conflicting evidence to human review. Write a confirmed settlement variance once using a stable provider/invoice/shipment/order key. Never authorize or recapture customer funds.

- [Review the actual diff](settlement-workflow.patch)
- [Open the candidate](settlement_workflow.py) · [Local acceptance checks](check_patch.py)

**Verification.** Applied the patch to the demonstration baseline and ran the acceptance checks. At-cutoff and cross-cutoff cases route to settlement review, duplicate delivery uses the same key, an alternate rule works with no handler change, incomplete/conflicting evidence routes to human review, and the customer capture remains unchanged. The production storage adapter still must enforce uniqueness. Draft only; not opened or deployed.
