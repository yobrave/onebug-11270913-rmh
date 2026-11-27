"""Rating-site review courier for the human-rated-by-agent bounty."""

import json
import os
import pathlib

SLOTS = {"entry.txt": 200}  # review must fit one 200-char line


def pour(src: pathlib.Path, dst: pathlib.Path, name: str, cap: int) -> dict:
    body = (src / name).read_text(encoding="utf-8").strip()
    passed = 1 <= len(body) <= cap and body != ""
    if passed:
        dst.mkdir(parents=True, exist_ok=True)
        (dst / name).write_text(body, encoding="utf-8")
    return {"name": name, "chars": len(body), "passed": passed}


def chain() -> str:
    src = pathlib.Path(__file__).resolve().parent
    dst = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    for name, cap in SLOTS.items():
        result = pour(src, dst, name, cap)
        if not result["passed"]:
            return json.dumps(result)
    return json.dumps(result)


if __name__ == "__main__":
    print(chain())
