# PLAN_CREATE_Speculative_Biology_Skills.md

**Статус:** проектный master-plan и индекс самостоятельных планов работ; Plan 00 завершён в Draft PR #1 и ожидает авторского review/merge; Plan 01 выполняется со статусом PARTIAL в Draft PR #2 на stage branch, основанной на Plan 00; Plan 02–13 не начаты  
**Дата ревизии:** 29 декабря 2026 г.  
**Назначение:** превратить прежний единый план Specbio + Worldbuilding Codex в последовательность независимых рабочих пакетов, каждый из которых можно реализовать в отдельной сессии/чате и передавать результат следующему пакету. Проект ведётся в GitHub-репозитории `Modik12345/Speculative-Biology-Skills-SBS-`; полноценные научные расчёты выполняются локально, а GitHub Actions служит для автоматической проверки, валидации и сборки артефактов.

> Этот документ — новая версия плана работ. Предыдущий подробный план сохранён без изменений: [PLAN_specbio_worldcodex_integration.md](reference/PLAN_specbio_worldcodex_integration.md). Это исторический проектный источник решений, а не upstream-репозиторий Specbio или Ellieworld. В случае расхождения приоритет имеют данный master-plan и соответствующий дочерний план; исторический документ сохраняется для происхождения решений. В `main` находятся LICENSE, master-plan и 14 дочерних планов. Реализация Plan 00 ведётся отдельно в `stage/00-architecture-compatibility-and-data-contracts` и PR #1; пока PR не принят, эта реализация не считается частью `main`.

## 1. Главная логика проекта

Проект следует организовать не по удобству перечисления модулей, а по тому, в каком порядке они реально нужны при создании мира. Биосферу нельзя обоснованно проектировать раньше, чем определены звезда, система планет, условия конкретной планеты, её геологическая история, поверхность, климат, гидрология и химические среды.

Worldbuilding Codex остаётся оркестратором научной модели мира, канона, последовательности этапов и аудитов. Specbio становится специализированным биологическим модулем, который получает уже подготовленный и пространственно определённый биогеографический профиль. Внешние решатели рассчитывают физические поля; экспертные профили K-Dense помогают поставить задачу и оценить выводы; Geoscience Skills и GIS-инструменты поддерживают только выбранные расчётные и пространственные workflow. В основной стек включены только инструменты, необходимые основной цепочке: VPLanet → BurnMan → ASPECT → ExoPlaSim → Landlab → Discopt Speciation → пространственный биогеографический реестр → Specbio. Упрощённые генераторы карт, альтернативные тяжёлые GCM и запасные решатели в рабочую архитектуру не входят.

### Практическая последовательность создания мира

```text
0. Общая архитектура, совместимость инструментов и контракты данных
   ↓
1. Звёздная система: звезда/звёзды, возраст, спектр, эволюция излучения
   ↓
2. Архитектура планет: орбиты, масса, радиус, вращение, приливы, спутники
   ↓
3. Внутреннее строение планеты: состав, минералогия, слои, тепло и гравитационный профиль
   ↓
4. Геодинамика: конвекция, тектоника, вулканизм, динамическая топография
   ↓
5. Первичная геология и география: кора, литология, высоты/глубины, берега, первичная маска суши
   ↓
6. Атмосфера и климат: климатические поля на первичной поверхности
   ↓
7. Гидрология и эволюция ландшафта: сток, реки, озёра, эрозия, осадконакопление, уточнённый рельеф
   ↓
8. Геохимия: вода–порода, растворённые вещества, redox, минералы и доступность элементов
   ↓
9. Биогеография: пространственные биомы, экорегионы, барьеры и доступные ниши
   ↓
10. Адаптация Specbio к универсальному World Biology Input
   ↓
11. Построение биосферы: филогения, организмы, экология и ареалы
   ↓
12. Когниция, культура, технология, язык, наука и история в Codex
   ↓
13. Генеративные явления, сквозной аудит, регрессионные испытания и выпуск
```

Эта последовательность не означает, что физические модели работают строго односторонне. Она означает, что у каждой обратной связи есть контролируемый этап и конкретный пакет данных. Например, первый рельеф нужен климатической модели как вход; климатические осадки и температура затем становятся forcing для окончательной гидрологии и эрозии. Если рельеф после этого существенно изменился, выполняется явно обозначенная повторная климатическая итерация.

### Где выполняются расчёты

GitHub — управляющая и версионируемая среда проекта, но не вычислительная машина для всей научной модели. Полные VPLanet-сценарии, подробные BurnMan sweeps, 3D ASPECT, продолжительные GCM ExoPlaSim и крупные глобальные Landlab прогоны запускаются локально. GitHub Actions запускает быстрые проверки навыков, схем, адаптеров, тестовых fixtures и отчётов. Actions не должен пытаться запускать полный ASPECT/GCM job только ради того, чтобы вся цепочка выполнялась в облачном runner.

## 2. Набор самостоятельных планов

Каждый документ ниже рассчитан на отдельный рабочий чат. Переходить к следующему документу следует только после завершения критериев текущего этапа и формирования пакета передачи.

