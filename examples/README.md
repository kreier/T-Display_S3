# CircuitPython Examples for T-Display-S3

Starter scripts designed for students and quick hardware verification on the LILYGO T-Display-S3 running CircuitPython 9.x / 10.x.

## Required Libraries

Copy these from the matching [Adafruit CircuitPython Library Bundle](https://circuitpython.org/libraries) into `CIRCUITPY/lib/`:

- `adafruit_st7789.mpy` (only needed when initializing the display manually via `paralleldisplaybus`)
- `adafruit_display_text` (folder — used for text labels)
- `terminalio` (built into CircuitPython)
- For Wi-Fi HTTP (`04_wifi_http_json.py`): `adafruit_connection_manager.mpy`, `adafruit_requests.mpy`
- For BME280 (`05_bme280_sensor.py`): `adafruit_bme280/`, `adafruit_bus_device/`, `adafruit_register/`
- For BH1750 (`06_bh1750_light_sensor.py`): `adafruit_bh1750.mpy`, `adafruit_bus_device/`, `adafruit_register/`

## How to Run an Example

1. Make sure CircuitPython for [`lilygo_tdisplay_s3`](https://circuitpython.org/board/lilygo_tdisplay_s3/) is installed.
2. Copy the desired `.py` file to the root of your `CIRCUITPY` drive and rename it to `code.py`.
3. Open a serial console (e.g., Thonny, Mu, or `screen`) to see print output and any errors.

## Included Scripts

| File | Description |
|------|-------------|
| [`01_hello_display.py`](01_hello_display.py) | Enables `LCD_POWER_ON`, initializes the 320×170 ST7789 display, and draws a colored banner with text. |
| [`02_buttons_and_battery.py`](02_buttons_and_battery.py) | Shows live state of both onboard buttons (`GPIO0` / `GPIO14`) and estimates LiPo battery voltage from `GPIO4`. |
| [`03_i2c_scanner.py`](03_i2c_scanner.py) | Scans the STEMMA QT / Qwiic I2C bus (`SDA` `GPIO18`, `SCL` `GPIO17`) and displays detected device addresses. |
| [`04_wifi_http_json.py`](04_wifi_http_json.py) | Connects to Wi-Fi using `settings.toml` (see [`settings.toml.example`](settings.toml.example)), fetches JSON over HTTPS, and displays status and IP. |
| [`05_bme280_sensor.py`](05_bme280_sensor.py) | Reads temperature, humidity, pressure, and altitude from a BME280 sensor over STEMMA QT / Qwiic I2C. |
| [`06_bh1750_light_sensor.py`](06_bh1750_light_sensor.py) | Reads ambient light (lux) from an Adafruit BH1750 STEMMA QT module and renders a live brightness bar and condition label. |

## Note on Display Power & Pin Aliases

The T-Display-S3 drives its 1.9" ST7789 LCD over an 8-bit parallel (I8080) bus. Two details are worth remembering:

- **Power Enable (`GPIO15` / `board.LCD_POWER_ON`):** Must be driven `True` (HIGH) before the screen and backlight will turn on.
- **Non-consecutive Data Pins:** `LCD_D0`–`D3` are `GPIO39`–`42`, while `LCD_D4`–`D7` jump over UART0 (`43`/`44`) to `GPIO45`–`48`.

Each example checks for built-in `board.DISPLAY` first and falls back to initializing `paralleldisplaybus.ParallelBus` using `board.LCD_*` aliases (or raw `microcontroller.pin.GPIO*` names).
