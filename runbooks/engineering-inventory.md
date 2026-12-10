# Engineering inventory

- **Checkout Integrations investigation brief:** [Adapter timeout and incident scope](../handoffs/Jira-timeout-investigation.md). Relevant if trace confirms a retry after a timeout but does not establish the dependency failure or wider scope.
- **Settlement workflow correction:** [Developer review packet](../handoffs/pr/PR.md) and [applied-and-checked diff](../handoffs/pr/settlement-workflow.patch). Relevant if the workflow validates payment capture but omits the provider-side final settlement check.
