#!/usr/bin/env python3
"""File Splitter - split a large file into smaller chunks and rejoin them.

Usage:
    python3 file_splitter.py split <file> --size 1MB [--output-dir parts]
    python3 file_splitter.py join <part1> <part2> ... --output restored.bin
"""
import argparse
import os
import re
import sys

SIZE_RE = re.compile(r"^(\d+(?:\.\d+)?)\s*(B|KB|MB|GB)?$", re.IGNORECASE)
MULTIPLIERS = {"B": 1, "KB": 1024, "MB": 1024 ** 2, "GB": 1024 ** 3}


def parse_size(text):
    """Parse a size like '1MB', '512KB' or '1024' into bytes."""
    match = SIZE_RE.match(text.strip())
    if not match:
        raise ValueError(f"Invalid size: {text!r} (use e.g. 512KB, 1MB, 10MB)")
    number, unit = match.groups()
    return int(float(number) * MULTIPLIERS[(unit or "B").upper()])


def split_file(path, chunk_size, output_dir):
    """Split path into numbered chunks in output_dir; return the part paths."""
    os.makedirs(output_dir, exist_ok=True)
    base = os.path.basename(path)
    parts = []
    with open(path, "rb") as src:
        index = 0
        while True:
            chunk = src.read(chunk_size)
            if not chunk:
                break
            index += 1
            part = os.path.join(output_dir, f"{base}.part{index:03d}")
            with open(part, "wb") as dst:
                dst.write(chunk)
            parts.append(part)
            print(f"Created {part} ({len(chunk)} bytes)")
    print(f"Split into {len(parts)} part(s).")
    return parts


def join_files(parts, output):
    """Join part files back into a single output file."""
    total = 0
    with open(output, "wb") as dst:
        for part in parts:
            with open(part, "rb") as src:
                while True:
                    chunk = src.read(65536)
                    if not chunk:
                        break
                    dst.write(chunk)
                    total += len(chunk)
            print(f"Joined {part}")
    print(f"Wrote {output} ({total} bytes).")
    return total


def main():
    parser = argparse.ArgumentParser(description="Split a file into chunks and rejoin them.")
    sub = parser.add_subparsers(dest="command", required=True)

    split_parser = sub.add_parser("split", help="Split a file into chunks")
    split_parser.add_argument("file", help="File to split")
    split_parser.add_argument("--size", default="1MB", help="Chunk size, e.g. 512KB, 1MB (default: 1MB)")
    split_parser.add_argument("--output-dir", default="parts", help="Folder for the parts (default: parts)")

    join_parser = sub.add_parser("join", help="Join parts back into one file")
    join_parser.add_argument("parts", nargs="+", help="Part files in order")
    join_parser.add_argument("--output", required=True, help="Output file")

    args = parser.parse_args()

    if args.command == "split":
        if not os.path.isfile(args.file):
            print(f"Error: '{args.file}' is not a file.")
            return 1
        try:
            chunk_size = parse_size(args.size)
        except ValueError as exc:
            print(f"Error: {exc}")
            return 1
        split_file(args.file, chunk_size, args.output_dir)
    else:
        for part in args.parts:
            if not os.path.isfile(part):
                print(f"Error: part '{part}' not found.")
                return 1
        join_files(args.parts, args.output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
