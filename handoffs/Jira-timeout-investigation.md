# Jira draft: investigate checkout-to-carrier adapter timeout

**Owner:** Checkout Integrations  
**Observed:** Four orders accepted before the cutoff reached the carrier after retry; settlement variance was USD 19.66. Neither the cause of the timeout nor the wider incident scope is verified.

**Investigate:** Join attempts, timeout and retry traces to downstream acknowledgments, compare both checkout cohorts, and confirm whether the retry path can be isolated. Attach the [integration trace](../integration-trace.json) and affected [order records](../inputs/review.json).

**Exit criteria:** Identify the failing dependency or timeout condition; establish affected scope and an isolation/mitigation plan. The separate settlement PR is not a timeout fix.
