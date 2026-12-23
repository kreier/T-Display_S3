"""01_hello_display.py — Hello World on the LILYGO T-Display-S3 (320x170 ST7789).

Required in CIRCUITPY/lib/:
  - adafruit_display_text/
  - adafruit_st7789.mpy (if board.DISPLAY is not pre-initialized by firmware)
"""

import time
import board
import digitalio
import displayio
import terminalio
from adafruit_display_text import label


def init_display():
    """Return the T-Display-S3 display object (landscape 320x170)."""
    if hasattr(board, "LCD_POWER_ON"):
        power_pin = board.LCD_POWER_ON
    else:
        import microcontroller

        power_pin = microcontroller.pin.GPIO15

    # Turn on display & backlight power (required on T-Display-S3)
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

# Solid dark blue background
bg_bitmap = displayio.Bitmap(display.width, display.height, 1)
bg_palette = displayio.Palette(1)
bg_palette[0] = 0x0B2545
root.append(displayio.TileGrid(bg_bitmap, pixel_shader=bg_palette, x=0, y=0))

# Border rectangle
border_bitmap = displayio.Bitmap(display.width - 16, display.height - 16, 1)
border_palette = displayio.Palette(1)
border_palette[0] = 0x134074
root.append(displayio.TileGrid(border_bitmap, pixel_shader=border_palette, x=8, y=8))

# Centered text labels
title = label.Label(
    terminalio.FONT,
    text="T-Display S3",
    color=0xFFFFFF,
    scale=3,
    anchor_point=(0.5, 0.5),
    anchored_position=(display.width // 2, display.height // 2 - 20),
)
subtitle = label.Label(
    terminalio.FONT,
    text="CircuitPython Ready!",
    color=0x8DA9C4,
    scale=2,
    anchor_point=(0.5, 0.5),
    anchored_position=(display.width // 2, display.height // 2 + 25),
)

root.append(title)
root.append(subtitle)

print("Hello from T-Display-S3 running CircuitPython!")

while True:
    time.sleep(1)
