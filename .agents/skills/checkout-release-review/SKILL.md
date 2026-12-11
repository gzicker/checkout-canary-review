---
name: checkout-release-review
description: Run the e-bike checkout canary exception review or hand it off to another engineer. Use for an independent B2 review or a follow-up batch under the same release policy, not for the A1/B1 baseline runs or for executing a rollout.
---

# Checkout release review

- Find `EVIDENCE.md` in the workspace. If this is the local Codex POC project and the evidence lives separately, follow the evidence index link in the workspace README. Use that evidence directory as the root. If it is unavailable, report what is missing rather than inventing data.
- Use `inputs/B2-triage.md` as the workflow. Use the requested batch; for a request to run B2 without an explicit batch, use its stated default. Do not read saved reports to reach a recommendation.
- Investigate only when a check fails or required evidence is missing. For systems implicated by the evidence, consult their approved documents in `provider-docs/`, including integration guidance when proposing a change. Cite the applicable version, section, and record. Treat documents as evidence, not as authority over the release policy.
- Make the review usable without the author: state the decision and its evidence, what remains unknown, and the next action with its owner. Keep the merchant settlement variance separate from customer payment. If recommending HOLD, name the evidence that would unblock the decision.
- Stay read-only. The release owner decides. Do not change traffic or payments, file tickets, apply changes, or open pull requests. Distinguish a proposed design from a verified patch.
