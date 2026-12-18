#!/usr/bin/env bash
# watch-corne.sh — timestamp every USB-level dropout of the Corne.
#
# Usage:
#   scripts/watch-corne.sh | tee -a /tmp/corne-watch.log
#
# Polls sysfs once per second (port-agnostic, no root needed) and prints a
# line whenever the board appears/disappears, including the sysfs path so
# the physical port is recorded too.
#
# Reading the output:
#   - "ABSENT" transitions = whole-board drops (left half / USB link:
#     dock port, USB cable, or left MCU). Also visible in the kernel
#     journal as "usb X-Y: USB disconnect" / "reset full-speed USB device".
#   - No output while keys on the RIGHT half stop working = the dropout is
#     on the split link (TRRS cable / jack / serial desync) — the OS never
#     sees it.
set -u

find_corne() {
    for d in /sys/bus/usb/devices/*; do
        [ -r "$d/idVendor" ] || continue
        if [ "$(cat "$d/idVendor" 2>/dev/null)" = "4653" ] &&
           [ "$(cat "$d/idProduct" 2>/dev/null)" = "0004" ]; then
            basename "$d"
            return 0
        fi
    done
    return 1
}

last="$(find_corne || true)"
printf '%s  start: %s\n' "$(date '+%F %T')" "${last:-absent}"

while sleep 1; do
    cur="$(find_corne || true)"
    if [ "$cur" != "$last" ]; then
        if [ -z "$cur" ]; then
            printf '%s  CHANGE %s -> ABSENT (whole board off USB)\n' \
                "$(date '+%F %T')" "${last:-?}"
        else
            printf '%s  CHANGE %s -> %s\n' \
                "$(date '+%F %T')" "${last:-absent}" "$cur"
        fi
        last="$cur"
    fi
done
