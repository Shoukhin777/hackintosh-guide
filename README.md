# Hackintosh Guide

macOS on a normal PC, from choosing the parts to the last update. Checked on 1 January 2027, for macOS 26 Tahoe and older, with OpenCore 1.0.8.

**Created and owned by Shoukhin.** Free to read and to copy under the MIT license.

![A rooftop workshop with an open PC on the desk and a screen that installs macOS](docs/room.jpg)

## Read this first

- **macOS 26 Tahoe is the last macOS for Intel PCs.** macOS 27 runs only on Apple chips. A Hackintosh built today stays on 26 or older for good.
- **Apple's license allows macOS only on Apple computers.** A Hackintosh breaks it. [More about that](docs/01-before-you-start.md#is-it-allowed)
- **What is tested and what is not.** The seven tools below are tested, some of them with the real OpenCore files. The steps of the guide come from the official documents of the OpenCore project. I have not tried them on every kind of PC, and your PC will have surprises of its own.

## Will it work on my PC?

| You have | Answer |
| --- | --- |
| Intel Core of the 8th to 10th generation and a Radeon RX 570 to 6900 XT | Yes, up to macOS 26 |
| The same processor with its own UHD 630 graphics | Yes, up to macOS 26 |
| AMD Ryzen desktop with such a Radeon | Yes, with extra patches |
| Intel Core of the 11th to 14th generation, desktop, with such a Radeon | Possible, not for a first build |
| Only an NVIDIA RTX, a Radeon RX 7000 or an RX 9000 | No |
| A laptop with an 11th generation Intel or later, or with an AMD processor | No |

More in [chapter 2](docs/02-hardware.md).

## The guide

1. [Before you start](docs/01-before-you-start.md): what to expect, the license, what you need
2. [Check your hardware](docs/02-hardware.md): processors, graphics, network, disks
3. [Set the BIOS](docs/03-bios.md)
4. [Make the USB stick](docs/04-usb-stick.md): on Windows, Linux or a Mac
5. [Build the EFI folder](docs/05-efi-folder.md): drivers, kexts, ACPI tables
6. [Write the config](docs/06-config.md): every setting that matters, for each platform
7. [Set the graphics](docs/07-graphics.md)
8. [Map the USB ports](docs/08-usb-map.md)
9. [Install macOS](docs/09-install.md)
10. [After the installation](docs/10-after-install.md): sound, sleep, updates, backups
11. [Laptops and AMD](docs/11-laptops-and-amd.md)
12. [Two systems on one PC](docs/12-two-systems.md)
13. [When it does not start](docs/13-troubleshooting.md)
14. [macOS 26 Tahoe](docs/14-tahoe.md): what the last version changed
15. [Words and sources](docs/15-words-and-sources.md)

And a [checklist](CHECKLIST.md) to print.

## The tools

Seven small programs take over the steps where most mistakes happen. They need Python 3.10 or later and nothing else. None of them uses the internet or changes your files.

| Tool | Question | Chapter |
| --- | --- | --- |
| [hackintosh-hardware-check](https://github.com/Shoukhin777/hackintosh-hardware-check) | Will macOS run on this PC, and up to which version? | 2 |
| [hackintosh-graphics-helper](https://github.com/Shoukhin777/hackintosh-graphics-helper) | Which ID does my Intel graphics chip need, and is it the right way round? | 7 |
| [hackintosh-usb-map-check](https://github.com/Shoukhin777/hackintosh-usb-map-check) | Is my USB map correct? | 8 |
| [opencore-efi-check](https://github.com/Shoukhin777/opencore-efi-check) | Is a file missing or a setting wrong before I restart? | 6 |
| [opencore-log-explainer](https://github.com/Shoukhin777/opencore-log-explainer) | Where did it stop, and what can I try? | 13 |
| [opencore-update-check](https://github.com/Shoukhin777/opencore-update-check) | What must change in my config for the new OpenCore? | 10 |
| [opencore-safe-share](https://github.com/Shoukhin777/opencore-safe-share) | How can I show my EFI folder without my serial numbers? | 10 |

They all live in the Hackintosh room of [Open House](https://shoukhin777.github.io/mac/).

## Thanks

To the people behind OpenCore, Lilu, WhateverGreen and the Dortania guides, who made all of this possible. This guide points to their work and does not replace it.

## Help

Found a mistake, or has something changed? Open an issue and name the source.

Apple, Mac and macOS are trademarks of Apple Inc. This project has nothing to do with Apple, and it contains no Apple files and no serial numbers.
