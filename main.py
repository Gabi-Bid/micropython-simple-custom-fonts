from machine import Pin, I2C
import micropython
import ssd1306

from Fonts.BoldTiny import BoldTiny

# Setup I2C and OLED
i2c = I2C(0, scl=Pin(6), sda=Pin(5), freq=400000)
oled = ssd1306.SSD1306_I2C(72, 40, i2c)


@micropython.native
def draw_text(oled, x, y, text, font_dict, spacing=1):
    pixel = oled.pixel
    fallback = font_dict.get(' ')

    for c in text:
        glyph = font_dict.get(c, fallback)
        if not glyph:
            continue

        width, bitmap = glyph
        first_bit = 1 << (width - 1)

        for row in range(len(bitmap)):
            line = bitmap[row]
            bit = first_bit

            for col in range(width):
                if line & bit:
                    pixel(x + col, y + row, 1)
                bit >>= 1

        x += width + spacing


while True:
    oled.fill(0)
    draw_text(oled, 0, 0, "Hello World!", BoldTiny)
    draw_text(oled, 0, 10, "123456789", BoldTiny)
    oled.show()
