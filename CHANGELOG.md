# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-12-23

### Added
- Starter CircuitPython examples in `examples/` for the LILYGO T-Display-S3 (CircuitPython 9.x / 10.x):
  - `examples/01_hello_display.py` — Initializes the 320×170 ST7789 display (handles `LCD_POWER_ON` / `GPIO15`, uses `board.DISPLAY` when available with `paralleldisplaybus` fallback) and displays a greeting banner.
  - `examples/02_buttons_and_battery.py` — Displays live state for both onboard buttons (`GPIO0` / `GPIO14`) and estimated LiPo battery voltage from `GPIO4`.
  - `examples/03_i2c_scanner.py` — Scans the STEMMA QT / Qwiic I2C bus (`SDA` `GPIO18`, `SCL` `GPIO17`) and lists detected addresses on screen and serial.
  - `examples/04_wifi_http_json.py` — Connects to Wi-Fi via `settings.toml`, fetches JSON over HTTPS using `adafruit_connection_manager` and `adafruit_requests`, and displays status and IP information.
  - `examples/05_bme280_sensor.py` — Reads temperature, humidity, pressure, and altitude from a BME280 sensor over STEMMA QT / Qwiic I2C.
  - `examples/06_bh1750_light_sensor.py` — Reads ambient light (lux) from an Adafruit BH1750 STEMMA QT module and renders a live brightness bar with lighting condition labels.
  - `examples/settings.toml.example` — Template for Wi-Fi credentials on `CIRCUITPY/settings.toml`.
  - `examples/README.md` — Setup guide, required library list, and notes on display power and non-consecutive parallel bus pins.
- Hardware GPIO pinout reference table and Quick Start flashing instructions in `README.md`.

### Changed
- Updated `README.md` and `docs/README.md` to reflect official CircuitPython support (`lilygo_tdisplay_s3`) starting in CircuitPython 9.0.x, replacing the outdated late-2023 notes.
- Updated `history/README.md` with an official CircuitPython support update and minor typo fixes.

### Prior Foundation
- GitHub Pages (Jekyll) workflow with `/api/v1/status.json`.
- Project history notes and MCU comparison table in `history/README.md`.
- Board reference photo in `docs/T-DISPLAY-S3.jpg`.
