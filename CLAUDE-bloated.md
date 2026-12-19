# Sales Analytics Project

This project analyzes our company's sales data. It is a data project. We use Python and SQL. The code is organized into folders.

## Conventions
- Use 4-space indentation in Python.
- Always put a space after commas.
- Use single quotes for strings.
- Line length should be under 100 characters.
- Write clean, readable, well-organized code.
- Be careful when writing queries.

## Domain
- Revenue = price * quantity, net of refunds.
- Active customer = ordered in the last 90 days.
- Join orders to customers on customer_id, never on email.
- Never query prod.* without a LIMIT; explore in sandbox.*.
- Exclude test accounts (is_test = true) from every metric.

## Folders
- pipelines/ has pipeline code.
- notebooks/ has notebooks.
- models/ has dbt models.
