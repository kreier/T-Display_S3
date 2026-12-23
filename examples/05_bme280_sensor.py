"""05_bme280_sensor.py — Read a BME280 sensor over STEMMA QT / Qwiic I2C.

Default I2C pins on T-Display-S3:
  - SDA: GPIO18
  - SCL: GPIO17
  - Typical BME280 address: 0x76 or 0x77

Required in CIRCUITPY/lib/:
  - adafruit_bme280/
  - adafruit_bus_device/
  - adafruit_register/
  - adafruit_display_text/
  - adafruit_st7789.mpy (if board.DISPLAY is not pre-initialized by firmware)
"""

import time
import board
import busio
import digitalio
import displayio
import microcontroller
import terminalio
from adafruit_bme280 import basic as adafruit_bme280
from adafruit_display_text import label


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


def init_i2c():
    """Initialize I2C on STEMMA QT pins (SCL=17, SDA=18)."""
    if hasattr(board, "STEMMA_I2C"):
        return board.STEMMA_I2C()
    if hasattr(board, "I2C"):
        return board.I2C()
    scl = getattr(board, "SCL", microcontroller.pin.GPIO17)
    sda = getattr(board, "SDA", microcontroller.pin.GPIO18)
    return busio.I2C(scl, sda)


display = init_display()
i2c = init_i2c()

# Use address=0x76 if your module uses SDO pulled low
bme280 = adafruit_bme280.Adafruit_BME280_I2C(i2c, address=0x77)
bme280.sea_level_pressure = 1013.25

root = displayio.Group()
display.root_group = root

bg = displayio.Bitmap(display.width, display.height, 1)
bg_pal = displayio.Palette(1)
bg_pal[0] = 0x0F172A
root.append(displayio.TileGrid(bg, pixel_shader=bg_pal))

title = label.Label(terminalio.FONT, text="BME280 Sensor", color=0x38BDF8, scale=2, x=16, y=22)
lbl_temp = label.Label(terminalio.FONT, text="Temp: --.- C", color=0xF97316, scale=2, x=16, y=62)
lbl_hum = label.Label(terminalio.FONT, text="Hum:  --.- %", color=0x22C55E, scale=2, x=16, y=96)
lbl_pres = label.Label(terminalio.FONT, text="Pres: ----.- hPa", color=0xE2E8F0, scale=2, x=16, y=130)

root.append(title)
root.append(lbl_temp)
root.append(lbl_hum)
root.append(lbl_pres)

while True:
    temp_c = bme280.temperature
    humidity = bme280.relative_humidity
    pressure = bme280.pressure
    altitude = bme280.altitude

    lbl_temp.text = f"Temp: {temp_c:5.1f} C"
    lbl_hum.text = f"Hum:  {humidity:5.1f} %"
    lbl_pres.text = f"Pres: {pressure:6.1f} hPa"

    print(
        f"Temp: {temp_c:.1f} C | Humidity: {humidity:.1f}% | "
        f"Pressure: {pressure:.1f} hPa | Alt: {altitude:.1f} m"
    )
    time.sleep(2.0)
