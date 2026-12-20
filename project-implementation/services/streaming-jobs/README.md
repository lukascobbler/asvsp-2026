# Apache Spark Structure Streaming

## Usage

- There are two SSS parts, one that filters `NEW` and `DELETED` events, and one that does Stream processing based on these filtered events.
- These containers will only start the job and watch over them, all execution is done on the Spark cluster, through Spark Connect.
- The Spark Master container automatically manages resources, while Spark Connect knows about all running jobs so it can give information to Spark Master on what resources are needed.