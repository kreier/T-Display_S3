"""02_buttons_and_battery.py — Read onboard buttons and battery voltage.

Hardware pins:
  - BOOT button: GPIO0 (active LOW)
  - USER button: GPIO14 (active LOW)
  - Battery ADC: GPIO4 (2:1 voltage divider)

Required in CIRCUITPY/lib/:
  - adafruit_display_text/
  - adafruit_st7789.mpy (if board.DISPLAY is not pre-initialized by firmware)
"""

import time
import analogio
import board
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


def read_battery_voltage(adc):
    """Convert raw 16-bit ADC reading to volts (accounts for 2:1 divider)."""
    return (adc.value * 3.3) / 65535 * 2.0


display = init_display()

# Buttons (active LOW with internal pull-ups)
btn_boot_pin = getattr(board, "BUTTON", microcontroller.pin.GPIO0)
btn_user_pin = getattr(board, "BUTTON2", microcontroller.pin.GPIO14)

btn_boot = digitalio.DigitalInOut(btn_boot_pin)
btn_boot.switch_to_input(pull=digitalio.Pull.UP)

btn_user = digitalio.DigitalInOut(btn_user_pin)
btn_user.switch_to_input(pull=digitalio.Pull.UP)

# Battery voltage ADC
bat_pin = getattr(board, "BATTERY", microcontroller.pin.GPIO4)
bat_adc = analogio.AnalogIn(bat_pin)

# Set up display UI
root = displayio.Group()
display.root_group = root

bg = displayio.Bitmap(display.width, display.height, 1)
bg_pal = displayio.Palette(1)
bg_pal[0] = 0x101820
root.append(displayio.TileGrid(bg, pixel_shader=bg_pal))

header = label.Label(terminalio.FONT, text="Buttons & Battery", color=0xFEE715, scale=2, x=16, y=24)
lbl_boot = label.Label(terminalio.FONT, text="BOOT (IO0):  RELEASED", color=0xFFFFFF, scale=2, x=16, y=68)
lbl_user = label.Label(terminalio.FONT, text="USER (IO14): RELEASED", color=0xFFFFFF, scale=2, x=16, y=102)
lbl_batt = label.Label(terminalio.FONT, text="Battery:     --.--- V", color=0x4CC9F0, scale=2, x=16, y=138)

root.append(header)
root.append(lbl_boot)
root.append(lbl_user)
root.append(lbl_batt)

last_print = 0.0
while True:
    boot_pressed = not btn_boot.value
    user_pressed = not btn_user.value
    volts = read_battery_voltage(bat_adc)

    lbl_boot.text = "BOOT (IO0):  " + ("PRESSED" if boot_pressed else "released")
    lbl_boot.color = 0x06D6A0 if boot_pressed else 0xFFFFFF

    lbl_user.text = "USER (IO14): " + ("PRESSED" if user_pressed else "released")
    lbl_user.color = 0x06D6A0 if user_pressed else 0xFFFFFF

    lbl_batt.text = f"Battery:     {volts:.2f} V"

    now = time.monotonic()
    if now - last_print >= 1.0:
        print(f"BOOT={boot_pressed} USER={user_pressed} BAT={volts:.2f}V")
        last_print = now

    time.sleep(0.05)
