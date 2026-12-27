select
    event_id,
    event_date,
    category,
    amount
from {{ ref('synthetic_smoke_events') }}
