# Speculative Biology Skills (SBS)

SBS связывает проверяемые модели планетарной среды с биогеографией и биологией спекулятивного мира. Репозиторий хранит переносимые Agent Skills, контракты данных, адаптеры, проверки и handoff-пакеты. Он не заменяет численные решатели и не запускает тяжёлые модели в GitHub Actions.

## Текущая стадия

- **Plan 00 — DONE в Draft PR #1:** архитектурная основа, совместимость хостов, metadata, контракты и CI прошли проверку; PR ожидает авторского review/merge, `main` пока не изменён.
- **Plan 01:** `PARTIAL` в [Draft PR #2](https://github.com/Modik12345/Speculative-Biology-Skills-SBS-/pull/2), основанном на stage branch Plan 00; реализованы расширение контракта, VPLanet file-output parser и test-only smoke input. Каноническая система и реальный solver run пока не готовы.
- **Plan 02–13:** не начаты.
- **Specbio upstream:** найден `wizzeh/skills/skills/specbio` — Ellieworld-specific Agent Skill, не solver/API. Полный worldbuilding source Ellieworld отсутствует в проверенном публичном дереве; граница адаптера остаётся design-only/unverified.
- **Исторический интеграционный план:** сохранён в [`docs/speculative-biology-skills/reference/PLAN_specbio_worldcodex_integration.md`](docs/speculative-biology-skills/reference/PLAN_specbio_worldcodex_integration.md).

## Навигация

- [Master plan](docs/speculative-biology-skills/PLAN_CREATE_Speculative_Biology_Skills.md)
- [Plan 00](docs/speculative-biology-skills/plans/PLAN_00_ARCHITECTURE_COMPATIBILITY_AND_DATA_CONTRACTS.md)
- [Архитектурные решения](docs/architecture/README.md)
- [Реестр совместимости](docs/architecture/COMPATIBILITY_REGISTER.md)
- [Схемы JSON Schema 2020-12](schemas/v1/registry.schema.json)
- [Локальные вычислительные среды](environments/README.md)
- [Шаблон handoff](docs/architecture/STAGE_HANDOFF_TEMPLATE.md)

## Принципы

1. Сначала входы, единицы, сетка, epoch и provenance; только потом расчёт.
2. Неизвестные данные обозначаются явно — их нельзя заменять догадками.
3. Филогенетическое родство, наследуемые признаки и функционально-экологические роли — разные оси.
4. Пространственные поля всегда привязаны к телу, системе координат, сетке, маске и эпохе; земной EPSG не подразумевается.
5. Тяжёлые расчёты выполняются локально в изолированных средах; Actions проверяет контракты, метаданные, fixtures и индекс результатов.
6. Каждая интеграция имеет статус: native, file adapter, custom adapter или unverified. Документированный контракт не считается работающим адаптером.

## Быстрые проверки

~~~bash
python -m pip install -r requirements-ci.txt
python tools/validate_repo.py
python tools/validate_results.py
python -m unittest discover -s tests -v
~~~

Научные solver-пакеты для этих проверок не нужны.
