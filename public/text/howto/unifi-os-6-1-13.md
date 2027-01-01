# UniFi OS 6.1.13: Affected Devices and Firmware Fixes

Canonical HTML: https://routeriphub.com/howto/unifi-os-6-1-13/

By RouterIPHub · Site owner Vikas Behl · Sources checked January 1, 2027

## Quick answer

If your Dream Router shows **UniFi OS 6.1.12** and **UniFi Network 10.6.109**, you still need the console update for Ubiquiti’s December 2026 security bulletin. The first number tells you whether the operating system has the fix. The second belongs to the Network application.

[Image: Laptop showing separate UniFi OS and Network application versions beside a white router]

Compare the console OS version with the Network app version; they are separate updates.

For the product families below, **6.1.13** is the first version Ubiquiti recommends for [Security Advisory Bulletin 075](https://community.ui.com/releases/Security-Advisory-Bulletin-075/b532d872-07a2-4281-aa7a-c276010e5ee6). Express, Express 7 and UniFi OS Server have separate version numbers. Use the product name on your console to choose the right row.

## Which devices need UniFi OS 6.1.13?

Ubiquiti lists **6.1.12 and earlier** as affected for all ten families in this table. Each product name opens its own official release notes. Use the update offered for that product even when another device has the same version number.

| Product family and release notes | Affected through | Minimum fixed OS |
|---|---|---|
| [Dream Routers](https://community.ui.com/releases/UniFi-OS-Dream-Routers-6-1-13/2a62efe9-99dd-45d4-aceb-f89931cb388b) | 6.1.12 | **6.1.13** |
| [Dream Machines](https://community.ui.com/releases/UniFi-OS-Dream-Machines-6-1-13/3cdff82f-c376-4a1d-9d95-6e4229de513c) | 6.1.12 | **6.1.13** |
| [Dream Wall](https://community.ui.com/releases/UniFi-OS-Dream-Wall-6-1-13/edd36973-41e5-4dee-91a6-2101d7657578) | 6.1.12 | **6.1.13** |
| [Cloud Gateways](https://community.ui.com/releases/UniFi-OS-Cloud-Gateways-6-1-13/64fd418f-1df1-438c-aa43-01320bd794e1) | 6.1.12 | **6.1.13** |
| [Enterprise Firewalls](https://community.ui.com/releases/UniFi-OS-Enterprise-Firewalls-6-1-13/3f1906cf-1590-442d-a23d-d1e34b83ebef) | 6.1.12 | **6.1.13** |
| [Cloud Keys](https://community.ui.com/releases/UniFi-OS-Cloud-Keys-6-1-13/436f589d-ce02-492f-a819-d627c6b8cba5) | 6.1.12 | **6.1.13** |
| [Network Video Recorders](https://community.ui.com/releases/UniFi-OS-Network-Video-Recorders-6-1-13/ec8952c1-6e24-4168-8a7a-88c65fef67f4) | 6.1.12 | **6.1.13** |
| [Enterprise Network Video Recorders](https://community.ui.com/releases/UniFi-OS-Enterprise-Network-Video-Recorders-6-1-13/ab3be736-8c17-4255-bc0c-5d52afc98c3d) | 6.1.12 | **6.1.13** |
| [Network Attached Storage](https://community.ui.com/releases/UniFi-OS-Network-Attached-Storage-6-1-13/0cf3599e-6562-4d5e-abe8-379844b5e668) | 6.1.12 | **6.1.13** |
| [Enterprise Network Attached Storage](https://community.ui.com/releases/UniFi-OS-Enterprise-Network-Attached-Storage-6-1-13/85ab432b-6e68-4f26-9c2a-87f4a6ce20fa) | 6.1.12 | **6.1.13** |

For example, if you manage a [Cloud Gateway Ultra](https://routeriphub.com/routers/ubiquiti-unifi-cloud-gateway-ultra/) and a separate UniFi video recorder, select **Cloud Gateways** for the first device and **Network Video Recorders** for the second. Each runs its own copy of UniFi OS. Updating the gateway leaves the recorder’s installed version unchanged.

## Express, Express 7 and UniFi OS Server have different fixes


[Image: Two white UniFi Express devices labeled Express and Express 7]

Identify the Express model before choosing the applicable firmware.

| Product and release notes | Affected versions | Recommended minimum |
|---|---|---|
| [UniFi Express 7](https://community.ui.com/releases/UniFi-OS-Express-7-5-2-18/8200f2c1-0eec-4686-a8de-72a2fceace6a) | 5.2.17 and earlier | **5.2.18** |
| [UniFi OS Server](https://community.ui.com/releases/UniFi-OS-Server-6-0-27/87a46868-6e77-4300-acae-42f2d6d0d7c9) | Earlier than 6.0.27 for CVE-2026-162357 | **6.0.27** |
| [Original UniFi Express (CVE-2026-162357)](https://community.ui.com/releases/UniFi-OS-Express-4-0-28/01ee8252-2a48-4e29-a05a-33460730a98e) | Earlier than 4.0.28 | **4.0.28** |

An Express 7 showing 5.2.18 meets this bulletin’s minimum. You can stop looking for a 6.1.13 download for that device. The original **UniFi Express** uses a separate update: 4.0.28 or later for CVE-2026-162357. Check the exact model on your console.

For OS Server, the bulletin recommends 6.0.27 or later. The [updated CVE-2026-162357 record](https://github.com/CVEProject/cvelistV5/blob/main/cves/2026/162xxx/CVE-2026-162357.json) lists versions earlier than 6.0.27 as affected, including any interim build below that minimum.

## What changed in 6.1.13?

The Dream Router and Dream Machine release notes identify two groups of security changes.

- **UniFi OS fixes.** The release addresses the issues in Bulletin 075. These include an authentication bypass under certain conditions, account permission problems and access that could persist after it should have ended. The [security bulletin explained for router owners](https://routeriphub.com/howto/unifi-router-security-update-075/) covers the practical risks.
- **A system utility update.** Ubiquiti also updated `sudo`, a utility that controls which commands can run with elevated permissions. The release notes list five security fixes for that component separately from the bulletin’s ten findings.

The bundled applications depend on the hardware. The Dream Router release lists **UniFi Network 10.6.109** and **Identity Sync Service 1.8.12**. The video recorder release lists **UniFi Protect 7.4.119** and **Identity Sync Service 1.8.12**. Both products can run the same OS version while showing different applications.

## How to check what’s installed


[Image: Laptop showing installed UniFi OS 6.1.12 and available 6.1.13]

Check the installed console OS, not just the available update.

Open **Update Manager** in UniFi Site Manager, choose your site and find the console. Read the version beside **UniFi OS**. A version listed only as available or scheduled still needs to be installed.

| What the console shows | How to read it |
|---|---|
| Dream Machine on 6.1.7 | Below the minimum. The last number is 7, which comes before 13. |
| Dream Router on 6.1.12 with 6.1.13 scheduled | The update is pending. Verify the installed number after the restart. |
| Cloud Gateway on 6.1.13 | Meets this bulletin’s minimum. Check for later official updates as usual. |
| Only a Network or Protect version | You’re looking at an application. Return to the console entry to confirm the OS. |

If you need to install the release, save a system backup first. Dream Router owners can follow the [step-by-step update guide](https://routeriphub.com/howto/update-unifi-dream-router/). For other consoles, use [Ubiquiti’s update instructions](https://help.ui.com/hc/en-us/articles/7605005245975-UniFi-Updates) and your product’s release notes above.

## Frequently asked questions

### Why can another user see the update before I can?

Ubiquiti announced a gradual rollout for Dream Routers. Check that you’re comparing the same model and release channel. If you’re below the recommended minimum and still can’t get the official update, contact support with the model and current version.

### Can I install the Dream Machine file on a Dream Router?

No. The version number can match across product families while the firmware files differ. Use the update offered by the console for your exact hardware.

### Do I need to downgrade if I already have a newer version?

No. Ubiquiti specifies the listed version **or later** for each product. Keep a newer official release for your model and check subsequent advisories for any further requirements.

**How we checked this guide:** We checked Ubiquiti’s public documentation and release notes. We did not perform hands-on device tests.
