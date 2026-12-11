#!/usr/bin/env python3
"""PostToolUse-хук: flake8 та заборонені патерни після зміни .py-файлу."""
import json
import re
import subprocess
import sys

FORBIDDEN = [
    (r"\btime\.sleep\s*\(", "time.sleep() заборонено — використай "
                            "явне очікування (WebDriverWait)"),
]
UI_DIRS = ("tests/", "pages/")


def main():
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    path = data.get("tool_input", {}).get("file_path", "")
    if not path.endswith(".py"):
        return 0
    normalized = path.replace("\\", "/")
    problems = []

    try:
        with open(path, encoding="utf-8") as handle:
            source = handle.read()
    except OSError:
        return 0

    if any(f"/{d}" in normalized or normalized.startswith(d)
           for d in UI_DIRS) and "/api/" not in normalized:
        for pattern, message in FORBIDDEN:
            if re.search(pattern, source):
                problems.append(message)

    result = subprocess.run([sys.executable, "-m", "flake8", path],
                            capture_output=True, text=True)
    if result.returncode != 0:
        problems.append("flake8:\n" + result.stdout.strip())

    if problems:
        print(f"Перевірка якості {path} не пройдена:", file=sys.stderr)
        for problem in problems:
            print(" - " + problem, file=sys.stderr)
        print("Виправ зауваження й збережи файл знову.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
