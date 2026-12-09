"""Transformations used by jobs/with_import.py.

Every function only builds DataFrame expressions, so it runs on the driver.
A Python UDF that imports `common` would fail on the executors, which do not
get the repo on their PYTHONPATH.
"""
from pyspark.sql import DataFrame
from pyspark.sql import functions as F

from common.data import SCHEMA, sample_rows

VAT_RATE = 0.1


def load_sample(spark) -> DataFrame:
    return spark.createDataFrame(sample_rows(), SCHEMA)


def add_vat(df: DataFrame, rate: float = VAT_RATE) -> DataFrame:
    return df.withColumn("amount_vat", F.round(F.col("amount") * (1 + rate), 2))


def total_by_country(df: DataFrame) -> DataFrame:
    return df.groupBy("country").agg(F.sum("amount_vat").alias("total_vat")).orderBy("country")
