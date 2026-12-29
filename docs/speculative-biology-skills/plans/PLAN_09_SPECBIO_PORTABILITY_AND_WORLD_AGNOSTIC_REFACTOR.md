# PLAN_09_SPECBIO_PORTABILITY_AND_WORLD_AGNOSTIC_REFACTOR

**Статус:** план работ, не реализация  
**Позиция в общей последовательности:** 09  
**Рабочая единица:** один отдельный чат/сессия  
**Master-plan:** [PLAN_CREATE_Speculative_Biology_Skills.md](../PLAN_CREATE_Speculative_Biology_Skills.md)

## 1. Цель

Преобразовать текущий Ellieworld-centric Specbio в переносимый biological skill, сохранив существующий мир как regression fixture/example.

## 2. Зависимости и границы

**Предыдущие этапы:** Plans 00 and 08; data contracts and WorldBiogeographyInput agreed.

**Входные данные:** Current Specbio SKILL.md, constraints.md, phylogeny/naming/bestiary/ocean ecology docs where accessible; WorldBiogeographyInput schema; classification registry baseline.

### Ellieworld source availability

The public upstream `wizzeh/skills/skills/specbio` contains the Specbio instructions and the condensed `references/constraints.md`, but not the linked canonical files `phylogeny.md`, `naming-morphemes.md`, `mat-bestiary.md`, `ocean-ecology.md`, `ellieworld.md` or the IR-photosynthesis design. No authoritative public Ellieworld source repository has been identified in the checked material. Do not treat `wizzeh/skills` as the complete world project, and do not infer missing organisms, clades, names or ecology.

The `constraints.md` facts may be preserved as a **partial Ellieworld profile/fixture**. The full legacy fixture and a claim that existing biology has been preserved require canonical project files or an author-approved export. If those remain unavailable, complete the world-agnostic input/skill architecture where possible, record legacy migration coverage as `PARTIAL`, preserve all actually available source material, and leave the missing canon as an explicit author input rather than inventing it.

**Навыки:** Specbio skill itself; Codex `writing-science`, `auditing-physics`, `interrogating-design`, `canon-rules`, `cross-checking`; K-Dense `astrobiologist`, `biogeochemist`.

**Программы и библиотеки:** Agent Skills format (`SKILL.md`) with canonical Codex location `.agents/skills/<skill-id>/`; host adapters only for explicitly supported agent environments. Schema/validation tooling from Plan 00. Avoid additional biology runtime packages unless required by a defined output contract.

### В границах этого плана

1. Inventory all hardcoded Ellieworld facts in Specbio SKILL.md, constraints, templates, naming system and validation checks. Mark each as planetary parameter, chemistry, ecology, taxonomic convention, style rule or workflow rule.
2. Move fixed parameters (1.95g, tidal locking, IR-only illumination, atmospheric composition/pressure, ocean structure, mineral constraints, heat-pipe tectonics, etc.) into an Ellieworld-specific world profile/fixture; do not delete the data.
3. Replace compulsory Ellieworld reference paths with world-profile manifest and WorldBiogeographyInput link. Make phylogeny/naming/bestiary documents optional project resources, not global prerequisites.
4. Define generic output schema for organism, lineage, ecological interaction, environment tolerance, areal range, confidence and derivation reference. Keep polished prose profile but make structured metadata explicit.
5. Keep the existing workflow: niche → phylogenetic placement → organism design → naming → constraint validation → evolutionary critique. Replace static Earth/Ellieworld checks with validators against selected world input.
6. Preserve the core Specbio rule that each organism belongs to a phylogenetic lineage and cannot invent capabilities not supported by inherited toolkit unless convergence is justified.
7. Create a validation mode for partial world inputs: distinguish not required, unknown but proceedable, and mandatory parameter missing. Never silently substitute Earth or Ellieworld defaults.
8. Make `.agents/skills/speculative-biology/` the canonical repo-local package for Codex/OpenAI Agent Skills. Preserve compatibility with the current Claude Code-based Specbio/Codex workflow through a generated or explicitly maintained `.claude/skills/` adapter derived from the same source; test discovery and behavior in both hosts. Do not copy Claude-only hooks or commands into the portable skill body.
9. Add Ellieworld fixture test and at least one radically different world input test. Verify no hardcoded Ellieworld value leaks into the second world.
10. Document backward compatibility/migration: how old Ellieworld organism records are interpreted and whether new fields may be absent.
### Вне границ этого плана

- Не реализовывать следующие этапы «заодно».
- Не менять канонические параметры или чужие слои без явного авторского решения.
- Не считать экспертный skill численным решателем и не объявлять непроверенную интеграцию работающей.
- Не запускать дорогостоящую модель до проверки входной схемы, единиц, сетки и минимального теста.
- Не скрывать неизвестные параметры: использовать `unknown`, `hypothesis`, `derived`, `input` и другие согласованные статусы.

## 3. Ожидаемые результаты

World-agnostic Specbio skill; Ellieworld profile/fixture preserved; organism/lineage schema; host compatibility notes; migration and regression tests.

## 4. Критерии завершения

Skill can process both Ellieworld and a different world without hidden defaults; old Ellieworld biology remains representable; all constraints trace to an explicit profile or biological rule.

## 5. Риски и контроль

Do not destroy Ellieworld-specific phylogeny/naming material. Do not promise portability of Claude slash commands/hooks merely because the body is Markdown.

## 6. Пакет передачи следующему этапу

Plan 10 receives validated world input, universal Specbio workflow, taxonomy and organism output schema.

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

**GitHub:** Actions проверяет Agent Skill frontmatter, triggers, references, required paths, schema and portable packaging.
**Локальная работа:** рефакторинг Specbio, cross-world evals и host-adapter checks выполняются в клоне репозитория; не требуется устанавливать научные solvers.
**Публикация:** skills и eval fixtures коммитятся через PR после успешного CI.


1. Прочитать master-plan и этот документ, затем изучить handoff предыдущего этапа.
2. Проверить текущее состояние рабочего репозитория, а не полагаться на старый transcript или старые commit SHA.
3. Перед применением инструмента перепроверить upstream версию, API, requirements, license и ограничения.
4. Работать только в рамках текущего плана. Не переходить к следующему этапу до выполнения критериев.
5. Сначала создать минимальный smoke test и проверить интерфейс. Не выдавать план/пример из документации за тест, выполненный в проекте.
6. Работать через отдельную stage branch и PR; не делать push, если GitHub account не имеет write-доступа. Не перезаписывать canon без явного разрешения автора.

## 8. Начальный запрос для нового чата

Скопировать в отдельный чат:

> Прочитай master-plan, этот план и handoff Plan 08. Изучи actual Specbio files before editing. Выполни только world-agnostic refactor and host compatibility adaptation. Сохрани Ellieworld as a fixture; не удаляй существующие данные, не создавай новую биосферу и не переходи к Codex civilizations. Проверь тесты на Ellieworld и отдельном world profile.