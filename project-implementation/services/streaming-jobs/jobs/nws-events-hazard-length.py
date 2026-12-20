import os
from common import read_kafka, spark_session, supervise, write_batches, GoldCache, EVENTS_TOPIC

JOB = "nws_analytics"
QUERY = "hazard_length"
GOLD = GoldCache(("lakehouse.gold.agg_state_severe_duration",))


def process_batch(batch, batch_id):
    # gold = GOLD.get(batch.sparkSession)  TODO: uncomment this when tables are defined
    # todo processing
    batch.createOrReplaceTempView("nws_events_batch")
    events = batch.sparkSession.sql("""
        SELECT
            key,
            CAST(value AS STRING),
            timestamp
        FROM nws_events_batch
    """)
    events.show(truncate=False)
    return events
    

if __name__ == "__main__":
    spark = spark_session()
    write_batches(
        read_kafka(spark, EVENTS_TOPIC), 
        process_batch, 
        JOB, 
        QUERY
    )
    supervise(spark)