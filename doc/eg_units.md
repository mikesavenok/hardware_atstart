# EG kB.EG-02 (rev010) — разбор по листам

Источник: `C:\Embedded\Artery\EG\Схема\kB.EG-02-rev010.pdf` (16 стр. PDF, 12
листов). Gerber/сборка/трафарет — rev003, для схемы не используются.

## Листы

| Стр. | Лист | Узел | Содержимое | Решение |
|---|---|---|---|---|
| 1 | 1 | — | блок-схема, связи листов | справочно |
| 2 | 2 | ISO | ADUM162N1BRZ (DD1): 4 канала вперёд (UART_TX, RE/DE ×2), 2 назад (UART_RX ×2); 0Ω R5..R16; активность UART — HL1/HL2 (KPTB-1612SURKCGKC) с 620Ω R1..R4; CAN-ветви зачёркнуты | берём |
| 3 | 3 | PWR | TPS54360DDAR 24→≈5 В; LM3671MF-3.3 5→3.3VCC; AM1D-0503SH30Z 5→3.3VISO; HL3 | берём |
| 4 | 4 | PHY | KSZ8081RNBIA-TR, ZQ1 25 МГц, REXT 6.49к, strap | не берём (DM9162) |
| 5 | 5 | MCU | MKV58F1M0; супервизор MCP120T-300I/TT; SWD X1 DS1021-2*5SF1-1; HL5 | идеи берём |
| 6–8 | 6 | RS485 ×3 | ST1480ABDR, канал одинаковый | берём канал, 2 экз. |
| 9–10 | 7 | CAN ×2 | исключено | нет |
| 11 | 8 | M-Bus | исключено | нет |
| 12 | 9 | Ethernet | X5 HR911105A + 49.9Ω + 220Ω LED | берём (X5) |
| 13 | 10 | USB | X6 USB-B + FT230XQ-R + ADUM1281BRZ | берём |
| 14 | 11 | CIDC | X7/X8 IDC-10, I2C-расширитель, RS485_2 | исключено |
| 15 | 12 | C15EDGRC | X9 (24В + M-Bus), X10 (2×RS-485), фильтры и защита | берём (без M-Bus) |
| 16 | — | — | пустой лист | — |

## Обозначения и экземпляры

- Суффикс `.N` у позиции — номер листа EG: `DD11.6.1` — лист 6 (RS485),
  экземпляр 1. Экземпляры: RS485 — U5.1..U5.3, CAN — U6.1/U6.2.
- Связи листов (стр. 1): MCU — RMII↔PHY↔Ethernet (X5), UART_0↔USB, UART_1..4
  и CAN_0/1 → ISO, I2C/CONTR → CIDC, RESET/PWR; ISO → UART_ISO_0/1 →
  RS485_0/1, CAN_ISO_0/1 → CAN_0/1; RS485_2 — с MCU напрямую (без ISO);
  M-Bus — UART_4 + RE/DE; C15EDGRC — клеммники X9/X10.

## Питание (стр. 3)

- DA3 TPS54360DDAR: +24VPWR → +5VPWR. R17 91к/R18 12к (EN), R21 100к (RT),
  C12 0.1мкФ (BOOT), L2 4.7мкГн, VD1 STPS1H100UY, R22 11к/R23 2к (FB),
  R20 30к + C7 1000пФ (COMP), C13..C16 22мкФ ×4, вход C3 0.1мкФ.
- DA2 LM3671MF-3.3: +5VPWR → +3.3VCC. L1 2.2мкГн, C6 4.7мкФ, C11 47мкФ.
- DA1 AM1D-0503SH30Z: +5VPWR → +3.3VISO/GNDISO (1 Вт). C4 1мкФ, C8 2.2мкФ,
  C9 0.1мкФ.
- HL3 KPH-1608CGCK + R19 620Ω — индикатор 3.3 В.

## Вход 24 В и защита (стр. 15, X9)

- X9 15EDGRC-3.5-05P-14-00A(H): 1 +24VIN, 2 COM, 3 PE, 4/5 M-Bus±.
- +24VIN → L12 ferrite → VD12 MURS120T3G (послед., защита от переполюсовки)
  → +24VPWR; C70 0.1мкФ до фильтра, C71 0.1мкФ и C72 0.01мкФ после, C74 100мкФ;
  VD11 SMAJ40A между +24VPWR и GND.
- COM → L13 ferrite → GND (минус AM1D-0503, системная земля).
- PE → C73 0.01мкФ → GNDISO (земля изолированной стороны; к ней же COM TVS
  RS-485 на X10).

## RS-485 (стр. 6 и 15)

- DD11.6.x ST1480ABDR: RO→UART_RX, DI←UART_TX, /RE+DE→RE/DE; R71 10к (RE/DE
  на GND), R72 10к (RO на VCC), C49 0.1мкФ; A→RS485_P, B→RS485_N.
