# PLAN_04_INITIAL_SURFACE_GEOLOGY_AND_GEOGRAPHY

**Статус:** план работ, не реализация  
**Позиция в общей последовательности:** 04  
**Рабочая единица:** один отдельный чат/сессия  
**Master-plan:** [PLAN_CREATE_Speculative_Biology_Skills.md](../PLAN_CREATE_Speculative_Biology_Skills.md)

## 1. Цель

Преобразовать геодинамическую историю в первичную физическую поверхность планеты — такую, которой достаточно для первого климатического прогона.

## 2. Зависимости и границы

**Предыдущие этапы:** Plan 03; если ASPECT не использовался, должна быть авторски утверждённая альтернативная геологическая/terrain scenario.

**Входные данные:** GeodynamicOutput, tectonic chronology, PlanetaryBaseline, crust/lithology assumptions and canonical grid.

**Навыки:** K-Dense `planetary-geologist`, `marine-geologist`, `volcanologist`, `petrologist`; Geoscience `xarray`; GeoAI `geo-data-engineering`, `cartography-geoviz`.

**Программы и библиотеки:** QGIS + GDAL/pyproj/rasterio/GeoPandas/xarray для сборки и QA поверхности; ASPECT outputs из Plan 03 как исходный физический сигнал. Landlab surface process modelling выполняется только в Plan 06 после появления климатического forcing.

### В границах этого плана

1. Выбрать canonical surface grid: body-fixed lat/lon, icosphere/quasi-spherical grid, cube-sphere or compatible hybrid. Описать poles, seams, coordinate orientation, central meridian, datum and regridding rules.
2. Собрать initial elevation/bathymetry from allowed sources: crustal structure, tectonic uplift/subsidence, volcanic provinces, impact structures if relevant, volcanic/sedimentary units and sea-level reference. ASPECT dynamic topography использовать как вклад, а не как единственный DEM.
3. Сформировать land/sea mask, coastlines, continental shelves, ocean basins, major tectonic provinces, crustal type and initial lithologic map. Для water inventory и sea level нужны явные assumptions.
4. На основе ASPECT outputs сформировать единый планетарный body-fixed grid, elevation/dynamic-topography layer, bathymetry constraints, land/sea mask и geological units; не считать dynamic topography автоматической DEM без преобразования и проверки.
5. Провести геологическую интерпретацию крупных областей: lithosphere/crustal type, volcanic/plutonic/sedimentary/metamorphic units only where supported by model inputs and history; неизвестные площади оставить как `unknown`.
6. Сохранить границы крупных геоструктур, побережья, шельфы и бассейны в согласованных vector/raster layers; QGIS использовать для инспекции и cartographic QA, а GDAL/pyproj/rasterio/xarray — для повторяемых преобразований.
7. Prepare ExoPlaSim map exports after target model resolution is selected: landmask `.sra` and geopotential `.sra` topography. Convert elevation to geopotential using model-consistent gravity and documented units/conventions; include landmask where required.
9. Проверить area preservation, land fraction, topography extrema, bathymetry, no NaNs/holes, coordinate continuity at wrap/poles, and layer alignment.

### Вне границ этого плана

- Не реализовывать следующие этапы «заодно».
- Не менять канонические параметры или чужие слои без явного авторского решения.
- Не считать экспертный skill численным решателем и не объявлять непроверенную интеграцию работающей.
- Не запускать дорогостоящую модель до проверки входной схемы, единиц, сетки и минимального теста.
- Не скрывать неизвестные параметры: использовать `unknown`, `hypothesis`, `derived`, `input` и другие согласованные статусы.

## 3. Ожидаемые результаты

`InitialSurfaceMap`: elevation, bathymetry, land/sea mask, lithology/tectonic units, shelves/basins, map grid metadata, surface epoch, ExoPlaSim landmap/topomap files and GIS QA report.

## 4. Критерии завершения

Климатическая модель может прочитать landmask/topography на своей сетке; величина topomap соответствует geopotential а не elevation; геологические units согласованы с tectonic history; уровень достоверности каждого map layer прозрачен.

## 5. Риски и контроль

ASPECT dynamic topography is not automatically a surface-elevation raster; all transformations must preserve sign, units, body radius, grid geometry and epoch. ExoPlaSim geopotential input must not be confused with elevation in metres.

## 6. Пакет передачи следующему этапу

Plan 05 получает initial land/sea mask, topographic geopotential, surface albedo/material assumptions, radius/gravity and tectonic context.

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

**GitHub:** Actions проверяет grid/CRS metadata, конвертеры и небольшие raster fixtures.
**Локальный run:** большие планетарные rasters, QGIS inspection и картографические экспорты выполнять локально. Сохранять исходные ASPECT references и версии конвертации.
**Публикация:** в Git — schemas, map index, selected overview and manifest; большие raster stacks — как release bundle.


1. Прочитать master-plan и этот документ, затем изучить handoff предыдущего этапа.
2. Проверить текущее состояние рабочего репозитория, а не полагаться на старый transcript или старые commit SHA.
3. Перед применением инструмента перепроверить upstream версию, API, requirements, license и ограничения.
4. Работать только в рамках текущего плана. Не переходить к следующему этапу до выполнения критериев.
5. Сначала создать минимальный smoke test и проверить интерфейс. Не выдавать план/пример из документации за тест, выполненный в проекте.
6. Работать через отдельную stage branch и PR; не делать push, если GitHub account не имеет write-доступа. Не перезаписывать canon без явного разрешения автора.

## 8. Начальный запрос для нового чата

Скопировать в отдельный чат:

> Прочитай master-plan, этот план и handoff Plan 03. Построй только первичную карту поверхности для первого климатического прогона. Не создавай реки/финальные водосборы до появления климатических осадков. Проверь ExoPlaSim landmap/topomap interface and geopotential units, если ExoPlaSim выбран. Не используй процедурные/упрощённые world map generators и не подменяй ими результаты ASPECT.