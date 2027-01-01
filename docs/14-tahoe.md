# 14. macOS 26 Tahoe

[13. When it does not start](13-troubleshooting.md) | [Guide](../README.md) | Next: [15. Words and sources](15-words-and-sources.md)

The last one for Intel, and the one with the most traps. If all you want is a calm system, macOS 15 Sequoia is easier: sound works, and more Mac models are supported.

| What changed | What it means for you |
| --- | --- |
| Only four Intel Macs are left | Model name must be iMac20,1, iMac20,2, MacPro7,1, MacBookPro16,1, MacBookPro16,2 or MacBookPro16,4 |
| AppleHDA is gone | **No sound from the jacks and inner speakers.** HDMI, DisplayPort and USB still work |
| OpenCore before 1.0.5 cannot load kexts | Update OpenCore first. 1.0.7 also improved XhciPortLimit |
| Lilu before 1.7.1 refuses to load | Use 1.7.2 or later. It also fixes crashes with AMD cards |
| WhateverGreen can crash with AMD cards | See [chapter 7](07-graphics.md#amd-card) |
| Updates are hidden | RestrictEvents with `revpatch=sbvmm`, SecureBootModel = Disabled |
| Intel Bluetooth does not load | Add the boot argument `-ibtcompatbeta` |
| Intel Wi-Fi | The original project has no build for it. Forks do, such as [laobamac/itlwm](https://github.com/laobamac/itlwm), which itself points to newer ones. Read the page before you trust one |
| Broadcom Wi-Fi | BCM43602 and BCM4350: [AppleBCMWLANCompanion](https://github.com/0xFireWolf/AppleBCMWLANCompanion), a beta. BCM4360 and BCM4352: only by changing the system itself |
| Skylake and Kaby Lake graphics | Not confirmed. Stay on macOS 15 |

## Sound jacks on macOS 26

There are two ways, and both have a price.

1. **VoodooHDA.** A general sound driver. The quality can be lower, and it needs a part of the system protection (SIP) switched off.
2. **Putting AppleHDA back.** It changes the sealed system volume. Every update removes it again.

My advice: a USB sound adapter costs little and needs none of this.

## Should you update from macOS 15?

Stay on 15 if you need the sound jacks, have Kaby Lake graphics, or use a Broadcom card with patches. Apple still published updates for macOS 15 in late 2026.

Before you move: copy the whole disk, update OpenCore and all kexts, change the model name if it is not on the list above, and start the new EFI folder from the stick.
