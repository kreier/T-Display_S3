# T-Display S3

![GitHub License](https://img.shields.io/github/license/kreier/T-Display_S3)
![GitHub Release](https://img.shields.io/github/v/release/kreier/T-Display_S3)

Support, documentation, and student-friendly examples for running **CircuitPython** on the [LILYGO T-Display-S3](https://github.com/Xinyuan-LilyGO/T-Display-S3) (ESP32-S3 with a 1.9" 170×320 ST7789 parallel-bus LCD, Wi-Fi, BLE, and LiPo support).

![picture T-Display S3](docs/T-DISPLAY-S3.jpg)

## CircuitPython Status

**Official CircuitPython support is now available** for the LILYGO T-Display-S3 (added starting in CircuitPython 9.0.x alongside ESP32-S3 parallel display bus support).

- **Firmware Download:** https://circuitpython.org/board/lilygo_tdisplay_s3/
- **Board Definition Source:** https://github.com/adafruit/circuitpython/tree/main/ports/espressif/boards/lilygo_tdisplay_s3
- **CircuitPython Library Bundle:** https://circuitpython.org/libraries
- **LILYGO Hardware Repo:** https://github.com/Xinyuan-LilyGO/T-Display-S3

> Earlier notes from 2023–2024 on researching parallel-bus support and Makerfabs reference boards are preserved in [history/README.md](history/README.md).

## Key Specifications

- **MCU:** ESP32-S3 dual-core Xtensa LX7 @ 240 MHz
- **Memory:** 8 MB PSRAM, 16 MB Flash
- **Display:** 1.9" IPS ST7789 TFT LCD (170×320, 8-bit Intel 8080 parallel bus)
- **Wireless:** Wi-Fi 802.11 b/g/n, Bluetooth LE 5.0
- **Controls:** 2 onboard buttons (`BOOT`/GPIO0 and `USER`/GPIO14) + `RESET`
- **Power:** USB-C, LiPo JST connector with charging circuit, battery voltage ADC (`GPIO4`)
- **Expansion:** Qwiic / STEMMA QT I2C connector (`SDA` GPIO18, `SCL` GPIO17)

## Quick Start

1. **Enter download mode** (first-time flash):
   - Hold the **BOOT** button (`GPIO0`).
   - Press and release **RESET**.
   - Release **BOOT**.
2. **Flash CircuitPython:**
   - Download the latest `.bin` (for `esptool` / web installer) or `.uf2` (if TinyUF2 is installed) from the [CircuitPython board page](https://circuitpython.org/board/lilygo_tdisplay_s3/).
   - Follow the flashing instructions on that page.
3. **Verify `CIRCUITPY`:**
   - Reset the board; a `CIRCUITPY` USB drive should appear on your computer.
4. **Install libraries** (for examples using `adafruit_st7789` or `adafruit_display_text`):
   - Download the matching version of the [Adafruit CircuitPython Bundle](https://circuitpython.org/libraries) and copy needed modules into `CIRCUITPY/lib/`.

## Hardware Pinout Reference

Based on the official [Xinyuan-LilyGO/T-Display-S3](https://github.com/Xinyuan-LilyGO/T-Display-S3) hardware configuration:

| Function | ESP32-S3 GPIO | Notes |
|----------|---------------|-------|
| `LCD_POWER_ON` | `GPIO15` | **Must be set HIGH** to power the display & backlight |
| `LCD_BL` | `GPIO38` | Backlight control |
| `LCD_D0` – `LCD_D3` | `GPIO39`, `40`, `41`, `42` | Parallel data bus (low nibble) |
| `LCD_D4` – `LCD_D7` | `GPIO45`, `46`, `47`, `48` | Parallel data bus (high nibble; skips UART0 `43`/`44`) |
| `LCD_RST` | `GPIO5` | Display reset |
| `LCD_CS` | `GPIO6` | Chip select |
| `LCD_DC` | `GPIO7` | Data / Command |
| `LCD_WR` | `GPIO8` | Write strobe |
| `LCD_RD` | `GPIO9` | Read strobe |
| `BOOT` Button | `GPIO0` | Active LOW (used for download mode) |
| `USER` Button | `GPIO14` | Active LOW |
| `BAT_VOLT` | `GPIO4` | Battery voltage divider ADC |
| `I2C SDA` | `GPIO18` | Qwiic / STEMMA QT |
| `I2C SCL` | `GPIO17` | Qwiic / STEMMA QT |

## Starter Examples

See [examples/](examples/) for ready-to-use CircuitPython scripts:

- [`01_hello_display.py`](examples/01_hello_display.py) — Initialize the 320×170 ST7789 display and draw a colored background with text.
- [`02_buttons_and_battery.py`](examples/02_buttons_and_battery.py) — Monitor both onboard buttons and the LiPo battery voltage on screen.
- [`03_i2c_scanner.py`](examples/03_i2c_scanner.py) — Scan the STEMMA QT / Qwiic I2C bus and display connected sensor addresses.
- [`04_wifi_http_json.py`](examples/04_wifi_http_json.py) — Connect to Wi-Fi (via `settings.toml`, see [`settings.toml.example`](examples/settings.toml.example)) and display JSON fetched over HTTPS.
- [`05_bme280_sensor.py`](examples/05_bme280_sensor.py) — Read temperature, humidity, pressure, and altitude from a BME280 over STEMMA QT / Qwiic.
- [`06_bh1750_light_sensor.py`](examples/06_bh1750_light_sensor.py) — Read ambient light (lux) from an Adafruit BH1750 STEMMA QT module with a live brightness bar.

## Repository Structure

```text
.
├── docs/        # GitHub Pages documentation and board photo
├── examples/    # CircuitPython starter scripts for students
└── history/     # Project background and MCU comparison table
```

## License

This repository is licensed under the [MIT License](LICENSE).
