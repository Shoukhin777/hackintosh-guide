# 2. Check your hardware

[1. Before you start](01-before-you-start.md) | [Guide](../README.md) | Next: [3. Set the BIOS](03-bios.md)

Two parts decide everything: the processor and the graphics chip. All else can be replaced or added.

**The quick way:** [hackintosh-hardware-check](https://github.com/Shoukhin777/hackintosh-hardware-check) reads your parts on Linux or Windows and gives a verdict for each.

    python tool.py scan
    python tool.py check hardware.txt

## Processor

| Intel Core | Name | Newest macOS | Notes |
| --- | --- | --- | --- |
| 2nd, 3rd generation | Sandy Bridge, Ivy Bridge | 12 Monterey | No AVX2, which macOS 13 and later need |
| 4th, 5th | Haswell, Broadwell | 26 Tahoe | Own graphics only up to macOS 12 |
| 6th | Skylake | 26 Tahoe | Own graphics up to macOS 12, with a trick up to 15 |
| 7th, and 8th with UHD 620 | Kaby Lake | 26 Tahoe | Own graphics up to macOS 15. macOS 26 is not confirmed |
| 8th, 9th | Coffee Lake | 26 Tahoe | Good choice |
| 10th | Comet Lake | 26 Tahoe | **The best choice.** Apple sold an iMac with these processors |
| 10th with G4 or G7 in the name | Ice Lake (laptops) | 26 Tahoe | Works, harder to set up |
| 11th | Rocket Lake (desktops) | 26 Tahoe | Must pose as Comet Lake. Needs an AMD card |
| 12th and later | Alder Lake, Raptor Lake | Not covered by the official guide | Some people run it on desktops with an AMD card. Not for a first build |
| 11th and later laptops | | None | Their graphics have no driver |

AMD Ryzen desktops work with extra kernel patches, see [chapter 11](11-laptops-and-amd.md). Virtual machines and Docker do not work on them. AMD laptops are not covered by the official guide. Pentium, Celeron and Atom processors have graphics that macOS cannot use.

## Graphics

| Card | macOS 26 | Notes |
| --- | --- | --- |
| Radeon RX 6600, 6600 XT | Yes | **The best choice.** Needs the boot argument `agdpmod=pikera` |
| Radeon RX 6800, 6800 XT, 6900 XT | Yes | Same boot argument |
| Radeon RX 6650 XT, 6950 XT | With a changed device ID | |
| Radeon RX 5500 XT, 5600 XT, 5700, 5700 XT | Yes | Same boot argument |
| Radeon RX 470, 480, 570, 580, 590 | Yes | Cheap and proven. Not the "580 2048SP" and not the "590 GME" |
| Radeon RX Vega 56, 64, Radeon VII | Yes | Avoid XFX |
| Radeon RX 6700, 6700 XT, 6750 XT | Only with the community driver NootRX | Do not buy one for this |
| Radeon RX 6400, 6500 XT | No | |
| Radeon RX 7000 and 9000 | No | There will never be a driver |
| NVIDIA GTX 600, 700 (Kepler) | No | Up to macOS 11 |
| NVIDIA GTX 900, 1000 | No | Only macOS 10.13 |
| NVIDIA GTX 16, RTX | No | There never was a driver |
| Intel UHD 630 | Yes | Good for office work. It cannot play protected films, such as Netflix in Safari |
| Intel UHD 700, Iris Xe, Arc | No | |

**Laptops with two graphics chips:** macOS can use only the Intel one. The other one must be switched off.

## Network

| Part | What to do |
| --- | --- |
| Intel I217, I218, I219 | Add IntelMausi |
| Intel I211 | Add AppleIGB (macOS 12 and later) |
| Intel I225-V, I226-V | Add AppleIGC |
| Realtek RTL8111, RTL8168 | Add RealtekRTL8111 |
| Realtek RTL8125, RTL8126 | Add RTL812xLucy or LucyRTL8125Ethernet |
| Aquantia AQC107, AQC113 | Built in. The card may need newer firmware |
| Intel Wi-Fi (AC and AX models) | Add AirportItlwm, made for exactly your macOS. For macOS 26 there are only builds from forks of the project |
| Broadcom BCM4360, BCM4352, BCM43602 | Simple up to macOS 13. Harder from macOS 14, see [chapter 14](14-tahoe.md) |
| Realtek, MediaTek, Qualcomm Wi-Fi | No driver. Use a cable or change the card |

## Disks

Nearly all SATA and NVMe disks work. Avoid these: Samsung PM981, PM981a and PM991, Micron 2200S, Intel 600p. A Samsung 970 EVO Plus needs its newest firmware. Intel Optane memory and Intel RST mode do not work; the disk mode in the BIOS must be AHCI.

## What never works

- Fingerprint readers and face recognition
- Apple Intelligence, which needs an Apple chip
- Most card readers that sit on the mainboard's own bus; readers on USB are fine
- Thunderbolt together with sleep, on most boards

## One good shopping list

If you buy used parts for this: an Intel Core i5-10400 or i7-10700, a board with B460, H470 or Z490 and a network chip from the table, a Radeon RX 6600, and an NVMe disk that is not on the list above. The rest of this guide uses that PC as its example.
