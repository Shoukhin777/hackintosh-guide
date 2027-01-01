# 5. Build the EFI folder

[4. Make the USB stick](04-usb-stick.md) | [Guide](../README.md) | Next: [6. Write the config](06-config.md)

Start from the folder `X64/EFI` of the OpenCore download. Then make it small: each file that you do not need is one more thing that can go wrong.

    EFI
      BOOT
        BOOTx64.efi
      OC
        OpenCore.efi
        config.plist
        ACPI       small tables that correct your firmware (.aml)
        Drivers    for the time before macOS starts (.efi)
        Kexts      drivers for macOS (.kext)
        Resources  pictures for the boot menu
        Tools      empty, or OpenShell.efi

## Drivers

Keep two. Delete all others.

- `OpenRuntime.efi`, from the OpenCore download. It must come from the same version as OpenCore.efi.
- `HfsPlus.efi`, from [OcBinaryData](https://github.com/acidanthera/OcBinaryData/tree/master/Drivers). Without it you do not see the installer.

Very old processors without RDRAND (Sandy Bridge, some Ivy Bridge i3) use `HfsPlusLegacy.efi` instead.

## Kexts

Take each one from the release page of its project, never from a collection.

| Kext | For whom | Notes |
| --- | --- | --- |
| [Lilu](https://github.com/acidanthera/Lilu/releases) | Everyone | Always first in the list. 1.7.2 or later for macOS 26 |
| [VirtualSMC](https://github.com/acidanthera/VirtualSMC/releases) | Everyone | Second. macOS does not start without it |
| [WhateverGreen](https://github.com/acidanthera/WhateverGreen/releases) | Nearly everyone | Graphics |
| SMCProcessor, SMCSuperIO | Intel | Temperatures and fans. They come with VirtualSMC |
| [AppleALC](https://github.com/acidanthera/AppleALC/releases) | macOS 15 and older | Sound jacks |
| Your network kext | Everyone | See the table in [chapter 2](02-hardware.md#network) |
| [USBToolBox](https://github.com/USBToolBox/kext/releases) with your own UTBMap | Everyone | See [chapter 8](08-usb-map.md) |
| [NVMeFix](https://github.com/acidanthera/NVMeFix/releases) | NVMe disks that are not from Apple | Power saving |
| [RestrictEvents](https://github.com/acidanthera/RestrictEvents/releases) | macOS 14.4 and later | For updates, with `revpatch=sbvmm` |
| [BlueToolFixup](https://github.com/acidanthera/BrcmPatchRAM/releases) | Bluetooth on macOS 12 and later | In the BrcmPatchRAM download |
| [IntelBluetoothFirmware](https://github.com/OpenIntelWireless/IntelBluetoothFirmware/releases) | Intel Bluetooth | With BlueToolFixup |
| [CpuTscSync](https://github.com/acidanthera/CpuTscSync) | Some server boards and laptops | If macOS is extremely slow |
| [AppleMCEReporterDisabler](https://github.com/acidanthera/bugtracker/files/3703498/AppleMCEReporterDisabler.kext.zip) | AMD with MacPro7,1 or iMacPro1,1 | macOS 12.3 and later |

Laptops need more, see [chapter 11](11-laptops-and-amd.md).

## ACPI tables (SSDT)

These correct small differences between PC firmware and Mac firmware. The best tool is [SSDTTime](https://github.com/corpnewt/SSDTTime). Run it on the PC itself under Windows or Linux, let it read your own tables (DSDT), and let it write only what you need.

| Platform | Needed |
| --- | --- |
| Haswell, Broadwell desktop | SSDT-PLUG, SSDT-EC |
| Skylake, Kaby Lake desktop | SSDT-PLUG, SSDT-EC-USBX |
| Coffee Lake desktop | SSDT-PLUG, SSDT-EC-USBX, SSDT-AWAC, and SSDT-PMC for B360, B365, H310, H370, Z390 |
| Comet Lake desktop | SSDT-PLUG, SSDT-EC-USBX, SSDT-AWAC, and SSDT-RHUB for Asus and some MSI boards |
| Laptops, 6th generation and later | SSDT-PLUG, SSDT-EC-USBX, SSDT-PNLF (brightness), SSDT-GPI0 or SSDT-XOSI (trackpad), and SSDT-AWAC from the 8th generation |
| AMD Ryzen desktop | SSDT-EC-USBX, and SSDT-CPUR only for B550 and A520 |

What they do:

- **PLUG**: processor power saving. Not needed from macOS 12.3.
- **EC** and **EC-USBX**: a stand-in for the Mac's embedded controller, and USB power.
- **AWAC**: switches on the old clock that macOS expects. Without it, 300 series boards and later stop early.
- **PMC**: makes the settings memory (NVRAM) work on true 300 series boards.
- **RHUB**: lets macOS find the USB ports again.

Only compiled files with the ending `.aml` work. Never put a whole `DSDT.aml` in the folder.

Next comes the file that ties all of this together.
