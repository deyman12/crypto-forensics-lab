"""Evidence manifests: what a run used, what it produced, and
how to reproduce it."""
import hashlib
import json
from pathlib import Path

from .bench import environment


def file_hash(path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def manifest(platform_name: str, parameters: dict, results: dict,
             input_files=()) -> dict:
    return {
        "platform": platform_name,
        "parameters": parameters,
        "results": results,
        "environment": environment(),
        "inputs": {str(p): file_hash(p) for p in input_files},
    }


def write_manifest(path, data: dict) -> None:
    Path(path).write_text(json.dumps(data, indent=2, default=str))
