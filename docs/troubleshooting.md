# Corne dropouts — running troubleshooting log

Symptom: the right half randomly goes off; sometimes the whole board dies
until reconnect. Always wired.

## Evidence gathered 2026-12-06

The Corne (left half — the only half on USB) sits behind a Dell dock hub
chain: `xhci root → 3-7 "Dell dock" → 3-7.3 "Dell dock" → 3-7.3.1 Corne v4`.

Kernel timeline of the Corne this boot:

| Time | Event |
|---|---|
| 21:01:53 | enumerated at boot |
| 21:54:58 | host-initiated port **reset**; usbhid re-probe of all 3 interfaces fails with **-32 (EPIPE, broken pipe)** — device stopped answering USB polls |
| 22:12:14 | full USB **disconnect**, re-appears 2 s later (replug or MCU self-reboot) |
| 22:18:25 | full USB **disconnect** — dead ~22 min until 22:40:07 (user replug) |
| 23:06:52 | two host-initiated **resets**, 22 s before the next drop |
| 23:07:14 | full USB **disconnect**, re-appears 2 s later |
| 23:56:08 | disconnect — user moves the board to a different dock port: `3-7.3.1` → `3-7.3.3` |
| 00:00:03 | **crash on the NEW port** (`3-7.3.3`), dead until user's replug at 00:00:07 |

**Conclusion from 00:00:03: the failure followed the board to a different
dock port within minutes — a single bad port is ruled out.** Remaining
suspects: the dock's own firmware/power behavior (ports as a group), the
USB-C cable (also moved with the board), and the Corne's firmware/MCU.

User-confirmed behavior:

- When only the right half dies, **the left keeps typing**.
- Reviving it = **replugging USB** (never the TRRS cable). A USB replug
  reboots the left MCU and re-handshakes the split link, so it also
  "fixes" right-half dropouts — the TRRS cable itself may be innocent.
- Underglow/RGB is **off** — LED current draw ruled out.
- Dropouts cluster **after idle / screen lock**, not while typing.
- The system never suspended during any of it (no PM entries this boot) —
  screen-lock idle only, host stays awake.

Facts from the logs:

- **Only the Corne flaps.** The DAC, dock audio and dock HID devices on
  the same dock stayed enumerated through every drop — the dock is not
  power-cycling as a whole; it's this port/device.
- Device autosuspend is already off for the Corne
  (`power/control = on`) — plain USB runtime PM is ruled out. The dock
  hub devices themselves have `power/control = auto`.
- `-32 / EPIPE` + host-initiated resets = the MCU stopped responding
  mid-transfer (hung device or port power dip), NOT bad signal integrity
  (there are no descriptor-read errors).
- Journal only goes back to Dec 2, so no longer history available.

## Interpretation

Two failure links, likely one root cause family (power/firmware
stability), plus a split-link desync:

1. **Whole board dead** — left MCU stops answering, sometimes reboots
   itself (2 s re-enum), sometimes hangs until replug.
2. **Right half only** — split link (TRRS) desync/brownout; USB replug
   reboots the link and brings it back.

## Ranked hypotheses and the test for each

1. **Dell WD19 dock firmware/power behavior** (ports as a group). The
   dock is a Dell WD19, managed by `fwupd`, and it is a full package
   version behind: package `01.00.04.01` → `01.01.03.01` pending,
   including a release Dell marks **Critical** (2026, via LVFS).
   Dell's WD19 firmware changelogs are historically full of USB-stability
   fixes; this is the highest-probability dock-side fix and needs no
   hardware changes.
   Fix: `fwupdmgr update` (each stage is seconds; the dock stays usable,
   expect USB devices to re-enumerate during it).
2. **USB-C cable** between board and dock — it moved with the board to
   the new port, so it survives as a suspect. Swap it (borrow any
   known-good data cable, ideally short).
3. **Left-half firmware hang / USB stack bug** (RP2040, vial build) —
   supported by the 2 s self-reboots and hangs-until-replug. Reflash
   both halves with the latest `crkbd_rev4_1_standard_vial.uf2`
   (foostan/kbd_firmware releases), then load
   `layouts/saved-layout-1.vil` back through Vial. Newer QMK also
   carries split-transport resync improvements for the right-half
   symptom. Note: the custom OLED build in
   [firmware/](../firmware/README.md) is built from the same current
   kbd_firmware source, so flashing it satisfies this step too.
4. **TRRS link** — reseat both ends; only if right-only dropouts
   persist after the reflash, try another 4-pole TRRS cable (avoid
   3-pole TRS and headset cables with CTIA mic wiring).
5. **Endgame if it must stay on the dock and drops continue after
   1–3**: a small *powered* USB hub between dock and Corne — its own
   power supply decouples the Corne from the dock's per-port power
   management entirely.

## Tools in this repo

    scripts/watch-corne.sh            # log every USB-level dropout (port-agnostic)
    scripts/reset-corne.py            # sudo python3 … — revive a dead-but-enumerated
                                      # board without replugging (USBDEVFS_RESET).
                                      # If lsusb no longer lists the board, replug is
                                      # the only option; the script says so.

## Status

- [x] Evidence collected from kernel journal + kanata log
- [x] Autosuspend, system suspend, RGB draw, dock-wide power cuts ruled out
- [x] Single-bad-port ruled out (crash followed the port swap, 2026-12-07 00:00)
- [x] WD19 dock firmware updated via fwupd (2026-12-07 ~00:10): WD19
      01.00.00.00→01.01.00.16, RTS5413 01.21→01.25, RTS5487 01.47→01.66,
      package 01.00.04.01→01.01.03.01. Final EC stage did NOT settle:
- [ ] DOCK RECOVERY IN PROGRESS (2026-12-07 ~00:12-00:42): dock boot-loops —
      enumerates ~5 s, then EC resets it; error -71 retry storm at root port.
      Tried: full AC drain + 30 s power-button hold (Dell KB 000193792),
      fwupd re-check (no components report pending), 11-minute host-
      disconnected quiet period on AC (fwupd "update on disconnect"
      finalization window). It briefly reports new FW (RTS5487 v1.66)
      each cycle, so the flash content is intact.
      Next: host laptop reboot (full xhci reset), then Dell support —
      the EC finalize is failing on its own; not host-side.
      RESULT (2026-12-07 00:44): fresh boot, fresh xhci — dock still fails,
      now at descriptor-read stage (error -110). Host fully exonerated;
      dock EC broken mid-finalize. User confirms: no warranty, no spare
      USB-C cable, dock LED self-flashing ~every 3 s even observed from
      outside — internal EC boot loop, matching the kernel retry cadence.
      RECOVERY IN PROGRESS (2026-12-07 00:55): scripts/dock-recovery-sniper.sh
      running detached as root — watches for the dock's ~1-5 s up-windows and
      auto-fires fwupdmgr reinstall/downgrade (EC component and package,
      cycling), logging to /tmp/opencode/dock-sniper.log. Sleep inhibited
      8 h. Parallel paths if it misses: Dell's free Windows "Dock Firmware
      Update Utility" on ANY other computer (documented recovery case for
      this exact state), else replace the dock (used WD19 or any-brand).
- [ ] USB-C cable swap (pending user)
- [ ] Corne firmware reflash both halves (pending user)
- [ ] Re-test and close out
