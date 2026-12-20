# Apache Spark cluster

## Usage in clients

- Each client submits its Spark jobs to the `spark:15002` container, which is a Spark Connect container. Must be within the `eventify-network`.
- Spark Connect abstracts away the Spark internal cluster.
- Internal cluster apstraction is okay for this one machine project, but in real systems, the architecture doesn't quite look like the one here.
  - Spark Connect is still used for batch queries, but behind it is not Spark Master, but some Kubernetes resource scheduler.
  - Stream queires run directly with `spark-submit` and reserve a fixed number of resources. The Spark Master is used directly.
  - Stream and batch queries are completely isolated.

## Apache Iceberg

- Apache Iceberg configuration files can be found in `config/spark-defaults.conf`.
- Apache Iceberg JAR file is downloaded into `/opt/spark/jars` (in the Dockerfile) as a Spark extension, so Spark knows its intrinsics.
- Main interaction with Iceberg specific files is done through Spark, and Spark modifies the metadata state.

## Eventify lakehouse

- Batch data's namespace is called `eventify`.
- It contains four layers: `landing`, `bronze`, `silver`, `gold`.