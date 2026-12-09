"""Task 1: a single file with no import from the repo.

Checks that the init container downloads the generation folder and that Spark
runs <fileset_base>/jobs/standalone.py.
"""
import os
import sys

from pyspark.sql import SparkSession
from pyspark.sql import functions as F


def main():
    spark = SparkSession.builder.appName("git_source_standalone").getOrCreate()
    print(f"[standalone] __file__ = {os.path.abspath(__file__)}")
    print(f"[standalone] PYTHONPATH = {os.environ.get('PYTHONPATH', '')}")
    print(f"[standalone] argv = {sys.argv}")

    df = spark.createDataFrame(
        [(1, "alice", 100), (2, "bob", 250), (3, "carol", 175)],
        ["id", "name", "amount"],
    )
    df = df.withColumn("amount_x2", F.col("amount") * 2)
    df.show()

    total = df.agg(F.sum("amount_x2")).first()[0]
    assert total == 1050, f"unexpected total {total}"
    print(f"[standalone] OK, total amount_x2 = {total}")
    spark.stop()


if __name__ == "__main__":
    main()
