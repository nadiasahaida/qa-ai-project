"""Проста перевірка синтаксису .feature-файлів (Gherkin) без залежностей."""
import re
import sys

STEP = re.compile(r"^(Given|When|Then|And|But|\*)\s+\S", re.I)
KEYWORDS = ("Feature:", "Background:", "Scenario:", "Scenario Outline:",
            "Examples:", "Rule:", "Функціонал:", "Передумова:",
            "Сценарій:", "Структура сценарію:", "Приклади:",
            "Дано ", "Коли ", "Тоді ", "І ", "Але ")


def check(path):
    errors = []
    with open(path, encoding="utf-8") as handle:
        lines = handle.read().splitlines()
    meaningful = [(n, line.strip()) for n, line in enumerate(lines, 1)
                  if line.strip() and not line.strip().startswith("#")
                  and not line.strip().startswith("@")]
    if not meaningful or not meaningful[0][1].startswith(
            ("Feature:", "Функціонал:")):
        errors.append("файл має починатися з 'Feature:'")
    scenarios = 0
    in_scenario = False
    steps = 0
    for number, line in meaningful:
        if line.startswith(("Scenario:", "Scenario Outline:", "Сценарій:",
                            "Структура сценарію:")):
            if in_scenario and steps == 0:
                errors.append(f"рядок {number - 1}: сценарій без кроків")
            scenarios += 1
            in_scenario = True
            steps = 0
        elif STEP.match(line) or line.startswith(
                ("Дано ", "Коли ", "Тоді ", "І ", "Але ")):
            steps += 1
        elif line.startswith("|") or line.startswith(KEYWORDS):
            continue
        elif not in_scenario and not line.startswith("Feature:"):
            continue
    if in_scenario and steps == 0:
        errors.append("останній сценарій без кроків")
    if scenarios == 0:
        errors.append("немає жодного Scenario")
    return errors


def main(paths):
    failed = False
    for path in paths:
        errors = check(path)
        if errors:
            failed = True
            for error in errors:
                print(f"{path}: {error}")
        else:
            print(f"{path}: OK")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
