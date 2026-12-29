# PLAN_13_INTEGRATION_TESTS_AND_RELEASE

**Статус:** план работ, не реализация  
**Позиция в общей последовательности:** 13  
**Рабочая единица:** один отдельный чат/сессия  
**Master-plan:** [PLAN_CREATE_Speculative_Biology_Skills.md](../PLAN_CREATE_Speculative_Biology_Skills.md)

## 1. Цель

Доказать, что независимые части проекта взаимодействуют как единая воспроизводимая цепочка, и зафиксировать выпуск без предположений о непроверенных интерфейсах.

## 2. Зависимости и границы

**Предыдущие этапы:** Plans 00–12; all required stage outputs and audit findings available.

**Входные данные:** All stage handoff bundles, skill/repo snapshots, output fixtures, current branch and uncommitted changes.

**Навыки:** Codex `verifying-completion`, `auditing-physics`, `auditing-canon`, `cross-checking`, `planning-worldbuilding`; selected domain skills for unresolved findings.

**Программы и библиотеки:** Repository test suite, JSON/YAML schemas, adapter fixtures, local solver environment definitions, GitHub Actions CI and release workflows. Полные научные расчёты выполняются локально; Actions выполняет только детерминированные лёгкие проверки.

### В границах этого плана

1. Freeze the candidate revisions of Codex, Specbio and external skill/tool references; record branch, commit SHA, package versions, lockfiles and licences.
2. Validate every data contract with JSON/YAML schema and minimal fixtures; validate units, grids, epochs, provenance and status enums.
3. Run staged tests for each solver interface: VPLanet output parsing; BurnMan profile generation; BurnMan-to-ASPECT ASCII import; ASPECT-to-surface adapter; terrain/landmask conversion; ExoPlaSim topomap/landmap import; Landlab component/grid compatibility; Discopt speciation validation; biome registry; Specbio input validation. Full numerical jobs execute locally and are referenced by run manifests.
4. Run an end-to-end small test system from star to one planet, a minimal map, climate/hydrology/geochemistry subset, one biome, one lineage and a small set of organisms. Full high-resolution simulations are run locally when needed for the chosen world; GitHub Actions does not run them.
5. Run existing Ellieworld data as a fixture to confirm no legacy constraints/phylogeny are lost. Compare before/after structured fields and prose references. **Evidence gate:** the public upstream Specbio skill does not contain its referenced phylogeny, naming lexicon, bestiary or full world/ecology documents. Use a full legacy regression only if the author supplies the canonical source or an approved export; until then, run only the explicitly documented partial constraints fixture and do not claim that legacy biology/phylogeny has been regression-tested.
6. Run a second world profile with significantly different gravity, star spectrum, rotation or solvent/atmosphere (as appropriate) to test absence of hard-coded Ellieworld or Earth defaults.
7. Check multi-star branch if used: fail closed or mark unsupported where current ExoPlaSim version cannot represent the forcing; never use a future feature as successful test.
8. Run spatial audit for grid seams, projection, surface/land fraction, topography units, hydrology closures, biome overlays and temporal consistency.
9. Run biological and classification audits for phylogeny, convergence, resource/energy budgets, environment tolerances and ecosystem network consistency.
10. Run Codex civilization derivation with checkpoints and ensure biology is imported once from Specbio, not regenerated.
11. Compile final documentation: architecture, tool compatibility, supported/unsupported interfaces, environment setup, usage order, per-stage prompts, troubleshooting and reproducibility instructions.
12. Release only files explicitly approved by the author. Do not commit/push or overwrite protected canon without explicit approval.

### Вне границ этого плана

- Не реализовывать следующие этапы «заодно».
- Не менять канонические параметры или чужие слои без явного авторского решения.
- Не считать экспертный skill численным решателем и не объявлять непроверенную интеграцию работающей.
- Не запускать дорогостоящую модель до проверки входной схемы, единиц, сетки и минимального теста.
- Не скрывать неизвестные параметры: использовать `unknown`, `hypothesis`, `derived`, `input` и другие согласованные статусы.

## 3. Ожидаемые результаты

Integration test report; reproducible fixture set; final tool/environment compatibility matrix; versioned master+child plans; release notes and unresolved limitations.

## 4. Критерии завершения

One small end-to-end workflow is reproducible; the documented Ellieworld fixture passes at its declared evidence scope (full legacy biology regression only when canonical source is available) and a second-world test passes; all local heavy runs have attached run manifests and checksums; any unrun task is honestly labeled; unsupported integrations are clearly documented.

## 5. Риски и контроль

Do not mark unexecuted tests as passed. Do not place full global 3D geodynamics/GCM jobs on GitHub-hosted Actions runners. A release must distinguish a functioning interface from a scientifically validated model and include links to local-run manifests/releases.

## 6. Пакет передачи следующему этапу

Project enters normal iterative world creation; every future world begins from Plan 01 and follows downstream plans with approved canonical inputs.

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

**GitHub:** выполнить `ci.yml`, `validate-results.yml` и сборку release package; CI artifacts содержат test logs, summary report и компактные fixtures.
**Локальные расчёты:** ASPECT, ExoPlaSim, большие VPLanet/BurnMan/Landlab/Discopt runs выполняются локально. Их `run-manifest.json` и checksums проверяются CI после добавления индекса/summary в репозиторий.
**Хранение:** Actions artifacts — временные outputs workflow; большие локальные bundles публикуются как GitHub Release assets (до 2 GiB на файл) с manifest/checksums.


1. Прочитать master-plan и этот документ, затем изучить handoff предыдущего этапа.
2. Проверить текущее состояние рабочего репозитория, а не полагаться на старый transcript или старые commit SHA.
3. Перед применением инструмента перепроверить upstream версию, API, requirements, license и ограничения.
4. Работать только в рамках текущего плана. Не переходить к следующему этапу до выполнения критериев.
5. Сначала создать минимальный smoke test и проверить интерфейс. Не выдавать план/пример из документации за тест, выполненный в проекте.
6. Работать через отдельную stage branch и PR; не делать push, если GitHub account не имеет write-доступа. Не перезаписывать canon без явного разрешения автора.

## 8. Начальный запрос для нового чата

Скопировать в отдельный чат:

> Прочитай master-plan, этот план и все stage handoffs. Выполняй только интеграционную проверку и оформление release. Проверяй реальные команды и фиксируй `NOT RUN`, если solver недоступен. Полные модели запускай локально; в Actions проверяй адаптеры, схемы и fixtures. Упакуй сводки и отчёты как Actions artifacts, а большие локальные результаты прикрепи как Release assets с manifest/checksums. Прогони маленький end-to-end fixture, Ellieworld fixture и второй независимый мир. Не создавай ложные PASS и не коммить/пушь без явного разрешения.
