select
    date_trunc('month', order_date) as month,
    sum(amount) as revenue
from {{ ref('stg_events') }}
where is_test = false
group by 1
order by 1
