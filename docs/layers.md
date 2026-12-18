corne v4.1 — Vial layers (saved layout 1)
=========================================

Board: foostan Corne v4.1, standard 3×6+3 (42 keys) plus the four optional
EX pads, Vial firmware (`crkbd_rev4_1_standard_vial` from foostan/kbd_firmware).
Keycode source of truth: `layouts/saved-layout-1.vil`.

Everything on this keyboard happens in firmware: kanata excludes the device
(`config.kbd`: `linux-dev-names-exclude ("foostan Corne v4")`). The OS session
layout is xkb `colemak_swap` (Colemak + Caps↔Backspace swap), which applies to
the Corne like any other keyboard — the firmware speaks plain QWERTY and the
OS prints Colemak.

The base layer deliberately mirrors the kanata setup used on the other
keyboards (see `~/.config/kanata/config.kbd` and its `layers.txt`): the same
physical home-row-mod positions, the same modifiers, the same printed Colemak
letters. Muscle memory is meant to transfer 1:1 between boards.

---------------------------------------------------------------------------
Notation
---------------------------------------------------------------------------

  Rows are drawn as the physical board: left half pinky→index, right half
  index→pinky. Both halves serialize in the .vil the other way (col 0 =
  pinky/outer), so the right half reads backwards there — see the matrix
  reference at the bottom.

  —     physical key, unassigned (KC_NO; drawn where the position exists)
  X†M   mod-tap (QMK *_T): tap = X, hold = modifier M
  _     KC_TRNS: transparent, falls through to the same key in BASE
  MO(n) momentary layer n while held
  —¹    position has no key (-1 in the .vil)
  [EX]  the v4 PCB's optional pads flanking the center gap (L/R-EX1 at top-row
        height, L/R-EX2 at home-row height). Usable as keys or encoders;
        entries are inert if the build leaves them unpopulated.

  Mods: S = shift, C = ctrl, M = meta/super, A = alt; L/R = left/right.
  e.g. `a†LS` = tap prints `a`, hold = Left Shift.

  "Printed" = what xkb colemak_swap types for the position. Except where
  noted, printed letters are shown and firmware keycodes are in the .vil.

---------------------------------------------------------------------------
BASE  (layer 0, default)
---------------------------------------------------------------------------

+------+-----+-----+-----+-----+-----+          +-----+-----+-----+-----+-----+-----+-----+
| Tab  |  q  |  w  |  f  |  p  |  g  |          |  j  |  l  |  u  |  y  |  ;  |  —  |     |
+------+-----+-----+-----+-----+-----+          +-----+-----+-----+-----+-----+-----+-----+
|Caps* |  a  |  r  |  s  |  t  |  d  | [EX2]    |     |  h  |  n  |  e  |  i  |  o  |Enter|
|      | a†LS| r†LC| s†LM| t†LA|     |          |     |     | n†RA| e†RM| i†RC| o†RS|     |
+------+-----+-----+-----+-----+-----+          +-----+-----+-----+-----+-----+-----+-----+
| Esc  |  z  |  x  |  c  |  v  |  b  |          |  n  |  m  |  ,  |  .  |  /  |  —  |     |
+------+-----+-----+-----+-----+-----+          +-----+-----+-----+-----+-----+-----+-----+
              [MO4] [MO1] [Space]      [Space] [MO2] [MO5]

   * Caps* = firmware sends KC_CAPSLOCK; the OS colemak_swap layout turns it
     into Backspace. This is how the Corne gets a backspace on the cheap —
     there is no KC_BSPC anywhere in the firmware.

Home-row mods (same positions and modifiers as kanata):

    hardware   printed Colemak   tap        hold
    --------   ----------------   --------   --------
    A          a                 a          LShift
    S          r                 r          LCtrl
    D          s                 s          LMeta
    F          t                 t          LAlt
    J          n                 n          RAlt
    K          e                 e          RMeta
    L          i                 i          RCtrl
    ;          o                 o          RShift

Thumbs (both halves, outer→inner): MO4/MO5 = outer, MO1/MO2 = middle,
Space = inner. Space is duplicated on both halves.

EX pads: unassigned in BASE. The right half's outer pinky column is also
unassigned except Enter (top: —, home: Enter, bottom: —).

