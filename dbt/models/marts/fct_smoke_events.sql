select
    event_id,
    event_date,
    category,
    amount
from {{ ref('stg_smoke__events') }}
