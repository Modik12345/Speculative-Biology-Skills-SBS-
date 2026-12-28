# PLAN_06_HYDROLOGY_AND_SURFACE_EVOLUTION

**Статус:** план работ, не реализация  
**Позиция в общей последовательности:** 06  
**Рабочая единица:** один отдельный чат/сессия  
**Master-plan:** [PLAN_CREATE_Speculative_Biology_Skills.md](../PLAN_CREATE_Speculative_Biology_Skills.md)

## 1. Цель

Использовать климатические forcing-поля для создания внутренне согласованных рек, водосборов, озёр, водных резервуаров и окончательного ландшафта.

## 2. Зависимости и границы

**Предыдущие этапы:** Plan 05; initial surface map and climate forcing available.

**Входные данные:** InitialSurfaceMap, WorldClimateOutput, sea-level/ice assumptions, geology/lithology, canonical grid and epoch.

**Навыки:** K-Dense `hydrologist`, `marine-geologist`, `planetary-geologist`, `geophysicist`; Geoscience `landlab`, `using-geoscience-skills`, `xarray`.

**Программы и библиотеки:** Landlab 2.12+ — единственный выбранный framework для flow routing, hydrology and surface evolution; `IcosphereGlobalGrid` — основная глобальная геометрия; QGIS/GDAL — валидация и визуальный QA. Полные прогоны выполняются локально.

### В границах этого плана

1. Выбрать гидрологическую representation: global planetary flow network on IcosphereGlobalGrid if supported by chosen Landlab components, or tiled/regional catchments with explicit boundary exchange. Validate at small scale first.
2. Подготовить runoff and water balance inputs from precipitation, evaporation, snow/ice melt, infiltration and surface storage. Не применять terrestrial rainfall-runoff parameterisation без адаптации к атмосфере/гравитации/жидкости планеты.
3. Вычислить flow directions, flow accumulation, drainage basins, channels, lakes/endoreic basins, estuaries and groundwater only if represented. Проверить закрытые бассейны и outlet continuity.
4. Рассчитать erosion, hillslope diffusion, sediment transport/deposition and coastline response компонентами Landlab. До запуска полной модели подтвердить поддержку каждого выбранного компонента на целевой grid. Если конкретная компонента не работает на IcosphereGlobalGrid, реализовать и протестировать адаптер/эквивалентный Landlab component; не подключать второй landscape engine.
5. Использовать tectonic uplift/subsidence from Plan 03 as time-dependent forcing через явно заданный и протестированный field adapter; не предполагать native coupling между ASPECT и Landlab.
6. Уточнить final terrain, bathymetry, shorelines, sediment/depositional units and drainage after climate forcing. If changes in topography/land fraction are significant, increment surface version and send a controlled rerun request to Plan 05.
7. Run water and sediment budget checks, route validation, polar/seam continuity, island/coast outlet cases, timestep stability and resolution sensitivity.
8. Export spatial water bodies, rivers, catchment IDs, flow fields, water residence/flow proxies where actually modeled, erosion/deposition and geological epoch changes.
9. Не симулировать динамическую океаническую циркуляцию автоматически из рек и ветров. Если нужны ocean currents, сформировать отдельный model-selection question and data boundary for the marine/ocean solver.

### Вне границ этого плана

- Не реализовывать следующие этапы «заодно».
- Не менять канонические параметры или чужие слои без явного авторского решения.
- Не считать экспертный skill численным решателем и не объявлять непроверенную интеграцию работающей.
- Не запускать дорогостоящую модель до проверки входной схемы, единиц, сетки и минимального теста.
- Не скрывать неизвестные параметры: использовать `unknown`, `hypothesis`, `derived`, `input` и другие согласованные статусы.

## 3. Ожидаемые результаты

`WorldHydrologyOutput`, `FinalSurfaceMap`, hydrology/sediment budget tests, map revision and possible climate rerun trigger.

## 4. Критерии завершения

Реки и озёра следуют потенциальному рельефу и water balance; глобальные/региональные стыки обработаны; выбранные Landlab components реально выполняются на выбранной сетке; surface data согласованы с климатом.

## 5. Риски и контроль

Landlab 2.12 requires NumPy ≥2.1. A global icosphere grid does not guarantee every component is supported on it; test selected modules and preserve grid topology/seam connectivity.

## 6. Пакет передачи следующему этапу

Plan 07 receives lithology, mineral phases, temperature/pressure, flow/water regions, sediments, fluids and hydrological epochs.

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

**GitHub:** Actions проверяет выбранные Landlab components на небольших Icosphere/routing fixtures, continuity checks и схемы output.
**Локальный run:** глобальную гидрологию, длительную erosion/deposition и высокое разрешение запускать локально в `env-landlab`.
**Публикация:** коммитить run manifest, water/sediment budget summaries и map indexes; большие raster/vector arrays прикреплять к Release.


1. Прочитать master-plan и этот документ, затем изучить handoff предыдущего этапа.
2. Проверить текущее состояние рабочего репозитория, а не полагаться на старый transcript или старые commit SHA.
3. Перед применением инструмента перепроверить upstream версию, API, requirements, license и ограничения.
4. Работать только в рамках текущего плана. Не переходить к следующему этапу до выполнения критериев.
5. Сначала создать минимальный smoke test и проверить интерфейс. Не выдавать план/пример из документации за тест, выполненный в проекте.
6. Работать через отдельную stage branch и PR; не делать push, если GitHub account не имеет write-доступа. Не перезаписывать canon без явного разрешения автора.

## 8. Начальный запрос для нового чата

Скопировать в отдельный чат:

> Прочитай master-plan, этот план и handoff Plan 05. Построй только гидрологию и поверхностную эволюцию из климатического forcing. Проверь выбранные Landlab components на целевой IcosphereGlobalGrid, явно протестируй ASPECT→Landlab forcing adapter и continuity/budget checks. Не подключай второй landscape engine и не моделируй биомы или жизнь.