| Порядок | План работ | Назначение | Основной результат |
|---:|---|---|---|
| 00 | [PLAN_00_ARCHITECTURE_COMPATIBILITY_AND_DATA_CONTRACTS.md](plans/PLAN_00_ARCHITECTURE_COMPATIBILITY_AND_DATA_CONTRACTS.md) | Общие интерфейсы, skill-host compatibility, версии и разделение окружений | Архитектурный baseline и единые контракты |
| 01 | [PLAN_01_STELLAR_SYSTEM_AND_ORBITAL_ARCHITECTURE.md](plans/PLAN_01_STELLAR_SYSTEM_AND_ORBITAL_ARCHITECTURE.md) | Создание звезды/звёзд и системы планет | `StellarSystem` и список планетных кандидатов |
| 02 | [PLAN_02_PLANETARY_BASELINE_AND_INTERIOR.md](plans/PLAN_02_PLANETARY_BASELINE_AND_INTERIOR.md) | Выбор конкретной планеты, её физические параметры и внутреннее строение | `PlanetaryBaseline` + `PlanetInteriorOutput` |
| 03 | [PLAN_03_GEODYNAMICS_TECTONICS_AND_GEOLOGICAL_HISTORY.md](plans/PLAN_03_GEODYNAMICS_TECTONICS_AND_GEOLOGICAL_HISTORY.md) | Геодинамика, тектонические режимы и история коры | `GeodynamicOutput` + временная геологическая модель |
| 04 | [PLAN_04_INITIAL_SURFACE_GEOLOGY_AND_GEOGRAPHY.md](plans/PLAN_04_INITIAL_SURFACE_GEOLOGY_AND_GEOGRAPHY.md) | Первичная карта геологии, рельефа, батиметрии и суши/океана | `InitialSurfaceMap` |
| 05 | [PLAN_05_ATMOSPHERE_CLIMATE_AND_OCEAN.md](plans/PLAN_05_ATMOSPHERE_CLIMATE_AND_OCEAN.md) | Атмосферная модель и климат на первичной поверхности | `WorldClimateOutput` и климатические forcing-поля |
| 06 | [PLAN_06_HYDROLOGY_AND_SURFACE_EVOLUTION.md](plans/PLAN_06_HYDROLOGY_AND_SURFACE_EVOLUTION.md) | Гидрология, речные сети, озёра, эрозия и осадконакопление | `WorldHydrologyOutput` + `FinalSurfaceMap` |
| 07 | [PLAN_07_GEOCHEMISTRY_AND_WATER_ROCK_INTERACTIONS.md](plans/PLAN_07_GEOCHEMISTRY_AND_WATER_ROCK_INTERACTIONS.md) | Минеральный состав, водно-породная химия и ограничения сред | `WorldGeochemistryOutput` |
| 08 | [PLAN_08_BIOGEOGRAPHY_AND_BIOME_REGISTRY.md](plans/PLAN_08_BIOGEOGRAPHY_AND_BIOME_REGISTRY.md) | Построение пространственных биомов и биогеографических зон | `WorldBiogeographyInput` |
| 09 | [PLAN_09_SPECBIO_PORTABILITY_AND_WORLD_AGNOSTIC_REFACTOR.md](plans/PLAN_09_SPECBIO_PORTABILITY_AND_WORLD_AGNOSTIC_REFACTOR.md) | Отвязка Specbio от Ellieworld и подготовка хост-совместимой skill-структуры | Универсальный Specbio + Ellieworld fixture |
| 10 | [PLAN_10_BIOSPHERE_BUILD_AND_CODEX_BIOLOGY_HANDOFF.md](plans/PLAN_10_BIOSPHERE_BUILD_AND_CODEX_BIOLOGY_HANDOFF.md) | Филогения, организмы, экология и пространственные ареалы | `WorldBiologyOutput` |
| 11 | [PLAN_11_COGNITION_CULTURE_AND_CIVILIZATION.md](plans/PLAN_11_COGNITION_CULTURE_AND_CIVILIZATION.md) | Продолжение цепочки Codex на основе биологических результатов | Утверждённые слои Cognition → History |
| 12 | [PLAN_12_GENERATIVE_PHENOMENA_AND_CROSS_DOMAIN_AUDIT.md](plans/PLAN_12_GENERATIVE_PHENOMENA_AND_CROSS_DOMAIN_AUDIT.md) | Замена Contradiction Injection, единая классификация и сквозные аудиты | Реестр явлений, финальный audit report |
| 13 | [PLAN_13_INTEGRATION_TESTS_AND_RELEASE.md](plans/PLAN_13_INTEGRATION_TESTS_AND_RELEASE.md) | Проверка всей цепочки на Ellieworld и независимом тестовом мире | Воспроизводимый release-ready skill workflow |

**Почему Specbio перенесён после географии:** в реальном процессе сначала создаётся мир и его биогеография, а затем проектируется биосфера. Техническую подготовку Specbio можно будет начать раньше только при отсутствии зависимости от ещё не утверждённого контракта; однако финальная отвязка и проверка его нового входа должны опираться на `WorldBiogeographyInput` из этапа 08.

## 3. Правило одной сессии — один план

Для каждого отдельного чата действует один и тот же протокол:

1. Прочитать этот master-plan и ровно один выбранный дочерний план.
2. Проверить актуальное состояние рабочего репозитория: ветку, незакоммиченные изменения, актуальные документы и исходные версии. Не использовать старые commit SHA без повторной проверки.
3. Проверить доступность и версию конкретных инструментов, которые понадобятся именно этому этапу. Не пытаться установить все пакеты проекта в одну среду.
4. Работать только в границах выбранного плана. Не начинать следующие этапы «заодно».
5. Не переписывать канон или чужой слой без явной причины, ссылки и одобрения пользователя.
6. По завершении выдать handoff: что изменено, какие команды/тесты действительно запускались, какие файлы являются outputs, что не проверено, какие решения требуют авторского подтверждения.
7. Пометить этап `DONE`, `PARTIAL` или `BLOCKED`. Следующий чат начинает только следующий план с переданными артефактами.

Каждый дочерний документ содержит готовую формулировку начального запроса для отдельного чата. Не требуется переносить всю историю предыдущих сессий — достаточно master-plan, соответствующего плана и handoff предыдущего этапа.

### Обязательный handoff-пакет

Каждый завершённый этап должен передать:

- `stage_id`, статус, дату и версии/commit SHA затронутых репозиториев;
- список изменённых/созданных файлов и важных исходных файлов;
- версии программ, библиотек и skill-пакетов;
- схемы выходных данных, единицы, координатную сетку, временной срез и разрешение;
- результаты проверок с точными командами и статусом (passed/failed/not run);
- канонические решения отдельно от предположений и гипотез;
- известные ограничения и неразрешённые вопросы;
- конкретные входы следующего плана.

