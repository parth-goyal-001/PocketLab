# Controller Board

**Verified:** 2026-12-23, by physical inspection

- Board: ESP32 DevKit, 38 pin
- Module: ESP-32, classic ESP32 
- Wireless: Wi-Fi 802.11 b/g/n and Bluetooth
- USB: Micro-USB, serial connection to PC
- Buttons: EN/RST and BOOT

## Impact on PocketLab

- PC mode will use serial communication
- No native USB features can be assumed
- Pin planning must use classic ESP32 pinout
- GPIO 34, 35, 36 and 39 are input only

## Still to verify

- Flash size
- USB-to-serial chip model
- Board works when powered