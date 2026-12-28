# PLAN_11_COGNITION_CULTURE_AND_CIVILIZATION

**Статус:** план работ, не реализация  
**Позиция в общей последовательности:** 11  
**Рабочая единица:** один отдельный чат/сессия  
**Master-plan:** [PLAN_CREATE_Speculative_Biology_Skills.md](../PLAN_CREATE_Speculative_Biology_Skills.md)

## 1. Цель

Продолжить деривационную цепочку Worldbuilding Codex строго от утверждённой биологии и реальных географических/ресурсных ограничений.

## 2. Зависимости и границы

**Предыдущие этапы:** Plan 10; WorldBiologyOutput accepted by author.

**Входные данные:** WorldBiologyOutput, PlanetaryBaseline, finalized biogeography/geography, resources/energy/material distributions, communication media and mobility networks.

**Навыки:** Codex `/civilization-build`, `deriving-social-systems`, `writing-science`, `writing-worldbuilding`, `auditing-human-assumptions`, `auditing-canon`, `cross-checking`, `interrogating-design`. K-Dense cognitive/ecology profiles if useful.

**Программы и библиотеки:** Worldbuilding Codex native commands/hooks in supported Claude Code runtime; if another host is used, invoke the corresponding adapter. No new planetary solver by default.

### В границах этого плана

1. Update civilization-build so Planet is a completed chain of stellar system → planet → geophysics/geography/climate/hydrology/geochemistry → biogeography, not a vague paragraph that silently assumes all these systems.
2. Import WorldBiologyOutput as the only approved biological base for cognition derivation. Do not regenerate species anatomy/metabolism/phylogeny within civilization step.
3. Derive sensory salience, information processing, memory, spatial cognition, temporal perception, and conceptual affordances from the actual sensory/cognitive biology and environment.
4. Derive communication from the biological communication channels, physical propagation medium, noise, range, energy cost and available infrastructure. Keep Codex communication-media classes separate from phylogenetic taxonomy.
5. Use landscape and resource maps to derive isolation, migration/contact, territoriality, travel, settlement possibilities and resource bottlenecks. Terrain and hydrology must be referenced by IDs/regions from planet layer.
6. Use `deriving-social-systems` for coordination structures; derive functional institutions rather than filling human institution templates. Include negative derivation: what familiar structures are not expected and why.
7. Derive culture and technology only after cognition/social constraints; include material availability and energy sources. Avoid claiming iron/steel/agriculture/cities by default.
8. Continue Language → Science → History with checkpoints, preserving Codex's rule that no downstream layer is approved before the prior one.
9. Run `auditing-human-assumptions`, canon audit and cross-checking. Biological change requests go back to Specbio/biology stage rather than silently editing organism rules.

### Вне границ этого плана

- Не реализовывать следующие этапы «заодно».
- Не менять канонические параметры или чужие слои без явного авторского решения.
- Не считать экспертный skill численным решателем и не объявлять непроверенную интеграцию работающей.
- Не запускать дорогостоящую модель до проверки входной схемы, единиц, сетки и минимального теста.
- Не скрывать неизвестные параметры: использовать `unknown`, `hypothesis`, `derived`, `input` и другие согласованные статусы.

## 3. Ожидаемые результаты

Approved cognition, communication, coordination/social system, culture, technology, language, science and history artifacts; traceability to WorldBiologyOutput and spatial map IDs; audit report.

## 4. Критерии завершения

Each layer has an explicit derivation chain and checkpoint; no biology is regenerated; geographic causes are referenced correctly; human defaults are audited.

## 5. Риски и контроль

Avoid treating geography as deterministic of culture; maintain multiple possible outcomes under the same constraints. Do not use environmental correlation as sole explanation.

## 6. Пакет передачи следующему этапу

Plan 12 checks generative phenomena and cross-domain consistency across all completed layers.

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

**GitHub:** Actions проверяет структурные схемы, ссылки на biology/world records и canon/audit checks, не выполняя автономные записи в `main`.
**Локальная работа:** сложные derivation sessions ведутся в feature/stage branch; результаты фиксируются в markdown/YAML, а решения автора отмечаются отдельно.
**Публикация:** PR включает handoff и список подтверждённых канонических решений.


1. Прочитать master-plan и этот документ, затем изучить handoff предыдущего этапа.
2. Проверить текущее состояние рабочего репозитория, а не полагаться на старый transcript или старые commit SHA.
3. Перед применением инструмента перепроверить upstream версию, API, requirements, license и ограничения.
4. Работать только в рамках текущего плана. Не переходить к следующему этапу до выполнения критериев.
5. Сначала создать минимальный smoke test и проверить интерфейс. Не выдавать план/пример из документации за тест, выполненный в проекте.
6. Работать через отдельную stage branch и PR; не делать push, если GitHub account не имеет write-доступа. Не перезаписывать canon без явного разрешения автора.

## 8. Начальный запрос для нового чата

Скопировать в отдельный чат:

> Прочитай master-plan, этот план и handoff Plan 10. Работай только в Codex chain Cognition → Culture → Technology → Language → Science → History, используя утверждённый WorldBiologyOutput и реальные spatial/resource constraints. Не переписывай биологию и не выдумывай карту. Сохраняй checkpoints и проводи human-assumption audit.
