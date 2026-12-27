# ADR4: Snowflake internal stage as the landing zone

Status: Decided (2026-12-27)

## Decision
Load files with PUT and COPY INTO from a named internal stage.

## Alternatives
Cloud storage bucket with a storage integration.

## Reason
Fewer parts and no cloud provider account. The project does not show cloud storage.
