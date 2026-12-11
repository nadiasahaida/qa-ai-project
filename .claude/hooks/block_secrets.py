#!/usr/bin/env python3
"""PreToolUse-хук: блокує запис секретів і небезпечні shell-команди.

Claude Code передає JSON у stdin. Код виходу 2 блокує дію, а текст із
stderr повертається агенту.
"""
import json
import re
import sys

SECRET_PATTERNS = [
    (r"AKIA[0-9A-Z]{16}", "ключ доступу AWS"),
    (r"gh[pousr]_[A-Za-z0-9]{36,}", "токен GitHub"),
    (r"sk-[A-Za-z0-9]{20,}", "API-ключ у форматі sk-..."),
    (r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----", "приватний ключ"),
    (r"(?i)bearer\s+[A-Za-z0-9\-._~+/]{20,}", "Bearer-токен"),
    (r"(?i)(api[_-]?key|secret|token|passwd|password)\s*[:=]\s*"
     r"[\"'][^\"'\s]{6,}[\"']", "жорстко закодований секрет"),
]
# Публічні демо-значення сайту Swag Labs не вважаємо секретом
ALLOWED_VALUES = ("secret_sauce", "wrong_password")

DANGEROUS_COMMANDS = [
    (r"rm\s+-[a-z]*r[a-z]*f?[a-z]*\s+(/|~|\*|\.\.?)(\s|$)",
     "рекурсивне видалення кореня/домашньої/поточної папки"),
    (r"git\s+push\s+.*--force", "force-push"),
    (r"git\s+reset\s+--hard", "git reset --hard"),
    (r"(curl|wget)[^|]*\|\s*(ba)?sh", "виконання скрипта з мережі"),
    (r"chmod\s+-R\s+777", "chmod -R 777"),
    (r"(cat|type|more)\s+\.env", "читання файлу .env"),
    (r"\b(mkfs|dd\s+if=|shutdown|reboot)\b", "руйнівна системна команда"),
]


def find_secret(text):
    for pattern, title in SECRET_PATTERNS:
        for match in re.finditer(pattern, text):
            if any(value in match.group(0) for value in ALLOWED_VALUES):
                continue
            return title
    return None


def main():
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    tool = data.get("tool_name", "")
    params = data.get("tool_input", {})

    if tool in ("Write", "Edit", "MultiEdit"):
        path = params.get("file_path", "")
        if path.endswith((".env", ".pem", ".key")):
            print(f"ЗАБЛОКОВАНО: запис у файл секретів {path}",
                  file=sys.stderr)
            return 2
        text = params.get("content", "") + params.get("new_string", "")
        for edit in params.get("edits", []):
            text += edit.get("new_string", "")
        found = find_secret(text)
        if found:
            print(f"ЗАБЛОКОВАНО: у {path} виявлено {found}. Використовуй "
                  "os.getenv(...) замість значення в коді.", file=sys.stderr)
            return 2

    if tool == "Bash":
        command = params.get("command", "")
        for pattern, title in DANGEROUS_COMMANDS:
            if re.search(pattern, command):
                print(f"ЗАБЛОКОВАНО: небезпечна команда ({title}): {command}",
                      file=sys.stderr)
                return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
