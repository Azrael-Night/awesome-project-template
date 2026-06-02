#!/usr/bin/env python3
"""Template Validator — Scan filled templates for leftover {{ PLACEHOLDER }} patterns.

Usage:
    python validate.py                        # Validate default docs/architecture/
    python validate.py --path PATH            # Validate a specific file or directory
    python validate.py --path docs/arch/      # Validate a directory of templates
"""

import re
import sys
from pathlib import Path


# ── Constants ──────────────────────────────────────────────────────────────

# Matches only uppercase+underscore placeholders: {{ KEY_NAME }}
# Ignores lowercase or mixed-case patterns that might be genuine template syntax.
PLACEHOLDER_RE = re.compile(r"\{\{\s*([A-Z_][A-Z0-9_]*)\s*\}\}")

# Matches the start or end of a fenced code block (``` or ~~~).
CODE_FENCE_RE = re.compile(r"^( {0,3})(```|~~~)")

DEFAULT_PATH = Path("docs/architecture/")


# ── Core validation logic ──────────────────────────────────────────────────

def validate_file(file_path: Path) -> list[tuple[int, str]]:
    """Scan a single markdown file for unfilled placeholders.

    Skips placeholders found inside fenced code blocks (``` or ~~~).

    Args:
        file_path: Path to a .md file.

    Returns:
        List of (line_number, placeholder_name) tuples for each unfilled
        placeholder found outside code blocks.
    """
    findings: list[tuple[int, str]] = []

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except (OSError, UnicodeDecodeError) as e:
        print(f"  Error reading {file_path}: {e}", file=sys.stderr)
        return findings

    in_code_block = False
    fence_char = ""

    for line_num, line in enumerate(lines, 1):
        fence_match = CODE_FENCE_RE.match(line)

        if fence_match:
            if not in_code_block:
                # Entering a code block
                in_code_block = True
                fence_char = fence_match.group(2)
            else:
                # Check if this fence closes the current block
                # (must match the same fence style: ``` or ~~~)
                if fence_match.group(2) in (fence_char, fence_char):
                    in_code_block = False
                    fence_char = ""
            continue

        if in_code_block:
            continue

        # Find all placeholders on this line
        for m in PLACEHOLDER_RE.finditer(line):
            placeholder_name = m.group(1)
            findings.append((line_num, placeholder_name))

    return findings


def validate_path(target: Path) -> dict[Path, list[tuple[int, str]]]:
    """Recursively validate markdown files at the given path.

    Args:
        target: A .md file or a directory to scan recursively.

    Returns:
        Dict mapping file Path → list of (line_number, placeholder_name) findings.
        Only files with at least one unfilled placeholder are included.
    """
    results: dict[Path, list[tuple[int, str]]] = {}

    if target.is_file():
        if target.suffix.lower() in (".md", ".markdown"):
            findings = validate_file(target)
            if findings:
                results[target] = findings
    elif target.is_dir():
        # Recursively scan all .md files
        for md_file in sorted(target.rglob("*.md")):
            findings = validate_file(md_file)
            if findings:
                results[md_file] = findings
        for md_file in sorted(target.rglob("*.markdown")):
            findings = validate_file(md_file)
            if findings:
                results[md_file] = findings
    else:
        print(f"Error: Path does not exist: {target}", file=sys.stderr)
        sys.exit(1)

    return results


# ── CLI argument parsing ──────────────────────────────────────────────────

def parse_args(argv: list[str]) -> Path:
    """Parse command-line arguments.

    Args:
        argv: sys.argv[1:] typically.

    Returns:
        The target Path to validate.
    """
    target = None
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg in ("-h", "--help"):
            print_help()
            sys.exit(0)
        elif arg == "--path":
            i += 1
            if i >= len(argv):
                print("Error: --path requires a path argument.", file=sys.stderr)
                sys.exit(1)
            target = Path(argv[i])
        else:
            print(f"Error: Unknown argument: {arg}", file=sys.stderr)
            print_help()
            sys.exit(1)
        i += 1

    if target is None:
        target = DEFAULT_PATH

    return target


def print_help() -> None:
    """Print usage help."""
    print()
    print("Usage: python validate.py [OPTIONS]")
    print()
    print("Scan markdown files for unfilled {{ PLACEHOLDER }} patterns.")
    print()
    print("Options:")
    print("  --path PATH    File or directory to validate")
    print("                 (default: docs/architecture/)")
    print("  -h, --help     Show this help and exit")
    print()
    print("Exit codes:")
    print("  0  All clear — no unfilled placeholders found.")
    print("  1  Unfilled placeholders found.")
    print()
    print("Examples:")
    print("  python validate.py")
    print("  python validate.py --path docs/architecture/")
    print("  python validate.py --path docs/architecture/01-charter.md")
    print()


# ── Reporting ─────────────────────────────────────────────────────────────

def print_report(results: dict[Path, list[tuple[int, str]]]) -> int:
    """Print validation results and return the appropriate exit code.

    Args:
        results: Dict mapping file Path → list of (line, placeholder) tuples.

    Returns:
        Number of total unfilled placeholders found.
    """
    total = sum(len(v) for v in results.values())
    files_with_issues = len(results)

    if total == 0:
        print()
        print("  [OK] No unfilled placeholders found.")
        print()
        return 0

    print()
    print(f"  [FAIL] Found {total} unfilled placeholder(s) in {files_with_issues} file(s):")
    print()

    for file_path, findings in sorted(results.items()):
        print(f"  {file_path}:")
        for line_num, placeholder in findings:
            print(f"    Line {line_num:4d}  —  {{{{ {placeholder} }}}}")
        print()

    print(f"  Summary: {total} unfilled placeholder(s) in {files_with_issues} file(s)")
    print()

    return total


# ── Main ───────────────────────────────────────────────────────────────────

def main() -> None:
    """Entry point for the template validator."""
    target = parse_args(sys.argv[1:])

    # Resolve relative to cwd
    if not target.is_absolute():
        target = Path.cwd() / target

    print()
    if target.is_file():
        print(f"  Validating file: {target}")
    else:
        print(f"  Validating directory: {target}")
    print()

    results = validate_path(target)
    total = print_report(results)

    if total > 0:
        sys.exit(1)
    else:
        sys.exit(0)


if __name__ == "__main__":
    main()
