select
    cast(date_trunc('month', event_date) as date) as metric_time__month,
    sum(amount) as smoke_total_amount
from marts.fct_smoke_events
group by all
order by 1
