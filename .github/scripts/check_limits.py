"""The size and writing limits of the code standard that no linter checks.

Rule 9 (no god files): a Python file stays under MAX_FILE_LINES lines.
Rule 14 (writing): no em dash anywhere, and no en dash used as a break between spaces.
"""

import re
import subprocess
import sys
from pathlib import Path

MAX_FILE_LINES = 300

# Baseline: files over the cap when the gate landed, each held at its own size. Only shrinks.
FILE_LINES_BASELINE: dict[str, int] = {}

DASH = re.compile('\u2014|\\s\u2013\\s')


def tracked_files() -> list[Path]:
    listing = subprocess.run(['git', 'ls-files'], capture_output=True, text=True, check=True).stdout
    return [Path(name) for name in listing.splitlines() if Path(name).is_file()]


def file_size_errors(paths: list[Path]) -> list[str]:
    errors = []
    for path in paths:
        if path.suffix != '.py':
            continue
        lines = len(path.read_text(encoding='utf-8').splitlines())
        cap = FILE_LINES_BASELINE.get(path.as_posix(), MAX_FILE_LINES)
        if lines > cap:
            errors.append(f'{path}: {lines} lines, over the cap of {cap} (rule 9)')
    return errors


def dash_errors(paths: list[Path]) -> list[str]:
    errors = []
    for path in paths:
        content = path.read_bytes()
        # A NUL byte is how git tells a binary file from text: no list of suffixes to keep complete.
        if b'\0' in content:
            continue
        for number, line in enumerate(content.decode('utf-8', errors='replace').splitlines(), start=1):
            if DASH.search(line):
                errors.append(f'{path}:{number}: em dash or spaced en dash (rule 14)')
    return errors


def main() -> int:
    paths = tracked_files()
    errors = file_size_errors(paths) + dash_errors(paths)
    for error in errors:
        print(error)
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