Не передавать просто длинный transcript чата без структурированного handoff.

## 4. Совместимость систем навыков и сред выполнения

### 4.1. Skill-host compatibility — это отдельный вопрос от научной совместимости

| Система | Реальное устройство | Переносимость и ограничения | Как использовать в проекте |
|---|---|---|---|
| Worldbuilding Codex | Сейчас это набор файлов `.claude/`, `CLAUDE.md`, Claude Code commands, agents и hooks | Текущие slash commands, lifecycle hooks и Claude-specific настройки не становятся автоматически командами Codex или универсальными Agent Skills. Текст отдельных `SKILL.md` переносим как методология, но для другого host нужен адаптер оркестрации | Оставить текущий Codex runtime каноническим; отдельно описать host adapter и не ломать `.claude` ради мнимой универсальности |
| Specbio | Markdown `SKILL.md` с YAML frontmatter и ссылками на project docs | Структурно ближе к переносимому Agent Skill, но текущая логика и пути жёстко привязаны к Ellieworld | После фиксации `WorldBiogeographyInput` вынести настройки конкретного мира из базового skill в world profile/fixture |
| K-Dense Scientific Agents | Отдельный репозиторий экспертных профилей: `AGENTS.md`, Agent Skills и plugin manifests | Профили предназначены для нескольких agent-host систем; это экспертные инструкции, а не численные решатели | Выбирать узкие профили по этапу: astronomer, stellar-astrophysicist, astrodynamicist, planetary-scientist, planetary-geologist, petrologist, mineralogist, geochemist, volcanologist, marine-geologist, hydrologist, climatologist, astrobiologist, biogeochemist |
| K-Dense Scientific Agent Skills | Отдельная коллекция skills для библиотек и API | Не является обязательным runtime-слоем данного проекта; в основной цепочке используются проверенные экспертные профили Scientific Agents и конкретные выбранные библиотеки/решатели | Не устанавливать весь набор; при пересмотре архитектуры добавлять только явно утверждённую библиотеку, без расширения dependency stack
| Geoscience Skills | Набор отдельных domain/workflow skills с маршрутизатором `using-geoscience-skills` и примерами/скриптами | Применимость зависит от конкретного grid/backend/package; известный Landlab skill test охватывает ограниченный helper/uplift case, а не валидацию полноценной landscape evolution модели; это не доказывает пригодность каждого workflow для alien planet | Использовать только `landlab`, `pyrolite`, `xarray` и GIS workflows, которые задействованы в основной цепочке; проверять конкретный скрипт и тест |
| Discopt Speciation skill | SKILL.md, examples и `speciation-expert` упакованы внутрь Python-пакета; установщик ставит Claude skill | Установщик ориентирован на Claude Code (`~/.claude` или `.claude`). Python API можно использовать независимо от skill-host; для Codex/других host нужен адаптер/копирование совместимого skill | Вызывать пакет/API из отдельного geochemistry runner; expert skill экспортировать/адаптировать, не считать автоматическую установку универсальной |

### 4.2. Ключевые проверенные версии и несовместимости

Версии ниже — зафиксированный на дату этой ревизии ориентир, а не бессрочная фиксация. При фактической реализации каждый дочерний план должен проверить релизы снова, затем закрепить точные версии и lockfiles.

| Компонент | Состояние/требования, подтверждённые при ревизии | Совместимость и ограничения |
|---|---|---|
| VPLanet | Документация 2.6.2; релиз 2.6.2 опубликован 18.12.2026. Модули включают `stellar`, `binary`, `distorb`, `spinbody`, `eqtide`, `distrot`, `atmesc`, `flare`, `magmoc`, `radheat`, `thermint` | Хороший центральный инструмент для связанной эволюции звезды/системы/планеты. Не заменяет детальную внутреннюю структуру звезды, минералогический BurnMan или пространственную GCM. Модульный набор требует выбирать применимые физические модели, а не включать всё автоматически |
| BurnMan | Версия 3.2.0; Python 3.10+, NumPy/SciPy/SymPy/Matplotlib | Минеральная физика, EOS, фазовые равновесия и 1D planetary interior profiles. Входные минеральные модели и базы данных могут ограничивать составы и P–T. Сам по себе не выводит географическую поверхность |
| ASPECT | Официальный cookbook проверен для ASPECT 3.1.0; BurnMan передаёт radial reference profile через ASCII data interface | Это доказанная файловая интеграция, а не автоматическое Python API-соединение. Cookbook демонстрирует 2D сферическую оболочку, свойства/единицы/порядок столбцов нужно воспроизвести адаптером. Не считать, что BurnMan 3.2.0 гарантированно совместим с любым ASPECT без smoke-test. 3D spherical-shell сценарий — отдельная проверка |
| Landlab | Релиз 2.12.0 (02.12.2026); требует NumPy ≥2.1; предоставляет `IcosphereGlobalGrid` и глобальную маршрутизацию стока | Единственный выбранный framework для гидрологии и поверхностной эволюции. Поддержку конкретных компонентов на IcosphereGlobalGrid нужно подтвердить тестами; при нехватке компонента расширять Landlab workflow/адаптер, а не подключать второй ландшафтный движок |
| ExoPlaSim | Документация 3.4.2; Python 3.8+, NumPy; для установки/компиляции нужны GCC/G++, GFortran; MPI необязателен | GCM для атмосферного климата, с экзопланетными режимами и входами для gravity/radius/landmap/topomap. Текущая 3.x ветка не обещает много звёзд и N-body: они указаны как функции будущей 4.0.0. Не закладывать их как доступные сейчас |
| ExoPlaSim map inputs | `landmap` — `.sra` land mask; `topomap` — `.sra` geopotential height map и требует `landmap` | `topomap` — не обычная DEM в метрах: физическая величина — геопотенциал (м²/с²). Конвертация должна учитывать локальную гравитацию/модельную договорённость, ориентацию/размер сетки, маску и перепроецирование. Нельзя просто переименовать GeoTIFF высот |
| Discopt Speciation | `discopt-speciation` 0.2.0; Python ≥3.12; `discopt[jax]`, NumPy, Pydantic, PyYAML, SciPy | Решает aqueous/solid/gas chemical equilibrium, saturation и activity models. Предполагает равновесие, а не kinetics/transport; список допустимых фаз и database ограничивают результат. Alien chemistry требует собственных реакций/констант и валидации. Не является climate/ocean GCM |

