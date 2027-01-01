# 9. Install macOS

[8. Map the USB ports](08-usb-map.md) | [Guide](../README.md) | Next: [10. After the installation](10-after-install.md)

Plug in the network cable. If you can, unplug all disks except the one for macOS. That protects your other systems.

## Start the stick

1. Put the stick into a USB 2 socket. Open the boot menu of the PC (often F12, F11, F8 or Esc) and choose the stick.
2. The OpenCore menu appears. Choose the installer. Its name is "macOS Base System" or "Install macOS". If you do not see it, press the **space bar**.
3. White text runs down the screen. That is right: it is the argument `-v`. It can stand still for a few minutes on the first start.

If it stops for more than ten minutes or restarts, take a photo of the last lines and go to [chapter 13](13-troubleshooting.md).

## Prepare the disk

4. Open **Disk Utility**. Choose **View > Show All Devices**.
5. Choose the **disk itself**, the top line, not the line below it. Check size and name.
6. Erase: name as you like, format **APFS**, scheme **GUID Partition Map**. **This deletes everything on that disk.**
7. Close Disk Utility.

## Install

8. Choose the macOS installation and then your disk. With the recovery installer, macOS is now downloaded. That takes time.
9. The PC restarts two to four times. **Each time choose the stick in the boot menu, and then in the OpenCore menu the entry "macOS Installer" or the name of your disk.** Not the installer from the beginning.
10. The time shown is not reliable. "Less than a minute" can take 20 minutes. Do not switch the PC off.
11. At last the welcome screens appear. **Skip the sign-in with an Apple Account for now.** Do that after chapter 10.

## If no network is found

The recovery installer needs a network driver that is in your EFI folder. Look at **Window > Network Utility**, or type `ping -c3 apple.com` in the Terminal. Without a working cable connection, make the full installer instead.
