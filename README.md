<img src="assets/icon.svg" width="64" height="64" alt="">

# corne

Everything for my [Corne v4.1](https://github.com/foostan/crkbd) (crkbd,
standard 3×6+3 split, running Vial): saved Vial layouts and their
documentation.

![Custom OLED display: layer letters on the left, Caps/modifier status on the right](firmware/oled-art/previews/demo.gif)

## Hardware / firmware

| | |
|---|---|
| Board | foostan Corne v4.1, standard 3×6+3 (42 keys + optional EX pads) |
| Firmware | Vial — `crkbd_rev4_1_standard_vial` from [foostan/kbd_firmware](https://github.com/foostan/kbd_firmware) |
| USB name | `foostan Corne v4` |
| Configured with | [Vial](https://get.vial.today/); layouts saved as `.vil` |
| Layers | 6: base (bas), navigation (nav), expressions (exp), number (num), view tag (vit), move tag (mvt) |

## How the Corne fits this machine's input stack

Keyboard input on this machine is already handled by two systems:

- **xkb** — the session layout is `colemak_swap`: Colemak on standard
  key positions (CapsLock is Caps Lock, Backspace is Backspace;
  `~/.config/xkb`, from
  `~/Programs/configuration/dotfiles/dotfiles/xkb/.config/xkb`).
- **kanata** — home-row mods + a NAV layer for the laptop/other keyboards
  (`~/.config/kanata/config.kbd`, from
  `~/Programs/configuration/dotfiles/kanata/.config/kanata`). The Corne is
  explicitly excluded from it:
  `linux-dev-names-exclude ("foostan Corne v4")`.

So the Corne is handled **entirely in firmware**, but designed against that
same OS-side setup:

- The firmware sends plain QWERTY; xkb translates it to Colemak, exactly
  like every other keyboard here.
- Home-row mods sit on the same physical positions with the same
  modifiers as kanata's (QWERTY `A S D F` / `; L K J` →
  LSft/LCtl/LGui/LAlt and RSft/RCtl/RGui/RAlt), so muscle memory
  transfers between boards.
- The left outer home key sends `KC_BSPACE` directly; Caps Lock is on
  the right outer top key (`KC_CAPSLOCK`), and `'` is on the right outer
  bottom key.
- The HJKL arrows on NAV (`MO(1)`) match kanata's NAV-layer positions.

Full layer-by-layer reference (diagrams, matrix↔position map, differences
vs kanata): **[docs/layers.md](docs/layers.md)**.

## Layouts

| File | Description |
|---|---|
| [layouts/layout2.vil](layouts/layout2.vil) | current layout (bas / nav / exp / num / vit / mvt) |
| [layouts/saved-layout-1.vil](layouts/saved-layout-1.vil) | previous layout (Vial's "saved layout 1") |

Workflow: in Vial, *File → Save layout* → drop the `.vil` into `layouts/`
and commit. Restore with *File → Load layout*. When a change is worth
keeping, update `docs/layers.md` to match in the same commit.

## Custom firmware

Stock Vial firmware plus custom OLED art — a giant layer banner instead
of the tiny sideways stock text: **[firmware/README.md](firmware/README.md)**
(build instructions, flashing, and how to change the art).