### 4.3. Изоляция окружений

В проекте поддерживаются отдельные воспроизводимые окружения для выбранных компонентов. Это не набор альтернатив: каждый environment соответствует закреплённому месту в основной цепочке.

- `env-vplanet` — VPLanet и его Python/runtime зависимости;
- `env-burnman` — BurnMan и связанные mineral-physics scripts;
- `env-aspect` — ASPECT, MPI/compiler stack и BurnMan ASCII adapter;
- `env-gis` — Python-геопространственные библиотеки (`xarray`, `rasterio`/GDAL bindings, GeoPandas, pyproj); QGIS используется как отдельное настольное приложение и не принуждается к общему Python venv;
- `env-exoplasim` — ExoPlaSim, GNU Fortran/C/C++ toolchain и проверенная MPI-конфигурация;
- `env-landlab` — Landlab 2.12+ и NumPy ≥2.1;
- `env-discopt` — Python ≥3.12, Discopt/JAX и совместимые библиотеки;
- `env-ci` — только лёгкие проверки Markdown/frontmatter, YAML/JSON Schema, Python unit tests, ссылок и skill fixtures.

Окружения фиксируются lock-файлами или versioned environment definitions. Их создают и устанавливают по мере прохождения соответствующего плана, а не все сразу. Между ними передаются версионированные артефакты: NetCDF/Zarr/HDF5/GeoTIFF/GeoPackage/GeoJSON для пространственных и временных массивов; BurnMan → ASPECT сохраняет документированный ASCII интерфейс. Для каждого адаптера предусмотрены unit/fixture tests на единицы, оси, размерность, coordinate reference, grid, epoch и round-trip read.

Полные вычисления выполняются локально. В Actions устанавливаются только лёгкие инструменты, необходимые для проверок контракта; не устанавливать туда ASPECT, ExoPlaSim или полный научный стек. Если конкретный solver недоступен в текущей локальной среде, статус результата `NOT RUN`/`BLOCKED`, а не выдуманный результат.

## 5. Ключевые архитектурные связи и обязательные развилки

### 5.1. Звезда → планета → климат

Звёздный модуль должен выдавать возраст, массу, радиус, эффективную температуру, светимость, спектральное распределение/спектр, временную эволюцию излучения и activity/XUV при необходимости. Планетный модуль связывает это с орбитой, eccentricity, obliquity, вращением, tidal evolution, спутниками и освещением.

VPLanet — единственный выбранный инструмент для согласованной эволюции звёздной системы и планет в рамках этой версии проекта. Из его модулей (`Stellar`, `Binary`, `DistOrb`, `SpinBody`, `EqTide`, `DistRot`, `AtmEsc`, `Flare`, `RadHeat`, `ThermInt`, `MagmOc`) включаются только физически применимые модули. Один run/manifest определяет каноническое решение орбитальной и приливной эволюции; второй независимый N-body источник в основной архитектуре не вводится.

Для многозвёздной системы важное ограничение: ExoPlaSim 3.4.2 не является подтверждённой многосветовой/N-body климатической моделью; эти возможности указаны в дорожной карте 4.0.0. Для текущей версии план должен выбрать один из путей: корректно усреднённое эффективное forcing, отдельная внешняя временная forcing-схема только если API реально допускает её, либо другая/кастомная climate strategy. При невозможности — это ограничение явно маркируется, а не замалчивается.

### 5.2. BurnMan → ASPECT и BurnMan → planetary constraints

BurnMan — общий внутренний физический источник для двух downstream-направлений:

1. **Геологическая ветвь:** composition + EOS + P/T → фазовые assemblages и 1D reference profiles (как минимум reference temperature, pressure, density, gravity, thermal expansivity, specific heat capacity и compressibility) → файл-адаптер ASPECT → mantle dynamics/thermal convection (далее tectonics). В примере ASPECT 3.1.0 используются ASCII reference profile/data plugins; это конкретный файловый контракт, не универсальная автоматическая интеграция.
2. **Планетная/климатическая ветвь:** согласованные mass/radius/density/gravity/internal heat constraints → Planetary Baseline и параметры climate setup.

В климатический GCM не передаётся минеральная таблица BurnMan как будто GCM знает минералогию. В нём используются лишь поддерживаемые скаляры/карты/граничные условия. Если масса/радиус/гравитация заданы пользователем, модель должна проверять их и сообщать несогласованность, а не молча перезаписывать авторские входы.

### 5.3. Geodynamics → initial map → climate → hydrology/surface evolution

ASPECT выдаёт состояние mantle dynamics и, в выбранной постановке, dynamic topography/geoid/surface fields. Dynamic topography не равна автоматически абсолютной DEM поверхности. Необходимо добавить crust/lithosphere/volcanic/sedimentary contributions, затем подготовить первичную карту суши/океана и рельефа.

ExoPlaSim требует land mask и geopotential topography в своём `.sra` интерфейсе. Поэтому сначала создаётся первичная поверхность (достаточная для climate run), затем climate outputs (precipitation, temperature, winds, evaporation, ice) передаются в Landlab для гидрологии и landscape evolution. Если результат сильно меняет высоты/океаническую маску, запускается повторный климатический прогон с новым `surface_version`.

### 5.4. Geology → fluids → Discopt → biogeography

Породы и минералы задают потенциальные источники растворённых элементов; климат, давление, жидкость и вода задают условия реакции; hydrology задаёт перемещение/обновление растворов. Discopt отвечает за локальное равновесие заданной химической системы, а не за автоматическую кинетику, выветривание и перенос по реке/океану.

