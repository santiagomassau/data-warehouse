# data-warehouse

An analytics engineering portfolio project on Snowflake, built with dbt Core. It is a personal project, not a production system.

[![CI](https://github.com/santiagomassau/data-warehouse/actions/workflows/ci.yml/badge.svg)](https://github.com/santiagomassau/data-warehouse/actions/workflows/ci.yml)

## Status
Foundation only. The dataset is not chosen. Nothing runs on Snowflake yet. The only data is a five-row synthetic seed that proves the pipeline works.

## Architecture (planned)

```mermaid
flowchart LR
    source[Public source] -->|Airflow extract| stage[Snowflake internal stage]
    stage -->|COPY INTO| raw[(RAW)]
    raw --> stg[Staging] --> int[Intermediate] --> marts[Marts: star schema]
    marts --> metrics[MetricFlow metrics]
    sample[Sample files] -.->|same dbt project| duck[(DuckDB: development and CI)]
```

## Run it locally
You need [uv](https://docs.astral.sh/uv/). No Snowflake account is needed.

```
git clone https://github.com/santiagomassau/data-warehouse.git
cd data-warehouse
uv sync --locked
uv run python scripts/verify.py
```

The script runs four checks:
1. `dbt parse` for the Snowflake target.
2. `dbt build` on DuckDB.
3. `sqlfluff lint`.
4. A comparison of the semantic layer metric with hand-written SQL.

## Decisions
See [docs/decisions](docs/decisions).

## License
MIT. See [LICENSE](LICENSE).
