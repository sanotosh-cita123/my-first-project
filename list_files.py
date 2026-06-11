#!/usr/bin/env python3
import sys
from pathlib import Path


def format_size(bytes):
    for unit in ("B", "KB", "MB", "GB"):
        if bytes < 1024:
            return f"{bytes:.1f} {unit}"
        bytes /= 1024
    return f"{bytes:.1f} TB"


def list_files(folder):
    path = Path(folder)
    if not path.is_dir():
        print(f"Error: '{folder}' is not a directory.")
        sys.exit(1)

    files = sorted(f for f in path.iterdir() if f.is_file())
    if not files:
        print("No files found.")
        return

    for f in files:
        size = f.stat().st_size
        print(f"{format_size(size):>10}  {f.name}")


if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else "."
    list_files(folder)
