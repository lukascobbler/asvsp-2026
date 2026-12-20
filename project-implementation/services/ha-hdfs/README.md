# High Availability HDFS

## Usage in clients

- To connect to the HA HDFS cluster, always use `hdfs://eventify`.
- Every client that uses the HDFS should internally have access to `config/core-site.xml` and `config/hdfs-site.xml` files.

## Configuration

- The cluster is set up so that the replication factor is 3.
- The cluster uses ZooKeeper for namenode leader election.
- Automatic failover is performed.
- INFO level warnings are turned down.
