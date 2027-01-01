# 8. Map the USB ports

[7. Set the graphics](07-graphics.md) | [Guide](../README.md) | Next: [9. Install macOS](09-install.md)

macOS uses at most **15 ports on one USB controller**. That sounds like plenty, but a USB 3 socket counts twice: once for its USB 2 wires, once for its USB 3 wires. Most mainboards offer 20 to 26. Without a map, macOS may lose the very port that holds your installer, and sleep does not work.

Do this **before** the installation, under Windows. It is the easiest way.

1. Download [USBToolBox](https://github.com/USBToolBox/tool/releases) (Windows.exe) and the [USBToolBox kext](https://github.com/USBToolBox/kext/releases).
2. Choose **Discover Ports**. Put a USB stick into each socket of the PC, one after the other, and wait each time until it shows up. Front, back, and the ones inside the case if you use them.
3. Choose **Select Ports**. Keep the ports that you use, at most 15 per controller. Set the type of each:

   | Type | Meaning |
   | --- | --- |
   | 0 | USB 2 socket |
   | 3 | USB 3 socket, blue or red. Use 3 for **both** halves |
   | 9 | USB-C, same port number no matter which way you plug it in |
   | 10 | USB-C, another port number when you turn the plug |
   | 255 | Built in, such as Bluetooth or a webcam |

4. Press **K** to build `UTBMap.kext`.
5. Put `USBToolBox.kext` and `UTBMap.kext` into `EFI/OC/Kexts` and enter them in the config with Ctrl+R. Do not use `UTBDefault.kext`.
6. Switch off `Kernel > Quirks > XhciPortLimit`.

Check the map. [hackintosh-usb-map-check](https://github.com/Shoukhin777/hackintosh-usb-map-check) finds too many ports, numbers that are used twice, wrong types, and a map that is made for another Mac model:

    python tool.py UTBMap.kext --config config.plist

## What to leave out

If you have more than 15: leave out the USB 3 half of sockets where only a mouse or a keyboard sits, and the sockets on inner connectors that you never use. Keep the ports of Bluetooth and of the webcam.

On Linux, USBToolBox does not run. Use a Windows PE stick, or map later in macOS with [USBMap](https://github.com/corpnewt/USBMap).
