# PLAN_02_PLANETARY_BASELINE_AND_INTERIOR

**Статус:** план работ, не реализация  
**Позиция в общей последовательности:** 02  
**Рабочая единица:** один отдельный чат/сессия  
**Master-plan:** [PLAN_CREATE_Speculative_Biology_Skills.md](../PLAN_CREATE_Speculative_Biology_Skills.md)

## 1. Цель

Выбрать конкретную планету, согласовать её макропараметры и создать внутреннюю модель, которая станет общим физическим источником для геодинамики и ряда планетарных ограничений.

## 2. Зависимости и границы

**Предыдущие этапы:** Plan 01; автор утвердил планету-кандидат.

**Входные данные:** StellarSystem и Planet candidate; mass/radius/orbit/spin/irradiation; data-contracts Plan 00.

**Навыки:** K-Dense `planetary-scientist`, `petrologist`, `mineralogist`, `geochemist`, `geophysicist`, `stellar-astrophysicist`. Codex `auditing-physics`, `writing-science`, `interrogating-design`.

**Программы и библиотеки:** BurnMan 3.2.0 — основной минералофизический и planetary-interior solver; согласованные EOS/mineral databases; VPLanet thermal outputs из Plan 01 как временные граничные условия. Не добавлять отдельный petrological/stellar evolution solver.

### В границах этого плана

1. Проверить взаимную согласованность массы, радиуса, средней плотности, поверхностной гравитации, момента инерции (если известен/моделируется) и орбитальной нагрузки. Не перезаписывать input без авторского решения.
2. Сформировать bulk composition: core/mantle/crust proportions, major elements, volatile inventory, oxidation state/oxygen fugacity where constrained. Не использовать автоматически земную Bulk Silicate Earth как дефолт alien planet.
3. Выбрать минералогические assemblages и решения по solid solutions/EOS в BurnMan. Зафиксировать, какая часть модели взята из существующей базы, а какая требует custom mineral/reaction parameters.
4. Создать внутренние слои и радиальные профили pressure, temperature, density, gravity, phase assemblage и других доступных thermoelastic properties. Для каждой фазы проверить P–T applicability/domain.
5. Сформировать тепловой бюджет: radiogenic heat sources, primordial heat, secular cooling, tidal heating, core/mantle flux. Перенести поддерживаемые временные forcing/thermal history поля из VPLanet и отдельно обозначить параметры, заданные вручную или неизвестные.
6. Связать VPLanet thermal outputs и BurnMan mineralogy явно: описать, какие параметры передаются (например, тепловой history/temperature constraints), какие модели независимы, где нужен calibration/adapter. Не считать эти пакеты непосредственно связанными по умолчанию.
7. Подготовить согласованный radial reference profile для ASPECT. Сверить с ASPECT 3.1.0 BurnMan cookbook формат полей, единицы, depth/radius convention и ASCII interface. Сам факт cookbook не доказывает compatibility любого BurnMan релиза без smoke test.
8. Создать две downstream groups: A — interior profile/material properties для геодинамики; B — approved planetary mass/radius/gravity/heat budget for surface/climate constraints. Не передавать минералогическую таблицу напрямую в GCM.
9. Оценить uncertainty и альтернативные composition scenarios; сохранять ranges вместо ложной точности, если composition/phase states плохо ограничены.

### Вне границ этого плана

- Не реализовывать следующие этапы «заодно».
- Не менять канонические параметры или чужие слои без явного авторского решения.
- Не считать экспертный skill численным решателем и не объявлять непроверенную интеграцию работающей.
- Не запускать дорогостоящую модель до проверки входной схемы, единиц, сетки и минимального теста.
- Не скрывать неизвестные параметры: использовать `unknown`, `hypothesis`, `derived`, `input` и другие согласованные статусы.

## 3. Ожидаемые результаты

`PlanetaryBaseline` выбранной планеты; `PlanetInteriorOutput`; BurnMan input/config and raw result; ASPECT-ready reference profile; тепловой бюджет и uncertainty report.

## 4. Критерии завершения

Масса/радиус/плотность/g согласованы или явно разрешены автором; минералогические и EOS допущения документированы; профили имеют units/domain checks; готов файл-адаптер для следующего геодинамического этапа или явно описанный блокер.

## 5. Риски и контроль

BurnMan не является geodynamics solver. Его базы могут не покрывать alien composition; неизвестные фазы/константы нельзя выдумывать. ASPECT cookbook подтверждает файловый профиль, но не автоматически всякую комбинацию версий и 3D постановок.

## 6. Пакет передачи следующему этапу

Plan 03 получает radial profile, density/gravity/thermal structure, lithosphere/mantle assumptions, compositional/rheological constraints, timeline.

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

**GitHub:** Actions проверяет schema planetary profile, units, parser и небольшой фиксированный fixture.
**Локальный run:** реальные BurnMan interior profiles, phase sweeps и sensitivity calculations выполнять локально в `env-burnman`.
**Публикация:** хранить в Git profile manifest, source assumptions, selected profile tables и checksums; большие arrays/export bundles прикреплять к Release.


1. Прочитать master-plan и этот документ, затем изучить handoff предыдущего этапа.
2. Проверить текущее состояние рабочего репозитория, а не полагаться на старый transcript или старые commit SHA.
3. Перед применением инструмента перепроверить upstream версию, API, requirements, license и ограничения.
4. Работать только в рамках текущего плана. Не переходить к следующему этапу до выполнения критериев.
5. Сначала создать минимальный smoke test и проверить интерфейс. Не выдавать план/пример из документации за тест, выполненный в проекте.
6. Работать через отдельную stage branch и PR; не делать push, если GitHub account не имеет write-доступа. Не перезаписывать canon без явного разрешения автора.

## 8. Начальный запрос для нового чата

Скопировать в отдельный чат:

> Прочитай master-plan, этот план и handoff Plan 01. Работай только с выбранной планетой и её bulk properties/interior. Используй BurnMan как минерало-физическую модель, VPLanet thermal modules только при необходимости и с ясным interface. Подготовь ASPECT reference profile по проверяемому файловому формату. Не строй тектонику, рельеф или климат на этом этапе.