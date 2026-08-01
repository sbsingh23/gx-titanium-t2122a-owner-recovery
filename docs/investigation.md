# Investigation and root cause

## Device under test

- GX Titanium 2122A
- EN7528 platform
- 256 MB DRAM
- MT29F2G01 SPI NAND
- EN7528 Free Bootbase 1.1
- 3.3 V UART at 115200 baud

## Symptom

After reset, the web interface remained reachable but LAN and DHCP controls
were absent. Direct CGI pages and firmware assets indicated that the features
still existed; access was being filtered rather than removed.

## Web-menu root cause

The romfile's `<Account>` entries used different nine-byte textual menu masks.
The working account carried a restricted mask; a full-privilege entry used:

```text
FF FF FF FF FF FF FF FF FF
```

Changing only the working account's `display_mask` to that value and restoring
the romfile exposed the complete menu after reboot. Username, password and all
network configuration remained unchanged.

## Final interpretation

`display_mask` controls web-menu visibility for an account. Owners who only
need LAN/DHCP controls can recover the menu without modifying or flashing
firmware.
