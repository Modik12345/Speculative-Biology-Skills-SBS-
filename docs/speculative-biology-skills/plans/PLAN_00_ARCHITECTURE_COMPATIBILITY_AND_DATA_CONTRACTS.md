# PLAN_00_ARCHITECTURE_COMPATIBILITY_AND_DATA_CONTRACTS

**Статус:** реализуется; handoff текущего этапа — PARTIAL  
**Позиция в общей последовательности:** 00  
**Рабочая единица:** один отдельный чат/сессия  
**Master-plan:** [PLAN_CREATE_Speculative_Biology_Skills.md](../PLAN_CREATE_Speculative_Biology_Skills.md)

## 1. Цель

Зафиксировать техническую основу серии, skill-host compatibility, общие идентификаторы/metadata и межмодельные контракты до начала построения системы. Это метаэтап, а не первая научная модель мира.

## 2. Зависимости и границы

**Предыдущие этапы:** Нет. Это первый подготовительный план.

**Входные данные:** Старый `PLAN_specbio_worldcodex_integration.md` (на проверенном `main` отсутствует), новый master-plan, целевой репозиторий `Modik12345/Speculative-Biology-Skills-SBS-` (ветка `main`, MIT `LICENSE` уже есть), доступные upstream Codex/Specbio и каталоги выбранных инструментов.

**Навыки:** Codex `planning-worldbuilding`, `interrogating-design`, `canon-rules`, `writing-science`, `verifying-completion`; K-Dense profiles использовать только для консультации по узким решениям. Geoscience `using-geoscience-skills` — только для маршрутизации выбранных геонаучных процедур.

**Программы и библиотеки:** Git/GitHub, GitHub Actions, GitHub CLI (`gh`), JSON Schema/Pydantic для контрактов, Markdown/YAML для metadata. Только проектирование CI и среды локальных расчётов; полноценные научные модели не запускать.

### В границах этого плана

1. Зафиксировать реальное состояние Codex и Specbio: default branch, SHA, ключевые файлы, доступные commands/hooks/agents и какие изменения уже присутствуют. Старые commit SHA считать только историческими.
2. Разделить runtime skills от portable Agent Skills. Проверить, что Worldbuilding Codex upstream использует Claude Code `.claude` commands/hooks, тогда как Codex использует собственные `.agents/skills` и `AGENTS.md`; переносимый текстовый SKILL.md не переносит автоматически Claude-специфичную оркестрацию. Определить минимальную host-adapter схему без переписывания всего Codex.
3. Разделить K-Dense Scientific Agents и K-Dense Scientific Agent Skills как два разных источника. Для используемых AGENTS.md/skill файлов предусмотреть ссылку на точную версию/commit.
4. Зафиксировать правила классификации: phylogenetic vs inherited-trait vs functional/ecological/environmental/cognitive; этот каркас должен быть доступен до начала построения биологии.
5. Ввести общие поля provenance: source/run id, tool/version, input version, method, units, coordinate grid, epoch, resolution, uncertainty, status (canon/derived/hypothesis/unknown), author decision. Одновременно ввести временный guardrail для `designing-worlds`: не генерировать физические противоречия и не требовать парадокс на каждый биом; полная схема Generative Phenomena будет закреплена в Plan 12.
6. Определить базовую систему сущностей и идентификаторов: universe_id, system_id, planet_id, epoch_id, grid_id, run_id, biome_id, lineage_id, organism_id.
7. Разработать контракты на уровне схем, не заполняя пока реальные численные результаты: StellarSystem, PlanetaryBaseline, PlanetInteriorOutput, GeodynamicOutput, InitialSurfaceMap, WorldClimateOutput, WorldHydrologyOutput, WorldGeochemistryOutput, WorldBiogeographyInput, WorldBiologyOutput, GenerativePhenomenon.
8. Утвердить раздельные execution environments для VPLanet, BurnMan, ASPECT, GIS, ExoPlaSim, Landlab, Discopt и лёгкого CI; каждый environment создаётся на своём этапе. Закрепить Landlab 2.12+ с NumPy ≥2.1.
9. Согласовать stage status и handoff protocol: DONE/PARTIAL/BLOCKED, список artifacts, tests, not-run checks, open questions и входы следующей сессии.
10. Обновить Codex skill responsibility map и Specbio I/O map только на уровне архитектурных схем; не делать рефакторинг Specbio в этом этапе.

### Вне границ этого плана

- Не реализовывать следующие этапы «заодно».
- Не менять канонические параметры или чужие слои без явного авторского решения.
- Не считать экспертный skill численным решателем и не объявлять непроверенную интеграцию работающей.
- Не запускать дорогостоящую модель до проверки входной схемы, единиц, сетки и минимального теста.
- Не скрывать неизвестные параметры: использовать `unknown`, `hypothesis`, `derived`, `input` и другие согласованные статусы.

## 3. Ожидаемые результаты

Архитектурный compatibility register; структура GitHub-репозитория; схема metadata и data contracts; Codex/Claude host adapter decision; workflows CI/validate-results/release; local-run policy; изолированные environments; шаблон stage handoff.

