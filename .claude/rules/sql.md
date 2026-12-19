---
paths:
  - "**/*.sql"
---

# SQL Conventions
- Never query prod.* without a LIMIT; explore in sandbox.*.
- Join orders to customers on customer_id, never on email.
- Always alias aggregates explicitly: SUM(amount) AS revenue.
