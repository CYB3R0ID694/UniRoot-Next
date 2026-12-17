# Handoff — UniRoot Next S23 (SM-S911B, AGZIF) DirtyFrag support

Read AGENTS.md first. Same bench, same voice. Ticket: make New Method root the S23.

## Device

- SM-S911B / dm1q, kernel `5.15.197-android13-8-34343818-abS91BXXUAGZIF`
- USB debugging available on the friend's PC, so use adb for every check.

## What is already done (in this kit)

- `libexpnext.so` — engine rebuilt from DFRoot v4.7 source with a JNI shim for `df.root.DFBridge.nativeRunAll`.
- Embedded `android13-5.15` module: upstream v4.7 `dfroot.ko` with:
  - `vermagic=` patched to the exact AGZIF string,
  - `/data/user_de/0/df.root/bootstrap` → `/system/bin/logcat`,
  - two NOPs in `.init.text` at file offsets `0x133c` and `0x1350` (`strb wzr,[x0]` writing `selinux_state`, and the `tbz` gate that skipped the AVC patches). NOP encoding `1f 20 03 d5`. This stops the init SIGSEGV.
- `exp.c` patched: `patch_bootstrap()` writes a 288-byte sh script to `/system/bin/logcat`; that script bind-mounts the app's staged ksud over `/system/bin/atrace` and runs `late-load`; markers `/dev/dfm5`, `/dev/dfm6`, `/dev/dfme2` drive the app's success poll.
- `DFBridge.java` in the repo: IPsec transform is AES-CBC only (no HMAC) because v4.7 does not compute ICV.
- `MainActivity.kt` / `RootEngine.kt`: run log finalizes on `***SUCCESS***` before ksud's restart kills the app; soft-reboot forced off for KernelSU Next.

## Known blocker

With the module above, the app still reports `libc++: loading custom module` then timeout, no `/dev/dfm*`. Likely cause: upstream module's `__versions` CRCs are from Samsung's `5.15.202` build, not `5.15.197`. A locally compiled module had exact vermagic but lacked valid CRCs because the full kernel build could not finish with NDK r21 clang 9 (fails on `cred->security` without `CONFIG_SECURITY`, then `block/ssg-iosched.c`).

## Do this on the friend's PC

1. `adb shell uptime` — confirm S23 attached.
2. Build APK from the repo in this kit: `gradlew assembleDebug`.
3. `adb install -r app/build/outputs/apk/debug/app-debug.apk`.
4. Clear markers: `adb shell "rm -f /dev/df /dev/dfm* /dev/dfme*"`
5. Run New Method in the app.
6. Immediately after failure, capture:
   - `adb shell dmesg | grep -iE 'dfroot|insmod|module|vermagic|denied|panic'`
   - `adb logcat -b all -d | grep -iE 'dfroot|insmod|dfm|UniRoot|avc'`
7. If dmesg says `no symbol version for module_layout` / CRC mismatch, rebuild `dfroot.ko` against the real source:
   - Source: `https://archive.org/download/samsung-opensource-14350/SM-S911B_17_Opensource.zip` (Samsung OSRC item 14350, `S911BXXUAGZIF`).
   - Kernel tree: `kernel_platform/msm-kernel`; defconfig `vendor/kalama_sec_defconfig`.
   - Need `CONFIG_MODULES`, `CONFIG_SECURITY`, `CONFIG_SELINUX`, `CONFIG_MODVERSIONS`, `CONFIG_MODULE_UNLOAD`, `LOCALVERSION="-android13-8-34343818-abS91BXXUAGZIF"`.
   - Use a newer AOSP Clang (NDK r26d / AOSP clang 17+) — r21's clang 9 cannot compile this tree.
   - `make -C msm-kernel O=obj ... modules_prepare && make M=...` then `make -j` to generate `Module.symvers` before the module build.
   - Apply the same two NOPs and bootstrap-path change to the resulting ko, then drop it into `upstream47/ko/dfroot-android13-5.15.ko` and rebuild `libexpnext.so` with `upstream47/build.sh`.
8. Sideload and repeat step 4–6 until `***SUCCESS***`. Then `adb shell su -c id` returns `uid=0(root)`.

## Failure table

- `***SUCCESS***` + app says interrupted → run-log finalize fix already in place; ignore.
- `libc++: loading custom module` then timeout → module never initialized; read dmesg for CRC/vermagic/SELinux.
- Kernel panic `Attempted to kill init! exitcode=0xb` → selinux_state write came back; re-check the two NOPs at 0x133c / 0x1350.
- `patch: crash_dump64 verification failed` → wrong splicehelper size; use the 1408-byte ELF in `upstream47/splicehelper`.
