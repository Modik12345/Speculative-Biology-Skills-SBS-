# PLAN_03_GEODYNAMICS_TECTONICS_AND_GEOLOGICAL_HISTORY

**Статус:** план работ, не реализация  
**Позиция в общей последовательности:** 03  
**Рабочая единица:** один отдельный чат/сессия  
**Master-plan:** [PLAN_CREATE_Speculative_Biology_Skills.md](../PLAN_CREATE_Speculative_Biology_Skills.md)

## 1. Цель

Получить модель эволюции мантии/литосферы и тектонических режимов, используя согласованный внутренний профиль, а не назначать тектонику только по названию планеты.

## 2. Зависимости и границы

**Предыдущие этапы:** Plan 02 completed; ASPECT-ready reference profile exists.

**Входные данные:** PlanetaryBaseline, PlanetInteriorOutput, thermal history, crust/lithosphere assumptions, chosen time epochs.

**Навыки:** K-Dense `planetary-scientist`, `planetary-geologist`, `geophysicist`, `petrologist`, `volcanologist`; Codex `auditing-physics`, `writing-science`, `planning-worldbuilding`.

**Программы и библиотеки:** ASPECT 3.1.0 — единственный геодинамический solver; BurnMan reference profile из Plan 02; VPLanet thermal history из Plan 01 через зафиксированные boundary constraints. Полноценные модели ASPECT запускаются локально.

### В границах этого плана

1. Выбрать постановку геодинамики: 2D spherical shell as smallest verified coupling baseline or 3D spherical shell only after separate configuration validation. Документировать approximation, resolution, rheology and boundary conditions.
2. Подготовить ASPECT `.prm` from PlanetInteriorOutput; import BurnMan ASCII profile through the documented `ascii reference profile`/ASCII data plugins. Reproduce sample case before altering composition.
3. Сформировать rheology, viscosity profile, thermal expansion, conductivity/cp etc with traceable provenance. Разделить calibrated assumptions, generic assumptions and unknown alien material behavior.
4. Выбрать tectonic regime scenario from heat budget, mantle viscosity, lithosphere strength, surface temperature and water/volatile state. Возможные regimes описывать как hypotheses до проверки.
5. Не импортировать земные plate rotations как историю чужой планеты. Тектонический режим, скорость движения литосферы, границы плит и начальные условия формировать внутри ASPECT постановки на основании выбранной реологии/режима планеты; любое искусственное ограничение движения плит должно быть обозначено как boundary condition, а не как геологическое наблюдение.
6. Вычислить временную последовательность mantle flow, thermal anomalies, subduction/upwelling/plumes/overturn if present, lithosphere deformation and dynamic topography. Не выводить features, отсутствующие в постановке.
7. Постобработать geoid/dynamic topography/vertical displacement и различить dynamic topography от absolute crustal elevation.
8. Сформировать geological event chronology: tectonic episodes, magmatism, crust generation/recycling, rifting/orogeny/volcanism, phase changes — только если они следуют из результата/сценария.
9. Провести sensitivity/uncertainty runs по ключевым rheology, viscosity, thermal and boundary parameters. Для дорогих расчётов ограничиться тестовой конфигурацией, пока pipeline не подтверждён.
10. Подготовить ASPECT-to-surface data contract с coordinate transform, timestamps, fields and metadata; не создавать окончательную речную сеть или климат.

### Вне границ этого плана

- Не реализовывать следующие этапы «заодно».
- Не менять канонические параметры или чужие слои без явного авторского решения.
- Не считать экспертный skill численным решателем и не объявлять непроверенную интеграцию работающей.
- Не запускать дорогостоящую модель до проверки входной схемы, единиц, сетки и минимального теста.
- Не скрывать неизвестные параметры: использовать `unknown`, `hypothesis`, `derived`, `input` и другие согласованные статусы.

## 3. Ожидаемые результаты

`GeodynamicOutput` с solver version, domain, meshes, P/T/velocity and composition fields; dynamic topography/geoid time series; tectonic history; crust/lithosphere scenario; uncertainty/limitations report.

## 4. Критерии завершения

Результат воспроизводим; BurnMan profile успешно прочитан; модельные поля имеют согласованные координаты/единицы/эпохи; dynamic topography правильно отделена от готовой DEM.

## 5. Риски и контроль

ASPECT mantle convection не моделирует автоматически всю surface geomorphology. BurnMan cookbook показывает проверяемый reference-profile handoff, но 3D spherical-shell input adapter необходимо валидировать отдельно.

## 6. Пакет передачи следующему этапу

Plan 04 получает geodynamic time series, deformation/dynamic topography, tectonic units, event chronology and crust/lithosphere constraints.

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

**GitHub:** Actions проверяет BurnMan ASCII adapter, ASPECT parameter files, parser/postprocessor и fixture outputs; полный solver не устанавливается в hosted runner.
**Локальный run:** ASPECT 3D spherical-shell/geodynamic simulations выполняются локально в закреплённом compiler/MPI environment. Сохранять input prm, BurnMan profile, solver log, mesh/time metadata и `run-manifest.json`.
**Публикация:** коммитить сводку и ссылки; большие mesh/field outputs прикреплять к Release с checksums.


1. Прочитать master-plan и этот документ, затем изучить handoff предыдущего этапа.
2. Проверить текущее состояние рабочего репозитория, а не полагаться на старый transcript или старые commit SHA.
3. Перед применением инструмента перепроверить upstream версию, API, requirements, license и ограничения.
4. Работать только в рамках текущего плана. Не переходить к следующему этапу до выполнения критериев.
5. Сначала создать минимальный smoke test и проверить интерфейс. Не выдавать план/пример из документации за тест, выполненный в проекте.
6. Работать через отдельную stage branch и PR; не делать push, если GitHub account не имеет write-доступа. Не перезаписывать canon без явного разрешения автора.

## 8. Начальный запрос для нового чата

Скопировать в отдельный чат:

> Прочитай master-plan, этот план и handoff Plan 02. Выполняй только геодинамику/тектонику. Воспроизведи документированный BurnMan → ASPECT data handoff, затем адаптируй под утверждённую планету. Не подключай второй геодинамический/тектонический solver; если ASPECT не позволяет выполнить нужную постановку, зафиксируй ограничение и остановись для пересмотра. Не объявляй dynamic topography готовой картой рельефа и не переходи к климату/биологии.