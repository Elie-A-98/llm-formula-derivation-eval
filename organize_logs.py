"""Move every log under logs/ into logs/<reasoning effort>/. Never overwrites."""

import sys
from pathlib import Path

from inspect_ai.log import read_eval_log


def organize(root: str = "logs") -> None:
    base = Path(root)
    for path in sorted(base.rglob("*.eval")):
        try:
            effort = read_eval_log(str(path), header_only=True).eval.model_generate_config.reasoning_effort
        except Exception as ex:
            print(f"skipped (unreadable): {path} ({ex})", file=sys.stderr)
            continue
        dest = base / (effort or "default") / path.name
        if path == dest:
            continue
        if dest.exists():
            print(f"skipped (target exists): {path} -> {dest}", file=sys.stderr)
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        path.rename(dest)
        print(f"moved: {path} -> {dest}")


if __name__ == "__main__":
    organize()
