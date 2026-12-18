#!/usr/bin/env python3
"""Generate OLED frame bitmaps for the Corne v4.1 `oledart` keymap.

Viewer model:

  * Two 0.91" 128x32 monochrome SSD1306 panels, mounted standing vertically
    in the center area. QMK is put into a vertical 32x128 user coordinate
    system with `OLED_ROTATION_270` on both halves, so both displays read
    upright with the same portrait frames.

  * Each frame below is drawn as the seated user sees it: 32 px wide,
    128 px tall. Packing writes QMK's rotated user buffer (32 columns,
    16 pages, page-major, LSB = top pixel of the page); the driver rotates
    the blocks onto the native 128x32 panel.

Displays:

  * Left half:  three giant letters stacked vertically = current layer
                (BAS / NAV / SYM / SPR / GUI / SGU).
  * Right half: three bands separated by 1 px rules:
                  y   0..41  CAPS  (inverted box when OS Caps Lock is on)
                  y  42      rule
                  y  43..84  GUI / ALT / CTL / SFT (inverted when active)
                  y  85      rule
                  y  86..127 ATG   (2x pixel text)

Edit constants below and re-run. C code (`oled.c`) does not need to change.

Output:
  ../keymaps/oledart/oled_frames.h   C arrays used by oled.c
  previews/*.png                      exactly what each display shows (4x)
"""

from pathlib import Path

from PIL import Image, ImageDraw

# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

OUT_DIR = Path(__file__).parent
KEYMAP_DIR = OUT_DIR.parent / "keymaps" / "oledart"

# Portrait canvas as seen by the seated user.
VW, VH = 32, 128
FRAME_SIZE = VW * VH // 8  # 512 bytes

# Actual Vial layers (docs/layers.md). Three-letter labels for the big
# stacked letters on the left display.
LAYERS = [
    {"name": "BASE", "label": "BAS"},
    {"name": "NAV", "label": "NAV"},
    {"name": "SYM", "label": "SYM"},
    {"name": "SPARE", "label": "SPR"},
    {"name": "GUI", "label": "GUI"},
    {"name": "SGUI", "label": "SGU"},
]

# Left half: giant stacked layer label.
LEFT_SCALE = 5  # 5x7 glyph -> 25x35 px; 4 gives 20x28 px
LEFT_GAP = 7

# Right half: status bands.
BAND1_RULE_Y = 42
BAND2_RULE_Y = 85

# Active CAPS box (inclusive coordinates).
CAPS_BOX = (0, 11, 31, 30)
CAPS_LINE1_Y = 13
CAPS_LINE2_Y = 22
CAPS_OFF_Y = 17

# Vertically stacked modifier labels: 7 px glyphs with 1 px box padding
# and 1 px gap between boxes.
MOD_LABELS = ["GUI", "ALT", "CTL", "SFT"]
MOD_TEXT_X = 7  # 17 px wide (3 x 5 + 2 gaps)
MOD_BOX_X0, MOD_BOX_X1 = 6, 24
MOD_CENTERS = [49, 59, 69, 79]

ATG_X = [0, 11, 22]
ATG_Y = 100
ATG_SCALE = 2

# Classic 5x7 font, column-major, LSB = top row.
FONT5X7 = {
    "A": [0x7E, 0x11, 0x11, 0x11, 0x7E],
    "B": [0x7F, 0x49, 0x49, 0x49, 0x36],
    "C": [0x3E, 0x41, 0x41, 0x41, 0x22],
    "D": [0x7F, 0x41, 0x41, 0x22, 0x1C],
    "E": [0x7F, 0x49, 0x49, 0x49, 0x41],
    "F": [0x7F, 0x09, 0x09, 0x09, 0x01],
    "G": [0x3E, 0x41, 0x49, 0x49, 0x7A],
    "H": [0x7F, 0x08, 0x08, 0x08, 0x7F],
    "I": [0x00, 0x41, 0x7F, 0x41, 0x00],
    "J": [0x20, 0x40, 0x41, 0x3F, 0x01],
    "K": [0x7F, 0x08, 0x14, 0x22, 0x41],
    "L": [0x7F, 0x40, 0x40, 0x40, 0x40],
    "M": [0x7F, 0x02, 0x0C, 0x02, 0x7F],
    "N": [0x7F, 0x04, 0x08, 0x10, 0x7F],
    "O": [0x3E, 0x41, 0x41, 0x41, 0x3E],
    "P": [0x7F, 0x09, 0x09, 0x09, 0x06],
    "Q": [0x3E, 0x41, 0x51, 0x21, 0x5E],
    "R": [0x7F, 0x09, 0x19, 0x29, 0x46],
    "S": [0x46, 0x49, 0x49, 0x49, 0x31],
    "T": [0x01, 0x01, 0x7F, 0x01, 0x01],
    "U": [0x3F, 0x40, 0x40, 0x40, 0x3F],
    "V": [0x1F, 0x20, 0x40, 0x20, 0x1F],
    "W": [0x3F, 0x40, 0x38, 0x40, 0x3F],
    "X": [0x63, 0x14, 0x08, 0x14, 0x63],
    "Y": [0x07, 0x08, 0x70, 0x08, 0x07],
    "Z": [0x61, 0x51, 0x49, 0x45, 0x43],
}

