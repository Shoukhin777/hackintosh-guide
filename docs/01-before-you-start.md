# 1. Before you start

[Guide](../README.md) | Next: [2. Check your hardware](02-hardware.md)

A Hackintosh is a normal PC that runs macOS. A small program called OpenCore starts before macOS and makes the PC look like a Mac.

## The state of things on 1 January 2027

- **macOS 26 Tahoe is the last macOS for Intel processors.** macOS 27 came out on 14 September 2026 and runs only on Apple's own chips.
- Nothing you install today gets a newer macOS later. Apple still publishes security updates for macOS 26. I found no end date that Apple has put in writing.
- There are early experiments that try to start macOS 27 on PCs. They have no graphics acceleration. This guide does not cover them.

So build a Hackintosh to learn, to use a PC that you already own, or to run software that needs macOS up to 26. If you want years of updates, a used Mac with an M1 chip or later is the better buy.

## Is it allowed?

Apple's license for macOS says that you may install it only on a computer made by Apple (section 2J of the macOS Tahoe license). A Hackintosh breaks that agreement. Many people build one at home for learning, but that does not change the license. Do not sell such PCs, and do not use one where your employer or a client depends on clean licenses. I am not a lawyer, and this is not legal advice.

This guide contains no macOS files, no Apple code and no serial numbers. You download macOS from Apple's own servers.

Stay away from ready-made "distros" and from complete EFI folders of strangers. You cannot know what is inside, and an EFI folder runs before every other protection of your PC.

## What you need

| Thing | Why |
| --- | --- |
| The PC that will run macOS | See [chapter 2](02-hardware.md) before you buy anything |
| A computer that works now, with Windows, Linux or macOS | To prepare the stick and to read help while the other PC is off. It can be the same PC |
| A USB stick of 16 GB or more, USB 2 if you have one | 4 GB is enough for the recovery installer. The full installer needs 32 GB |
| A network cable | The recovery installer downloads more than 10 GB from Apple |
| An empty disk for macOS | By far the safest way. See [chapter 12](12-two-systems.md) if you must share a disk |
| A backup of everything on the PC | You will erase a disk and change BIOS settings |
| One or two evenings | The first try rarely works, and that is normal |

**BitLocker:** if Windows uses it, save the recovery key before you touch the BIOS. Otherwise Windows may lock you out.

## The way through this guide

![The eight steps of a Hackintosh build and the tool for each](steps.svg)

1. [Check your hardware](02-hardware.md)
2. [Set the BIOS](03-bios.md)
3. [Make the USB stick](04-usb-stick.md)
4. [Build the EFI folder](05-efi-folder.md) and [the config](06-config.md)
5. [Set the graphics](07-graphics.md) and [map the USB ports](08-usb-map.md)
6. [Install macOS](09-install.md)
7. [Finish it: sound, network, sleep, updates](10-after-install.md)
8. [When it does not start](13-troubleshooting.md)
