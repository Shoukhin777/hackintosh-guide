# 11. Laptops and AMD

[10. After the installation](10-after-install.md) | [Guide](../README.md) | Next: [12. Two systems on one PC](12-two-systems.md)

## Laptops

A laptop is harder than a desktop. You cannot swap the graphics, and keyboard, trackpad, battery and brightness each need their own driver. First look whether someone has written about exactly your model.

**What you need in addition:**

| Part | Kext | Notes |
| --- | --- | --- |
| Keyboard | [VoodooPS2](https://github.com/acidanthera/VoodooPS2/releases) | Nearly every laptop keyboard, even if the trackpad is of another kind |
| Trackpad on I2C | [VoodooI2C](https://github.com/VoodooI2C/VoodooI2C/releases) with VoodooI2CHID or another plug-in | Most laptops since 2016. Needs SSDT-GPI0 or SSDT-XOSI |
| Trackpad on SMBus, Synaptics | [VoodooRMI](https://github.com/VoodooSMBus/VoodooRMI/releases) | Many ThinkPads |
| Battery | SMCBatteryManager, often with [ECEnabler](https://github.com/1Revenger1/ECEnabler/releases) | Comes with VirtualSMC |
| Brightness | SSDT-PNLF and WhateverGreen | |
| Brightness keys | [BrightnessKeys](https://github.com/acidanthera/BrightnessKeys/releases) | |

Under Windows, Device Manager > Human Interface Devices tells you the kind of trackpad: "I2C HID Device" means VoodooI2C.

Load only one copy of `VoodooInput.kext`. It comes with several of these kexts, and two copies stop the start.

**Settings:** ReleaseUsbOwnership on. Dell and VAIO: CustomSMBIOSGuid on and UpdateSMBIOSMode = Custom. HP: LapicKernelPanic and UnblockFsConnect on.

**Second graphics chip:** switch it off with `-wegnoegpu` for the first start, and later with an SSDT, or it empties the battery. HDMI outputs that are wired to the NVIDIA chip will not work.

**Screen stays black after the text:** check SSDT-PNLF, and add `-igfxblr` on Coffee Lake and later. There are reports that the brightness control of WhateverGreen has problems since macOS 26.7.

## AMD Ryzen and Threadripper

AMD processors need patches to the kernel. They are kept at [AMD-OSX/AMD_Vanilla](https://github.com/AMD-OSX/AMD_Vanilla).

1. Copy the entries of its `patches.plist` into `Kernel > Patch` of your config. Copy, do not replace the whole file.

2. Enter your number of **cores**, not threads, in the four patches with the comment `Force cpuid_cores_per_package`:

   | Cores | 4 | 6 | 8 | 12 | 16 | 24 | 32 |
   | --- | --- | --- | --- | --- | --- | --- | --- |
   | Value | 04 | 06 | 08 | 0C | 10 | 18 | 20 |

   It is the second byte of `Replace`. For macOS 13.3 and later and six cores, `BA000000 00` becomes `BA060000 00`.

3. Switch on `Kernel > Quirks > ProvideCurrentCpuInfo`, and `Kernel > Emulate > DummyPowerManagement`.

4. Model name: MacPro7,1 with an AMD card. Add AppleMCEReporterDisabler.

5. B550 and A520 boards need SSDT-CPUR. No other board does.

**What will not work:** virtual machines with Apple's hypervisor, and so Docker and the Android emulator. Some Adobe programs crash. Some music programs are unstable. AppleBCMWLANCompanion needs VT-d in its normal mode, which AMD does not have.

**Graphics inside a Ryzen (Vega):** only with the community driver [NootedRed](https://github.com/ChefKissInc/NootedRed).