K-Dense geochemist/petrologist/mineralogist/volcanologist и Geoscience Skills `pyrolite`/GIS helpers формируют и оценивают постановку, но химические потоки, weathering rates и атмосферное влияние требуют отдельной физической модели/допущений. В ExoPlaSim попадают только подготовленные переменные, которые модель поддерживает; pH/ионный состав не передаются как неизвестный GCM input.

### 5.5. Biogeography → Specbio → Codex

Биом — пространственный объект с координатами, маской, климатическими диапазонами, hydrology, geology, chemistry, energy regime, connectivity и temporal validity. Это не синоним климатической зоны и не таксон.

Specbio получает выбранную область/набор биомов и может возвращать ареалы, вероятностную пригодность, популяционную структуру и биогеохимические воздействия. Codex использует утверждённый `WorldBiologyOutput` для Cognition/Culture/Technology, а не повторно генерирует ту же биологию.

## 6. Общие контракты данных

Имена ниже — концептуальные контракты. Реализация должна зафиксировать схему (YAML/JSON schema или typed model) и стабильные идентификаторы.

| Контракт | Производитель | Обязательные поля/смысл | Потребитель |
|---|---|---|---|
| `StellarSystem` | Codex + VPLanet/stellar model | `system_id`, звезда/звёзды, mass/radius/age/luminosity/spectrum, stellar evolution/activity, тела, орбитальные элементы и эпоха, uncertainty/status | Planetary Architecture, climate forcing |
| `PlanetaryBaseline` | Codex + VPLanet + утверждённые входы | `planet_id`, system link, mass/radius/mean density/surface gravity, spin/obliquity, orbit/irradiation/tides, atmospheric/volatile inventory, heat budget, status/source | BurnMan, ASPECT, surface/climate models |
| `PlanetInteriorOutput` | BurnMan (+ VPLanet evolution context) | layer model, composition, EOS/database, P/T/radius/depth profiles, density/gravity, phase assemblage, α/Cp/compressibility/viscosity assumptions, uncertainty | ASPECT, material constraints |
| `GeodynamicOutput` | ASPECT | run config, rheology, initial/boundary conditions, plate kinematics, velocity/thermal/compositional fields, dynamic topography/geoid, time steps, solver provenance | Surface geology |
| `InitialSurfaceMap` | Surface modelling + GIS | body-fixed grid, elevation/bathymetry, land/sea mask, crust/lithology, coast/shelf/basin units, source epoch, resolution | ExoPlaSim and hydrology |
| `WorldClimateOutput` | ExoPlaSim + explicit stellar/atmospheric boundary assumptions | temperature, pressure, precipitation, humidity, winds, radiation/illumination, evaporation, ice/surface fluxes, ocean representation metadata, run/time statistics | Hydrology, geochemistry, biome registry |
| `WorldHydrologyOutput` | Landlab 2.12+ | catchments, flow direction/accumulation, rivers/lakes, groundwater only if modeled, sediment/erosion, sea connections, water budgets and epochs | Geochemistry, biogeography |
| `WorldGeochemistryOutput` | Discopt + input chemistry + expert review | mineral/aqueous/gas phases, activities/speciation, pH/redox/salinity/ionic strength, saturation, reactions/database/model, limitations and uncertainty | Biogeography and Specbio |
| `WorldBiogeographyInput` | Codex + GIS | biome/eco-region masks, environmental envelopes, substrata, climate/hydro/chemistry, barriers/corridors, time and grid, confidence | Specbio |
| `WorldBiologyOutput` | Specbio | phylogeny, organisms, traits, ecology, areal distributions, population/dispersion info, environmental tolerances and provenance | Codex cognition/culture and feedback models |
| `GenerativePhenomenon` | Codex + relevant domain skills | effect, conditions, observation status, mechanism status, compatible constraints, hypotheses, discriminating tests, rarity/time-scale | Story design and cross-domain audit |

Для пространственных данных требуется единая body-fixed reference frame (не предполагать Earth EPSG), версия сетки, единицы, время/эпоха, null/mask semantics, metadata о resampling/reprojection. NetCDF/Zarr подходят для многомерных временных полей; GeoTIFF/COG — для растров/DEM; GeoPackage/GeoJSON — для векторных сущностей; VTK/XDMF/HDF5 — для solver meshes; JSON/YAML — для канонических параметров/метаданных. Формат выбирается по модели и поддержке, а не насильно унифицируется один формат на всё.

## 7. Основные навыки Codex и их позиция в последовательности

| Skill/command | Где используется | Роль после реорганизации |
|---|---|---|
| `designing-worlds` | Весь planetary sequence, особенно 01–08 | Верхнеуровневая постановка, выбор сценариев/неопределённостей; больше не генерирует географию только через prose, должна ссылаться на отдельные моделируемые поля |
| `/civilization-build` | Оркестрация после Planetary Environment Layer | Разделить широкое Planet на подтверждённые подпроходы; не разрешать biology до готовой биогеографии и Bio Input |
| `writing-science` | Каждый научный deliverable | Описывает научный смысл, входы, методы, ограничение и provenance, не подменяя численные output |
| `auditing-physics` | С самого planetary baseline и далее | Проверяет физическую непротиворечивость и диапазоны применимости моделей |
| `interrogating-design` | При неопределённости выбора | Помогает формулировать варианты и решения, не записывает hypothesis как canon без согласования |
| `canon-rules`, `auditing-canon`, `cross-checking` | Все этапы и release | Стабильные термины/ID, ссылки, статусы канона и согласованность документов |
| `deriving-social-systems` | Этап 11 | Использует реальные ограничения biology + geography + resources; включает изоляцию, маршруты, рельеф и среду коммуникации |
| `auditing-human-assumptions` | Cognition/Culture и финальный аудит | Защищает от неявного переноса земных/человеческих норм |
| `verifying-completion`, `planning-worldbuilding` | Каждый stage handoff | Контроль полного завершения, передача состояния и раздельное планирование сессий |

## 8. Рекомендованный набор научных профилей и skills по этапам

