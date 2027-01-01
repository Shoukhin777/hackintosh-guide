# 12. Two systems on one PC

[11. Laptops and AMD](11-laptops-and-amd.md) | [Guide](../README.md) | Next: [13. When it does not start](13-troubleshooting.md)

## The good way: one disk for each

Put macOS with OpenCore on one disk and Windows or Linux on the other. Choose with the boot menu of the PC (F12 or similar). Neither system touches the other, and you can remove one without harm.

Unplug the macOS disk while you install Windows. Windows likes to write its start files to the first disk it sees.

OpenCore shows Windows in its own menu too. If you start Windows from there, it sees the Mac model name and may ask for a new activation. Starting it from the PC's menu avoids that.

## One disk for both

Possible, but plan it:

- macOS wants a start partition (EFI) of at least 200 MB. Windows makes 100 MB. Make it bigger **before** you install macOS, or install macOS first.
- There is only one EFI partition. Copy `EFI/OC` next to `EFI/Microsoft`. Do not overwrite the whole folder.
- A Windows update may put itself first again. Set `Misc > Boot > LauncherOption` to `Full`, so that OpenCore registers itself as its own entry.
- Make a full backup first.

## Linux

Add `OpenLinuxBoot.efi` and, for ext4 disks, `Ext4Dxe.efi` from the OpenCore download to your drivers. OpenCore then finds the kernels by itself. Or start Linux from the PC's menu and leave OpenCore out of it.

Linux and macOS cannot write to each other's disks without extra programs. Use an exFAT partition for shared files.

## The clock is wrong after a change of system

macOS keeps the PC clock in world time, Windows in local time. Teach Windows world time. In a command prompt as administrator:

    reg add "HKLM\SYSTEM\CurrentControlSet\Control\TimeZoneInformation" /v RealTimeIsUniversal /t REG_DWORD /d 1 /f
