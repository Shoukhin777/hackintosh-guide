# 6. Write the config

[5. Build the EFI folder](05-efi-folder.md) | [Guide](../README.md) | Next: [7. Set the graphics](07-graphics.md)

`config.plist` tells OpenCore what to load and how to behave. Start from `Docs/Sample.plist` of the **same** OpenCore download, copy it to `EFI/OC/config.plist`, and edit it with [ProperTree](https://github.com/corpnewt/ProperTree). Do not use "configurator" apps. They write settings that OpenCore does not know.

Delete the lines that begin with `#WARNING`. Then press **Ctrl+Shift+R** in ProperTree and choose your `EFI/OC` folder. ProperTree enters all your tables, drivers and kexts in the right order. Later, after small changes, use **Ctrl+R**.

Every name is case-sensitive. Change only what is listed here.

## Booter > Quirks

| Setting | Haswell to Kaby Lake | Coffee Lake desktop | Comet Lake desktop | Coffee, Comet Lake laptop | Ice Lake laptop | AMD Ryzen |
| --- | --- | --- | --- | --- | --- | --- |
| DevirtualiseMmio | No | Yes | Yes | No (9th and 10th generation: Yes) | Yes | No (TRX40: Yes) |
| EnableWriteUnprotector | Yes | No | No | No | No | No |
| ProtectUefiServices | No | Z390 only | Yes | 9th and 10th generation | Yes | No |
| RebuildAppleMemoryMap | No | Yes | Yes | Yes | Yes | Yes |
| SetupVirtualMap | Yes | Yes | **No** | Yes | **No** | Yes, but No for B550, A520, TRX40 and many X570 |
| SyncRuntimePermissions | No | Yes | Yes | Yes | Yes | Yes |

If the PC stops right after you choose macOS, this table is the first place to look again.

## DeviceProperties

See [chapter 7](07-graphics.md).

## Kernel > Quirks

| Setting | Value |
| --- | --- |
| DisableIoMapper | Yes, unless VT-d is off in the BIOS |
| AppleXcpmCfgLock | Yes, unless CFG Lock is off in the BIOS (Haswell and later) |
| AppleCpuPmCfgLock | The same for Ivy Bridge and older |
| PanicNoKextDump, PowerTimeoutKernelPanic | Yes |
| LapicKernelPanic | Yes on HP computers |
| CustomSMBIOSGuid | Yes on Dell and VAIO, together with UpdateSMBIOSMode = Custom |
| XhciPortLimit | No, if you have a USB map. It does not work well since macOS 11.3 |
| ProvideCurrentCpuInfo | Yes on AMD |

Rocket Lake and newer desktops must also pose as Comet Lake under Kernel > Emulate: `Cpuid1Data` = `55060A00000000000000000000000000`, `Cpuid1Mask` = `FFFFFFFF000000000000000000000000`.

## Misc

| Setting | Value |
| --- | --- |
| Debug > AppleDebug, ApplePanic, DisableWatchDog | Yes |
| Debug > Target | 67 (writes a log to the stick) |
| Security > AllowSetDefault, BlacklistAppleUpdate | Yes |
| Security > ScanPolicy | 0 |
| Security > SecureBootModel | Disabled for macOS 14.4 and later. Default for macOS 11 to 14.3 |
| Security > Vault | Optional |

## NVRAM

Under `7C436110-AB2A-4BBB-A880-FE41995C9F82`:

| Key | Value |
| --- | --- |
| boot-args | `-v debug=0x100 keepsyms=1`, plus what your parts need |
| prev-lang:kbd | Type String, `en-US:0`. The sample file is set to Russian |
| csr-active-config | `00000000`. This keeps the system protection (SIP) on |

Boot arguments for certain parts:

| Argument | For |
| --- | --- |
| `agdpmod=pikera` | Radeon RX 5000 and 6000 |
| `alcid=1` | Sound with AppleALC. The number depends on your sound chip |
| `revpatch=sbvmm` | Updates on macOS 14.4 and later, with RestrictEvents |
| `-ibtcompatbeta` | Intel Bluetooth on macOS 26 |
| `-wegnoegpu` | Switches off every graphics chip except the Intel one |
| `npci=0x2000` | Only if the BIOS has no Above 4G Decoding |

## PlatformInfo

Choose a Mac model that your macOS version still supports.

| PC | macOS 26 | macOS 15 | macOS 12 |
| --- | --- | --- | --- |
| Desktop, 8th to 10th generation | iMac20,1 (i9 with 10 cores: iMac20,2) | the same, or iMac19,1 | iMac19,1 or iMac20,1 |
| Desktop, 4th to 7th generation with an AMD card | iMac20,1 or MacPro7,1 | iMac19,1 | iMac17,1 |
| Desktop with a processor without graphics, AMD Ryzen, 11th generation and later | MacPro7,1 | MacPro7,1 | MacPro7,1 |
| Laptop, 8th to 10th generation | MacBookPro16,1 | MacBookPro15,2 or 16,1 | MacBookPro15,2 |
| Laptop, Ice Lake | MacBookPro16,2 | MacBookPro16,2 or MacBookAir9,1 | MacBookAir9,1 |

Create the serial values with [GenSMBIOS](https://github.com/corpnewt/GenSMBIOS) and enter them under Generic: `SystemProductName`, `SystemSerialNumber`, `MLB`, `SystemUUID`. For `ROM` use the address of your network card without colons. **Never use the serial number of a real Mac, and never use values from someone's shared folder.**

## UEFI

| Setting | Value |
| --- | --- |
| Quirks > ReleaseUsbOwnership | Yes on laptops |
| Quirks > UnblockFsConnect | Yes on HP computers |
| APFS > MinDate, MinVersion | -1 for macOS 10.15 and older. Leave at 0 for newer |

## Check it

Three checks before the first start. Each takes a second.

1. `Utilities/ocvalidate` in the OpenCore download: are all settings known and of the right type?
2. [opencore-efi-check](https://github.com/Shoukhin777/opencore-efi-check): are all files there, is the order right, does it fit your macOS?

       python tool.py E:\ --macos 26

3. Read the boot arguments once more with your own eyes.
