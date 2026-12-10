#!/usr/bin/env python3
"""Rebuild Android boot.img for Xiaomi Mi A2 Lite (daisy) from Image.gz-dtb + ramdisk.cpio.gz."""
import hashlib, struct, sys

if len(sys.argv) != 4:
    print(f"Usage: {sys.argv[0]} <Image.gz-dtb> <ramdisk.cpio.gz> <out_boot.img>")
    sys.exit(1)

kernel = open(sys.argv[1], "rb").read()
ramdisk = open(sys.argv[2], "rb").read()
psize = 2048
align = lambda n: ((n + psize - 1) // psize) * psize

kaddr, raddr, saddr, tags = 0x80008000, 0x81000000, 0x0, 0x80000100
os_ver = 0x200001A6
name = b"GooglePixel18".ljust(16, b"\x00")
cmdline = (
    b"androidboot.hardware=qcom msm_rtb.filter=0x237 ehci-hcd.park=3 "
    b"lpm_levels.sleep_disabled=1 androidboot.bootdevice=7824900.sdhci "
    b"earlycon=msm_hsl_uart,0x78af000 loop.max_part=7 "
    b"androidboot.boot_devices=soc/7824900.sdhci androidboot.selinux=permissive "
    b"printk.devkmsg=on rootfstype=erofs"
).ljust(512, b"\x00")

h = hashlib.sha1()
for part in (kernel, struct.pack("<I", len(kernel)), ramdisk, struct.pack("<I", len(ramdisk)), b"", struct.pack("<I", 0)):
    h.update(part)
digest = h.digest() + b"\x00" * 12

hdr = bytearray(psize)
struct.pack_into("<8s10I", hdr, 0, b"ANDROID!", len(kernel), kaddr, len(ramdisk), raddr, 0, saddr, tags, psize, 0, os_ver)
hdr[48:64] = name
hdr[64:576] = cmdline
hdr[576:608] = digest

out = bytes(hdr) + kernel + b"\x00" * (align(len(kernel)) - len(kernel)) + ramdisk + b"\x00" * (align(len(ramdisk)) - len(ramdisk))
open(sys.argv[3], "wb").write(out)
print(f"Wrote {sys.argv[3]} ({len(out)} bytes)")
