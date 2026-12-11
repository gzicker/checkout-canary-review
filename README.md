# Checkout canary release review

An e-bike retailer has deployed a new checkout to 10% of traffic. This Codex workflow reviews order callbacks and merchant settlement evidence, then recommends whether to keep the current exposure, hold the rollout, or roll back. The release owner makes the decision.

## Run it in Codex

1. Clone the repository and open the folder as a Codex workspace:

   ```sh
   git clone https://github.com/gzicker/checkout-canary-review.git
   cd checkout-canary-review
   ```

2. Start a fresh chat for each case. Paste the **full prompt** from the table below as the first message, so the workflow is visible in chat. Use the repository root as the working directory.
3. Compare the recommendation and evidence with the expected result. The [reference reports](captures/updated-review/) show the expected findings; the wording and presentation of a fresh run may vary.

| Case | Prompt | Batch | Expected result |
|---|---|---|---|
| A1 | [A1 prompt](inputs/A1-run.md) | Baseline | **KEEP at 10%.** All six orders reconcile. |
| B1 | [B1 prompt](inputs/B1-run.md) | Review | **ROLLBACK recommended** by the initial gate. Four canary orders have merchant settlement shortfalls; both stable controls reconcile. |
| B2 | [B2 prompt](inputs/B2-triage.md) | Same review batch | **HOLD at 10%.** The observed variances remain visible. The governing provider rule and trace explain the merchant-side differences; customer captures match accepted prices. Wider scope and containment are not yet verified. |

A1 and B1 have identical workflow instructions and differ only in the batch line. B2 keeps the B1 input fixed and adds an evidence-driven exception branch. The prompts contain the workflows. Files supply records, rules, and implementation evidence.

## Run a repeat review with the project skill

For independent use after the walkthrough, open a new Codex chat in the repository and enter:

```text
$checkout-release-review Run the review batch.
```

The [project skill](.agents/skills/checkout-release-review/SKILL.md) contains the full exception-triage workflow and reads the repository evidence directly. It does not load a separate prompt file. It does not replace the visible prompts in the walkthrough. No connector, API key, or live provider is needed. If your client does not surface the skill, use the full B2 prompt above.

## Inspect the evidence

- [Raw order callbacks](inputs/checkout-orders.json): cohort, four downstream callbacks, customer total and capture, and merchant settlement reference.
- [Carrier settlement protocol](provider-docs/carrier-settlement.md): versioned provider rules and their governing events.
- [Integration trace](integration-trace.json): checkout and downstream events by order ID.
- [Evidence index](EVIDENCE.md): all input sources and their roles.

## Inspect the engineering handoff

The [investigation draft](handoffs/Jira-timeout-investigation.md) addresses the unresolved timeout cause and scope. The [reconciliation patch](handoffs/pr/PR.md) is a separate reference implementation. It does not fix the upstream timeout or implement a complete asynchronous checkout. The B2 prompt asks for a preventive change only when the evidence supports one and distinguishes a proposed design from a verified patch.

To run the included patch checks locally with Python 3:

```sh
python3 handoffs/pr/check_patch.py
```

No credentials or live integrations are required for the evidence or patch checks. The records, carrier protocol, and checkout scenario are synthetic. Do not use them as real carrier guidance. No live rollout, payments, Jira, or pull requests are changed by these workflows.

The reference reports were computed from the same local evidence. They are not live Codex executions of the current prompts.
