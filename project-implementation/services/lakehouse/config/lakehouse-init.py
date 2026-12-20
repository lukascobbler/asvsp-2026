from hdfs_native import Client
from pyspark.sql import SparkSession

ROOT = "hdfs://eventify/eventify"
NAMESPACES = ("bronze", "silver", "gold")

def init_landing():
    Client("hdfs://eventify").mkdirs("/eventify/landing", create_parent=True)


def init_namespaces(spark):
    for name in NAMESPACES:
        spark.sql(f"CREATE NAMESPACE IF NOT EXISTS lakehouse.{name} LOCATION '{ROOT}/{name}'")
    spark.sql("SHOW NAMESPACES IN lakehouse").show()
    

def init_tables(spark):
    # spark.sql("""
    #     CREATE TABLE IF NOT EXISTS lakehouse.gold.agg_state_daily_alerts (
    #         state STRING,
    #         month INT,
    #         avg_daily_alerts DOUBLE
    #     )
    # """)
    # TODO: initialize all tables when their layout is known
    pass

if __name__ == "__main__":
    spark = SparkSession.builder.getOrCreate()
    init_landing()
    init_namespaces(spark)
    init_tables(spark)
    spark.stop()