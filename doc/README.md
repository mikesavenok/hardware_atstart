# Проект main_board (ранее Mini_Control_24v)

Плата управления 24 В, KiCad 10.

## Корневые файлы

| Файл | Назначение |
|---|---|
| `main_board.kicad_pro` | файл проекта KiCad |
| `main_board.kicad_sch` | корневая схема (`Корневой лист`) |
| `main_board.kicad_pcb` | плата |
| `Gerber/` | экспортированные Gerber-файлы и BOM (`Mini_Control_24v.csv`) |

## Листы схемы

- `main_board.kicad_sch` — корневой лист
- `USB_Interface.kicad_sch` — USB-интерфейс
- `Digital_inputs.kicad_sch` — цифровые входы
- `Digital_Outputs.kicad_sch` — цифровые выходы
- `Power_Supply.kicad_sch` — питание
- `RS_485_interface.kicad_sch` — интерфейс RS-485

## Текущее состояние

- Плата: 60 компонентов, 0 дорожек / переходов / полигонов — не трассирована.
- ERC: 1 нарушение, помеченное как исключённое — `pin_not_connected` на выводе `SH` разъёма J7 (`/USB_Interface/`); исключение записано в `erc_exclusions` файла `main_board.kicad_pro`.
- DRC: 2 предупреждения `Silkscreen clipped by board edge` и 171 неподключённый элемент (следствие отсутствия трассировки); расхождений схема/плата нет.

## Документы

- [scope.md](scope.md) — объём работ, исходные данные, состав платы.
- [eg_units.md](eg_units.md) — разбор схем EG (kB.EG rev010) по листам: что
  берём в plc_start, цепи, номиналы, защита.
- [atstart_ref.md](atstart_ref.md) — справка AT32F437ZMT7 / AT-START-F437:
  тактирование, RMII+DM9162, USART1/2/3 с DE (из проекта прошивки).
- [eg_pdf_text.py](eg_pdf_text.py) — выгрузка текстового слоя PDF EG в
  `output/eg_pages/pNN.txt` (PyMuPDF).
- [changelog.md](changelog.md) — история выполненных изменений.
