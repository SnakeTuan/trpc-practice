"""Sample rows, imported by common.transform and jobs/with_import.py."""

SCHEMA = ["id", "name", "country", "amount"]


def sample_rows():
    return [
        (1, "alice", "vn", 100),
        (2, "bob", "vn", 250),
        (3, "carol", "sg", 175),
        (4, "dave", "sg", 75),
    ]