Не подключать весь набор всегда. В каждом чате загружать основной профиль и только нужные вспомогательные.

| Этапы | K-Dense Scientific Agents | Geoscience/прочие skills и программы |
|---|---|---|
| 01 звезда/система | `astronomer`, `stellar-astrophysicist`, `astrodynamicist`, `planetary-scientist` | Astropy; VPLanet 2.6.2 |
| 02 интерьер | `planetary-scientist`, `petrologist`, `mineralogist`, `geochemist`, `geophysicist` | BurnMan 3.2.0; VPLanet thermal history from Plan 01 |
| 03 геодинамика | `planetary-geologist`, `geophysicist`, `petrologist`, `volcanologist` | ASPECT 3.1.0; BurnMan ASCII reference profile |
| 04 первичная карта | `planetary-geologist`, `marine-geologist`, `volcanologist`, `petrologist` | QGIS, GDAL/rasterio, pyproj, GeoPandas, `xarray`; GeoAI geodata/cartography skills |
| 05 климат | `planetary-scientist`, `climatologist`, `hydrologist`, `marine-geologist` | ExoPlaSim 3.4.2 — единственный выбранный GCM |
| 06 гидрология/ландшафт | `hydrologist`, `marine-geologist`, `planetary-geologist`, `geophysicist` | Landlab 2.12+; QGIS/GDAL; Geoscience `landlab` и `xarray` skills |
| 07 химия | `geochemist`, `petrologist`, `mineralogist`, `volcanologist`, `marine-geologist` | Discopt Speciation 0.2.0; Geoscience `pyrolite` |
| 08 биогеография | `climatologist`, `hydrologist`, `planetary-geologist`, `astrobiologist` | QGIS/GDAL, `xarray`, GeoAI geodata/cartography skills |
| 09–10 biology | `astrobiologist`, `biogeochemist`, Specbio skill | Specbio world profile, `WorldBiogeographyInput`, `WorldBiologyOutput`; no separate external population simulator |
| 11 civilization | Codex `deriving-social-systems`, `auditing-human-assumptions` и другие | Specbio `WorldBiologyOutput`, biogeography, resource access and mobility outputs |

**Терминологическая оговорка:** `K-Dense Scientific Agents` и `K-Dense Scientific Agent Skills` — два разных репозитория. Первый содержит профессиональные `AGENTS.md` и профили-эксперты (например, planetary geologist); второй документирует отдельные библиотеки/API. Использовать точное имя и ссылку на выбранный профиль, а не обобщённое «K-Dense skill».

## 9. Уровни исполнения и достоверности

Проект не содержит отдельного упрощённого генератора планет/географии для «быстрого прототипа». Тестовые fixtures используются только для проверки форматов, адаптеров и программной логики; они не подменяют физические расчёты и не становятся каноном.

| Уровень | Что выполняется | Что допустимо утверждать |
|---|---|---|
| `CONTRACT_TESTED` | Схемы, единицы, преобразования, интерфейсные fixtures; solver может не запускаться | Интерфейс проверен, научный результат не получен |
| `MODEL_RUN` | Утверждённая модель запущена на выбранной конфигурации и локальном оборудовании; run provenance сохранён | Выводы относятся к указанным условиям, сетке, временному диапазону и допущениям |
| `CROSS_VALIDATED` | Независимые проверки сохранения массы/энергии, чувствительности, сходимости и межмодельных handoff выполнены в заявленном объёме | Повышенная уверенность только для проверенных подсистем |

Не называть тестовый fixture «прототипом планеты». Не смешивать подтверждённую модель, неисполненный план и условную гипотезу.

## 10. Основные правила принятия решений

1. Авторские параметры и ограничения не перезаписываются solver автоматически. Различать `input`, `derived`, `fitted`, `hypothesis`, `unknown`.
2. Два численных решателя не объявляются совместимыми только потому, что оба используют Python/NetCDF. Проверять схемы данных, units, grids, time, solver versions и round-trip read.
3. Skills не являются физическими движками. Agent profile может посоветовать постановку, но только solver считает поле; GIS инструмент только преобразует/анализирует в границах своего метода.
4. Сначала небольшой smoke/benchmark на простейшем сценарии, затем полноценная симуляция. Не запускать дорогую модель, пока контракты входа и единицы не проверены.
5. По возможности держать raw solver outputs и производные нормализованные продукты отдельно. Канон должен указывать, какой именно run утверждён.
6. Для alien chemistry не предполагать, что Earth databases полны; недостающие реакции, константы и модели активности фиксировать явно.
7. Не строить биом только по широте/температуре. Нужны substratum, water, climate, chemistry, energy source, barriers/connectivity и epoch.
8. Не генерировать организмы на этапе формирования географии. Если Specbio обнаруживает отсутствие среды, вернуть требование владельцу planet layer.
9. Не создавать «по одному парадоксу на биом». Generative phenomena остаются необязательными по содержанию, но не требуют дополнительных программных зависимостей.
10. Никаких изменений репозиториев в рамках доработки этого master-plan: реализация начнётся только в отдельном чате по выбранному дочернему плану.

## 11. Главные риски и способы их снижения

- **Toolchain incompatibility:** отделённые окружения, locked versions, smoke tests, data contracts.
- **Неправильная причинная последовательность:** первичный рельеф → климат → гидрология/эрозия → возможный климатический rerun.
- **Предел ExoPlaSim для многозвёздных систем:** если климатический forcing нескольких звёзд нельзя подать в текущий ExoPlaSim с проверенной временной/спектральной точностью, пометить такую систему `BLOCKED` для climate stage. Не заменять GCM упрощённым генератором и не приписывать ExoPlaSim неподдерживаемые возможности.
- **Переоценка BurnMan → ASPECT coupling:** воспроизвести именно ASCII adapter cookbook и проверить версии; расширение на выбранный spherical-shell вариант отдельно доказать.
- **Глобальная поверхность:** использовать единую canonical body grid; проверять конкретные Landlab components на IcosphereGlobalGrid. При неподдерживаемой операции исправить компонентный адаптер или grid mapping внутри выбранного Landlab workflow, не подменять основной движок альтернативным генератором.
- **Геохимия вне базы:** собственные databases/reactions и обозначенная uncertainty; Discopt equilibrium ≠ kinetics.
- **Утечка Ellieworld:** сохранить его как regression fixture; тестировать независимый второй мир с совершенно иными параметрами.
- **Несовместимость skill-host:** текст skills и оркестрацию commands/hooks тестировать отдельно; не заявлять переносимость Claude Code механики автоматически.

