from datetime import date, datetime
from decimal import Decimal

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

remote = "sc://localhost:15002"
spark = SparkSession.builder.remote(remote).getOrCreate()
print(f"Connected to Spark {spark.version} at {remote}")

LANDING = "hdfs://eventify/example/landing"
BRONZE = "hdfs://eventify/example/bronze"
NAMESPACE = "lakehouse.example_bronze"

SCHEMAS = {
    "customers": "customer_id INT, name STRING, country STRING, signup_date DATE",
    "orders": "order_id INT, customer_id INT, amount DECIMAL(10,2), ordered_at TIMESTAMP",
}

ROWS = {
    "customers": [
        (1, "Ana", "RS", date(2026, 1, 5)),
        (2, "Marko", "RS", date(2026, 2, 14)),
        (3, "Lena", "DE", date(2026, 3, 2)),
        (4, "Tom", "GB", date(2026, 4, 20)),
    ],
    "orders": [
        (101, 1, Decimal("19.99"), datetime(2026, 12, 1, 9, 15)),
        (102, 1, Decimal("5.50"), datetime(2026, 12, 2, 14, 30)),
        (103, 2, Decimal("120.00"), datetime(2026, 12, 3, 11, 0)),
        (104, 3, Decimal("42.10"), datetime(2026, 12, 3, 18, 45)),
        (105, 4, Decimal("7.25"), datetime(2026, 12, 4, 8, 5)),
        (106, 3, Decimal("63.00"), datetime(2026, 12, 5, 20, 10)),
    ],
}

for name, schema in SCHEMAS.items():
    (
        spark.createDataFrame(ROWS[name], schema)
        .coalesce(1)
        .write.mode("overwrite")
        .option("header", True)
        .csv(f"{LANDING}/{name}")
    )
    print(f"Wrote {LANDING}/{name}")

spark.read.text(f"{LANDING}/orders").show(truncate=False)

spark.sql(f"CREATE NAMESPACE IF NOT EXISTS {NAMESPACE} LOCATION '{BRONZE}'")

for name, schema in SCHEMAS.items():
    (
        spark.read.option("header", True).schema(schema).csv(f"{LANDING}/{name}")
        .withColumn("_source_file", F.col("_metadata.file_path"))
        .withColumn("_ingested_at", F.current_timestamp())
        .writeTo(f"{NAMESPACE}.{name}")
        .createOrReplace()
    )
    print(f"Loaded {NAMESPACE}.{name}")

spark.sql(f"SHOW TABLES IN {NAMESPACE}").show()
spark.table(f"{NAMESPACE}.customers").show(truncate=False)

spark.sql(f"""
    SELECT c.name, c.country, count(*) AS orders, sum(o.amount) AS total
    FROM {NAMESPACE}.orders o
    JOIN {NAMESPACE}.customers c ON o.customer_id = c.customer_id
    GROUP BY c.name, c.country
    ORDER BY total DESC
""").show()

spark.sql(f"SELECT committed_at, snapshot_id, operation FROM {NAMESPACE}.orders.snapshots").show(truncate=False)
spark.sql(f"SELECT file_path, record_count FROM {NAMESPACE}.orders.files").show(truncate=False)

spark.stop()