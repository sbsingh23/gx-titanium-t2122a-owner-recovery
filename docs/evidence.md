# Evidence notes

## What the images demonstrate

`before-limited-menu.png` shows the restricted network menu available to the
working account before recovery:

```text
WLAN | WLAN5G | CWMP | SNMP
```

`after-lan-dhcp-unlocked.png` shows the LAN page after recovery, including:

- LAN IPv4 address and subnet controls;
- DHCP server enable/disable and relay choices;
- DHCP pool and lease-time fields;
- LAN DNS controls; and
- IPv6 RA and DHCPv6 controls.

## Authenticity and privacy

- Both are direct screenshots from the tested device.
- The before screenshot was cropped, not reconstructed.
- No menu label or result was added to either screenshot.
- The crop excludes unrelated subscriber-provisioning fields.
- The visible IPv4 values in the after screenshot are generic private-network
  addresses and do not identify an internet subscriber.
- PNG metadata was checked before inclusion; no comment or embedded profile was
  present.

The images do not prove compatibility with every firmware or hardware revision.
They document the result on one authorized test device.

## File fingerprints

These SHA-256 values identify the exact evidence files reviewed for inclusion:

```text
f2e14a0952e998108031117da420074417cb9784efd09b6b25f4ecc1237d53c8  before-limited-menu.png
6fcaba31a54720fb74d9ed363600ac5ed4c648054da30b89c51aa38f1547753e  after-lan-dhcp-unlocked.png
```
