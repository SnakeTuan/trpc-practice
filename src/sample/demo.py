"""Dependency-free Rubick Git source demo; output identifies the selected branch."""
import json

print(json.dumps({"demo": "rubick-git-source", "branch_marker": "DEMO_BRANCH_MAIN", "result": 6 * 7}, sort_keys=True))
