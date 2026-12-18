corne v4.1 — Vial layers (layout2)
==================================

Board: foostan Corne v4.1, standard 3×6+3 (42 keys) plus the four optional
EX pads, Vial firmware (`crkbd_rev4_1_standard_vial` from foostan/kbd_firmware).
Keycode source of truth: `layouts/layout2.vil`.

Layer names:

    0  base        (bas)  default
    1  navigation  (nav)  MO(1), hold LEFT MIDDLE thumb
    2  expressions (exp)  MO(2), hold RIGHT MIDDLE thumb
    3  number      (num)  no trigger assigned yet
    4  view tag    (vit)  MO(4), hold LEFT OUTER thumb
    5  move tag    (mvt)  MO(5), hold RIGHT OUTER thumb

Everything on this keyboard happens in firmware: kanata excludes the device
(`config.kbd`: `linux-dev-names-exclude ("foostan Corne v4")`). The OS session
layout is xkb `colemak_swap` (Colemak on standard key positions — CapsLock is
Caps Lock, Backspace is Backspace), which applies to the Corne like any other
keyboard — the firmware speaks plain QWERTY and the OS prints Colemak.

The base layer keeps the same home-row-mod positions and modifiers as the
kanata setup used on the other keyboards (see `~/.config/kanata/config.kbd`
and its `layers.txt`): muscle memory is meant to transfer 1:1 between boards.

---------------------------------------------------------------------------
Notation
---------------------------------------------------------------------------

  Diagrams show the physical board: left half pinky→index, then the optional
  EX pads (left EX then right EX), then right half index→pinky. The bottom
  row has no EX positions (`·` = no key). Thumbs are shown left outer→inner,
  then right inner→outer.

  —     assigned dead key (KC_NO)
  ·     no key position on that row
  _     KC_TRNS: transparent, falls through to the same key in BASE
  X†M   mod-tap (QMK *_T): tap = X, hold = modifier M
  MO(n) momentary layer n while held
  KPn   QMK keypad keycode (KC_KP_n)
  BL-   BL_DEC (QMK backlight decrease);  BL+ = BL_INC (increase)
  M     meta/super;  A = alt;  C = ctrl;  S = shift;  L/R = left/right
        M-1 = GUI+1;  SM-1 = Shift+GUI+1;  M-Esc = GUI+Esc
  e.g. `a†LS` = tap prints `a`, hold = Left Shift.

  Printed letters follow Colemak from QWERTY positions: left A S D F print
  a r s t; right H J K L print h n e i; right bottom N M , . / print
  k m , . /.

---------------------------------------------------------------------------
LAYER 0 — base (bas), default
---------------------------------------------------------------------------

+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
| Tab |  q  |  w  |  f  |  p  |  g  |  —  |  —  |  j  |  l  |  u  |  y  |  ;  |Caps |
+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
|BSpc |a†LS |r†LC |s†LM |t†LA |  d  |  —  |  —  |  h  |n†RA |e†RM |i†RC |o†RS |Enter|
+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
| Esc |  z  |  x  |  c  |  v  |  b  |  ·  |  ·  |  k  |  m  |  ,  |  .  |  /  |  '  |
+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
thumbs: L: [MO4] [MO1] [Space]   R: [Space] [MO2] [MO5]

  * Outer pinky columns: left = Tab / Backspace / Esc; right = Caps Lock /
    Enter / ' (apostrophe; Shift gives "). Backspace is sent directly as
    KC_BSPACE; the OS layout does not swap Caps and Backspace.
  * EX pads are unassigned (KC_NO) in BASE.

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

Thumbs (left outer→inner, right inner→outer): MO4, MO1, Space on the left;
Space, MO2, MO5 on the right. Space is duplicated on both halves.

---------------------------------------------------------------------------
LAYER 1 — navigation (nav), MO(1) hold LEFT MIDDLE thumb
---------------------------------------------------------------------------

+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
|  `  | KP1 | KP2 | KP3 | KP4 | KP5 |LCtrl|RCtrl| KP6 | KP7 | KP8 | KP9 | KP0 |  —  |
+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
|BSpc |a†LS |r†LC |s†LM |t†LA |PrtSc|LAlt |RAlt |  ←  |  ↓  |  ↑  |  →  |Mute |Enter|
+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
| Del | MPv | Ply | MNx | V-  | V+  |  ·  |  ·  |Home |PgDn |PgUp | End | BL- | BL+ |
+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
thumbs: L: [MO4] [MO1] [Space]   R: [Space] [MO2] [MO5]

  * Top row: ` on the left outer pinky; keypad digits 1–5 on the left,
    6–0 on the right (KC_KP_1…KC_KP_0; the host treats them as keypad keys,
    so digits depend on NumLock). Outer right pinky is dead.
  * EX pads give the four modifiers: left EX1/EX2 = LCtrl/LAlt, right
    EX1/EX2 = RCtrl/RAlt.
  * Left home row: outer pinky is Backspace; the four home-row mod-tap
    positions (physical A, S, D, F) are KC_TRNS (drawn as the effective
    BASE values: a/r/s/t with their mod-taps); the inner G position is
    Print Screen. The home-row mod-taps therefore still work while NAV is
    held (e.g. hold S for LCtrl + G for Ctrl+PrtSc screenshot).
  * Right home row: arrows sit on the physical H/J/K/L keys as ← ↓ ↑ →.
    SCOLON position is Mute; outer pinky is Enter.
  * Bottom left: Esc position is Delete; Z/X/C/V/B are Prev, Play, Next,
    Vol−, Vol+. Bottom right inner→outer (six keys): Home, PgDn, PgUp,
    End, BL_DEC, BL_INC (the last two are QMK backlight keys, not display
    brightness).
  * Thumbs repeat BASE (MO4/MO1/Space | Space/MO2/MO5) so other layers can
    still be chorded; Space and Enter stay live.

