# 4. Make the USB stick

[3. Set the BIOS](03-bios.md) | [Guide](../README.md) | Next: [5. Build the EFI folder](05-efi-folder.md)

The stick has two parts: the macOS installer, and the folder `EFI` with OpenCore, which you build in the next chapters.

There are two kinds of installer. The **recovery installer** is small, can be made on any system, and downloads macOS during the installation. The **full installer** needs a Mac or a working Hackintosh, and needs no internet.

**Everything on the stick will be erased. Check the name of the stick twice.**

## Get OpenCore

Download the newest release from [acidanthera/OpenCorePkg](https://github.com/acidanthera/OpenCorePkg/releases). On 1 January 2027 that is 1.0.8. Take the DEBUG file for the first build: it writes a log that tells you what went wrong. Unpack it.

macOS 26 needs OpenCore 1.0.5 or later.

## Recovery installer, on Windows or Linux

1. Open a terminal in the folder `Utilities/macrecovery` of OpenCore. You need Python 3.

2. Download the recovery files from Apple:

       # macOS 26 Tahoe
       python3 macrecovery.py -b Mac-CFF7D910A743CAAF -m 00000000000000000 -os latest download

       # macOS 15 Sequoia
       python3 macrecovery.py -b Mac-7BA5B2D9E42DDD94 -m 00000000000000000 download

   On Windows, write `python` instead of `python3`. You get `BaseSystem.dmg` and `BaseSystem.chunklist`, together under 1 GB.

3. Format the stick as FAT32 with a GPT partition table.

   **Windows:** use [Rufus](https://rufus.ie). Choose "Non bootable" and FAT32 (or Large FAT32).

   **Linux:** find the stick with `lsblk`, for example `/dev/sdX`. Then:

       sudo umount /dev/sdX?*
       sudo sgdisk --zap-all --new=1:0:0 --typecode=1:0700 /dev/sdX
       sudo mkfs.vfat -F 32 -n OPENCORE /dev/sdX1

4. Make a folder `com.apple.recovery.boot` on the stick and copy both files into it.

5. Copy the folder `EFI` next to it, once it is ready. The stick then looks like this:

       com.apple.recovery.boot/BaseSystem.dmg
       com.apple.recovery.boot/BaseSystem.chunklist
       EFI/BOOT/BOOTx64.efi
       EFI/OC/OpenCore.efi
       EFI/OC/config.plist

## Full installer, on a Mac

1. Get the installer: `softwareupdate --list-full-installers`, then `softwareupdate --fetch-full-installer --full-installer-version 26.7.4` with the version you want.

2. Format a stick of 32 GB in Disk Utility: View > Show All Devices, choose the stick itself, Mac OS Extended (Journaled), GUID Partition Map, name `MyVolume`.

3. Run:

       sudo "/Applications/Install macOS Tahoe.app/Contents/Resources/createinstallmedia" --volume /Volumes/MyVolume

4. Mount the hidden EFI partition of the stick with [MountEFI](https://github.com/corpnewt/MountEFI) and copy the folder `EFI` there.
