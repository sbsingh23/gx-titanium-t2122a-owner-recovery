# Windows guide

This guide uses PowerShell and Python's Windows launcher (`py`). Commands do not
need Administrator privileges.

## 1. Prepare a private working folder

Create a folder outside any cloud-synced or public directory. Put only your
untouched downloaded romfile in it. This example uses:

```text
C:\GX-Recovery-Private
```

Never place the romfile inside the cloned Git repository.

## 2. Open PowerShell in the project folder

Example:

```powershell
cd "$env:USERPROFILE\Desktop\gx-titanium-t2122a-owner-recovery"
```

Confirm Python:

```powershell
py --version
```

## 3. Patch to a different output file

Replace `admin` with the username that already works on the device:

```powershell
py scripts\patch_romfile.py `
  C:\GX-Recovery-Private\romfile-original.cfg `
  C:\GX-Recovery-Private\romfile-unlocked.cfg `
  --username admin `
  --unlock-menus
```

The program refuses to overwrite either the input or an existing output.

## 4. Verify the exact change

```powershell
py scripts\verify_romfile.py `
  C:\GX-Recovery-Private\romfile-original.cfg `
  C:\GX-Recovery-Private\romfile-unlocked.cfg `
  --username admin `
  --allow-menu-unlock
```

Proceed only if the final output contains both:

```text
Verification: PASS
No differences were found outside the allowed fields.
```

## 5. Restore through the configuration interface

Use the router's **romfile/configuration** restore option. Do not select a
firmware-image option. Keep power stable and wait for the complete reboot.

## 6. Confirm and archive privately

Log in with the same credentials, confirm that the required local menu appears,
then download a fresh known-good romfile. Keep all romfiles private.

