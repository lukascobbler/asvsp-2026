import logging
import os
import time
import signal
import sys
from datetime import datetime, timedelta, timezone

from pyspark import cloudpickle
from pyspark.sql import SparkSession

KAFKA_BOOTSTRAP_SERVERS = os.environ["KAFKA_BOOTSTRAP_SERVERS"]
STARTUP_DELAY_SECONDS = int(os.environ["STARTUP_DELAY_SECONDS"])
CHECKPOINT_ROOT = os.environ["CHECKPOINT_ROOT"]
EVENTS_TOPIC = os.environ["EVENTS_TOPIC"]
RAW_TOPIC = os.environ["RAW_TOPIC"]
TRIGGER_INTERVAL = "60 seconds"
PROGRESS_INTERVAL_SECONDS = 60
SHUFFLE_PARTITIONS = "6"

logging.basicConfig(
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
log = logging.getLogger("stream")

cloudpickle.register_pickle_by_value(sys.modules[__name__])


def checkpoint_location(job, query):
    return f"{CHECKPOINT_ROOT}/{job}/{query}"


def spark_session():
    time.sleep(STARTUP_DELAY_SECONDS)
    spark = SparkSession.builder.getOrCreate()
    spark.conf.set("spark.sql.shuffle.partitions", SHUFFLE_PARTITIONS)
    return spark


def read_kafka(spark, topic):
    return (
        spark.readStream.format("kafka")
        .option("kafka.bootstrap.servers", KAFKA_BOOTSTRAP_SERVERS)
        .option("subscribe", topic)
        .option("startingOffsets", "earliest")
        .load()
    )

# Starts a query that calls process_batch(batch, batch_id) for every micro-batch,
# with batch as an ordinary DataFrame. Use it when the output isn't Kafka, or when
# each batch needs extra work such as joining gold tables.
# todo: research output_mode="update"
def write_batches(df, process_batch, job, query, output_mode="update"):
    return (
        df.writeStream
        .queryName(f"{job}.{query}")
        .outputMode(output_mode)
        .foreachBatch(process_batch)
        .option("checkpointLocation", checkpoint_location(job, query))
        .trigger(processingTime=TRIGGER_INTERVAL)
        .start()
    )


class GoldCache:
    def __init__(self, tables):
        self.tables = tables
        self.reload_hour = int(os.environ["GOLD_RELOAD_HOUR_UTC"])
        self.frames = {}
        self.loaded_at = None
        # todo when registering gold tables, make sure they are cached

    def last_reload_time(self, now):
        reload_at = now.replace(hour=self.reload_hour, minute=0, second=0, microsecond=0)
        return reload_at if now >= reload_at else reload_at - timedelta(days=1)

    def get(self, spark):
        now = datetime.now(timezone.utc)
        if self.loaded_at is None or self.loaded_at < self.last_reload_time(now):
            for frame in self.frames.values():
                frame.unpersist()
            self.frames = {name: spark.table(name).cache() for name in self.tables}
            for frame in self.frames.values():
                frame.count()
            self.loaded_at = now
        return self.frames


# Keeps the container alive while its query runs. Logs progress every minute, stops
# the query on docker stop, and exits with an error code if the query stops or fails,
# so Docker restarts the container and the query resumes from its checkpoint.
def supervise(spark):
    def stop(*_):
        log.warning("Stopping all queries")
        for query in spark.streams.active:
            query.stop()
        sys.exit(0)

    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)

    try:
        while not spark.streams.awaitAnyTermination(PROGRESS_INTERVAL_SECONDS):
            for query in spark.streams.active:
                progress = query.lastProgress
                if progress:
                    log.info("%s batch %s: %s rows", query.name, progress["batchId"], progress["numInputRows"])
        log.error("A query stopped unexpectedly")
    except Exception:
        log.exception("A query failed")

    for query in spark.streams.active:
        query.stop()
    sys.exit(1)