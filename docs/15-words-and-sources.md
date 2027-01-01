# 15. Words and sources

[14. macOS 26 Tahoe](14-tahoe.md) | [Guide](../README.md)

## Words

| Word | Meaning |
| --- | --- |
| ACPI, DSDT, SSDT | Tables in which the firmware describes the PC. An SSDT adds or corrects something |
| AVX2 | A group of processor commands that macOS 13 and later need |
| Boot arguments | Words that are handed to macOS at the start, such as `-v` |
| CFG Lock | A lock on processor registers that macOS wants to write to |
| CSM | The part of a BIOS that imitates old PCs |
| EFI partition | The small hidden partition from which a PC starts |
| Framebuffer, ig-platform-id | The layout of the outputs of an Intel graphics chip |
| iGPU, dGPU | Graphics inside the processor; graphics on its own card or chip |
| Kext | A driver for macOS |
| NVRAM | A small memory on the board that keeps settings without power |
| OpenCore | The program that starts before macOS and makes it run on a PC |
| Plist | The file format of Apple settings |
| Quirk | A switch in OpenCore that works around a peculiarity of the firmware or of macOS |
| SIP | The protection of macOS against changes to itself |
| SMBIOS | Data about the computer, including the Mac model that it claims to be |
| SMC | A chip in every Mac. VirtualSMC imitates it |
| Spoof, fake ID | To report another number so that a driver accepts a part |
| Vault | A signature over the OpenCore files. Not the same as FileVault |

## Sources

Read on 1 January 2027. The facts are from these pages and from the source files of the drivers. The words are mine.

- [OpenCore Install Guide](https://dortania.github.io/OpenCore-Install-Guide/), [Post-Install](https://dortania.github.io/OpenCore-Post-Install/), [GPU Buyers Guide](https://dortania.github.io/GPU-Buyers-Guide/) and [Getting Started with ACPI](https://dortania.github.io/Getting-Started-With-ACPI/) by Dortania. **This is the official guide. When it and this guide disagree, trust it.**
- [OpenCorePkg](https://github.com/acidanthera/OpenCorePkg): release notes, sample file and manual
- [Lilu](https://github.com/acidanthera/Lilu), [WhateverGreen](https://github.com/acidanthera/WhateverGreen) with its [manual for Intel graphics](https://github.com/acidanthera/WhateverGreen/blob/master/Manual/FAQ.IntelHD.en.md), [AppleALC](https://github.com/acidanthera/AppleALC), [VirtualSMC](https://github.com/acidanthera/VirtualSMC), [RestrictEvents](https://github.com/acidanthera/RestrictEvents)
- [AMD_Vanilla](https://github.com/AMD-OSX/AMD_Vanilla), [USBToolBox](https://github.com/USBToolBox/tool), [AppleBCMWLANCompanion](https://github.com/0xFireWolf/AppleBCMWLANCompanion)
- Apple: [computers that can run macOS Tahoe](https://support.apple.com/en-us/122867) and the [license of macOS Tahoe](https://www.apple.com/legal/sla/docs/macOSTahoe.pdf)
- Reports from late 2026 about macOS 26.7 and the last Intel version: [kextcache.com](https://kextcache.com/macos-tahoe-hackintosh-guide/), [9to5Mac](https://9to5mac.com/2026/06/08/macos-golden-gate-heres-the-list-of-macs-compatible-with-the-update/)

Apple, Mac, macOS and the macOS names are trademarks of Apple Inc. This project has nothing to do with Apple.
