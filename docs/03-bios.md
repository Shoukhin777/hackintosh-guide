# 3. Set the BIOS

[2. Check your hardware](02-hardware.md) | [Guide](../README.md) | Next: [4. Make the USB stick](04-usb-stick.md)

Update the BIOS first. Old versions cause many of the problems in [chapter 13](13-troubleshooting.md). Then load the default settings and change these. Your BIOS may not have all of them, and that is fine.

Take a photo of each page before you change it.

| Setting | Value | Why |
| --- | --- | --- |
| Secure Boot | Off | OpenCore is not signed by Microsoft |
| Fast Boot | Off | It skips parts that macOS needs |
| CSM, Legacy Boot | Off | The most common reason for a black screen. On some laptops it must stay on |
| CFG Lock | Off | If you cannot find it, switch on `AppleXcpmCfgLock` in the config |
| VT-d | Off for the start | Or keep it on and switch on `DisableIoMapper` in the config |
| Intel SGX, Platform Trust | Off | Not used. Platform Trust off also affects Windows 11 and BitLocker, so save your key |
| Thunderbolt | Off until all else works | |
| Above 4G Decoding | On | If it is missing, use the boot argument `npci=0x2000`. Never use both |
| Resizable BAR | Off | If it must stay on, set `ResizeAppleGpuBars` to 0 |
| XHCI Hand-off, EHCI Hand-off | On | USB |
| Disk mode | AHCI | Windows that was installed in RAID or RST mode may stop starting after this change |
| Graphics memory (DVMT Pre-Allocated) | 64 MB | Only for Intel graphics |
| OS Type | Windows UEFI mode or Other OS | |
| Serial port, parallel port | Off | |
| AMD boards: IOMMU | Off | |

Hyper-Threading, VT-x and Execute Disable Bit stay on.

Windows 11 asks for Secure Boot. An installed Windows 11 still starts without it, but some games with anti-cheat do not. Think about that before you build a PC for both.
