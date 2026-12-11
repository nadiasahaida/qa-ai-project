#!/usr/bin/env bash
# Stop-хук: запускає змінені/нові тести та перевіряє .feature-файли.
# Код виходу 2 не дає агенту завершити задачу, доки перевірка не пройде.
set -u
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0

INPUT=$(cat)
# Захист від зациклення: якщо хук уже відпрацював у цьому циклі — пропускаємо
if echo "$INPUT" | grep -q '"stop_hook_active": *true'; then
  exit 0
fi

command -v git >/dev/null 2>&1 || exit 0
git rev-parse --is-inside-work-tree >/dev/null 2>&1 || exit 0

CHANGED=$( (git diff --name-only HEAD 2>/dev/null; \
            git ls-files --others --exclude-standard) | sort -u)

TESTS=$(echo "$CHANGED" | grep -E '^tests/.*test_.*\.py$' || true)
FEATURES=$(echo "$CHANGED" | grep -E '\.feature$' || true)

STATUS=0
if [ -n "$FEATURES" ]; then
  # shellcheck disable=SC2086
  python tools/check_feature.py $FEATURES || STATUS=2
fi
if [ -n "$TESTS" ]; then
  # shellcheck disable=SC2086
  python -m pytest -q -p no:cacheprovider $TESTS || STATUS=2
fi

if [ "$STATUS" -ne 0 ]; then
  echo "Верифікація не пройдена: виправ тести/сценарії й повтори." >&2
  exit 2
fi
exit 0
