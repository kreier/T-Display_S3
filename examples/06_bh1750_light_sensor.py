"""06_bh1750_light_sensor.py — Read an Adafruit BH1750 light sensor via STEMMA QT.

Default I2C pins on T-Display-S3:
  - SDA: GPIO18
  - SCL: GPIO17
  - Default BH1750 address: 0x23 (0x5C when ADDR is pulled HIGH)

Required in CIRCUITPY/lib/:
  - adafruit_bh1750.mpy
  - adafruit_bus_device/
  - adafruit_register/
  - adafruit_display_text/
  - adafruit_st7789.mpy (if board.DISPLAY is not pre-initialized by firmware)
"""

import time
import adafruit_bh1750
import board
import busio
import digitalio
import displayio
import microcontroller
import terminalio
from adafruit_display_text import label

MAX_BAR_LUX = 1000.0
BAR_WIDTH = 288
BAR_HEIGHT = 24
BAR_X = 16
BAR_Y = 128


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


def classify_light(lux):
    """Return a short human-readable description and accent color."""
    if lux < 10:
        return "Dark", 0x64748B
    if lux < 100:
        return "Dim", 0x38BDF8
    if lux < 500:
        return "Indoor", 0x22C55E
    if lux < 5000:
        return "Bright", 0xFACC15
    return "Daylight", 0xFB923C


display = init_display()
i2c = init_i2c()
sensor = adafruit_bh1750.BH1750(i2c)

root = displayio.Group()
display.root_group = root

bg = displayio.Bitmap(display.width, display.height, 1)
bg_pal = displayio.Palette(1)
bg_pal[0] = 0x111827
root.append(displayio.TileGrid(bg, pixel_shader=bg_pal))

title = label.Label(terminalio.FONT, text="BH1750 Light Sensor", color=0x9CA3AF, scale=2, x=16, y=22)
lbl_lux = label.Label(terminalio.FONT, text="--.-- lux", color=0xFFFFFF, scale=3, x=16, y=68)
lbl_cond = label.Label(terminalio.FONT, text="--", color=0xFACC15, scale=2, x=16, y=104)

root.append(title)
root.append(lbl_lux)
root.append(lbl_cond)

# Simple horizontal bar graph (0 .. MAX_BAR_LUX)
bar_bitmap = displayio.Bitmap(BAR_WIDTH, BAR_HEIGHT, 2)
bar_palette = displayio.Palette(2)
bar_palette[0] = 0x1F2937  # track
bar_palette[1] = 0xFACC15  # fill
bar_tile = displayio.TileGrid(bar_bitmap, pixel_shader=bar_palette, x=BAR_X, y=BAR_Y)
root.append(bar_tile)

last_fill = -1
while True:
    lux = sensor.lux
    condition, color = classify_light(lux)

    lbl_lux.text = f"{lux:7.1f} lux"
    lbl_cond.text = condition
    lbl_cond.color = color
    bar_palette[1] = color

    fill_px = int(min(lux, MAX_BAR_LUX) / MAX_BAR_LUX * BAR_WIDTH)
    if fill_px != last_fill:
        for x in range(BAR_WIDTH):
            pixel = 1 if x < fill_px else 0
            for y in range(BAR_HEIGHT):
                bar_bitmap[x, y] = pixel
        last_fill = fill_px

    print(f"{lux:.2f} Lux ({condition})")
    time.sleep(0.5)
