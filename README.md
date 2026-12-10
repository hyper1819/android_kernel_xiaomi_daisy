# android_kernel_xiaomi_daisy — PixelOS Android 18 Beta 1 (`DP21.261120.006`)

Prebuilt kernel, verified `IKCONFIG` defconfig, and boot image repack tooling for **Xiaomi Mi A2 Lite (`daisy` / `MSM8953` / Snapdragon 625)** running **PixelOS 18.0 Global Edition (Android 18 Beta 1)**.

## Kernel Specifications
- **Kernel Version**: `4.9.337-Zero+` (`arm64`)
- **SoC / Board**: Qualcomm Snapdragon 625 (`MSM8953`), `xiaomi/daisy`
- **Filesystem Support**: `EROFS` (`lz4hc`), `F2FS`, `EXT4`, `OverlayFS`
- **Android 18 Requirements**:
  - `CONFIG_CGROUP_*` & `cgroup2` (`/sys/fs/cgroup`)
  - `CONFIG_BPF=y`, `CONFIG_BPF_SYSCALL=y`, `CONFIG_NETFILTER_XT_MATCH_BPF=y` (4.9 eBPF netd/clatd/tethering)
  - `CONFIG_ZRAM=y` with `LZ4` (`2.5 GB` zram0 swap)
  - `KernelSU` integrated (`/system/bin/su`)
- **Boot Cmdline**:
  `androidboot.hardware=qcom msm_rtb.filter=0x237 ehci-hcd.park=3 lpm_levels.sleep_disabled=1 androidboot.bootdevice=7824900.sdhci earlycon=msm_hsl_uart,0x78af000 loop.max_part=7 androidboot.boot_devices=soc/7824900.sdhci androidboot.selinux=permissive printk.devkmsg=on rootfstype=erofs`

## Tree Layout
- `arch/arm64/configs/daisy_pixelos18_defconfig` — Full 5,081-line kernel configuration extracted from `/proc/config.gz`
- `prebuilt/Image.gz-dtb` — Verified `4.9.337-Zero+` kernel + appended DTB
- `scripts/repack_boot.py` — Rebuilds A/B `boot.img` (`psize=2048`) with `Image.gz-dtb` and recovery ramdisk
