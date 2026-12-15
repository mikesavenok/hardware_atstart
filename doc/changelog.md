# Журнал выполненных работ

## 2026-12-15 — Линейка PLC-START, ветка переименована base_plc → plc_start

- `git branch -m base_plc plc_start`; файлы `main_board.*` и ветка `main` не
  затронуты.
- Линейка — `PLC-START`, ветка разработки — `plc_start`; шелкография платы —
  `PLC-START` / `Rev 01` / `Cline` (ревизия — два разряда).
- `doc/scope.md`: заголовок и раздел «Состав plc_start», строка о линейке,
  шелкография.
- `doc/README.md`, `doc/eg_units.md`: ссылки `base_plc` → `plc_start`.
- Прежние записи changelog не переписываются.

## 2026-12-14 — Разбор схем EG зафиксирован в документации

- Добавлен `doc/eg_units.md`: все 16 стр. PDF EG (листы 1–12) — состав,
  решение «берём/нет», номиналы и цепи PWR, ISO, вход/защита X9 и выход X10,
  RS-485 (ST1480 + X10), USB (FT230X + ADUM1281), Ethernet X5, справочно
  PHY KSZ8081, MCU MKV58, CAN/M-Bus, CIDC; связи листов и система обозначений.
- Добавлен `doc/eg_pdf_text.py` — выгрузка текстового слоя PDF EG по страницам
  в `output/eg_pages/pNN.txt` (PyMuPDF), чтобы не рендерить страницы заново.
- Gerber EG (`C:\Embedded\Artery\EG\Gerber`, rev003) для схемы не используется:
  в нём нет позиций, номиналов и цепей; только как механическая сверка.
- `doc/README.md`: ссылки на `eg_units.md` и `eg_pdf_text.py`.
- Добавлен `doc/atstart_ref.md` — справка AT32F437ZMT7 / AT-START-F437
  (HEXT 8 МГц → PLL 250 МГц, PA8 = CLKOUT1 25 МГц, RMII-пины AT32, DM9162
  addr 0x03, USART1/2/3 с DE, I2C1 PB6/PB7) из проекта прошивки.
- `.clinerules`: в стартовый чек-лист добавлена ссылка на `doc/eg_units.md`
  и `doc/atstart_ref.md` — схемы заново не изучать.

## 2026-12-14 — Ветка base_plc, решения по составу

- Создана ветка `base_plc` от `main` (367fe6e); `main` — прежняя схема
  `Mini_Control_24v`.
- `doc/scope.md`: AT32F437ZMT7 — функциональный и конструктивный аналог
  STM32F429ZIT6 (LQFP144).
- `doc/scope.md`: Ethernet DM9162 (обвязка по AT-START-F437); RS-485 2× —
  USART1 внешний мир (Modbus RTU), USART2 модули расширения (iobus); CAN нет;
  питание и защита от помех по EG; проверка доступности компонентов в РФ.
- `doc/scope.md`: внешние цепи — 24 В, Ethernet RJ45 HR911105A, USB type B
  (настройка), RS-485 2×; X7/X8 (IDC-10) исключены.
- `doc/scope.md`: не входят DI/DO, аналог (задел), M-Bus, память.
- `doc/scope.md`: шелкография — `BasePLC` / `Rev 01` / `Cline` (ревизия — два
  разряда).
- Добавлен `doc/Datasheet AT32F435_437.pdf`.
- Живой IPC с KiCad восстановлен (проект открыт пользователем).

## 2026-12-14 — Зафиксирован объём проекта

- Добавлен `doc/scope.md`: цель переработки, исходные данные (EG, прошивка,
  руководство AT-START-F437), состав текущей платы, открытые вопросы.
- DI/DO и аналоговые каналы в текущую плату не входят (задел на будущую плату).
- В `doc/README.md` добавлен раздел «Документы» со ссылками.

## 2026-12-14 — Переименование проекта Mini_Control_24v -> main_board

Коммит `16832ee` (переоформлено через `--amend` после `c8fb5b1`).

- `git mv Mini_Control_24v.kicad_pro -> main_board.kicad_pro`
- `git mv Mini_Control_24v.kicad_sch -> main_board.kicad_sch`
- `git mv Mini_Control_24v.kicad_pcb -> main_board.kicad_pcb`
- Обновлены жёсткие ссылки на старое имя:
  - `main_board.kicad_pro`: `meta.filename`, `schematic.top_level_sheets[0].filename`;
  - `main_board.kicad_pcb`: 19 × `(sheetfile "main_board.kicad_sch")`;
  - все шесть `.kicad_sch`: имя проекта в `(instances ...)` изменено на `main_board`.
- MCP перенастроен на `main_board.*`, повторно выполнены ERC/DRC — результаты идентичны состоянию до переименования, в отчётах `source` = `main_board.kicad_sch` / `main_board.kicad_pcb`.

## 2026-12-14 — Очистка репозитория

Коммит `80b1c36`.

- Из отслеживания удалены архивы бэкапов и локальные файлы `.kicad_prl`.
- Добавлен `.gitignore` (`output/`, `.history/`, `*-backups/`, `*.kicad_prl`, `*.lck`, `~*`, `fp-info-cache`).
- В репозитории остались только схема, плата, файл проекта, `Gerber/` и `.gitignore`.

## 2026-12-14 — Добавлены правила и документация

- Создан `.clinerules` с правилами проекта (git, KiCad, документация).
- Создана папка `doc/` с описанием проекта и этим журналом.
