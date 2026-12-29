# PLAN_00_ARCHITECTURE_COMPATIBILITY_AND_DATA_CONTRACTS

**Статус:** DONE в stage branch / Draft PR #1; ещё не включён в main  
**Позиция в общей последовательности:** 00  
**Рабочая единица:** один отдельный чат/сессия  
**Master-plan:** [PLAN_CREATE_Speculative_Biology_Skills.md](../PLAN_CREATE_Speculative_Biology_Skills.md)

## 1. Цель

Зафиксировать техническую основу серии, skill-host compatibility, общие идентификаторы/metadata и межмодельные контракты до начала построения системы. Это метаэтап, а не первая научная модель мира.

## 2. Зависимости и границы

**Предыдущие этапы:** Нет. Это первый подготовительный план.

**Входные данные:** исторический план [`PLAN_specbio_worldcodex_integration.md`](../reference/PLAN_specbio_worldcodex_integration.md), новый master-plan, целевой репозиторий `Modik12345/Speculative-Biology-Skills-SBS-` (в `main` уже находятся LICENSE и комплект планов; реализация Plan 00 ведётся в stage branch / PR #1), upstream Worldbuilding Codex, Specbio skill и каталоги выбранных инструментов.

**Навыки:** Codex `planning-worldbuilding`, `interrogating-design`, `canon-rules`, `writing-science`, `verifying-completion`; K-Dense profiles использовать только для консультации по узким решениям. Geoscience `using-geoscience-skills` — только для маршрутизации выбранных геонаучных процедур.

**Программы и библиотеки:** Git/GitHub, GitHub Actions, GitHub CLI (`gh`), JSON Schema/Pydantic для контрактов, Markdown/YAML для metadata. Только проектирование CI и среды локальных расчётов; полноценные научные модели не запускать.

### Разделение источников Specbio и Ellieworld

Не смешивать три разных источника:

1. Исторический интеграционный план SBS — [`reference/PLAN_specbio_worldcodex_integration.md`](../reference/PLAN_specbio_worldcodex_integration.md), написан в рамках этой работы и сохранён как исторический документ.
2. Публичный upstream skill — [`wizzeh/skills/skills/specbio/SKILL.md`](https://github.com/wizzeh/skills/blob/c22571cddec23943a31f88e24ce0b7e0be3dd7c2/skills/specbio/SKILL.md) и его [`references/constraints.md`](https://github.com/wizzeh/skills/blob/c22571cddec23943a31f88e24ce0b7e0be3dd7c2/skills/specbio/references/constraints.md). Это Ellieworld-specific Agent Skill и краткая сводка физических ограничений, а не solver/API и не полный архив мира.
3. Исходные worldbuilding-данные Ellieworld, на которые ссылается skill: `phylogeny.md`, `naming-morphemes.md`, `mat-bestiary.md`, `ocean-ecology.md`, `ellieworld.md` и IR-photosynthesis design. Они отсутствуют в проверенном публичном дереве `wizzeh/skills`; их авторитетный источник пока не установлен.

**Ключевая трактовка:** Ellieworld — исходный мир/legacy case, связанный с существующим Specbio, а не отдельная обязательная программная зависимость. В Plan 00 достаточно зафиксировать источник, границу и лицензию. Отсутствие полного набора Ellieworld-материалов не блокирует архитектурные контракты Plan 00, но ограничивает полноту будущего регрессионного fixture и рефакторинга Plans 09–10. До получения канонических материалов допустим только явно `PARTIAL` fixture из опубликованного `constraints.md`; нельзя придумывать филогению, виды или экологические данные.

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

Реализация архитектурного этапа завершена в ветке `stage/00-architecture-compatibility-and-data-contracts`; PR #1 остаётся Draft и не смержен, `main` не изменялся. Критерии Plan 00 выполнены; статус `DONE` зафиксирован в [handoff](../../architecture/HANDOFFS/PLAN_00_ARCHITECTURE_COMPATIBILITY_AND_DATA_CONTRACTS.md).

- Worldbuilding Codex и Codex host-механизмы не тождественны: первый использует Claude Code `.claude` commands/hooks; у Codex есть собственные `.agents/skills` и `AGENTS.md`. См. `HOST_COMPATIBILITY.md`.
- Ellieworld — исходный мир, для которого написан upstream Specbio, а не отдельный solver или software dependency. Полные исходные документы мира, филогении и bestiary отсутствуют в проверенном публичном дереве upstream; это downstream input для Plans 09–10, а не blocker архитектурного Plan 00. Для них запрещено выдумывать отсутствующий canon.
- Ссылка master-plan на `wizzeh/skills/skills/specbio` проверена: это portable skill для Ellieworld, не универсальная библиотека или solver. Файлы `SKILL.md` и `references/constraints.md` доступны; проектные документы `phylogeny.md`, `naming-morphemes.md`, `mat-bestiary.md`, `ocean-ecology.md` в этом upstream-репозитории отсутствуют. Skill лицензирован GPL-3.0, поэтому его текст не скопирован в MIT SBS; сохранены ссылка и точные SHA.
- Исторический `PLAN_specbio_worldcodex_integration.md` восстановлен из сохранённых материалов автора и добавлен в этот stage branch по пути `docs/speculative-biology-skills/reference/PLAN_specbio_worldcodex_integration.md`; документ сохранён как исторический, с приоритетом новых планов при расхождении.
- Solver versions and commit pins, CI contract, schema registry and local-run policy are documented in architecture. Никаких scientific models не запускалось.
- GitHub Actions на обновлённом PR head `f459811cebb201645090caed04f719fd33f882fc` завершились успешно: CI run #12 выполнил `tools/validate_repo.py` и 12 unit/fixture tests (`Ran 12 tests in 0.516s — OK`); Validate result manifests run #12 завершился с `PASS`, 0 manifests checked и 0 errors. Run IDs: CI `52482139352`, Validate result manifests `52482139214`.
- Эти проверки подтверждают структуру/контракты и валидатор пустого индекса; они не являются запуском научных solver-моделей или проверкой runtime-интеграции Codex/Claude. Такие проверки остаются `NOT RUN` и не входят в критерии завершения архитектурного Plan 00: все ещё не реализованные solver adapters явно размечены как designed/unverified, а tag-triggered release не запускался, поскольку релиз не создавался.

## 9. Начальный запрос для нового чата

Скопировать в отдельный чат:

> Прочитай `PLAN_CREATE_Speculative_Biology_Skills.md` и только `PLAN_00_ARCHITECTURE_COMPATIBILITY_AND_DATA_CONTRACTS.md`. Проверь актуальное состояние репозиториев и upstream-документации. Выполняй только этот подготовительный этап. Ничего не моделируй и не начинай следующие стадии. Различай skill-host portability и совместимость численных библиотек. По завершении выдай handoff со схемами, `.github/workflows` design, точными SHA/версиями, локальными environment definitions, artifact policy, тестами и нерешёнными вопросами.