---------------------------------------------------------------------------
LAYER 1  (MO(1), hold LEFT MIDDLE thumb) — numbers + navigation
---------------------------------------------------------------------------

+------+-----+-----+-----+-----+-----+          +-----+-----+-----+-----+-----+-----+-----+
|  `   |  1  |  2  |  3  |  4  |  5  | LCtrl    |     |  6  |  7  |  8  |  9  |  0  |  —  |
+------+-----+-----+-----+-----+-----+  [EX1]  RCtrl+-----+-----+-----+-----+-----+-----+-----+
|Caps* |  _  |  _  |  _  |  _  |  —  | LAlt     |     |  ←  |  ↓  |  ↑  |  →  |  —  | Del |
|      | LS† | LC† | LM† | LA† |     |  [EX2]  RAlt|     |     |     |     |     |     |     |
+------+-----+-----+-----+-----+-----+          +-----+-----+-----+-----+-----+-----+-----+
|  —   |  —  |  —  |  —  |  —  |  —  |          |Home |PgDn |PgUp | End |  —  |  —  |     |
+------+-----+-----+-----+-----+-----+          +-----+-----+-----+-----+-----+-----+-----+

  * The number row reads left-to-right across the board: 1–5 on the left
    (Q–T positions), 6–0 on the right (Y–P positions, 6 innermost).
  * Left home row stays transparent: the BASE home-row mods keep working
    while the layer is held (G position is dead).
  * Arrows sit on the exact positions of kanata's NAV layer: H←, J↓, K↑,
    L→ (vim-style, on the HJKL hardware keys). Unlike kanata's NAV they
    are plain arrows — no Alt is held, so no release-key trickery needed.
  * Del takes Enter's position; Home/PgDn/PgUp/End run index→pinky on the
    bottom right row.
  * Caps* is still the xkb-swapped Backspace.
  * Thumb keys are KC_NO while the layer is held (no accidental stacking).

---------------------------------------------------------------------------
LAYER 2  (MO(2), hold RIGHT MIDDLE thumb) — shifted symbols
---------------------------------------------------------------------------

+------+-----+-----+-----+-----+-----+          +-----+-----+-----+-----+-----+-----+-----+
|  —   |  !  |  @  |  #  |  $  |  %  | LCtrl    |     |  ^  |  &  |  *  |  `  |  ~  |  —  |
+------+-----+-----+-----+-----+-----+  [EX1]  RCtrl+-----+-----+-----+-----+-----+-----+-----+
|  —   |  —  |  —  |  —  |  —  |  —  | LAlt     |     |  —  |  —  |  —  |  —  |  —  |  —  |
|      |     |     |     |     |     |  [EX2]  RAlt|     |     |     |     |     |     |     |
+------+-----+-----+-----+-----+-----+          +-----+-----+-----+-----+-----+-----+-----+
|  —   |  —  |  —  |  —  |  —  |  —  |          |  —  |  —  |  —  |  —  |  —  |  —  |     |
+------+-----+-----+-----+-----+-----+          +-----+-----+-----+-----+-----+-----+-----+

  * Symbol row reads ! @ # $ % ^ & * ` ~ across the board, matching the
    number row. The 9- and 0-positions are remapped: instead of ( and ),
    they give ` and ~.
  * No home-row mods here (nothing transparent) — hold the layer only as
    long as needed to type the symbol.

---------------------------------------------------------------------------
LAYER 4  (MO(4), hold LEFT OUTER thumb) — Super + numbers
---------------------------------------------------------------------------

+------+-----+-----+-----+-----+-----+          +-----+-----+-----+-----+-----+-----+-----+
|  —   | M-1 | M-2 | M-3 | M-4 | M-5 |          |     | M-6 | M-7 | M-8 | M-9 | M-0 |  —  |
+------+-----+-----+-----+-----+-----+          +-----+-----+-----+-----+-----+-----+-----+
|  —   |  —  |  —  |  —  |  —  |  —  |          |     |  —  |  —  |  —  |  —  |  —  |  —  |
+------+-----+-----+-----+-----+-----+          +-----+-----+-----+-----+-----+-----+-----+
|M-Esc |  —  |  —  |  —  |  —  |  —  |          |  —  |  —  |  —  |  —  |  —  |  —  |     |
+------+-----+-----+-----+-----+-----+          +-----+-----+-----+-----+-----+-----+-----+

  * GUI+1..0 across the board (LGUI on the left, RGUI on the right, same
    positions as the number row). M-Esc = GUI+Esc at the Esc position.
  * EX pads are transparent — they fall through to BASE, where they are
    KC_NO, i.e. dead on this layer.

---------------------------------------------------------------------------
LAYER 5  (MO(5), hold RIGHT OUTER thumb) — Shift+Super + numbers
---------------------------------------------------------------------------

+------+-----+-----+-----+-----+-----+          +-----+-----+-----+-----+-----+-----+-----+
|  —   |SM-1 |SM-2 |SM-3 |SM-4 |SM-5 |          |     |SM-6 |SM-7 |SM-8 |SM-9 | M-0 |  —  |
+------+-----+-----+-----+-----+-----+          +-----+-----+-----+-----+-----+-----+-----+
|  —   |  —  |  —  |  —  |  —  |  —  |          |     |  —  |  —  |  —  |  —  |  —  |  —  |
+------+-----+-----+-----+-----+-----+          +-----+-----+-----+-----+-----+-----+-----+
| A-`  |  —  |  —  |  —  |  —  |  —  |          |  —  |  —  |  —  |  —  |  —  |A-`  |     |
+------+-----+-----+-----+-----+-----+          +-----+-----+-----+-----+-----+-----+-----+

  * SM = Shift+GUI (SGUI). Same positions as layer 4, but the 0-position
    stays plain GUI+0 on both GUI layers (asymmetric on purpose or not —
    it's plain RGUI(KC_0) in both layer 4 and layer 5).
  * Alt+` at the outer bottom keys: LAlt+` on the left Esc position,
    RAlt+` on the right outer bottom position.