- Выход X10 15EDGRC-3.5-05P: 1/2 RS485_0 A/B, 3/4 RS485_1 A/B, 5 COM=GNDISO.
- Канал 0: L10 11мкГн, R101/R102 12Ω, TVS VD9 SM712-02HTG.
- Канал 1: L11 11мкГн, R97/R98 12Ω, TVS VD8 SM712-02HTG.
- Каналы RS485_0/1 — через ISO (ADUM162), RS485_2 — без изоляции на CIDC.

## USB (стр. 13)

- X6 DS1099-WN0 (USB type B): 1 VCC, 2 DATA−, 3 DATA+, 4 GND, 5 SHELL.
- VBUS → L6 ferrite → FT230XQ-R (DD14) VCC (5 В); C56 0.1мкФ, C57 4.7мкФ.
- 3V3OUT (8) → VCCIO (1) и VDD1 изолятора; R84 10к на RESET; C63/C64 0.1мкФ.
- D−/D+: R82/R83 27Ω, C58/C60 47пФ, VD2 CD0603-S01575.
- DD13 ADUM1281BRZ (1+1): TXD→VIB→VOB→UART_RX; UART_TX→VIA→VOA→RXD;
  VDD2 = +3.3VCC, C65 0.1мкФ; RE/DE не подключён.

## Ethernet (стр. 12)

- X5 HR911105A: R74..R77 49.9Ω на выводы 1,2,3,6 (пары), средние точки —
  C51/C52 0.1мкФ; C53 10мкФ, C54/C55 0.1мкФ; L5 ferrite; LED через R78/R79 220Ω;
  R80/R81 0Ω — в схеме пометка «DEL !!!» (не ставить).

## PHY (стр. 4, справочно — у нас DM9162)

- DD2 KSZ8081RNBIA-TR, RMII: страпы CONFIG0..2, PHYAD0/1, DUPLEX, ISO;
  ZQ1 25 МГц + C17/C18 18пФ; R24 6.49к (REXT); R25 10к, R26 4.7к;
  C19..C22, C24 0.1мкФ; C20/C23 10мкФ; L3 ferrite; nINT/NAND_TREE, nRST,
  LED0/NWAYEN, LED1/SPEED.

## MCU (стр. 5, справочно — у нас AT32F437ZMT7)

- DD3 MKV58F1M0VLL24 (Kinetis KV58); DA4 MCP120T-300I/TT на RESET (R48 10к,
  C45 0.1мкФ); X1 DS1021-2*5SF1-1 (SWD-10: VTref, TMS, TCK, TDO, TDI, #RES,
  TRST, GND); X2 DM3AT-SF-PEJM5 (microSD, R49..R52/R68..R70 10к, R53 10Ω);
  R28/R30/R33..R35 100Ω; C25, C29, C36 0.1мкФ, C31 10мкФ, C37 1000пФ;
  HL5 KPH-1608SURCK + R43 620Ω. Сети MCU: UART_TX_1..4/RX_1..4, I2C_SCL_0/1,
  SPI/CS/ALARM/STB (не используются).

## CAN и M-Bus (стр. 9–11, исключено)

- CAN: 2 трансивера с CAN_BUS_0/1 на X10 (R95/R96/R99/R100 12Ω, VD10
  SM712-02HTG); M-Bus (стр. 11): UART_4 + RE/DE → MBUS± на X9 (4/5). Не берём.

## CIDC (стр. 14, исключено)

- X7/X8 IDC-10MS: 1 RS485_A, 2 RS485_B, 3 #INT, 4/7 GND, 5/6 +24V, 8 #RES,
  9 I2C_SCL, 10 I2C_SDA; TVS USBLC6-2SC6 (VD4/VD5); I2C-расширитель (DD15),
  буферы SN74LVC1G32DBVR/SN74LVC2G17DCKR, ключи MUN5235DW1T1G/DMN62D0UDW-7,
  RS485_2 через L7 11мкГн, VD8 SM712-02HTG, 12Ω → RS485C_P/N; #RES, INT,
  PWR_ON/SLAVE_ON. В plc_start не входит.

## Где искать детали без просмотра PDF

- Текст PDF по страницам: `doc/eg_pdf_text.py` (PyMuPDF) — извлечение
  текстовых слоёв в `output/eg_pages/pNN.txt` (обозначения, номиналы, цепи);
  запуск: `python doc\eg_pdf_text.py`. Рендер PNG при необходимости —
  `pix = page.get_pixmap(dpi=150)`.

## Итог для plc_start

- Берём: питание (стр. 3), вход/защиту X9 и выход X10 (стр. 15), канал
  RS-485 (стр. 6), USB с изоляцией (стр. 13), X5 (стр. 12), супервизор и SWD.
- Не берём: PHY KSZ8081 (у нас DM9162), CAN, M-Bus, CIDC X7/X8 с RS485_2.