---------------------------------------------------------------------------
LAYER 2 — expressions (exp), MO(2) hold RIGHT MIDDLE thumb
---------------------------------------------------------------------------

+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
|  —  |  !  |  @  |  #  |  $  |  %  |LCtrl|RCtrl|  ^  |  &  |  *  |  (  |  )  |  —  |
+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
|BSpc |  —  |  —  |  —  |  —  |  —  |LAlt |RAlt |  —  |  —  |  —  |  —  |  —  |Enter|
+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
|  —  |  —  |  —  |  —  |  —  |  —  |  ·  |  ·  |  —  |  —  |  —  |  —  |  —  |  —  |
+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
thumbs: L: [—] [—] [Space]   R: [Space] [_] [—]

  * Top row is the shifted US number row across the physical Q–T / Y–P
    positions: ! @ # $ % on the left, ^ & * ( ) on the right. The outer
    pinky keys on both halves are dead.
  * EX pads give LCtrl/LAlt and RCtrl/RAlt. Left outer home is Backspace,
    right outer home is Enter, both inner thumbs are Space.
  * Everything else is currently KC_NO. There are no punctuation, bracket,
    operator, minus/equal, backslash, backtick/tilde or F-key bindings on
    this layer yet.
  * Right middle thumb is KC_TRNS, so the MO(2) key itself falls through to
    BASE's MO(2).

---------------------------------------------------------------------------
LAYER 3 — number (num), no trigger assigned
---------------------------------------------------------------------------

+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
|  —  |  —  |  —  |  —  |  —  |  —  |  —  |  —  |  —  | KP7 | KP8 | KP9 |  —  |  —  |
+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
|  —  |  —  |  —  |  —  |  —  |  —  |  —  |  —  |  —  | KP4 | KP5 | KP6 |  —  |  —  |
+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
|  —  |  —  |  —  |  —  |  —  |  —  |  ·  |  ·  |  —  | KP1 | KP2 | KP3 |  —  |  —  |
+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
thumbs: L: [—] [_] [—]   R: [—] [—] [—]

  * Layer 3 is currently unreachable: no key in any layer is MO(3), TG(3)
    or TD(0). The unused tap-dance slot 0 contains TG(3), but no key uses
    TD(0).
  * Only the right half has bindings: keypad 7-8-9 / 4-5-6 / 1-2-3, with
    the inner column and the two outer columns empty. Missing: KP_0,
    decimal point, KP_Enter, and the arithmetic operators.
  * Left half and all EX pads are dead.
  * Left middle thumb is KC_TRNS, which falls through to BASE's MO(1);
    other thumbs are KC_NO.

---------------------------------------------------------------------------
LAYER 4 — view tag (vit), MO(4) hold LEFT OUTER thumb
---------------------------------------------------------------------------

+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
|  —  | M-1 | M-2 | M-3 | M-4 | M-5 |  _  |  _  | M-6 | M-7 | M-8 | M-9 | M-0 |  —  |
+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
| A-` |  —  |  —  |  —  |  —  |  —  |  _  |  _  |  —  |  —  |  —  |  —  |  —  |  —  |
+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
|M-Esc|  —  |  —  |  —  |  —  |  —  |  ·  |  ·  |  —  |  —  |  —  |  —  |  —  |  —  |
+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
thumbs: L: [—] [—] [—]   R: [—] [—] [—]

  * Top row: Super+1…Super+5 on the left (LGUI), Super+6…Super+0 on the
    right (RGUI). Outer pinky keys on both halves are dead. There is no
    Mango bind for Super+0 in the current config.
  * Left home outer (BSpc position) is Alt+`; left bottom outer (Esc
    position) is Super+Esc (previous tag in Mango).
  * EX pads are KC_TRNS (BASE has KC_NO there, so they are dead); all other
    keys and thumbs are KC_NO.

---------------------------------------------------------------------------
LAYER 5 — move tag (mvt), MO(5) hold RIGHT OUTER thumb
---------------------------------------------------------------------------

+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
|  —  |SM-1 |SM-2 |SM-3 |SM-4 |SM-5 |  _  |  _  |SM-6 |SM-7 |SM-8 |SM-9 | M-0 |  —  |
+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
|  —  |  —  |  —  |  —  |  —  |  —  |  _  |  _  |  —  |  —  |  —  |  —  |  —  |  —  |
+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
|  —  |  —  |  —  |  —  |  —  |  —  |  ·  |  ·  |  —  |  —  |  —  |  —  |  —  |  —  |
+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+
thumbs: L: [—] [—] [—]   R: [—] [—] [—]

  * Top row: Super+Shift+1…Super+Shift+5 on the left, Super+Shift+6…9 on
    the right. The 0-position (P position) is asymmetric: it is plain
    RGUI(KC_0) = Super+0, not SGUI(KC_0); the outer pinky keys are dead.
  * EX pads are KC_TRNS (BASE has KC_NO there, so they are dead); all other
    keys and thumbs are KC_NO.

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
  * Caps/Backspace: xkb `colemak_swap` keeps standard CapsLock and
    Backspace positions. The Corne sends KC_BSPACE directly at the left
    outer home position and puts KC_CAPSLOCK on the right outer top key.
  * kanata is layout-agnostic (hardware keys); QMK keycodes go through
    the OS layout too, so the "printed" letters above only hold while the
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
