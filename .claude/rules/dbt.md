---
paths:
  - "models/**/*.sql"
---

# dbt Conventions
- Use `ref()` for dependencies between dbt models.
- Exclude test accounts with `where is_test = false`.
- Materialize staging transformations in the existing dbt project structure.
