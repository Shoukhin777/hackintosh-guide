# 13. When it does not start

[12. Two systems on one PC](12-two-systems.md) | [Guide](../README.md) | Next: [14. macOS 26 Tahoe](14-tahoe.md)

Nearly every first try stops somewhere. The place where it stops tells you what is wrong.

**The quick way:** give the log from the stick, or the last line on the screen, to [opencore-log-explainer](https://github.com/Shoukhin777/opencore-log-explainer):

    python tool.py opencore-2027-01-01-120000.txt
    python tool.py --text "Still waiting for root device"

Change one thing at a time. Write down what you changed.

## The eight stages of a start

| Stage | What you see | Usual causes when it stops |
| --- | --- | --- |
| 1. OpenCore | Logo of the PC, menu | Wrong folder structure, missing file, Vault |
| 2. Hand-over | `EXITBS:START` | Booter quirks, CFG Lock, AMD patches |
| 3. Kernel | Lines with kext names | Order of the kexts, two copies of one kext |
| 4. Hardware search | `PCI configuration begin` | Above 4G Decoding, SSDT-EC, SSDT-AWAC |
| 5. Disks and USB | `Waiting for root device` | USB map, disk mode |
| 6. Security chip | `DSMOS has arrived` | VirtualSMC |
| 7. Graphics | `IOConsoleUsers`, then black | `agdpmod=pikera`, ig-platform-id, CSM |
| 8. Installer | Windows and a mouse pointer | Network, disk format |

## Before the menu

**The PC goes back to the BIOS.** The stick must hold `EFI/BOOT/BOOTx64.efi` directly at the top. A folder inside a folder is the classic mistake. The stick must be FAT32.

**"No vault provided".** Set Misc > Security > Vault to `Optional`.

**"Incompatible OpenRuntime".** Files from two OpenCore versions. Copy all from the same download.

**The menu is empty.** ScanPolicy must be 0, and HfsPlus.efi must be there and switched on. Press the space bar.

## After you choose macOS

**Stops at `EXITBS:START`.** In this order:

1. Compare the Booter quirks with the table in [chapter 6](06-config.md#booter--quirks). SetupVirtualMap is the most frequent one.
2. CFG Lock off in the BIOS, or AppleXcpmCfgLock on.
3. AMD: newest patches, right core count, ProvideCurrentCpuInfo on.
4. Some firmware wants the old set: EnableWriteUnprotector on, RebuildAppleMemoryMap off, SyncRuntimePermissions off.

**"This version of Mac OS X is not supported".** The Mac model is too old for this macOS. See the table in [chapter 6](06-config.md#platforminfo).

**Stops at `PCI configuration begin`, `RTC`, `HPET`.** Above 4G Decoding on. SSDT-EC there and switched on. SSDT-AWAC on 300 series boards and later. Newest BIOS.

**"Still waiting for root device", or a crossed-out circle.** macOS lost the stick. Other socket, USB 2 if possible. USB map. XHCI Hand-off on.

**"kextd stall ... AppleACPICPU".** VirtualSMC is missing or stands before Lilu.

**Black screen after `IOConsoleUsers`.** See [chapter 7](07-graphics.md). On an AMD RX 5000 or 6000 it is nearly always the missing `agdpmod=pikera`.

**Restarts again and again on macOS 11.3 or later.** XhciPortLimit off, USB map in.

## In the installer

**The disk is not shown.** View > Show All Devices. Disk mode AHCI. No Samsung PM981.

**"The recovery server could not be contacted".** No network. Check the cable, the kext, and the date in the Terminal with `date`.

**"MediaKit reports not enough space".** The EFI partition is too small. Erase the whole disk, or make that partition 200 MB.

**Everything is in Russian.** Set `prev-lang:kbd` to `en-US:0` and choose Reset NVRAM in the menu. On ThinkPads, be careful with Reset NVRAM: some older models did not start afterwards.

## A start that worked stops working

Start from your stick. That is why you kept it. Then put the last working EFI folder back. If macOS itself was updated, try a start in safe mode: add the boot argument `-x` once.

## Where to ask

Show: your parts, the macOS version, a photo of the last lines, the log, and your EFI folder **after** you have run it through [opencore-safe-share](https://github.com/Shoukhin777/opencore-safe-share).

- [r/hackintosh](https://www.reddit.com/r/hackintosh/)
- [AMD-OSX forum](https://forum.amd-osx.com)
