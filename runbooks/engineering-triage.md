# Engineering triage and disposition

Use this playbook only for a verified release-check exception. When a signal is missing, identify the missing evidence and route for human review rather than inferring a failure or a resolution.

Choose the smallest useful handoff for each finding:

| What the evidence supports | Disposition |
| --- | --- |
| A dependency failure is observed, but its cause or blast radius is unknown | Prepare an investigation for the owning team. Use the team's issue tracker only when an approved route is configured; otherwise return a ready-to-file brief. |
| A local workflow defect is reproducible, and a scoped change with a regression check addresses it | Hand off the candidate diff for developer review. Link an applicable validated change in the engineering inventory, if one exists. Keep review and deployment separate. |
| A provider charge or customer-facing amount needs a business decision | Route the discrepancy to Payments Review; no automatic customer charge. |
| None of the above, or evidence is insufficient to propose a change | Say what needs to be verified. Do not create work simply to complete a report. |

Multiple handoffs are appropriate only if the evidence establishes different jobs to do. For example, an upstream failure may still need diagnosis while a separately verified local defect already has a reviewable correction. A patch for the local defect is not proof that the upstream failure has been resolved.

[Engineering inventory](engineering-inventory.md)
