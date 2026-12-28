# PLAN_05_ATMOSPHERE_CLIMATE_AND_OCEAN

**Статус:** план работ, не реализация  
**Позиция в общей последовательности:** 05  
**Рабочая единица:** один отдельный чат/сессия  
**Master-plan:** [PLAN_CREATE_Speculative_Biology_Skills.md](../PLAN_CREATE_Speculative_Biology_Skills.md)

## 1. Цель

Рассчитать climate forcing на утверждённой первичной поверхности, учитывая звёздное излучение, орбиту, вращение, атмосферу и возможные ocean boundary conditions.

## 2. Зависимости и границы

**Предыдущие этапы:** Plan 04; первичная поверхность и топография уже проверены.

**Входные данные:** StellarSystem, PlanetaryBaseline, InitialSurfaceMap, atmosphere composition/pressure/mass, rotation/obliquity, volatile inventory, target epoch.

**Навыки:** K-Dense `planetary-scientist`, `climatologist`, `hydrologist`, `marine-geologist`; Codex `auditing-physics`, `writing-science`. ExoPlaSim configuration and scientific documentation.

**Программы и библиотеки:** ExoPlaSim 3.4.2 — единственный выбранный пространственный GCM этого проекта. Полноценные климатические интеграции выполняются локально. Другой GCM и low-dimensional surrogate в основную архитектуру не добавляются.

### В границах этого плана

1. Зафиксировать atmospheric composition, pressure, mean molecular mass, gas constant, greenhouse/shortwave properties, clouds/aerosols, volatile/condensable inventory and their epistemic status.
2. Перевести stellar spectra/temporal forcing and orbital/rotation/obliquity into the inputs supported by selected climate model. Для multi-star системы оценить, может ли ExoPlaSim 3.4.x корректно представить forcing: multi-source light is roadmap for 4.0, not assume present support.
3. Зафиксировать ExoPlaSim как основной климатический решатель. До полноценного run проверить, что звёздный спектр, temporal forcing, atmosphere, gravity/radius, land mask и topography входят в поддерживаемую моделью область. Если необходимые граничные условия не поддерживаются, пометить scenario `BLOCKED` и запросить решение автора, а не подменять его упрощённой моделью.
4. Prepare gravity and radius from PlanetaryBaseline. Never pass all mineral-phase data from BurnMan; pass only supported model parameters.
5. Convert InitialSurfaceMap to model grid. For ExoPlaSim use landmap `.sra` and topomap geopotential `.sra` with matching dimensions and documented units. Test a flat-topography/known-gravity case before full terrain.
6. Choose ocean representation explicitly: aquaplanet, slab/mixed-layer or supported ocean/ice coupling. Do not promise dynamic 3D ocean circulation/currents unless selected model documentation and outputs verify it; otherwise mark as separate future subsystem.
7. Run climate smoke tests, then target equilibrium/transient/seasonal integrations appropriate to orbital period, atmosphere and available compute. Separate spin-up from analysis interval.
8. Export temperature, precipitation, winds, humidity, evaporation, radiative terms, surface fluxes, sea/ice coverage and model-supported ocean variables. Store time mean and variability, not only one annual average.
9. Check mass/energy budgets where feasible; compare with analytic radiative/energy-balance bounds calculated from the same declared stellar/atmospheric inputs; run sensitivity to atmospheric composition/cloud assumptions.
10. Prepare climate forcing fields for Plan 06, plus constraints for water phase stability and geochemical conditions for Plan 07.

### Вне границ этого плана

- Не реализовывать следующие этапы «заодно».
- Не менять канонические параметры или чужие слои без явного авторского решения.
- Не считать экспертный skill численным решателем и не объявлять непроверенную интеграцию работающей.
- Не запускать дорогостоящую модель до проверки входной схемы, единиц, сетки и минимального теста.
- Не скрывать неизвестные параметры: использовать `unknown`, `hypothesis`, `derived`, `input` и другие согласованные статусы.

## 3. Ожидаемые результаты

`WorldClimateOutput`: climate fields, variability/seasonality, run metadata, spin-up/averaging windows, ocean representation declaration, forcing assumptions, uncertainty and model limitations.

## 4. Критерии завершения

GCM runs with correct resolution and planet parameters; topography and surface files match model dimensions/units; forcing includes star/rotation; ocean scope is accurately stated; output fields are reproducible and ready for hydrology.

## 5. Риски и контроль

ExoPlaSim 3.x does not establish a general multi-star/N-body GCM forcing interface; if individual stellar spectra/phase-dependent illumination materially affect climate and cannot be represented, this scenario remains `BLOCKED`. `topomap` must contain geopotential, not elevation.

## 6. Пакет передачи следующему этапу

Plan 06 receives precipitation/runoff proxies, temperature, winds, evaporation, ice/sea levels, surface radiation/heat and relevant ocean boundary fields.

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

**GitHub:** Actions проверяет ExoPlaSim config schema, `.sra` landmap/topomap converter, geopotential units и parser на маленьких fixtures; GCM на runner не запускается.
**Локальный run:** полные климатические spin-up/transient integrations, resolution/parameter sensitivity выполнять локально. Записывать `exoplasim` version/build, compiler/MPI details, forcing configuration, grid, spin-up and averaging windows.
**Публикация:** коммитить manifest, климатические summary fields/plots и checksums; тяжёлые NetCDF outputs прикреплять к Release.


1. Прочитать master-plan и этот документ, затем изучить handoff предыдущего этапа.
2. Проверить текущее состояние рабочего репозитория, а не полагаться на старый transcript или старые commit SHA.
3. Перед применением инструмента перепроверить upstream версию, API, requirements, license и ограничения.
4. Работать только в рамках текущего плана. Не переходить к следующему этапу до выполнения критериев.
5. Сначала создать минимальный smoke test и проверить интерфейс. Не выдавать план/пример из документации за тест, выполненный в проекте.
6. Работать через отдельную stage branch и PR; не делать push, если GitHub account не имеет write-доступа. Не перезаписывать canon без явного разрешения автора.

## 8. Начальный запрос для нового чата

Скопировать в отдельный чат:

> Прочитай master-plan, этот план и handoff Plan 04 plus PlanetaryBaseline/StellarSystem. Выбери и настрой только climate workflow. Проверь actual ExoPlaSim docs and interfaces. Не выдумывай multi-star support для ExoPlaSim 3.4.x; явно укажи тип ocean model. Экспортируй климатические forcing для гидрологии и эрозии.