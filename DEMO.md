# Git source Job demo

Run `python src/sample/demo.py`. Only the Python standard library is required.

- Branch `demo_git_main_20261211` prints `DEMO_BRANCH_MAIN`.
- Branch `demo_git_alt_20261211` prints `DEMO_BRANCH_ALT`.
- Both return JSON with `result: 42` and exit successfully.
- Select the same script on two Jobs bound to this repository with different branches; compare log markers.
- The notebook filename containing spaces also exercises full snapshot publication.
