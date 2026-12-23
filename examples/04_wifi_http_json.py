"""04_wifi_http_json.py — Connect to Wi-Fi and fetch JSON on the T-Display-S3.

Setup:
  1. Copy examples/settings.toml.example to CIRCUITPY/settings.toml
     and set CIRCUITPY_WIFI_SSID and CIRCUITPY_WIFI_PASSWORD.

Required in CIRCUITPY/lib/:
  - adafruit_connection_manager.mpy
  - adafruit_requests.mpy
  - adafruit_display_text/
  - adafruit_st7789.mpy (if board.DISPLAY is not pre-initialized by firmware)
"""

import os
import time
import adafruit_connection_manager
import adafruit_requests
import board
import digitalio
import displayio
import microcontroller
import terminalio
import wifi
from adafruit_display_text import label

JSON_URL = "https://httpbin.org/get"
REFRESH_SECONDS = 60


def init_display():
    """Return the T-Display-S3 display object (landscape 320x170)."""
    power_pin = getattr(board, "LCD_POWER_ON", microcontroller.pin.GPIO15)
    lcd_power = digitalio.DigitalInOut(power_pin)
    lcd_power.switch_to_output(value=True)

    if hasattr(board, "DISPLAY") and board.DISPLAY is not None:
        return board.DISPLAY

    import paralleldisplaybus
    import adafruit_st7789

    displayio.release_displays()

    display_bus = paralleldisplaybus.ParallelBus(
        data_pins=(
            board.LCD_D0,
            board.LCD_D1,
            board.LCD_D2,
            board.LCD_D3,
            board.LCD_D4,
            board.LCD_D5,
            board.LCD_D6,
            board.LCD_D7,
        ),
        command=board.LCD_DC,
        chip_select=board.LCD_CS,
        write=board.LCD_WR,
        read=board.LCD_RD,
        reset=board.LCD_RST,
        frequency=15_000_000,
    )

    return adafruit_st7789.ST7789(
        display_bus,
        width=320,
        height=170,
        rotation=270,
        colstart=35,
    )


display = init_display()

root = displayio.Group()
display.root_group = root

bg = displayio.Bitmap(display.width, display.height, 1)
bg_pal = displayio.Palette(1)
bg_pal[0] = 0x0D1B2A
root.append(displayio.TileGrid(bg, pixel_shader=bg_pal))

title = label.Label(terminalio.FONT, text="Wi-Fi HTTP JSON", color=0xE0E1DD, scale=2, x=16, y=24)
lbl_wifi = label.Label(terminalio.FONT, text="Wi-Fi: connecting...", color=0xFFD166, scale=1, x=16, y=58)
lbl_ip = label.Label(terminalio.FONT, text="Local IP:  --", color=0xFFFFFF, scale=1, x=16, y=82)
lbl_status = label.Label(terminalio.FONT, text="HTTP:      waiting", color=0x4CC9F0, scale=1, x=16, y=108)
lbl_origin = label.Label(terminalio.FONT, text="Public IP: --", color=0x06D6A0, scale=2, x=16, y=140)

root.append(title)
root.append(lbl_wifi)
root.append(lbl_ip)
root.append(lbl_status)
root.append(lbl_origin)

ssid = os.getenv("CIRCUITPY_WIFI_SSID")
password = os.getenv("CIRCUITPY_WIFI_PASSWORD")

if not ssid:
    lbl_wifi.text = "Missing settings.toml!"
    lbl_wifi.color = 0xEF476F
    raise RuntimeError("Set CIRCUITPY_WIFI_SSID and CIRCUITPY_WIFI_PASSWORD in settings.toml")

print(f"Connecting to {ssid}...")
wifi.radio.connect(ssid, password)

local_ip = str(wifi.radio.ipv4_address)
lbl_wifi.text = f"Wi-Fi: {ssid}"
lbl_wifi.color = 0x06D6A0
lbl_ip.text = f"Local IP:  {local_ip}"
print(f"Connected! Local IP: {local_ip}")

pool = adafruit_connection_manager.get_radio_socketpool(wifi.radio)
ssl_context = adafruit_connection_manager.get_radio_ssl_context(wifi.radio)
requests = adafruit_requests.Session(pool, ssl_context)

while True:
    try:
        lbl_status.text = f"GET {JSON_URL}"
        lbl_status.color = 0xFFD166
        with requests.get(JSON_URL) as response:
            data = response.json()
            origin = data.get("origin", "unknown")
            lbl_status.text = f"HTTP {response.status_code} OK"
            lbl_status.color = 0x06D6A0
            lbl_origin.text = f"IP: {origin}"
            print(f"HTTP {response.status_code} — origin: {origin}")
    except (OSError, RuntimeError, ValueError) as err:
        lbl_status.text = f"Error: {err}"
        lbl_status.color = 0xEF476F
        print("Request failed:", err)

    time.sleep(REFRESH_SECONDS)
