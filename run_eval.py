"""Run `inspect eval` with the given arguments, then file the logs by reasoning effort."""

import os
import subprocess
import sys

from organize_logs import organize

LOG_DIR = "logs"

if __name__ == "__main__":
    args = sys.argv[1:]
    if any(a == "--log-dir" or a.startswith("--log-dir=") for a in args):
        sys.exit("run_eval.py sets the log folder itself; remove --log-dir.")
    env = {**os.environ, "INSPECT_EVAL_LOG_FILE_PATTERN": "{task}_{model}_{id}"}
    try:
        code = subprocess.run(["inspect", "eval", *args, "--log-dir", LOG_DIR], env=env).returncode
    finally:
        organize(LOG_DIR)
    sys.exit(code)
