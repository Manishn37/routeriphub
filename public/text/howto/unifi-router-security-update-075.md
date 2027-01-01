# UniFi Router Security Update: 10 Vulnerabilities Fixed

Canonical HTML: https://routeriphub.com/howto/unifi-router-security-update-075/

By RouterIPHub · Site owner Vikas Behl · Sources checked January 1, 2027

## Quick answer

Ubiquiti disclosed **10 UniFi OS vulnerabilities on December 30, 2026**. Three carry a critical rating. If you own a Dream Router, Dream Machine, Dream Wall or Cloud Gateway, check whether it runs **UniFi OS 6.1.13 or later**. A device still on 6.1.12 needs the update, even if you installed that version recently.

[Image: White router next to a laptop showing UniFi OS update information]

Use your exact UniFi console model and installed OS version to choose the security update.

You can make the first check without taking your network offline. Open UniFi Site Manager, choose your site and look for the console in **Update Manager**. Write down the model and the installed UniFi OS version before you start an update.

## Which update do you need?

[Security Advisory Bulletin 075](https://community.ui.com/releases/Security-Advisory-Bulletin-075/b532d872-07a2-4281-aa7a-c276010e5ee6) covers more than home routers. Ubiquiti lists four different minimum versions, depending on what you manage.

| If you manage | Minimum version for this bulletin |
|---|---|
| Dream Router, Dream Machine, Dream Wall, Cloud Gateway or Enterprise Firewall | **6.1.13** |
| Cloud Key, UniFi video recorder or UniFi network storage, including the listed enterprise models | **6.1.13** |
| UniFi Express 7 | **5.2.18** |
| UniFi OS Server | **6.0.27** |
| Original UniFi Express (CVE-2026-162357) | **4.0.28** |

If a newer official release is already installed for your model, keep it. For a direct link to each product’s release notes, use the [UniFi OS version table](https://routeriphub.com/howto/unifi-os-6-1-13/).

## Why the three critical flaws matter

Two of the critical findings, **CVE-2026-162355** and **CVE-2026-162356**, scored 9.6 out of 10. Both could let someone with network access and limited permissions obtain sensitive information that could be used to change accounts in a connected external directory. An external directory is a separate system a business can use to manage employee accounts.

Most households don’t run an employee directory. The third critical issue still gives home users a reason to update. **CVE-2026-162357**, rated 9.0, could allow someone with network access to get past the sign-in check under certain conditions. Ubiquiti says this issue does not require an existing account. The [updated CVE record](https://github.com/CVEProject/cvelistV5/blob/main/cves/2026/162xxx/CVE-2026-162357.json) also includes the original UniFi Express, which needs 4.0.28 or later.

The bulletin describes what could happen on affected software. Finding an older version on your router tells you the fix is due. It doesn’t establish that anyone has accessed your network.

## What else did Ubiquiti fix?

Ubiquiti rated four other issues high and three medium. They cover several situations where a user could gain more permissions than intended, change accounts or directory settings, read sensitive information or keep access after an administrator withdrew it.

One finding changes the usual advice about resetting a router. **CVE-2026-162362** concerns someone who already has local access and high privileges. On certain affected devices, that person could retain access through a factory reset or firmware recovery. Ubiquiti excludes UniFi OS Server from this particular finding.

For a routine update, leave the reset button alone. If you’ve spotted an administrator you don’t recognize, save the account details and relevant event times privately. Ask the person responsible for the network or Ubiquiti Support to investigate. Installing a patch alone can’t tell you whether earlier account changes were legitimate.

## What to do today


[Image: Rack-mounted gateway and video recorder with Ethernet connections]

Check the gateway and recorder separately if both run UniFi OS.

- **At home**, check the console version and make a backup. If an update is due, choose a time when the household can lose internet briefly. Follow the [Dream Router update walkthrough](https://routeriphub.com/howto/update-unifi-dream-router/) if that’s your model.
- **At a small business**, check each site separately. If a gateway and a video recorder both run UniFi OS, record the installed version for each. Review recent administrator and directory changes with the account owner.
- **On a managed network**, ask your installer to confirm the model and installed OS version after maintenance. An email saying “Network updated” leaves open whether the console received the fix.

## Frequently asked questions


[Image: Printed UniFi security update checklist with router and phone]

Check the installed OS, save a backup and review administrator changes.

### Does changing my Wi-Fi password fix the vulnerabilities?

No. A new Wi-Fi password changes who can join your wireless network. The fixes in this bulletin come through the applicable UniFi OS or Server update.

### My only UniFi device is an access point. Do I need 6.1.13?

The advisory doesn’t list standalone access points as targets for this release. Check what manages the access point. A separate Cloud Key or UniFi OS Server may need its own update.

### Can I wait for automatic updates?

Check the installed version and the scheduled update first. If the console still runs an affected version and there’s no timely installation scheduled, arrange a maintenance window with the owner. Check the installed version again afterward.

**How we checked this guide:** We checked Ubiquiti’s public documentation and release notes. We did not perform hands-on device tests.
