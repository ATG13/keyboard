# Custom firmware — OLED layer/status display

Custom OLED artwork for the Corne v4.1, built from foostan's
[kbd_firmware](https://github.com/foostan/kbd_firmware) (the same source
the stock `crkbd_rev4_1_standard_vial` release is built from). Vial
support, the EEPROM layout and everything else about the stock firmware
is untouched — only the OLED rendering is replaced.

## What it shows

| Display | Content |
|---|---|
| Left half | **Three giant stacked letters** for the current layer: `BAS` / `NAV` / `SYM` / `SPR` / `GUI` / `SGU` (BASE, NAV, SYM, SPARE, GUI, SGUI) |
| Right half | Three status bands: **CAPS** (inverted box when Caps Lock is on), **GUI / ALT / CTL / SFT** (inverted when held), and an **ATG** wordmark |

The art is drawn for how the displays are actually mounted on the v4.1:
the 128x32 strips **stand vertically** in the center area (where the
optional EX keys would be), so the seated user sees each as a 32 px wide,
128 px tall portrait canvas. No boot splash; the layer/status display
starts immediately.

Right-half state is synced from the USB master by `SPLIT_LAYER_STATE_ENABLE`,
`SPLIT_LED_STATE_ENABLE`, and `SPLIT_MODS_ENABLE` in `keymaps/oledart/config.h`.
Content is assigned by physical side (`is_keyboard_left()`), so it stays on the
correct displays even if USB is plugged into the right half.

## Files

    firmware/
    ├── oled-art/generate.py          the art: all pixels defined here
    ├── oled-art/previews/*.png       exactly what each display shows (4x)
    ├── keymaps/oledart/              the QMK keymap (stock files + oled.c)
    │   ├── keymap.c, vial.json       compiled defaults + Vial geometry
    │   ├── config.h                  Vial UID/unlock, split sync, OLED timeout
    │   ├── rules.mk                  Vial/encoder/OLED features + oled.c
    │   ├── oled.c                    frame picker + rotation + state cache
    │   └── oled_frames.h             generated, do not edit
    └── build/crkbd_rev4_1_standard_oledart.uf2     ready to flash

Preview sheets: `previews/sheet_BAS_caps_ctl.png`, `previews/sheet_NAV_idle.png`.
All 32 right-half CAPS/modifier combinations are in `previews/right_*.png`.

## Flashing

The v4.1 has reset + boot buttons next to the TRRS jack, and the
firmware enables double-tap-to-bootloader:

1. Flash **each half** with the same `firmware/build/*.uf2`.
2. Per half: double-tap the reset button (within the 500 ms window) →
   the board enumerates as a `RPI-RP2` USB drive → copy the UF2 onto it.
   (Alternative: hold BOOT, tap RESET.)
3. Do **not** hold `Q`/`P` while plugging in — that also wipes the
   EEPROM (bootmagic).
4. The Vial layout lives in wear-leveled flash and normally survives a
   reflash. If keys look stock afterwards, just re-load
   `layouts/saved-layout-1.vil` in Vial (*File → Load layout*).

Reflashing both halves also retires hypothesis 2 (firmware stability) in
[docs/troubleshooting.md](../docs/troubleshooting.md).

## Rebuilding after art changes

The heavy part (the kbd_firmware clone with submodules) lives at
`~/.t3/projects/kbd_firmware`; the keymap is symlinked from there into
this repo's `firmware/keymaps/oledart`, so edits happen here and the
build picks them up. One-time setup already done on this machine:

- `~/tools/xpack-arm-none-eabi-gcc-13.2.1-1.1` — ARM toolchain (no sudo)
- `~/tools/qmk-venv` — qmk CLI (uv-managed Python 3.12)

Then:

    cd ~/.t3/projects/corne/firmware/oled-art
    python3 generate.py                     # regen frames + previews

    cd ~/.t3/projects/kbd_firmware
    kb=crkbd make vial-qmk-init              # (re)link overlay into vial-qmk

    cd src/vial-kb/vial-qmk
    PATH=~/tools/qmk-venv/bin:~/tools/xpack-arm-none-eabi-gcc-13.2.1-1.1/bin:$PATH \
      qmk compile -kb tmp/crkbd/rev4_1/standard -km oledart

    cp .build/tmp_crkbd_rev4_1_standard_oledart.uf2 \
       ~/.t3/projects/corne/firmware/build/

If the kbd_firmware clone is missing, recreate it with:

    git clone --depth 1 --recurse-submodules --shallow-submodules \
      https://github.com/foostan/kbd_firmware ~/.t3/projects/kbd_firmware
    ln -s <this repo>/firmware/keymaps/oledart \
      ~/.t3/projects/kbd_firmware/keyboards/crkbd/vial-qmk/keymaps/oledart

Tuning knobs in `generate.py`: `LEFT_SCALE` (5 = 25x35 px letters, 4 =
20x28 px) and `LEFT_GAP`; layer labels in `LAYERS`; right-panel box/line
coordinates at the top of the file.

## Orientation / driver model

- The displays are 128x32 SSD1306 panels driven in a 32x128 portrait user
  coordinate system: `oled_init_user()` returns `OLED_ROTATION_270` on both
  halves, so the mirrored panel mountings display the same frames upright.
- Frames are stored in QMK's rotated 32x128 user-buffer layout (16 pages of
  32 bytes, page-major, LSB = top pixel of the page). The QMK driver rotates
  the blocks onto the native 128x32 panel; raw writes bypass text shaping.
- If a display reads upside down on the glass, change its rotation in
  `keymaps/oledart/oled.c` between `OLED_ROTATION_270` and
  `OLED_ROTATION_90` (they differ by a 180-degree flip).
  Verified on hardware: the right half is upright at 270 when it is the USB
  master, but was upside down at 90 when it was the slave; both halves now
  use 270.
- `oled.c` writes a full 512-byte frame only when the displayed state
  changes. `oled_write_raw()` marks only changed blocks dirty, so unchanged
  frames cause no I2C traffic. `OLED_TIMEOUT` blanks the panels after 60 s of
  no key activity; the next key wakes them.
