# Справка AT32F437ZMT7 / AT-START-F437 (для новой схемы)

Источник: `C:\Embedded\Artery\workspace\AT32F437ZMT7_WorkBench`
(`BOARD_ETH_NOTES.md`, `doc/PINMAP.md`). Ниже — карта пинов текущей прошивки
AT-START-F437; окончательное назначение задаёт новая схема (прошивка
перенастраивается под неё).

## Тактирование

- HEXT 8 МГц → PLL 250 МГц; источник PLL — HEXT, не HICK
  (`crm_pll_config(CRM_PLL_SOURCE_HEXT, 125, 1, CRM_PLL_FR_4)`).
- PA8 = CLKOUT1 (PLL/5/2 = 25 МГц) → XI PHY: кварца у DM9162 на плате нет.

## Ethernet: EMAC RMII + DM9162

| сигнал | пин | режим |
|---|---|---|
| REF_CLK (50 МГц от PHY) | PA1 | MUX 11 |
| MDIO | PA2 | MUX 11 |
| MDC | PC1 | MUX 11 |
| CRS_DV | PD8 | MUX 11 |
| RXD0 | PD9 | MUX 11 |
| RXD1 | PD10 | MUX 11 |
| TX_EN | PG11 | MUX 11 |
| TXD0 | PG13 | MUX 11 |
| TXD1 | PG14 | MUX 11 |
| PHY RESET# (0 = сброс) | PE15 | GPIO out |
| PHY power-down (0 = работа) | PG15 | GPIO out |
| 25 МГц на PHY | PA8 | CLKOUT1, MUX 0 |

- PHY DM9162, MDIO-адрес 0x03 (ID 0x0181B8A0); автосогласование включено.
- После подачи 25 МГц PHY нужна пауза ~50 мс на захват PLL.

## RS-485 / Modbus RTU (DE аппаратный)

| порт | TX | RX | DE |
|---|---|---|---|
| USART1 | PA9 | PA10 | PA12 |
| USART2 | PD5 | PD6 | PD4 |
| USART3 | PB10 | PB11 | PB14 |

Проверен USART1 (Modbus RTU, slave 1); USART2/USART3 прошивкой проверялись
как пины, DMA: USART1 — DMA1_CH2/CH3, USART2 — CH4/CH5, USART3 — CH6/CH7.

## Прочее

- I2C1: PB6 (SCL), PB7 (SDA), 100 кГц.
- LED: PD13, PD14, PD15; кнопка PA0.
- Сеть: 192.168.30.239/24.

## Что важно перенести в схему

- RMII-пины AT32 (PA1, PA2, PC1, PD8..PD10, PG11, PG13, PG14) — альт. функции
  смотреть в даташите AT32F435/437 (таблица AF), у STM32F429 они на других
  пинах — слепо копировать символ ST нельзя.
- DM9162: 50 МГц REF_CLK от PHY → PA1, 25 МГц от PA8 → XI PHY, RESET# и
  power-down — на GPIO (PE15/PG15 в прошивке).
- HEXT 8 МГц — кварц + PLL от HEXT.