## 12. Условия завершения всей серии

- Каждый из планов 00–13 завершён или его исключение обосновано и одобрено автором.
- Начиная со звезды и системы, есть последовательный пакет данных для конкретной планеты.
- Каждый расчёт имеет версию solver, входные параметры, единицы, временной горизонт, сетку/разрешение и provenance.
- Проверены совместимости и изолированные среды; Landlab использует закреплённое окружение с NumPy ≥2.1.
- BurnMan outputs используются корректно через две ветви, ASPECT получает профиль через проверенный интерфейс.
- Климат получает физически корректную маску и geopotential topography; ограничения ExoPlaSim для многозвёздного forcing явно обработаны как поддержанный или неподдержанный сценарий.
- Гидрология связана с климатом, поверхность — с геологической историей, а геохимия — с водой/породой.
- Биомы являются пространственными и временными объектами; WorldBiogeographyInput полон настолько, чтобы Specbio не подменял географию выдумкой.
- Specbio отвязан от Ellieworld, но Ellieworld продолжает проходить регрессионные проверки как fixture.
- Codex принимает WorldBiologyOutput и начинает cognition/social/civilization pipeline без повторной генерации биологии.
- Generative phenomena не нарушают физический канон; все гипотезы и открытые механизмы правильно маркированы.
- Один полный сценарий воспроизводится в отдельном чате по планам, используя handoff вместо полного transcript предыдущей сессии.

## 13. GitHub-репозиторий и модель исполнения

