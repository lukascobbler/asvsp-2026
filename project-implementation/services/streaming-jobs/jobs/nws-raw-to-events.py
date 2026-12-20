import os

from common import read_kafka, spark_session, supervise, KAFKA_BOOTSTRAP_SERVERS, TRIGGER_INTERVAL, checkpoint_location, EVENTS_TOPIC, RAW_TOPIC

JOB = "nws_events"
QUERY = "detect_events"

# Starts a query that writes df to a Kafka topic with Spark's built-in Kafka sink.
# df needs a value column and may have a key column.
def write_kafka(df):
    return (
        df.writeStream.format("kafka")
        .queryName(f"{JOB}.{QUERY}")
        .option("kafka.bootstrap.servers", KAFKA_BOOTSTRAP_SERVERS)
        .option("kafka.acks", "all")
        .option("kafka.enable.idempotence", "true")
        .option("topic", EVENTS_TOPIC)
        .option("checkpointLocation", checkpoint_location(JOB, QUERY))
        .trigger(processingTime=TRIGGER_INTERVAL)
        .start()
    )

def detect_events(raw):
    # TODO event detection, polled_at is inside the value, value is a json, make a schema for that json
    raw.createOrReplaceTempView("nws_raw")
    return raw.sparkSession.sql("""
        SELECT
            nws_raw.key,
            nws_raw.value
        FROM nws_raw
    """)
    

if __name__ == "__main__":
    spark = spark_session()
    write_kafka(
        detect_events(
            read_kafka(spark, RAW_TOPIC)
        )
    )
    supervise(spark)