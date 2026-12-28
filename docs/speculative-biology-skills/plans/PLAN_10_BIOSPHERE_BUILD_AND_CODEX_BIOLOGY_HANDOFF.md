# PLAN_10_BIOSPHERE_BUILD_AND_CODEX_BIOLOGY_HANDOFF

**Статус:** план работ, не реализация  
**Позиция в общей последовательности:** 10  
**Рабочая единица:** один отдельный чат/сессия  
**Master-plan:** [PLAN_CREATE_Speculative_Biology_Skills.md](../PLAN_CREATE_Speculative_Biology_Skills.md)

## 1. Цель

Создать биосферу как следствие планетарных и биогеографических ограничений: сначала филогения, затем организмы, взаимодействия и пространственные ареалы.

## 2. Зависимости и границы

**Предыдущие этапы:** Plans 08 and 09 completed; WorldBiogeographyInput and portable Specbio available.

**Входные данные:** PlanetaryBaseline, WorldBiogeographyInput, WorldGeochemistryOutput, classification registry, world profile and approved biological premises.

**Навыки:** World-agnostic Specbio; K-Dense `astrobiologist`, `biogeochemist`, `evolutionary-biologist`, `ecologist` where available; Codex `writing-science`, `auditing-physics`, `cross-checking`.

**Программы и библиотеки:** Specbio validators, phylogeny/ecology schemas, spatial registry, deterministic Python tooling created in this repository. Внешний population/ecosystem simulator в основной архитектуре не используется.

### В границах этого плана

1. Определить possible origin-of-life/biochemical premises and energy gradients from the actual world inputs. Mark unknowns and distinguish author canon from scientific hypothesis.
2. Construct root lineages and phylogenetic tree without importing Ellieworld ancestry or Earth taxonomy as mandatory. Each major split must have an explicit evolutionary or ecological rationale.
3. Build trait inheritance/toolkit matrix so organisms cannot gain unsupported anatomy, metabolism, sensory systems, biomaterials or reproductive mechanisms without an explicit innovation/convergence path.
4. Populate niches from WorldBiogeographyInput: producers/primary energy harvesters, consumers, decomposers, grazers, filter feeders, predators, parasites, symbionts and other roles only as supported by environment.
5. For each organism, produce structured record plus prose description: clade, habitat/biome ID, morphology, size/mass, metabolism, structure/biomaterials, sensory, locomotion, feeding, reproduction, lifecycle, ecology, selective pressures and trade-offs.
6. Validate physics (gravity, pressure, temperatures, solvent, chemistry, radiation/illumination), material availability, energy budget, carrying capacity and food-web closure at the appropriate precision.
7. Construct ecological networks: trophic links, competition, symbiosis, parasitism, ecosystem engineering, dispersal, population fragmentation and extinction vulnerabilities.
8. Assign species/lineage spatial distributions and habitat tolerance ranges. Distinguish confirmed range, potential habitat and unknown distribution; include epoch, grid and barriers.
9. Identify feedbacks to geosphere/atmosphere/ocean: biomineralisation, sediment production, chemical cycling, mat effects, soil formation or gas flux only where mechanistically supported. Send feedback to the appropriate planetary model owner rather than editing its canonical map directly.
10. Compile `WorldBiologyOutput` and send it to Codex. Codex should not rerun organism design inside `/civilization-build`.

### Вне границ этого плана

- Не реализовывать следующие этапы «заодно».
- Не менять канонические параметры или чужие слои без явного авторского решения.
- Не считать экспертный skill численным решателем и не объявлять непроверенную интеграцию работающей.
- Не запускать дорогостоящую модель до проверки входной схемы, единиц, сетки и минимального теста.
- Не скрывать неизвестные параметры: использовать `unknown`, `hypothesis`, `derived`, `input` и другие согласованные статусы.

## 3. Ожидаемые результаты

Phylogeny, organism registry, structured and prose organism profiles, ecological network, spatial species/lineage distributions, biological constraints, `WorldBiologyOutput`, feedback requests and unresolved hypotheses.

## 4. Критерии завершения

Every organism is phylogenetically placed, physically and chemically validated, ecologically connected and spatially located or explicitly unlocated; no hidden Earth/Ellieworld assumptions; output is parseable by Codex.

## 5. Риски и контроль

Do not optimize organisms solely for narrative novelty; preserve ecological feasibility. Do not treat all hypothetical metabolic pathways as established science. Biogeochemical feedback needs explicit process model.

## 6. Пакет передачи следующему этапу

Plan 11 receives approved biology, biological constraints, sensorium/communication limits, manipulation capabilities, population ecology and spatial ranges.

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

**GitHub:** Actions запускает deterministic validators, phylogeny/ecology schemas, biome-location checks и skill eval fixtures.
**Локальная работа:** объёмное построение организмов/экосистем выполняется в stage branch с сохранением provenance и ареалов; новые внешние simulators не добавлять.
**Публикация:** коммитить biology records, outputs и handoff, разделяя canon и hypotheses.


1. Прочитать master-plan и этот документ, затем изучить handoff предыдущего этапа.
2. Проверить текущее состояние рабочего репозитория, а не полагаться на старый transcript или старые commit SHA.
3. Перед применением инструмента перепроверить upstream версию, API, requirements, license и ограничения.
4. Работать только в рамках текущего плана. Не переходить к следующему этапу до выполнения критериев.
5. Сначала создать минимальный smoke test и проверить интерфейс. Не выдавать план/пример из документации за тест, выполненный в проекте.
6. Работать через отдельную stage branch и PR; не делать push, если GitHub account не имеет write-доступа. Не перезаписывать canon без явного разрешения автора.

## 8. Начальный запрос для нового чата

Скопировать в отдельный чат:

> Прочитай master-plan, этот план и handoff Plans 08–09. Создавай только биосферу по WorldBiogeographyInput и универсальному Specbio. Сначала согласуй базовую филогению и наследуемый набор признаков, затем организмы и экологию. Не переходи к cognition/culture; подготовь полный WorldBiologyOutput для Codex.