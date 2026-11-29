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

def clean(raw_tags:list[str],vocabulary:list[str]) -> list[str]:
    result = []

    for tag in raw_tags:
        tag = tag.strip().lower()
        if tag in vocabulary and tag not in result:
            result.append(tag)
    return result