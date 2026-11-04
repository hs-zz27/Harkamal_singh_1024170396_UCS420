#!/usr/bin/env python3

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path


ENDPOINT_ID = "f69df677-051b-441e-b266-e92c15974880"
SCRIPT_DIR = Path(__file__).resolve().parent
ASSIGNMENT_DIR = SCRIPT_DIR.parent
ENV_FILE = ASSIGNMENT_DIR / ".env"
DEFAULT_IMAGE = SCRIPT_DIR / "hf_hf_acenac_p__tablet_94.jpg"


def load_env_file(path: Path) -> None:
    if not path.is_file():
        raise FileNotFoundError(f"Environment file not found: {path}")

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        name, value = line.split("=", 1)
        name = name.strip()
        value = value.strip().strip("\"'")
        if name:
            os.environ.setdefault(name, value)


def predict(image_path: Path) -> int:
    load_env_file(ENV_FILE)
    api_key = os.environ.get("LANDING_API_KEY")
    if not api_key:
        raise RuntimeError(f"Set LANDING_API_KEY in {ENV_FILE}")
    if not image_path.is_file():
        raise FileNotFoundError(f"Image file not found: {image_path}")

    command = [
        "curl",
        "--fail-with-body",
        "--location",
        "--request",
        "POST",
        (
            "https://predict.app.landing.ai/inference/v1/predict"
            f"?endpoint_id={ENDPOINT_ID}"
        ),
        "--header",
        f"apikey: {api_key}",
        "--form",
        f"file=@{image_path}",
    ]
    output_path = image_path.with_suffix(".json")
    with output_path.open("w", encoding="utf-8") as output_file:
        result = subprocess.run(command, check=False, stdout=output_file)
    print(f"Saved prediction response to {output_path}")
    return result.returncode


if __name__ == "__main__":
    image = Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else DEFAULT_IMAGE
    try:
        raise SystemExit(predict(image))
    except (FileNotFoundError, RuntimeError) as error:
        print(error, file=sys.stderr)
        raise SystemExit(1)
