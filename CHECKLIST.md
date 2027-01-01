# Checklist

Print this, or copy it into an issue of your own repository and tick as you go.

## Before

- [ ] Processor and graphics chip are in the "works" column of [chapter 2](docs/02-hardware.md)
- [ ] Backup made, and its restore tried
- [ ] BitLocker recovery key saved
- [ ] Empty disk for macOS at hand, other disks unplugged
- [ ] Network cable plugged in
- [ ] USB ports mapped under Windows

## BIOS

- [ ] Newest BIOS version
- [ ] Off: Secure Boot, Fast Boot, CSM, CFG Lock, VT-d, Thunderbolt
- [ ] On: Above 4G Decoding, XHCI Hand-off, AHCI

## EFI folder

- [ ] BOOTx64.efi, OpenCore.efi and OpenRuntime.efi from the same download
- [ ] HfsPlus.efi there and switched on
- [ ] Lilu first, VirtualSMC second
- [ ] Kext for the network chip
- [ ] UTBMap.kext, XhciPortLimit off
- [ ] SSDTs for your platform, all ending in .aml
- [ ] Mac model fits the macOS version
- [ ] Own serial values, not those of a real Mac
- [ ] Vault = Optional, ScanPolicy = 0
- [ ] `ocvalidate` finds nothing
- [ ] `opencore-efi-check` finds nothing

## Installation

- [ ] The right disk erased, as APFS with GUID
- [ ] After each restart: the stick, then "macOS Installer" or the name of the disk
- [ ] Apple Account skipped for now

## After

- [ ] EFI folder copied to the disk, stick kept
- [ ] Sound, network, Bluetooth
- [ ] Sleep and waking up, three times
- [ ] Copy of the working EFI folder on another computer, with the date
- [ ] Time Machine or another backup switched on