## 4. Критерии завершения

Есть ясный владелец каждого поля и контракта; GitHub-структура и CI contract утверждены; local-heavy execution path и artifact policy определены; каждая интеграция помечена native/file adapter/custom/unverified; текущие Codex hooks/commands не объявлены универсальными; можно начать Plan 01 без повторного проектирования схемы.

## 5. Риски и контроль

Не превращать этот этап в установку всех пакетов или полную реализацию научного фреймворка. Создать только GitHub scaffolding/CI design, общие схемы и правила локальных расчётов; не выполнять научные расчёты.

## 6. Пакет передачи следующему этапу

Plan 01 получает schema skeleton StellarSystem, tool compatibility register, host adapter decision и stage handoff template.

В handoff обязательно включить:

- статус `DONE`, `PARTIAL` или `BLOCKED`;
- commit SHA/branch и список изменённых/созданных файлов;
- версии solver, skills и библиотек;
- какие проверки реально запускались, с точными командами и результатами;
- какие проверки не запускались и почему;
- outputs с единицами, grid/time metadata, run IDs и provenance;
- решения, требующие author approval, и список открытых вопросов.

## 7. Правила отдельной сессии

### Работа с GitHub и локальными расчётами

**GitHub:** этот этап создаёт repository structure, `.agents/skills/`, `AGENTS.md` и workflow definitions. Тестовая инфраструктура должна работать на hosted runner без научных solver installs.
**Вычисления:** научных локальных расчётов на этом этапе нет. Actions проверяет документацию, frontmatter, schemas, references и fixtures.
**Результаты:** планы, schemas, workflow definitions и handoff входят в Git; результаты Actions загружаются как workflow artifacts.


1. Прочитать master-plan и этот документ, затем изучить handoff предыдущего этапа.
2. Проверить текущее состояние рабочего репозитория, а не полагаться на старый transcript или старые commit SHA.
3. Перед применением инструмента перепроверить upstream версию, API, requirements, license и ограничения.
4. Работать только в рамках текущего плана. Не переходить к следующему этапу до выполнения критериев.
5. Сначала создать минимальный smoke test и проверить интерфейс. Не выдавать план/пример из документации за тест, выполненный в проекте.
6. Работать в GitHub stage branch и через PR. Не делать push/commit, если подключённый GitHub account не имеет write-доступа; не перезаписывать канон без явного разрешения автора.

## 8. Результат проверки и текущий handoff (2026-12-29)

Подготовительная реализация ведётся в ветке `stage/00-architecture-compatibility-and-data-contracts`; `main` не изменялся. Состояние этапа зафиксировано как `PARTIAL` в [handoff](../../architecture/HANDOFFS/PLAN_00_ARCHITECTURE_COMPATIBILITY_AND_DATA_CONTRACTS.md).

- Worldbuilding Codex и Codex host-механизмы не тождественны: первый использует Claude Code `.claude` commands/hooks; у Codex есть собственные `.agents/skills` и `AGENTS.md`. См. `HOST_COMPATIBILITY.md`.
- Ссылка master-plan на `wizzeh/skills/skills/specbio` проверена: это portable skill для Ellieworld, не универсальная библиотека или solver. Файлы `SKILL.md` и `references/constraints.md` доступны; проектные документы `phylogeny.md`, `naming-morphemes.md`, `mat-bestiary.md`, `ocean-ecology.md` в этом upstream-репозитории отсутствуют. Skill лицензирован GPL-3.0, поэтому его текст не скопирован в MIT SBS; сохранены ссылка и точные SHA.
- Старый `PLAN_specbio_worldcodex_integration.md` отсутствует в доступном целевом `main`; Plan 09 остаётся источником намерения выполнить world-agnostic refactor, но не заменяет проверку реального исходного проекта.
- Solver versions and commit pins, CI contract, schema registry and local-run policy are documented in architecture. Никаких scientific models не запускалось.
- GitHub Actions для PR завершились успешно: `CI` выполнил `tools/validate_repo.py` и 12 unit/fixture tests (`Ran 12 tests in 0.445s — OK`); `Validate result manifests` завершился с `PASS`, 0 manifests checked и 0 errors. Последние проверенные запуски: CI #5 (52479053975) и Validate result manifests #5 (52479053904).
- Эти проверки подтверждают структуру/контракты и валидатор пустого индекса; они не являются запуском научных solver-моделей или проверкой runtime-интеграции Codex/Claude.

## 9. Начальный запрос для нового чата

Скопировать в отдельный чат:

> Прочитай `PLAN_CREATE_Speculative_Biology_Skills.md` и только `PLAN_00_ARCHITECTURE_COMPATIBILITY_AND_DATA_CONTRACTS.md`. Проверь актуальное состояние репозиториев и upstream-документации. Выполняй только этот подготовительный этап. Ничего не моделируй и не начинай следующие стадии. Различай skill-host portability и совместимость численных библиотек. По завершении выдай handoff со схемами, `.github/workflows` design, точными SHA/версиями, локальными environment definitions, artifact policy, тестами и нерешёнными вопросами.