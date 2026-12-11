# QA AI Project — AI-Native QA Repository

Автоматизоване тестування Swag Labs (UI, Selenium + Page Object) і REST API
(requests) з вбудованою ШІ-системою для агента Claude Code: правила, скіли,
кастомні команди, хуки-запобіжники, субагенти, MCP та CI.

Доказ роботи системи: [AI_WORKFLOW_DEMO.md](AI_WORKFLOW_DEMO.md).
Головний контекст агента: [CLAUDE.md](CLAUDE.md) (копія для інших
агентів — [AGENTS.md](AGENTS.md)).

## Швидкий старт
```bash
python -m venv venv
venv\Scripts\activate            # Windows (Linux/macOS: source venv/bin/activate)
pip install -r requirements.txt
pytest                           # UI + API + перевірка хуків
allure serve reports/allure-results
```
Тільки API: `pytest tests/api`. Без вікна браузера: `set HEADLESS=1`.
Офлайн-мок API: `python tools/mock_api.py 8800` і
`set API_BASE_URL=http://127.0.0.1:8800`.

## Архітектура ШІ-системи
| Компонент | Де | Призначення |
|---|---|---|
| Контекст | `CLAUDE.md`, `AGENTS.md` | структура, команди, стек, обмеження |
| Правила | `.claude/rules/` | `ui-selenium-pom`, `api-requests`, `reporting-logging` — прив'язані до `paths` |
| Скіли | `.claude/skills/` | `test-design`, `failure-triage`, `bdd-gherkin` |
| Команди | `.claude/commands/` | `/gen-test`, `/review-qa`, `/analyze-fail` |
| Субагенти | `.claude/agents/` | `qa-reviewer` (read-only), `test-writer` (запис + pytest) |
| Хуки | `.claude/hooks/`, `.claude/settings.json` | `block_secrets.py` (PreToolUse), `lint_and_check.py` (PostToolUse), `run_affected_tests.sh` (Stop) |
| Git-хуки | `.pre-commit-config.yaml` | flake8, заборона `time.sleep`, секрети, `.feature` |
| MCP | `.mcp.json` | Playwright, SQLite, GitHub (без токенів) |
| CI/CD | `.github/workflows/qa.yml`, `Dockerfile`, `Jenkinsfile` | запуск перевірок і Allure |

## Структура
```
pages/ tests/ tests/api/ features/ utils/ tools/ reports/
.claude/{settings.json,rules,skills,commands,agents,hooks}
```

## Docker
```bash
docker build -t qa-ai .
docker run --rm qa-ai
```
