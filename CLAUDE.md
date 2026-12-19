<!-- Maintainer note: review this memory system monthly; prune stale rules. -->
# Sales Analytics Project

This project analyzes company sales data with Python, SQL, dbt/DuckDB, and Jupyter notebooks.

## Folder Map
- `pipelines/` - data loading and pipeline code
- `models/` - dbt source-facing and staging models
- `notebooks/` - exploratory analysis
- `docs/` - semantic definitions and project documentation

## Run and Test
- Install dependencies: `pip install -r requirements.txt`
- Build models: `dbt run`
- Test models: `dbt test`
- Start notebooks: `jupyter notebook`

## Always-True Rules
- Exclude test accounts (`is_test = true`) from every metric.
- Net revenue is `price * quantity`, minus refunds.
- A customer is active if they ordered in the last 90 days.
- A customer is churned if they have no order in the last 90 days.

@docs/semantic-layer.md
