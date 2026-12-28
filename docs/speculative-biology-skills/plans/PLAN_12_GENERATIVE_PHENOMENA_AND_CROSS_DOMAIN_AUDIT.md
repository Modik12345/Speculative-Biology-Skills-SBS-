# PLAN_12_GENERATIVE_PHENOMENA_AND_CROSS_DOMAIN_AUDIT

**Статус:** план работ, не реализация  
**Позиция в общей последовательности:** 12  
**Рабочая единица:** один отдельный чат/сессия  
**Master-plan:** [PLAN_CREATE_Speculative_Biology_Skills.md](../PLAN_CREATE_Speculative_Biology_Skills.md)

## 1. Цель

Заменить требование `one paradox per biome` на опциональные научно допустимые явления и провести согласование классификаций между биологией, средами, географией и социальными системами.

## 2. Зависимости и границы

**Предыдущие этапы:** Plan 08 classification baseline; Plans 10–11 have accepted biology/civilization artifacts. Can be run earlier for Codex policy update, but final audit needs all layers.

**Входные данные:** Codex designing-worlds and auditing skills; classification registry; planetary and biological outputs; biome registry; cognition/communication classes.

**Навыки:** Codex `designing-worlds`, `auditing-physics`, `interrogating-design`, `writing-science`, `canon-rules`, `auditing-canon`, `cross-checking`; K-Dense domain profiles according to phenomenon.

**Программы и библиотеки:** Structured markdown/YAML registry; science-model tools only when a specific mechanism needs verification. No generic anomaly generator.

### В границах этого плана

1. Replace `Contradiction Injection — one paradox per biome` with optional Generative Phenomenon / Generative Anomaly instruction. A phenomenon is never permission to violate established physics/chemistry/biology.
2. Distinguish a real observed in-world effect with open mechanism from a rare but physically possible event. Add status values OBSERVED, MECHANISM_OPEN, HYPOTHESIS, RARE_EVENT, IN_WORLD_UNEXPLAINED, DISPROVEN as suitable.
3. For each phenomenon record observable effect, conditions, scale, what laws/constraints it respects, hypotheses, distinguishing tests, rarity/probability logic if relevant, knowledge state of inhabitants and author, provenance and confidence.
4. Check that extremely rare event estimates include event mechanism, probability per trial, opportunity count, timescale and expected frequency; a nonzero mathematical probability alone is insufficient.
5. Finalize classification registry: phylogeny/inherited traits and cross-cutting functional/ecological/environmental/cognitive labels are separate linked dimensions. No convergence is false ancestry.
6. Map Codex communication-medium categories to environmental/physical signal descriptors; do not place them as organism taxa. Attach to biological sensory/communication profiles by ID.
7. Run cross-domain audit: mass/radius/g, star flux, interior profile, tectonics chronology, topography/hydrology, atmosphere/climate, chemistry, biome constraints, organism traits, sensory/communication, society and history.
8. Create findings rather than silently fixing cross-layer contradictions. Assign each finding to its true owner; an upstream error must be fixed upstream and downstream artifacts regenerated/versioned.
9. Ensure anomalies are optional: do not create one per biome if no compelling phenomenon exists.

### Вне границ этого плана

- Не реализовывать следующие этапы «заодно».
- Не менять канонические параметры или чужие слои без явного авторского решения.
- Не считать экспертный skill численным решателем и не объявлять непроверенную интеграцию работающей.
- Не запускать дорогостоящую модель до проверки входной схемы, единиц, сетки и минимального теста.
- Не скрывать неизвестные параметры: использовать `unknown`, `hypothesis`, `derived`, `input` и другие согласованные статусы.

## 3. Ожидаемые результаты

GenerativePhenomenon registry and authoring policy; finalized classification registry; cross-domain findings with owners; updated audit checklists.

## 4. Критерии завершения

No required physical paradoxes remain; all phenomenon states distinguish observation from mechanism; classifications do not conflate taxa and functions; blockers are traceable to owning stage.

## 5. Риски и контроль

An unexplained effect is not automatically plausible; rare event is not a loophole; the agent must not promote hypotheses into canon unilaterally.

## 6. Пакет передачи следующему этапу

Plan 13 receives completed system and all audit findings, then runs end-to-end regression and release process.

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

**GitHub:** Actions проверяет явления и классификационные records по schemas, provenance и cross-domain fixtures.
**Локальная работа:** научная проверка конкретного механизма использует уже закреплённые инструменты соответствующего этапа; новые solver dependencies не добавляются ради одного явления.
**Публикация:** audit findings и решения автора фиксируются в Git через PR.


1. Прочитать master-plan и этот план, затем изучить handoff предыдущего этапа.
2. Проверить текущее состояние рабочего репозитория, а не полагаться на старый transcript или старые commit SHA.
3. Перед применением инструмента перепроверить upstream версию, API, requirements, license и ограничения.
4. Работать только в рамках текущего плана. Не переходить к следующему этапу до выполнения критериев.
5. Сначала создать минимальный smoke test и проверить интерфейс. Не выдавать план/пример из документации за тест, выполненный в проекте.
6. Работать через отдельную stage branch и PR; не делать push, если GitHub account не имеет write-доступа. Не перезаписывать canon без явного разрешения автора.

## 8. Начальный запрос для нового чата

Скопировать в отдельный чат:

> Прочитай master-plan, этот план и handoff Plans 08–11. Исправь только генеративные явления, классификационный registry и сквозные аудиты. Не создавай искусственный парадокс для каждого биома. Разделяй наблюдение, открытый механизм, гипотезу и редкое событие. Не исправляй канон без author approval.
