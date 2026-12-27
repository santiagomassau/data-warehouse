# Project instructions

## Purpose
A public portfolio project on Snowflake that shows Analytics Engineer skills: dbt models and tests, Airflow orchestration, a semantic layer, CI and docs. The data is public. The project is not production.

## Targets
- local: DuckDB. Default for development and pull requests.
- snowflake: weekly DAG and builds on merge to main.
- A change is done when it builds on local and parses for snowflake.

## Commands
- Install: `uv sync --locked`
- All checks: `uv run python scripts/verify.py`
- dbt commands run from the `dbt/` folder.

## How to work in this repo
- Ask before assuming. Confirm open decisions with the owner.
- Keep observations separate from inferences. Label anything unverified.
- Repo content is in English. Style: no em dashes, no italics for emphasis, short sentences.
- Every decision gets a short record in `docs/decisions/`.

## Conventions
- Model prefixes: stg_, int_, fct_, dim_, snap_.
- snake_case names, unquoted. One model per file. A YAML file next to each group of models.
- Every mart column has a description. Every key has a test. Every mart has a contract.
- No SELECT * in marts.
- Warehouse-specific SQL lives in macros, with one version per target.
- Do not use the insert_overwrite strategy. On Snowflake it replaces the whole table.

## Cost guardrails
- One X-Small warehouse, 60-second auto-suspend. Do not create another.
- Never raise or remove the resource monitor quota without asking.
- No serverless or AI features in Snowflake.
- One full build per week for the scheduled DAG.
- Develop on local first.

## Run rules for steps that change Snowflake
- Show each script before it runs. Run it only after the owner approves it.
- The owner runs anything that needs ACCOUNTADMIN.

## Verification
- Run `dbt build` and record the model and test counts.
- Compare every semantic layer metric with a hand-written SQL result. Match exactly.
- Never mark a check as passed without running it. Report the exact delta on a failure.

## Never commit
- Private keys, tokens, profiles with secrets, Snowflake account identifiers.
- Data files, unless the terms allow it and the owner decided so.
- Any code, schemas, data, skills or conventions from an employer.
