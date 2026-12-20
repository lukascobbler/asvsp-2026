# Apache Airflow cluster

## Usage

- Define DAGs and jobs in the `dags/` and `jobs/` directories.
- DAGs are run automatically when the Airflow cluster starts up.

## Database

- Apache Airflow uses PostgreSQL for its state store. That PostgreSQL instance is shared between multiple different services that need a relational database for metadata storing.
