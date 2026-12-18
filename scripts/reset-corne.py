# corne revival tool — reset the keyboard over USB without replugging.
#
# Usage:
#   sudo scripts/reset-corne.py
#
# Issues a USB port reset (USBDEVFS_RESET ioctl) on the Corne's device
# node. Use it when the board is dead-but-connected: keys do nothing,
# Vial can't reach it, but `lsusb` still lists "foostan Corne v4".
# Needs root because /dev/bus/usb/* nodes are root-only on Fedora.
#
# Honest limits:
#   * If the device has VANISHED from lsusb (the port lost power — the
#     common "both halves dead" case), nothing software-side can revive
#     it: only replugging restores VBUS. This tool will say so.
#   * A port reset is not an MCU reboot: if the right half is dead from
#     split-link desync, a replug (or reflashing) is still the fix.
import errno
import fcntl
import glob
import os
import struct
import sys
import time

VID = "4653"
PID = "0004"
USBDEVFS_RESET = 0x80045514  # _IOR('U', 20, int) from <linux/usbdevice_fs.h>


def find_corne():
    for d in glob.glob("/sys/bus/usb/devices/*"):
        try:
            if (open(f"{d}/idVendor").read().strip() == VID
                    and open(f"{d}/idProduct").read().strip() == PID):
                bus = int(open(f"{d}/busnum").read())
                dev = int(open(f"{d}/devnum").read())
                return d, bus, dev
        except (FileNotFoundError, PermissionError, ValueError):
            continue
    return None


found = find_corne()
if not found:
    print(f"[{time.strftime('%F %T')}] Corne is NOT on the USB bus at all —")
    print("the port lost power/device hung off the bus. Only a replug helps.")
    sys.exit(1)

sysfs, bus, dev = found
node = f"/dev/bus/usb/{bus:03d}/{dev:03d}"
print(f"[{time.strftime('%F %T')}] found Corne at {sysfs} -> {node}")

try:
    fd = os.open(node, os.O_RDWR)
except PermissionError:
    print("permission denied — rerun with: sudo scripts/reset-corne.py")
    sys.exit(2)

try:
    fcntl.ioctl(fd, USBDEVFS_RESET, struct.pack("i", 0))
    print(f"[{time.strftime('%F %T')}] USBDEVFS_RESET issued OK — watch the")
    print("kernel log (dmesg) for re-enumeration; give it ~2 s before typing.")
except OSError as e:
    if e.errno == errno.ENODEV:
        print("device already gone from the bus — only a replug helps.")
        sys.exit(3)
    raise
finally:
    os.close(fd)
