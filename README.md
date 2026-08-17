# micropython-simple-custom-fonts

A tiny variable-width bitmap font example for MicroPython displays.

Each glyph in `Fonts/BoldTiny.py` is stored as `(width, row_bitmasks)`, where every bit represents one pixel. This is more compact than storing rows as `"0101"` strings.

```python
from Fonts.BoldTiny import BoldTiny

draw_text(oled, 0, 0, "Hello World!", BoldTiny)
```

`main.py` contains the `draw_text()` renderer and an SSD1306 example. Copy the font and renderer into your project and adapt the display setup as needed.
