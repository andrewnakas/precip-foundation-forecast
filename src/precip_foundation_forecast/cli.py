from __future__ import annotations

import argparse
import json
from pathlib import Path

from .demo import write_demo_artifacts


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate demo forecast artifacts")
    parser.add_argument("--output-dir", default="data/demo", help="Directory for generated JSON artifacts")
    args = parser.parse_args()
    payload = write_demo_artifacts(Path(args.output_dir))
    print(json.dumps({"status": "ok", "output_dir": args.output_dir, "lead_hours": payload["forecast"]["lead_hours"]}, indent=2))


if __name__ == "__main__":
    main()
