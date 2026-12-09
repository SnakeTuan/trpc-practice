"""Task 2: a file that imports functions from another folder of the repo.

`common/` sits at the repo root, not next to this file, so the import only works
when the init container put <fileset_base> on the driver's PYTHONPATH.
"""
import os
import sys

from pyspark.sql import SparkSession

print(f"[with_import] PYTHONPATH = {os.environ.get('PYTHONPATH', '')}")
print(f"[with_import] sys.path = {sys.path}")

import common.transform as transform  # noqa: E402
from common.data import sample_rows  # noqa: E402


def main():
    spark = SparkSession.builder.appName("git_source_with_import").getOrCreate()
    print(f"[with_import] common.transform from {transform.__file__}")

    df = transform.add_vat(transform.load_sample(spark))
    df.show()
    result = {row["country"]: row["total_vat"] for row in transform.total_by_country(df).collect()}
    print(f"[with_import] total_by_country = {result}")

    assert df.count() == len(sample_rows())
    assert result == {"sg": 275.0, "vn": 385.0}, f"unexpected result {result}"
    print("[with_import] OK")
    spark.stop()


if __name__ == "__main__":
    main()
