# Data engineering and infrastructure

[Career map](../README.md) · [12-week plan](../plan.md) · [Resources](../resources.md)

Data engineers move data. Analytics engineers turn it into consistent reporting tables. Database administrators keep databases healthy. Architects and platform engineers make design choices that affect many teams.

[Data Engineer](#data-engineer) · [Analytics Engineer](#analytics-engineer) · [Database Administrator](#database-administrator) · [Data Architect](#data-architect) · [Data Platform Engineer](#data-platform-engineer)

## Data Engineer

**Can we deliver fresh, reliable data every day?**

1. Learn Python file handling, SQL joins, schema design and the difference between event time and load time.
2. Load CSV and JSON into staging tables. Validate keys, data types and dates. Keep bad records with an error reason.
3. Add incremental loading, retries, logs, scheduling and backfills. Start locally with SQLite or PostgreSQL before scaling.

**Portfolio project**

Ingest daily shop files. Rebuild one missing day and handle a corrected sale without duplicating it.

**Check your work**

Run the same input twice. Row counts and revenue should stay fixed. Show how you recover from a partial load.

**Go further**

Learn distributed processing or streaming when the workload calls for it.

## Analytics Engineer

**Can every team calculate revenue consistently?**

1. Master SQL windows, grain, primary keys, joins and dimensional modeling.
2. Turn raw sources into staging, intermediate and reporting models. Define each metric once.
3. Add dbt tests for uniqueness, relationships and accepted values. Document source-to-report lineage.

**Portfolio project**

Build a sales mart with one row per store, product and day. Reconcile it with raw transactions.

**Check your work**

Introduce a duplicate product key and show which test catches it before totals inflate.

**Go further**

Learn semantic models, incremental builds and query tuning.

## Database Administrator

**Can we recover the database after a failure?**

1. Learn PostgreSQL tables, constraints, transactions and isolation.
2. Read query plans and compare index choices on realistic local data.
3. Practice backup, restore, monitoring and capacity planning on a disposable database.

**Portfolio project**

Create a small order database, restore a backup to a separate instance and time a frequent report.

**Check your work**

Check row counts, totals and constraints after restoration. Show a query plan before and after indexing.

**Go further**

Study replication, availability and recovery planning.

## Data Architect

**How should multiple systems share data?**

1. Start with experience designing tables and moving data between systems. Document users, ownership and freshness needs.
2. Model shared identities, schema changes and interfaces. Compare batch and streaming options.
3. Describe failure recovery, cost, retention and how existing consumers will migrate.

**Portfolio project**

Design a common product catalog for online and in-store sales. Include a diagram and an example data contract.

**Check your work**

Trace a renamed product from source to report. Explain how old reports keep working during migration.

**Go further**

Lead architecture reviews and assess decisions against observed workloads.

## Data Platform Engineer

**How can several teams run data jobs reliably?**

1. Practice Linux, scripting, version control and operating a working data pipeline.
2. Package a job with configuration, pinned dependencies and reproducible environments.
3. Add scheduling, logs, resource limits and a clear failure notification.

**Portfolio project**

Give two sample teams a reusable template for a daily data import. Include local setup and recovery instructions.

**Check your work**

Start from a clean directory, run both jobs and recover one failed job without interrupting the other.

**Go further**

Explore infrastructure as code, orchestration and cost management.

[Back to the career map](../README.md) · [Plan your project](../plan.md#portfolio-checklist)