---------------------------------------------------------------------------
LAYER 3  — empty (spare)
---------------------------------------------------------------------------

All positions KC_NO. Reserved for future use.

---------------------------------------------------------------------------
Differences vs the kanata setup (things to keep in mind)
---------------------------------------------------------------------------

  * Layer switching: kanata uses held modifiers (LAlt or f held → NAV);
    the Corne uses dedicated thumb keys. No timing games, no 200 ms waits.
  * Arrows: kanata's NAV holds Alt and releases it inside the arrow
    aliases; the Corne's MO(1) is a plain layer — arrows are always plain.
  * Mod-tap resolution: kanata's variant is permissive-hold with per-key
    tap-keys lists (rolls tap, chords need a 200 ms hold — see the chord
    limitation note in kanata's layers.txt). The Corne uses stock QMK
    mod-taps (TAPPING_TERM 200 ms default): no tap-keys lists exist in
    firmware, so roll and chord resolution will NOT behave identically.
    Expect roughly the mirror-image tradeoff (chords favored over fast
    rolls). Worth a ydotool verification like the 2026-11-13 kanata one
    if same-hand rolls start producing modifiers.
  * Caps/Backspace: on kanata keyboards the swap lives in xkb only, and
    kanata never touches caps. On the Corne the firmware sends
    KC_CAPSLOCK and leans on the same xkb swap for its backspace —
    switching the OS layout group to plain us (the escape-hatch group)
    makes that key an actual Caps Lock again.
  * kanata is layout-agnostic (hardware keys); QMK keycodes go through
    the OS layout too, so the "printed" column above only holds while the
    session layout is colemak_swap.

---------------------------------------------------------------------------
.vil matrix reference (for reading/writing layouts by hand)
---------------------------------------------------------------------------

  The .vil `layout` array is [layer][row][col], mirroring the 8×7 matrix:

    rows 0-3  left half:  top, home, bottom, thumb
    rows 4-7  right half: top, home, bottom, thumb
    cols 0-5  outer (pinky) → inner (index) — for BOTH halves, so the
              right half reads pinky-first there; diagrams above show the
              physical view instead
    col  6    EX pads: row 0/4 = EX1 (top), row 1/5 = EX2 (home); -1 where
              no key exists (bottom rows and thumb cols 0-2/6)
    thumb row keys live at cols 3-5 = outer, middle, inner

  Verify against QMK's crkbd `LAYOUT_split_3x6_3` coordinates and foostan's
  v4 VIA json (EX pads, 8×7 matrix) when in doubt.
