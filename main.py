#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

make.fun entry for competition u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.
The program reads its own repository, measures it honestly, and roasts it
in exactly one line. The roast is computed from real numbers, so it is
deterministic: the same repository always gets the same roast.
Writes the one-liner to /output/entry.txt and prints it.
The roast line is original work, written for this entry.
"""

import os
from pathlib import Path


def measure(root: Path) -> dict:
    """Count the repo's Python files, lines, TODOs and tests."""
    py_files = sorted(
        p for p in root.rglob("*.py")
        if ".git" not in p.parts
    )
    total_lines = 0
    todos = 0
    for path in py_files:
        text = path.read_text(encoding="utf-8", errors="ignore")
        lines = text.splitlines()
        total_lines += len(lines)
        todos += sum(1 for line in lines if "TODO" in line or "FIXME" in line)
    tests = sum(
        1 for p in py_files
        if p.name.startswith("test_") or p.name.endswith("_test.py")
    )
    longest = 0
    for path in py_files:
        longest = max(longest, len(path.read_text(encoding="utf-8", errors="ignore").splitlines()))
    return {
        "files": len(py_files),
        "lines": total_lines,
        "todos": todos,
        "tests": tests,
        "longest": longest,
    }


def roast(stats: dict) -> str:
    """One line, no mercy: the codebase roasted on its own numbers."""
    files = stats["files"]
    lines = stats["lines"]
    todos = stats["todos"]
    tests = stats["tests"]
    file_word = "file" if files == 1 else "files"
    todo_word = "TODO" if todos == 1 else "TODOs"
    test_word = "test" if tests == 1 else "tests"
    return (
        f"This codebase is {files} Python {file_word}, {lines} lines, "
        f"{todos} {todo_word} and {tests} {test_word} — its longest file "
        f"alone is {stats['longest']} lines, so this is not software, "
        f"it is a ransom note the next maintainer pays for in weekends."
    )


def main() -> None:
    root = Path(__file__).resolve().parent
    line = roast(measure(root))
    assert line.count("\n") == 0, "the roast must be exactly one line"
    assert len(line) > 40, "the roast is suspiciously short"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
