# PLAN_08_BIOGEOGRAPHY_AND_BIOME_REGISTRY

**Статус:** план работ, не реализация  
**Позиция в общей последовательности:** 08  
**Рабочая единица:** один отдельный чат/сессия  
**Master-plan:** [PLAN_CREATE_Speculative_Biology_Skills.md](../PLAN_CREATE_Speculative_Biology_Skills.md)

## 1. Цель

Объединить уже подготовленные геологические, географические, климатические, гидрологические и химические поля в пространственную модель доступных местообитаний, до начала создания организмов.

## 2. Зависимости и границы

**Предыдущие этапы:** Plans 04–07; climate and surface versions согласованы после возможных итераций.

**Входные данные:** FinalSurfaceMap, WorldClimateOutput, WorldHydrologyOutput, WorldGeochemistryOutput, PlanetaryBaseline, canonical grid and epochs.

**Навыки:** Codex `designing-worlds`, `writing-science`, `auditing-physics`; K-Dense `planetary-geologist`, `climatologist`, `hydrologist`, `astrobiologist`; GeoAI `terrain-hydrology`, `cartography-geoviz`, `geo-data-engineering`; Geoscience `xarray`.

**Программы и библиотеки:** QGIS/GDAL and GeoAI skills for overlay/QA, xarray/NetCDF/Zarr for gridded layers, GeoPackage/GeoJSON for polygons. Биом-классификатор выводит зоны из утверждённых climate, geology, hydrology and chemistry layers; не генерирует географию самостоятельно.

### В границах этого плана

1. Define distinction between biomes, ecoregions, abiotic habitat envelopes, geologic provinces and climate zones. Biome is not a taxon and must not be assigned only from latitude or temperature.
2. Create biome schema: ID/name, spatial mask/polygon, `grid_id`, epoch, area, elevation/depth, climate envelope, hydrologic state, substrate/lithology, chemical envelope, illumination/energy regime, pressure and planetary constraints.
3. Overlay/align terrain, bathymetry, lithology, climate means/variability, water bodies, drainage, chemistry and energy gradients on common grid. Quantify lost coverage and regridding uncertainty.
4. Identify transition zones and mosaics; represent uncertain boundaries as gradients/probability/confidence where possible rather than false sharp lines.
5. Model connectivity, fragmentation, refugia, corridors, barriers, isolated basins and migration pathways. Keep spatial topology separate from phylogenetic classification.
6. Generate abiotic habitat classes and potential ecological niches without populating them with organisms. For the same world, distinct epochs may have different biome masks.
7. Use Codex `designing-worlds` to add narrative/resource signatures only after physical and spatial attributes are established. Apply the provisional Plan 00 guardrail: do not introduce physical contradictions or force one paradox per biome; the full Generative Phenomena procedure is completed in Plan 12.
8. Export a compact WorldBiogeographyInput per region and references to high-resolution arrays; don't require Specbio to ingest every global field for each organism.
9. Create sample test: one region with complete climate/geology/water/chemistry fields, one with missing chemistry (should mark unknown), one with boundary uncertainty and one isolated habitat.

### Вне границ этого плана

- Не реализовывать следующие этапы «заодно».
- Не менять канонические параметры или чужие слои без явного авторского решения.
- Не считать экспертный skill численным решателем и не объявлять непроверенную интеграцию работающей.
- Не запускать дорогостоящую модель до проверки входной схемы, единиц, сетки и минимального теста.
- Не скрывать неизвестные параметры: использовать `unknown`, `hypothesis`, `derived`, `input` и другие согласованные статусы.

## 3. Ожидаемые результаты

Spatial biome/eco-region registry; per-biome environmental envelopes and masks; connectivity/barrier/corridor graph; `WorldBiogeographyInput` with source refs and epoch metadata.

## 4. Критерии завершения

Each biome is spatially locatable, environmentally specified, versioned and reproducible; missing inputs remain unknown; no organisms or phylogeny are generated prematurely.

## 5. Риски и контроль

Главный риск — классифицировать биомы по слишком малому числу переменных или несовместимым spatial grids. Все маски, координаты, epochs, resolution and units должны быть согласованы.

## 6. Пакет передачи следующему этапу

Plan 09 uses WorldBiogeographyInput schema and Ellieworld fixture to detach Specbio from hard-coded planetary constraints.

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

**GitHub:** Actions проверяет spatial registry schemas, CRS/grid alignment и небольшие overlay fixtures.
**Локальный run:** полные raster overlays, ecoregion segmentation и карта биомов планеты выполняются локально.
**Публикация:** коммитить biome registry metadata, index and summaries; большие spatial layers прикреплять к Release.


1. Прочитать master-plan и этот документ, затем изучить handoff предыдущего этапа.
2. Проверить текущее состояние рабочего репозитория, а не полагаться на старый transcript или старые commit SHA.
3. Перед применением инструмента перепроверить upstream версию, API, requirements, license и ограничения.
4. Работать только в рамках текущего плана. Не переходить к следующему этапу до выполнения критериев.
5. Сначала создать минимальный smoke test и проверить интерфейс. Не выдавать план/пример из документации за тест, выполненный в проекте.
6. Работать через отдельную stage branch и PR; не делать push, если GitHub account не имеет write-доступа. Не перезаписывать canon без явного разрешения автора.

## 8. Начальный запрос для нового чата

Скопировать в отдельный чат:

> Прочитай master-plan, этот план и handoff Plans 04–07. Построй только биогеографические зоны и biome registry. Используй физические поля и реальные карты, не назначай организмы. Не превращай климатические пояса или геологические единицы в таксоны. Включай ареал, связность, барьеры, неопределённость границ и эпоху.