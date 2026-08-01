# Rollback and recovery

## Before changing anything

1. Download the current romfile from your own device.
2. Keep two untouched copies on separate storage.
3. Record the router's management IP and the working login username.
4. Confirm that you can reach the configuration-restore page.
5. Do not proceed during unstable power.

## Normal rollback

If menu recovery causes an unexpected result but the web interface remains
reachable, restore the untouched original romfile through the same **romfile**
upload option and allow the router to reboot fully.

## If the management page becomes unreachable

- Disconnect the device from the upstream network.
- Connect one computer directly by Ethernet.
- Renew the computer's DHCP lease or assign a temporary address in the router's
  documented management subnet.
- Try the recorded management address.
- Use a hardware reset only if you understand that it may restore provider
  restrictions and erase local configuration.

This project does not provide bootloader, flash-programming or firmware
modification instructions. Recovery beyond the normal configuration interface should be
handled by an authorized service provider or qualified owner-operated repair
process.
