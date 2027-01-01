# 7. Set the graphics

[6. Write the config](06-config.md) | [Guide](../README.md) | Next: [8. Map the USB ports](08-usb-map.md)

## AMD card

Nothing to enter under DeviceProperties. For the RX 5000 and 6000 series add `agdpmod=pikera` to the boot arguments, or the screen stays black after the text.

Plug the screen into the card, not into the mainboard. If one output stays black, try another one. DisplayPort is the safest choice.

**macOS 26:** use Lilu 1.7.2 or later. It fixes crashes with AMD cards. If it still crashes, start once without WhateverGreen to see whether that is the cause. WhateverGreen also handles `agdpmod=pikera`, so a card that needs it then stays black unless you add the kernel patch that the [official macOS 26 page](https://dortania.github.io/OpenCore-Install-Guide/extras/tahoe.html) links to.

## Intel graphics

macOS needs to know which layout your chip has: how many outputs, and of what kind. That is the `ig-platform-id`. It goes under `DeviceProperties > Add > PciRoot(0x0)/Pci(0x2,0x0)`.

**The bytes are stored backwards.** A guide says 0x3E9B0007, the config needs `07009B3E`. This is the most common mistake. [hackintosh-graphics-helper](https://github.com/Shoukhin777/hackintosh-graphics-helper) does it for you:

    python tool.py suggest comet-lake desktop
    python tool.py check config.plist

| Processor | Screen on the Intel chip | If it stays black | AMD card does the picture |
| --- | --- | --- | --- |
| Coffee Lake desktop | `07009B3E` | `00009B3E` | `0300913E` |
| Comet Lake desktop | `07009B3E` | `00009B3E` | `0300C89B` |
| Kaby Lake desktop | `00001259` | | `03001259` |
| Skylake desktop, up to macOS 12 | `00001219` | | `01001219` |
| Haswell desktop, up to macOS 12 | `0300220D` | | `04001204` |
| Coffee, Comet Lake laptop | `0900A53E` | `00009B3E` | |
| Kaby Lake laptop | `00001B59` | `00001659` | |
| Skylake laptop, up to macOS 12 | `00001619` | `00001B19` | |
| Broadwell laptop, up to macOS 12 | `06002616` | | |
| Haswell laptop, up to macOS 12 | `0600260A` | `0500260A` | |
| Ice Lake laptop | `0000528A` | | |

Some chips also need a `device-id` so that the driver accepts them:

| Chip | device-id |
| --- | --- |
| UHD 620 in an 8th or 10th generation laptop (Whiskey, Comet Lake) | `9B3E0000` |
| UHD 620 in an 8th generation laptop of the Kaby Lake kind (i5-8250U) | `16590000` |
| HD 4200, 4400, 4600 in a laptop | `12040000` |
| HD 5600 | `26160000` |

If the BIOS gives the graphics chip less than 64 MB and has no setting for it, add these two:

| Key | Type | Value |
| --- | --- | --- |
| framebuffer-patch-enable | Data | `01000000` |
| framebuffer-stolenmem | Data | `00003001` |

## A card that macOS cannot use

NVIDIA RTX cards and the like still draw power, and can stop macOS from sleeping. Add the boot argument `-wegnoegpu`, or better, switch the card off with an SSDT. The official guide shows [how](https://dortania.github.io/Getting-Started-With-ACPI/Desktops/desktop-disable.html).

## How to see that it works

In macOS, the menu bar and the Dock are see-through, and windows move without stutter. In the Terminal:

    system_profiler SPDisplaysDataType | grep -i metal

A line with "Metal" means that the driver is loaded.
