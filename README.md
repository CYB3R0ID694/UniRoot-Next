<div align="center">

# UniRoot Next

**Unprivileged (DirtyFrag) One-Tap Android Root for Samsung Galaxy S25 / S25+ / S25 Ultra, S26 Ultra, Z Fold 8 & GKI 2.0 Devices — with Full KernelSU-Next v3.4.2 & Auto-Root on Boot Support**

[![Latest Release](https://img.shields.io/github/v/release/MahanYTT/UniRoot-Next?style=for-the-badge&logo=github&label=Release&color=4f46e5)](https://github.com/MahanYTT/UniRoot-Next/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/MahanYTT/UniRoot-Next/total?style=for-the-badge&logo=android&label=Downloads&color=16a34a)](https://github.com/MahanYTT/UniRoot-Next/releases/latest)
[![KernelSU-Next](https://img.shields.io/badge/KernelSU--Next-v3.4.2%20(33355--5)-7c3aed?style=for-the-badge)](https://github.com/KernelSU-Next/KernelSU-Next)
[![Android GKI](https://img.shields.io/badge/GKI%20Kernels-5.10%20%E2%80%93%206.18%20(Android%2012%E2%80%9317)-0284c7?style=for-the-badge)](https://github.com/MahanYTT/UniRoot-Next)
[![Samsung KDP/DEFEX](https://img.shields.io/badge/Samsung-KDP%20%2B%20DEFEX%20Bypass-ea580c?style=for-the-badge)](https://github.com/MahanYTT/UniRoot-Next)
[![License: MIT](https://img.shields.io/badge/License-MIT%20(Credit%20Required)-14b8a6?style=for-the-badge)](LICENSE)

<p align="center">
  <a href="https://github.com/MahanYTT/UniRoot-Next/releases/latest"><b>Download APK</b></a> •
  <a href="#features"><b>Features</b></a> •
  <a href="#supported-kernels--devices"><b>Compatibility</b></a> •
  <a href="#usage"><b>Usage</b></a> •
  <a href="#faq"><b>FAQ</b></a>
</p>

Maintained by **[MahanYTT](https://github.com/MahanYTT)** — continuation of [UniRoot](https://github.com/kuuky29/UniRoot) by **kuuky**.

> **Disclaimer:** Use at your own risk. Neither the developer nor contributors are responsible for bootloops, bricked devices, or data loss.

</div>

---

## Overview

**UniRoot Next** provides one-tap root access on **Samsung Galaxy** (One UI 6, One UI 7, One UI 8, and One UI 9) and **Android GKI 2.0** devices (`Linux 5.10`–`6.18`, Android 12–17) without unlocking the bootloader or tripping Samsung Knox (`0x0`).

Bundled **KernelSU-Next (`v3.4.2`)** and **KernelSU** kernel modules are pre-patched for Samsung KDP, RKP, and DEFEX.

---

## Features

- **New Exploit (Default)** — Fast, unprivileged rooting via DirtyFrag (`CVE-2026-43284`) with no PC, ADB, or Shizuku needed.
- **KernelSU-Next & KernelSU Classic** — Supports both flavors (KernelSU-Next `v3.4.2` selected by default) with 8 bundled Samsung KDP+DEFEX GKI modules (`android12-5.10` through `android17-6.18`).
- **Auto-Root on Boot & Soft Reboot** — Automatically re-roots after reboot and performs a clean soft-reboot so root modules and Zygisk/LSPosed initialize cleanly.
- **In-App Updater** — Checks GitHub Releases automatically, verifies SHA-256 and APK signatures, and installs updates in-app.
- **Smart `ksud` Updater** — Checks upstream KernelSU-Next / KernelSU releases and patches newer `ksud` binaries on-device with the bundled Samsung modules.
- **Old Exploit Profiles** — Includes legacy `CVE-2026-43499` profiles (Local & Shizuku modes), custom profile editor, and the Root My Galaxy feed.

---

## Supported Kernels & Devices

### New Method (GKI 2.0)

| GKI KMI | Kernel | Example Devices | Status |
| :--- | :--- | :--- | :---: |
| **`android12-5.10`** | `5.10.x` | Galaxy S22 series, Z Fold 4 / Flip 4 | ✅ |
| **`android13-5.10`** | `5.10.x` | Generic GKI 5.10 (Android 13+) | ✅ |
| **`android13-5.15`** | `5.15.x` | Generic GKI 5.15, Galaxy S23 series (auto-detected S23 ksud path) | ✅ |
| **`android14-5.15`** | `5.15.x` | Generic GKI 5.15 (Android 14+) | ✅ |
| **`android14-6.1`** | `6.1.x` | Galaxy S24 series, Z Fold 6 / Flip 6 | ✅ |
| **`android15-6.6`** | `6.6.x` | Galaxy S25 series, Z Fold 7 / Flip 7 | ✅ |
| **`android16-6.12`** | `6.12.x` | Galaxy S26 series, Z Fold 8 | ✅ |
| **`android17-6.18`** | `6.18.x` | GKI 6.18 devices | ✅ |

*Requires firmware prior to the `CVE-2026-43284` security patch.*

### Old Method (Bundled Profiles)

- **Galaxy S25 series** (`S93XX`, `6.6.127 ZZHL`, `6.6.127 ZZI4`) — Local
- **Galaxy S26 Ultra** (`6.12.69 ZZHK`) — Shizuku (`UID 2000`)
- **Galaxy Z Fold 8** (`F976X 6.12.58`) — Shizuku (`UID 2000`)
- **Oppo Find X9** — Local / Shizuku

---

## Usage

1. Install the latest **[UniRoot Next APK](https://github.com/MahanYTT/UniRoot-Next/releases/latest)**.
2. Install **[KernelSU-Next Manager](https://github.com/KernelSU-Next/KernelSU-Next/releases)** (`v3.4.2` recommended) or **[KernelSU Manager](https://github.com/tiann/KernelSU/releases)**.
3. Open **UniRoot Next** (**New Exploit** and **KernelSU Next** are selected by default), optionally enable **Start on boot** or **Auto soft reboot**, and tap **Root now**.

---

## FAQ

<details>
<summary><b>Does this trip Samsung Knox or require an unlocked bootloader?</b></summary>

No. Root is loaded in memory after boot without touching `boot.img` / `init_boot.img`, so the bootloader stays locked and Knox remains `0x0`.
</details>

<details>
<summary><b>Does root survive a full reboot?</b></summary>

Because the module runs in RAM, root resets on reboot. Enable **Start on boot** to re-root automatically after each reboot.
</details>

<details>
<summary><b>KernelSU-Next Manager says "Kernel update required".</b></summary>

Make sure the `3.4.2 · kdp-samsung` profile is selected, reboot once if an older module is already loaded, and tap **Root now** again.
</details>

---

## Build from Source

```powershell
git clone https://github.com/MahanYTT/UniRoot-Next.git
cd UniRoot-Next
./gradlew assembleRelease
```

Output: `app/build/outputs/apk/release/app-release.apk`.

---

## 📄 License & Attribution

Licensed under the **[MIT License](LICENSE)** (`Copyright (c) 2026 MahanYTT`). You are free to use, modify, fork, and redistribute this code, provided that visible credit and the original copyright notice attributing **[MahanYTT](https://github.com/MahanYTT)** ([MahanYTT/UniRoot-Next](https://github.com/MahanYTT/UniRoot-Next)) are preserved in all copies or substantial portions of the project.

---

## 🙏 Credits & Acknowledgments

- **[MahanYTT](https://github.com/MahanYTT)** — UniRoot Next maintainer
- **[kuuky](https://github.com/kuuky29/UniRoot)** — Original UniRoot
- **[diabl0w](https://github.com/diabl0w/DFRoot)** — DirtyFrag engine
- **[snothin](https://github.com/snothin/GhostSam)** — Samsung KDP/DEFEX modules & `ksud` patching
- **[polygraphene](https://github.com/polygraphene)** — DFRoot / DFReroot research
- **[KernelSU-Next](https://github.com/KernelSU-Next/KernelSU-Next)** & **[KernelSU](https://github.com/tiann/KernelSU)**
- **[YuKongA](https://github.com/YuKongA/miuix)** — Miuix Compose UI library
