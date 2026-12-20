from pyspark.sql import SparkSession


def count_buckets():
    spark = SparkSession.builder.getOrCreate()
    spark.range(1_000_000).selectExpr("id % 10 AS bucket").groupBy("bucket").count().show()
