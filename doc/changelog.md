# Журнал выполненных работ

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