**Целевой репозиторий:** [Modik12345/Speculative-Biology-Skills-SBS-](https://github.com/Modik12345/Speculative-Biology-Skills-SBS-). Владелец репозитория уже создал его; на момент ревизии ветка `main` содержит `LICENSE`, а файлы проекта предстоит добавить.

### 13.1. Предлагаемая структура репозитория

```text
.
├── AGENTS.md
├── README.md
├── LICENSE
├── PLAN_CREATE_Speculative_Biology_Skills.md
├── plans/
│   ├── PLAN_00_...md
│   ├── ...
│   └── PLAN_13_...md
├── .agents/
│   └── skills/
│       ├── stellar-system-design/SKILL.md
│       ├── planetary-interior/SKILL.md
│       ├── planetary-geodynamics/SKILL.md
│       ├── planetary-geography/SKILL.md
│       ├── planetary-climate/SKILL.md
│       ├── planetary-hydrology/SKILL.md
│       ├── planetary-geochemistry/SKILL.md
│       ├── biogeography/SKILL.md
│       └── speculative-biology/SKILL.md
├── schemas/
├── src/sbs/
├── tools/
├── configs/
├── environments/
├── tests/
│   ├── unit/
│   ├── adapters/
│   ├── fixtures/
│   └── skill-evals/
├── results/
│   ├── index/
│   └── reports/
├── runs/                 # локальные тяжёлые outputs; не коммитить по умолчанию
└── .github/workflows/
    ├── ci.yml
    ├── validate-results.yml
    └── release.yml
```

Канонический repo-local формат навыков для Codex — `.agents/skills/<skill-id>/SKILL.md`, с корневым `AGENTS.md` для правил репозитория. При экспорте в другой host создаётся проверяемый host-specific пакет; не поддерживать вручную расходящиеся копии одного skill.

### 13.2. GitHub Actions — только автоматизация, подходящая hosted runner

- `ci.yml`: запуск на `pull_request`, `push` в `main` и `workflow_dispatch`; проверка Markdown/frontmatter, ссылок, YAML/JSON Schema, структуры skills, Python unit tests, адаптеров, тестовых fixtures и лицензий.
- `validate-results.yml`: запуск при добавлении/изменении небольших `results/index/*.json` и отчётов; проверка `run_id`, SHA, версии инструментов, конфигураций, units, grids, epochs, checksums и ссылок на релизные файлы. Формирует диагностический отчёт и загружает его как Actions artifact.
- `release.yml`: ручная или tag-based сборка утверждённого набора навыков, схем, инструкций и release notes. Публиковать только проверенные файлы.
- Для workflow использовать минимальные `permissions`, фиксированные версии actions и не запускать автоматические записи в `main` без отдельного разрешения.

GitHub-hosted runner — временная машина job, а не постоянная научная рабочая станция. Для публичных репозиториев standard runners бесплатны, но их ресурсы ограничены; Actions artifacts предназначены для результатов конкретных workflow и имеют настраиваемый срок хранения. Поэтому Actions не выполняет полноценные 3D ASPECT, длительные ExoPlaSim GCM или большие глобальные Landlab runs.

### 13.3. Локальные научные расчёты и публикация результатов

1. Клонировать репозиторий и переключиться на stage branch `stage/<id>-<slug>`.
2. Создать только environment текущего этапа по закреплённому lock/environment file.
3. Запустить тяжёлую модель на локальном оборудовании через stage runner/config. Полный запуск всегда выполняется после проверок входной схемы, размерностей и короткого solver smoke test.
4. Сохранять расчёты в `runs/<planet_id>/<stage_id>/<run_id>/`: `config/`, `logs/`, `raw/`, `derived/`, `reports/`, `run-manifest.json`.
5. В `run-manifest.json` записывать commit SHA, clean/dirty состояние рабочей копии, tool/package versions, environment lock hash, входные config/data hashes, точную команду, OS/CPU/RAM, grid/resolution, epochs/time range, units, seeds (если применимо), runtime, exit status, output checksums и известные ограничения.
6. Большие raw solver outputs и временные промежуточные файлы не коммитить. `runs/` должен быть в `.gitignore`. В Git хранить input configs, схемы, source code, fixtures, run manifests, небольшие проверочные outputs и summary/report.
7. Большие локальные результаты публиковать как GitHub Release assets (через `gh release upload`) с соответствующим `run-manifest.json`, checksums и ссылкой в `results/index/`. GitHub Releases позволяют прикреплять файлы до 2 GiB каждый. Actions artifacts использовать для временных CI outputs и отчётов, а не как постоянное хранилище многогигабайтных научных массивов.
8. Когда манифест/сводка попадают в репозиторий, Actions проверяет provenance и структуру результата, но не утверждает научную корректность модели автоматически.

Нельзя рассчитывать на то, что файл с локального компьютера автоматически станет Actions artifact. Workflow может приложить только файл, доступный самому runner в ходе его выполнения; для локальных тяжёлых результатов применяются Release assets или хранение выбранных малых результатов в Git.

### 13.4. Разделение вычислительной нагрузки

| Этап | Где выполнять полноценный run | Что проверяет Actions |
|---|---|---|
| 01 VPLanet | Локально для проектных сценариев и длинной эволюции | Parser, schemas, единицы, короткие fixture cases |
| 02 BurnMan | Локально для profile sweeps и sensitivity | Parser, profile schema, единицы и контрольный малый расчёт |
| 03 ASPECT | Локально; 3D spherical-shell runs | ASCII adapter, configuration schema, postprocessor и fixture outputs |
| 04 GIS | Локально для планетарных массивов/карт | CRS/grid metadata и проверка малых тестовых растров |
| 05 ExoPlaSim | Локально для climate integrations | `landmap`/`topomap` conversion, config schema, parser и небольшие fixture checks |
| 06 Landlab | Локально для глобальных/high-resolution runs | Выбранные components на тестовой сетке, budget/continuity checks |
| 07 Discopt | Локально для больших parameter sweeps | Малые chemical-equilibrium fixtures, convergence/status schema |
| 08–13 Skills, biology, audits, release | Локально для больших datasets; Actions для детерминированных проверок | Skill evals, schemas, consistency tests, reports and packaging |

### 13.5. Git-процесс

- `main` содержит проверенную базовую версию.
- Один дочерний план — одна stage branch и отдельный PR; в одном чате не реализовывать соседние этапы.
- PR должен включать handoff, результаты тестов, run-manifest links и обновление статуса плана.
- После одобрения PR мержится в `main`; следующий чат начинается с `main` и handoff предыдущего этапа.
- Тяжёлые данные не включаются в PR без необходимости; большие bundles прикрепляются к GitHub Release, а в PR сохраняются манифест и ссылки.

## 14. Источники и документация для повторной проверки

### Worldbuilding и biology skills
- [Worldbuilding Codex](https://github.com/alainator/worldcodex)
- [Codex `designing-worlds`](https://github.com/alainator/worldcodex/blob/master/.claude/skills/designing-worlds/SKILL.md)
- [Codex `civilization-build`](https://github.com/alainator/worldcodex/blob/master/.claude/commands/civilization-build.md)
- [Specbio skill](https://github.com/wizzeh/skills/blob/main/skills/specbio/SKILL.md)
- [Specbio constraints](https://github.com/wizzeh/skills/blob/main/skills/specbio/references/constraints.md)

### Expert and geoscience skills
- [K-Dense Scientific Agents](https://github.com/K-Dense-AI/scientific-agents)
- [Geoscience Skills](https://github.com/SteadfastAsArt/geoscience-skills)
- [GeoAI Skills](https://github.com/muend/geoai-skills)
- [Discopt Speciation](https://github.com/jkitchin/discopt-speciation)

### Main scientific tools
- [VPLanet documentation](https://virtualplanetarylaboratory.github.io/vplanet/)
- [VPLanet releases](https://github.com/VirtualPlanetaryLaboratory/vplanet/releases)
- [Astropy](https://www.astropy.org/)
- [BurnMan](https://geodynamics.github.io/burnman/)
- [ASPECT BurnMan cookbook 3.1.0](https://aspect-documentation.readthedocs.io/en/v3.1.0/user/cookbooks/cookbooks/burnman/doc/burnman.html)
- [ASPECT 3D spherical shell postprocessing](https://aspect-documentation.readthedocs.io/en/stable/user/cookbooks/cookbooks/shell_3d_postprocess/doc/shell_3d_postprocess.html)
- [ExoPlaSim 3.4.2 documentation](https://exoplasim.readthedocs.io/en/latest/)
- [ExoPlaSim model inputs](https://exoplasim.readthedocs.io/en/latest/source/exoplasim.html)
- [Landlab](https://landlab.csdms.io/)
- [Landlab IcosphereGlobalGrid](https://landlab.csdms.io/generated/api/landlab.grid.icosphere.html)
- [QGIS](https://qgis.org/)
- [GDAL](https://gdal.org/)

### GitHub and skill-host workflow
- [Target repository](https://github.com/Modik12345/Speculative-Biology-Skills-SBS-)
- [Codex repo-local skills and GitHub Actions workflow](https://developers.openai.com/blog/skills-agents-sdk)
- [Codex skill evaluation guidance](https://developers.openai.com/blog/eval-skills)
- [GitHub-hosted runners](https://docs.github.com/en/actions/reference/runners/github-hosted-runners)
- [GitHub Actions artifacts](https://docs.github.com/en/actions/tutorials/store-and-share-data)
- [GitHub Releases and asset limits](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)

**Обязательное правило повторной проверки:** названия, версии и API в этом документе — ориентир на 28.12.2026. Перед исполнением конкретного плана проверить upstream changelog, install instructions, requirements, license, tests и version-specific docs. Если skill или solver изменился, обновить дочерний план и матрицу совместимости до запуска реализации.