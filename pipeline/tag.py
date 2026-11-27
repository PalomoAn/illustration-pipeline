import argparse
import json
from pathlib import Path

def load_vocabulary(path: Path) -> list[str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    result = []
    for line in lines:
        clean = line.strip()
        if clean and not clean.startswith("#"):
            result.append(clean.lower())
    return result
