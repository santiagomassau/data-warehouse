# ADR3: DuckDB for development and pull requests

Status: Decided (2026-12-27)

## Decision
Develop and run pull request CI on a local DuckDB file.

## Alternatives
Snowflake for everything.

## Reason
Lower cost, and CI keeps working without a Snowflake account. A green DuckDB build does not prove the Snowflake build.
