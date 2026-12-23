"""03_i2c_scanner.py — Scan the STEMMA QT / Qwiic I2C bus on T-Display-S3.

Default I2C pins:
  - SDA: GPIO18
  - SCL: GPIO17

Required in CIRCUITPY/lib/:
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
    """Initialize I2C on board.I2C() or STEMMA QT pins (SCL=17, SDA=18)."""
    if hasattr(board, "I2C"):
        return board.I2C()
    scl = getattr(board, "SCL", microcontroller.pin.GPIO17)
    sda = getattr(board, "SDA", microcontroller.pin.GPIO18)
    return busio.I2C(scl, sda)


display = init_display()
i2c = init_i2c()

root = displayio.Group()
display.root_group = root

bg = displayio.Bitmap(display.width, display.height, 1)
bg_pal = displayio.Palette(1)
bg_pal[0] = 0x1A1A2E
root.append(displayio.TileGrid(bg, pixel_shader=bg_pal))

title = label.Label(terminalio.FONT, text="I2C Bus Scanner", color=0xE94560, scale=2, x=16, y=24)
status = label.Label(terminalio.FONT, text="Scanning...", color=0xFFFFFF, scale=2, x=16, y=68)
devices_lbl = label.Label(terminalio.FONT, text="", color=0x06D6A0, scale=2, x=16, y=110)

root.append(title)
root.append(status)
root.append(devices_lbl)

while True:
    while not i2c.try_lock():
        time.sleep(0.01)

    try:
        addresses = [hex(addr) for addr in i2c.scan()]
    finally:
        i2c.unlock()

    if addresses:
        summary = ", ".join(addresses)
        status.text = f"Found {len(addresses)} device(s):"
        devices_lbl.text = summary
        print("I2C devices found:", summary)
    else:
        status.text = "No I2C devices found"
        devices_lbl.text = "Check Qwiic / wiring"
        print("No I2C devices found")

    time.sleep(2.0)
