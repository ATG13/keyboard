#!/usr/bin/env bash
# Flash the custom OLED firmware onto whichever Corne half is in
# bootloader mode (RPI-RP2 USB drive). Waits for the drive to appear,
# so you can run it first and then double-tap reset.
#
# Usage:
#   scripts/flash-oled.sh            # flash the built UF2
#   scripts/flash-oled.sh <file.uf2> # flash something else (e.g. stock)
#
# Do this once per half: plug USB into the half, double-tap its RESET
# button, let the script copy, wait for the reboot, then move on.

set -euo pipefail

uf2="${1:-$(dirname "$0")/../firmware/build/crkbd_rev4_1_standard_oledart.uf2}"

if [ ! -f "$uf2" ]; then
    echo "UF2 not found: $uf2" >&2
    exit 1
fi

echo "Waiting for RPI-RP2 (double-tap the RESET button next to the TRRS jack)..."
for _ in $(seq 1 120); do
    for mnt in "/media/$USER/RPI-RP2" "/run/media/$USER/RPI-RP2"; do
        if [ -d "$mnt" ]; then
            echo "Copying $(basename "$uf2") to $mnt ..."
            cp "$uf2" "$mnt/"
            sync
            echo "Done — the board reboots into the new firmware."
            exit 0
        fi
    done
    sleep 0.5
done

echo "Timed out: RPI-RP2 never appeared. Check the double-tap (within ~0.5 s)" >&2
echo "or hold BOOT and tap RESET instead." >&2
exit 1
