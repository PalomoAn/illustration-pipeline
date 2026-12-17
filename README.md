# illustration-pipeline

Converts my PNG illustrations into web-ready WebP files for [elmyutant.dev](https://www.elmyutant.dev).

## What it does

- Finds every PNG under a source folder (recursively).
- Resizes to a max of 2000 px on the longest side (keeps aspect ratio) and saves as WebP at quality 82. Transparency is kept.
- Names each file with a URL-safe slug. If the PNG sits in a `YEAR/MONTH` folder (e.g. `2024/03` or `2024/marzo`, English or Spanish month names), the slug gets a `2024-03-` prefix.
- Skips files that are already up to date, so re-runs are fast.
- Skips cloud-only files (OneDrive/iCloud "online-only" on Windows) instead of triggering a download.
- Writes `manifest.json` with each file's slug, date, size and status.

## Usage

Requires Python 3.10+.

```bash
pip install -r requirements.txt
python pipeline/convert.py --src "path/to/illustrations" --out out
```

| Flag | Default | Description |
|---|---|---|
| `--src` | (required) | Folder with the PNGs |
| `--out` | `out` | Output folder for WebP files and `manifest.json` |
| `--dry-run` | off | List what would happen, convert nothing |

## Planned

- AI tagging of illustrations.
