# File Splitter

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

A command-line tool that splits a large file into smaller numbered chunks (for example, to fit on a USB drive or send in parts) and joins the chunks back into the original file.

## Features

- Split by size: `512KB`, `1MB`, `10MB`, `1GB`, or plain bytes
- Numbered part files (`.part001`, `.part002`, ...) in a folder of your choice
- `join` command reassembles the parts in order into the original file
- Streams data in chunks, so huge files use very little memory

## How to Run

```bash
python3 file_splitter.py split bigfile.zip --size 1MB
python3 file_splitter.py split bigfile.zip --size 512KB --output-dir parts
python3 file_splitter.py join parts/bigfile.zip.part001 parts/bigfile.zip.part002 --output restored.zip
```

## Example Output

```
Created parts/bigfile.zip.part001 (1048576 bytes)
Created parts/bigfile.zip.part002 (1048576 bytes)
Created parts/bigfile.zip.part003 (524288 bytes)
Split into 3 part(s).
```

## Author

**Shabd Vyas** — [github.com/shabdvyas](https://github.com/shabdvyas)
