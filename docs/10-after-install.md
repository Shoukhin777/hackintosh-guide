# 10. After the installation

[9. Install macOS](09-install.md) | [Guide](../README.md) | Next: [11. Laptops and AMD](11-laptops-and-amd.md)

Do these in order, and restart after each. Then you know which step broke something.

## 1. Move OpenCore to the disk

Until now the PC starts only with the stick. Mount the EFI partition of the stick with [MountEFI](https://github.com/corpnewt/MountEFI), copy the folder `EFI` to the desktop, and eject it. Mount the EFI partition of the macOS disk and copy the folder there.

If Windows is on the same disk, do not replace its `EFI` folder. See [chapter 12](12-two-systems.md).

**Keep the stick.** It is your way back when a later change goes wrong.

## 2. Sound

**macOS 15 and older:** find the name of your sound chip, for example ALC897, in the manual of the board. Look it up in the [list of AppleALC](https://github.com/acidanthera/AppleALC/wiki/Supported-codecs) and try the numbers one by one with the boot argument `alcid=`, such as `alcid=11`. When one works, enter it for good as `layout-id` under DeviceProperties.

**macOS 26:** the sound jacks of the board need an extra kext, see [chapter 14](14-tahoe.md#sound-jacks-on-macos-26). HDMI, DisplayPort, a USB headset and a small USB sound adapter work without it.

## 3. Network and Bluetooth

The cable should work already. For Intel Wi-Fi use the AirportItlwm build for exactly your macOS version, or itlwm with the app HeliPort. Bluetooth of an Intel card needs IntelBluetoothFirmware, IntelBTPatcher and BlueToolFixup.

## 4. Sleep

Most sleep problems are USB problems, so check the map first. Then, in the Terminal:

    sudo pmset -a autopoweroff 0 powernap 0 standby 0 proximitywake 0

In the BIOS, switch off Wake on LAN. An unsupported graphics card must be switched off. To see what woke the PC:

    pmset -g log | grep -i "wake reason" | tail

## 5. Apple Account, iMessage, FaceTime

These check the serial data of the computer. Your values must be your own, complete, and not those of a real Mac. The network port must be `en0` and marked as built in. Apple can refuse a computer at any time, and nobody outside Apple can promise that it works. The official guide has a [page about it](https://dortania.github.io/OpenCore-Post-Install/universal/iservices.html).

Do not put your only copy of anything into an account that you use on a Hackintosh.

## 6. Films

Protected films (Apple TV, Netflix in Safari) need a supported AMD card, and work best with the model name MacPro7,1 or iMacPro1,1. Intel graphics alone cannot play them. Most sites work in Chrome or Firefox in lower quality.

## 7. Clean up

When all works for some days:

- Replace the DEBUG files of OpenCore with the RELEASE files of the same version.
- Remove `-v`, `debug=0x100` and `keepsyms=1`, and set Debug > Target to 3.
- Copy the working `EFI` folder to another computer. Write the date on it.
- Switch on Time Machine, or another backup.

## 8. Updates

**Order:** first OpenCore and the kexts, then macOS. Try every new EFI folder from the stick first, and copy it to the disk only when it starts.

OpenCore changes its settings between versions. [opencore-update-check](https://github.com/Shoukhin777/opencore-update-check) compares your config with the new sample file and can add what is new:

    python tool.py config.plist Sample.plist -o new-config.plist

**macOS 14.4 and later** offers updates only with RestrictEvents, `revpatch=sbvmm` and SecureBootModel = Disabled. Small updates (26.7.3 to 26.7.4) are usually safe. Wait a few days and read what others report.

## 9. Ask for help without giving yourself away

An EFI folder holds your serial numbers and sometimes your Wi-Fi password. Before you show it to anyone, run [opencore-safe-share](https://github.com/Shoukhin777/opencore-safe-share):

    python tool.py EFI -o EFI-to-share
