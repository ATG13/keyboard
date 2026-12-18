#!/usr/bin/env bash
# dock-recovery-sniper.sh — catch the WD19's brief USB up-windows and push
# firmware through them. Last-resort recovery for a dock stuck in a
# post-update EC boot loop (enumerates ~1-5 s, then resets).
#
# Run as root, detached, e.g.:
#   setsid sh -c 'exec sudo -S -p "" bash dock-recovery-sniper.sh < pwfile' \
#       >> /tmp/opencode/dock-sniper.log 2>&1 &
#
# Each time the dock's upstream hub fully enumerates, it fires ONE fwupd
# transaction, cycling strategies across windows:
#   0: reinstall the WD19 (EC) component  — rewrite the current image
#   1: downgrade the WD19 (EC) component  — push the previous known-good
#   2: reinstall the package-level device  — full composite re-push
# A window that survives long enough for the transaction to complete
# should let the EC finalize properly on its own power afterwards.
#
# Success sign: the dock's LED stops its ~3 s flash cycle and the device
# stays enumerated. Then power-cycle the dock once to finalize.
LOG=${SNIPER_LOG:-/tmp/opencode/dock-sniper.log}
WD19=c3237021d62b16d498ff65535b4aa894e2cda950
PKG=e3e7e52a846bf8f9d33a1ecc84339d17ed22af9d
n=0
log() { printf '%s  %s\n' "$(date '+%F %T')" "$*" >> "$LOG"; }

log "sniper start (pid $$)"

dock_up() {
    local d
    for d in /sys/bus/usb/devices/*; do
        [ -r "$d/idVendor" ] || continue
        if [ "$(cat "$d/idVendor" 2>/dev/null)" = "0bda" ] &&
           [ "$(cat "$d/idProduct" 2>/dev/null)" = "5487" ] &&
           [ -r "$d/product" ]; then
            return 0
        fi
    done
    return 1
}

while true; do
    if dock_up; then
        n=$((n + 1))
        case $((n % 3)) in
            0) verb=reinstall; id=$WD19; tag="reinstall WD19 (EC)" ;;
            1) verb=downgrade; id=$WD19; tag="downgrade WD19 (EC)" ;;
            2) verb=reinstall; id=$PKG;  tag="reinstall package" ;;
        esac
        log "window #$n: $tag"
        out=$(timeout 150 fwupdmgr "$verb" "$id" --assume-yes 2>&1)
        rc=$?
        log "window #$n: rc=$rc  $(echo "$out" | tail -2 | tr '\n' ' ')"
        if [ $rc -eq 0 ]; then
            log "SUCCESS ($tag) — power-cycle the dock once now"
            exit 0
        fi
        sleep 5
    else
        sleep 0.5
    fi
done