WHITE = 1
BLACK = 0


# ---------------------------------------------------------------------------
# Pixel drawing (viewer orientation: 32 wide, 128 tall)
# ---------------------------------------------------------------------------


def new_frame():
    return Image.new("1", (VW, VH), BLACK)


def text_width(text, scale=1, gap=1):
    return len(text) * 5 * scale + (len(text) - 1) * gap * scale


def draw_text(d, x, y, text, scale=1, color=WHITE, gap=1):
    """Draw `text` with the 5x7 pixel font; returns the next x."""
    cursor = x
    for ch in text:
        glyph = FONT5X7[ch]
        for col, line in enumerate(glyph):
            for row in range(7):
                if line & (1 << row):
                    px = cursor + col * scale
                    py = y + row * scale
                    d.rectangle((px, py, px + scale - 1, py + scale - 1), fill=color)
        cursor += (5 + gap) * scale
    return cursor


def draw_hline(d, y):
    d.line((0, y, VW - 1, y), fill=WHITE)


def render_left(idx):
    """LEFT half: three giant stacked letters for the current layer."""
    img = new_frame()
    d = ImageDraw.Draw(img)
    label = LAYERS[idx]["label"]

    letter_w = 5 * LEFT_SCALE
    letter_h = 7 * LEFT_SCALE
    total_h = 3 * letter_h + 2 * LEFT_GAP
    x0 = (VW - letter_w) // 2
    y0 = (VH - total_h) // 2

    for i, ch in enumerate(label):
        y = y0 + i * (letter_h + LEFT_GAP)
        draw_text(d, x0, y, ch, scale=LEFT_SCALE)
    return img


