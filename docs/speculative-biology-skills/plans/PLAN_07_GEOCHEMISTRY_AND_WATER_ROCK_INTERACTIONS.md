# PLAN_07_GEOCHEMISTRY_AND_WATER_ROCK_INTERACTIONS

**Статус:** план работ, не реализация  
**Позиция в общей последовательности:** 07  
**Рабочая единица:** один отдельный чат/сессия  
**Master-plan:** [PLAN_CREATE_Speculative_Biology_Skills.md](../PLAN_CREATE_Speculative_Biology_Skills.md)

## 1. Цель

Преобразовать геологический субстрат, гидрологию и климатические условия в химически обоснованные среды, доступные для биогеографии и Specbio.

## 2. Зависимости и границы

**Предыдущие этапы:** Plans 02–06; mineralogy, final surface, water/hydrology and climate fields ready.

**Входные данные:** PlanetInteriorOutput/rock chemistry; lithology and sediment maps; WorldClimateOutput; WorldHydrologyOutput; fluid composition/solvent; gas/volatile boundary values.

**Навыки:** K-Dense `geochemist`, `petrologist`, `mineralogist`, `volcanologist`, `marine-geologist`; `biogeochemist` is reserved for Plan 10 biological feedback, not abiotic equilibrium stage. Geoscience `pyrolite` for compositional plots/classification and routing skill to pick suitable tools. Discopt `speciation-expert` for difficult equilibria.

**Программы и библиотеки:** Discopt Speciation 0.2.0 (Python ≥3.12, JAX backend requirements; skill is packaged under `src/discopt/speciation/skill/`); bundled PHREEQC-derived databases with documented applicability; Geoscience `pyrolite` for composition transforms/classification/plots; custom reaction constants/database only for reactions actually required by this world's chemistry.

### В границах этого плана

1. Разделить bulk rock composition, mineral assemblage, weathering products, dissolved aqueous species, gases and secondary precipitates. Не считать их одной таблицей composition.
2. Выбрать actual solvent and fluid chemistry. Discopt speciation assumes aqueous systems in its current documented implementation; for non-water solvents, exotic solvents, unknown ion systems or unparameterized chemistry do not claim support without custom validated thermodynamics.
3. Выбрать database and activity model only within its domain: `phreeqc.dat`, `pitzer.dat`, `llnl.dat`, `sit.dat`, `wateq4f_PWN.dat`. Например, `phreeqc.dat` ориентирована на существенно менее концентрированные растворы, а `pitzer.dat` лучше подходит для концентрированных brines/evaporites, но имеет более узкую element/redox coverage. Конкретные пределы T/P/ionic strength и состав поддерживаемых элементов обязательно перепроверить по текущему файлу базы и документации перед каждым расчётом; не переносить земные limits как универсальные alien-water constants.
4. For every calculation declare species, candidate solid/gas phases, total amounts, fixed reservoirs, T/P, pH/pe conditions, ionic strength and charge balance. If custom reactions/constants are added, provide source or explicitly mark them as hypotheses.
5. Run equilibria and validate convergence/residuals, present phases, saturation indices, pH, ionic strength and charge imbalance. If convergence fails, do not report a chemical result as canonical.
6. Сделать scenario calculations for representative water-rock environments: surface runoff, lake/closed basin, ocean water column/shore, groundwater/porous substrate, hydrothermal/volcanic fluids where supported.
7. Отделить equilibrium from kinetics and transport: Discopt does not automatically produce weathering rates, river advection, sediment transport or ocean mixing. If these rates are needed, propose a separate explicit process model or bounded approximation.
8. Use K-Dense petrologist/mineralogist/geochemist to critique phase choices, mass balance and redox assumptions. Use pyrolite for plots/normalizations/rock classification only with justified reference compositions; Earth primitive-mantle/chondrite normalization is not a universal alien reference.
9. Convert chemistry into spatial envelopes: element availability, pH/redox/salinity/ionic strength, mineral saturation, dissolved gases, toxic/reactive constraints, and uncertainty. Store per water body/substrate/epoch.
10. If a chemically derived flux should affect atmosphere/climate, define the intermediate process converting weathering/speciation into volatile/CO₂ flux or albedo/thermal property; pass only a variable supported by climate model and rerun as an explicit scenario. Never feed pH/species table directly to ExoPlaSim.

### Вне границ этого плана

- Не реализовывать следующие этапы «заодно».
- Не менять канонические параметры или чужие слои без явного авторского решения.
- Не считать экспертный skill численным решателем и не объявлять непроверенную интеграцию работающей.
- Не запускать дорогостоящую модель до проверки входной схемы, единиц, сетки и минимального теста.
- Не скрывать неизвестные параметры: использовать `unknown`, `hypothesis`, `derived`, `input` и другие согласованные статусы.

## 3. Ожидаемые результаты

`WorldGeochemistryOutput` per environment/epoch; reaction/data provenance; application-range and convergence reports; chemical habitat constraints; any approved atmosphere/climate feedback represented as an explicit derived flux with a checked conversion model.

## 4. Критерии завершения

Each result states database/activity model, domain, T/P, species/phases, convergence and limitations; no equilibrium output is misrepresented as kinetic or transported; unknown alien chemistry remains hypothesis/unknown.

## 5. Риски и контроль

Discopt package requires Python ≥3.12 and JAX support; bundled databases are Earth-origin and bounded. Skill installer is Claude-specific even though Python API can run independently.

## 6. Пакет передачи следующему этапу

Plan 08 receives spatial chemical constraints with the final map and climate/hydrology layers.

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

**GitHub:** Actions запускает небольшие Discopt equilibrium fixtures, проверяет convergence/status fields и реакционные схемы.
**Локальный run:** parameter sweeps, uncertainty bounds и world-specific reaction databases рассчитывать локально в `env-discopt`.
**Публикация:** в Git хранить reaction provenance, manifests и компактные таблицы; крупные sweep outputs прикреплять к Release.


1. Прочитать master-plan и этот документ, затем изучить handoff предыдущего этапа.
2. Проверить текущее состояние рабочего репозитория, а не полагаться на старый transcript или старые commit SHA.
3. Перед применением инструмента перепроверить upstream версию, API, requirements, license и ограничения.
4. Работать только в рамках текущего плана. Не переходить к следующему этапу до выполнения критериев.
5. Сначала создать минимальный smoke test и проверить интерфейс. Не выдавать план/пример из документации за тест, выполненный в проекте.
6. Работать через отдельную stage branch и PR; не делать push, если GitHub account не имеет write-доступа. Не перезаписывать canon без явного разрешения автора.

## 8. Начальный запрос для нового чата

Скопировать в отдельный чат:

> Прочитай master-plan, этот план и handoff Plan 06. Построй только геохимический слой и водно-породные химические сценарии. Проверь актуальную Discopt API/database scope, Python/JAX requirements and exact skill location/installation method. Не путай equilibrium с kinetics; не передавай raw pH/speciation в ExoPlaSim; не придумывай отсутствующие константы.