def render_right(state):
    """RIGHT half: CAPS / modifiers / ATG status display.

    state bits: 0 = CAPS, 1 = GUI, 2 = ALT, 3 = CTL, 4 = SFT.
    """
    caps = bool(state & (1 << 0))
    mods = {
        "GUI": bool(state & (1 << 1)),
        "ALT": bool(state & (1 << 2)),
        "CTL": bool(state & (1 << 3)),
        "SFT": bool(state & (1 << 4)),
    }

    img = new_frame()
    d = ImageDraw.Draw(img)

    # --- CAPS band (y 0..41) ---
    if caps:
        d.rectangle(CAPS_BOX, fill=WHITE)
        draw_text(d, (VW - text_width("CAPS")) // 2, CAPS_LINE1_Y, "CAPS", color=BLACK)
        draw_text(d, (VW - text_width("ON")) // 2, CAPS_LINE2_Y, "ON", color=BLACK)
    else:
        draw_text(d, (VW - text_width("CAPS")) // 2, CAPS_OFF_Y, "CAPS", color=WHITE)

    draw_hline(d, BAND1_RULE_Y)

    # --- Modifier band (y 43..84) ---
    for label, cy in zip(MOD_LABELS, MOD_CENTERS):
        tx = MOD_TEXT_X
        ty = cy - 3
        if mods[label]:
            d.rectangle((MOD_BOX_X0, cy - 4, MOD_BOX_X1, cy + 4), fill=WHITE)
            draw_text(d, tx, ty, label, color=BLACK)
        else:
            draw_text(d, tx, ty, label, color=WHITE)

    draw_hline(d, BAND2_RULE_Y)

    # --- ATG band (y 86..127) ---
    for x, ch in zip(ATG_X, "ATG"):
        draw_text(d, x, ATG_Y, ch, scale=ATG_SCALE)

    return img


# ---------------------------------------------------------------------------
# QMK rotated-buffer packing (32 columns, 16 pages, page-major)
# ---------------------------------------------------------------------------


def pack_portrait(img):
    px = img.load()
    out = bytearray(FRAME_SIZE)
    for y in range(VH):
        page, bit = y // 8, y % 8
        for x in range(VW):
            if px[x, y]:
                out[page * VW + x] |= 1 << bit
    return bytes(out)


def c_braced(data):
    toks = [f"0x{b:02X}" for b in data]
    lines = [",".join(toks[i : i + 16]) for i in range(0, len(toks), 16)]
    return "{" + ",\n     ".join(lines) + "}"


def preview_img(img):
    return img.resize((VW * 4, VH * 4), Image.NEAREST).convert("RGB")


def make_sheet(left_img, right_img, path):
    """Side-by-side 4x preview resembling the two mounted displays."""
    scale = 4
    w, h = VW * scale, VH * scale
    pad, gap = 14, 18
    sheet = Image.new("RGB", (2 * w + gap + 2 * pad, h + 2 * pad), (24, 26, 31))
    sheet.paste(preview_img(left_img), (pad, pad))
    sheet.paste(preview_img(right_img), (pad + w + gap, pad))
    sheet.save(path)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main():
    left_frames = [render_left(i) for i in range(len(LAYERS))]
    right_frames = [render_right(s) for s in range(32)]

    h = [
        "// Generated by firmware/oled-art/generate.py — do not edit by hand.",
        "#pragma once",
        "#include <stdint.h>",
        "",
        f"#define OLEDART_LAYER_COUNT {len(LAYERS)}",
        "#define OLEDART_STATUS_COUNT 32",
        f"#define OLEDART_FRAME_SIZE {FRAME_SIZE}",
        "",
        "// Left half: current layer, giant stacked three-letter label.",
        f"static const uint8_t layer_frames_left[{len(LAYERS)}][{FRAME_SIZE}] = {{",
    ]
    for i, layer in enumerate(LAYERS):
        h.append(f"    // layer {i}: {layer['name']} ({layer['label']})")
        h.append("    " + c_braced(pack_portrait(left_frames[i])) + ",")
    h.append("};")
    h.append("")
    h.append("// Right half status; bit 0 CAPS, 1 GUI, 2 ALT, 3 CTL, 4 SFT.")
    h.append(f"static const uint8_t status_frames_right[32][{FRAME_SIZE}] = {{")
    for s in range(32):
        flags = [
            name
            for bit, name in enumerate(["CAPS", "GUI", "ALT", "CTL", "SFT"])
            if s & (1 << bit)
        ]
        h.append(f"    // {s:02d}: {' + '.join(flags) if flags else 'none'}")
        h.append("    " + c_braced(pack_portrait(right_frames[s])) + ",")
    h.append("};")
    h.append("")

    KEYMAP_DIR.mkdir(parents=True, exist_ok=True)
    (KEYMAP_DIR / "oled_frames.h").write_text("\n".join(h))

    pv = OUT_DIR / "previews"
    pv.mkdir(exist_ok=True)
    for old in pv.glob("*.png"):
        old.unlink()

    for i, layer in enumerate(LAYERS):
        preview_img(left_frames[i]).save(pv / f"left_L{i}_{layer['name']}.png")
    for s, img in enumerate(right_frames):
        flags = "_".join(
            name.lower()
            for bit, name in enumerate(["caps", "gui", "alt", "ctl", "sft"])
            if s & (1 << bit)
        )
        preview_img(img).save(pv / f"right_{s:02d}_{flags or 'none'}.png")

    state_caps_ctl = (1 << 0) | (1 << 3)
    state_idle = 0
    make_sheet(left_frames[0], right_frames[state_caps_ctl], pv / "sheet_BAS_caps_ctl.png")
    make_sheet(left_frames[1], right_frames[state_idle], pv / "sheet_NAV_idle.png")

    print(
        f"wrote {KEYMAP_DIR / 'oled_frames.h'} "
        f"({len(LAYERS)} left + 32 right frames of {FRAME_SIZE} bytes) and previews/"
    )


if __name__ == "__main__":
    main()
