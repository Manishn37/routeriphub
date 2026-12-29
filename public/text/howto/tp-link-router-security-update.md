# TP-Link Router Security Update: Check Your Firmware

Canonical HTML: https://routeriphub.com/howto/tp-link-router-security-update/

Router Security 7 min read • [All Setup Guides](https://routeriphub.com/howto/)


Before updating your TP-Link router, check its model number, hardware version and installed firmware. Compare these details with TP-Link’s official security advisories. An app saying your router is up to date doesn't necessarily mean it's still receiving security patches or that every known vulnerability has been fixed.

[Image: TP-Link Archer-style router beside a laptop displaying the firmware upgrade panel]

Firmware settings are found in the router’s local management interface. The layout varies by model.

## 1. Find your router’s hardware and firmware version

Turn your router over and look for the label near its serial number. You should find a model name and a hardware revision marked as **Ver**.

[Image: Close-up of a router underside label with model and Ver 1.0 fields]

Look for the model name and the Ver field on your own router label.

Connect to your own router’s main Wi-Fi or a LAN port. Open its settings through [192.168.0.1](https://routeriphub.com/ip/192-168-0-1/) only if that is your router’s current gateway, or use `tplinkwifi.net` if your model supports it. Confirm the page belongs to your router before entering the administrator password. If you see an unexpected security warning, stop and verify the address and connection method.

On many Archer routers, the installed firmware and hardware details appear under **Advanced → System → Firmware Upgrade**.

Write down these four details:

| Information | Example |
| --- | --- |
| Router model | Archer AX55 |
| Hardware version | V1 |
| Regional firmware | US |
| Installed firmware | Full version and build number |

Your router’s label and installed firmware will differ. Record the full hardware revision, including any decimal digits.

If your router's label says V2, don't download a V1 firmware file simply because it has a more recent release date.

## 2. Check whether TP-Link has released a security patch

Visit the [TP-Link Product Security Center](https://www.tp-link.com/us/product-security/) and look for advisories mentioning your router model.

Read the affected-products table carefully. Security advisories usually identify particular hardware revisions and the firmware versions that address the reported vulnerability.

For example, TP-Link’s advisory covering CVE-2026-9254 and related vulnerabilities lists the following fixed versions:

| Router | Hardware | Advisory-listed fixed firmware |
| --- | --- | --- |
| Archer BE800 | V1 | 1.4.2 Build 260708 |
| Archer BE3600 | V1 | 1.2.6 Build 20260617 |
| Archer AX75 | V1 | 1.1.6 Build 260716 |
| Archer AX55 | V1 | 1.5.14 Build 20261020 |

[TP-Link’s security advisory](https://www.tp-link.com/us/support/faq/5264/) was checked on December 25, 2026. It provides links to the regional firmware downloads for the affected models.

**Archer AX55 (US) V1:** The release notes for [1.5.14 Build 20261020](https://www.tp-link.com/us/support/download/archer-ax55/v1/#Firmware) require 1.1.7 Build 20230213 or later before installation. TP-Link says this update cannot be downgraded. A configuration backup is not a firmware rollback.

These versions address the vulnerabilities identified in that advisory. They aren't necessarily the latest available firmware or compatible with every regional variant.

Archer AX12 owners should follow our separate [Archer AX12 security update guide](https://routeriphub.com/howto/tp-link-archer-ax12-security-update/), which explains the hardware and regional firmware requirements for that model.

## 3. Update your TP-Link router safely

Choose a time when nobody needs the internet. Your router may restart during the installation, temporarily disconnecting phones, computers and smart-home devices.

### Update using the TP-Link Tether app

If your router supports cloud-based firmware updates:

1. Connect your phone to your main router Wi-Fi. Open the Tether app and select your router.
2. Go to **More → System → Firmware Update**.
3. Check whether a newer version is available. Read the release notes (including any configuration-reset or prerequisite instructions) before starting.
4. Start the update and wait for the router to restart.
5. Reconnect and confirm the installed firmware version.

[Image: Phone displaying a Firmware Update menu beside a home router]

Look for Firmware Update. Use the path documented above for supported models; the interface varies by router and app version.

Menu names can differ between router models and app versions. For the exact screen layout, refer to TP-Link’s firmware update instructions linked below.

### Update through the router’s settings page

Connect a computer to a LAN port using an Ethernet cable where possible.

Open `tplinkwifi.net` and sign in using your router's administrator password. Navigate to **Advanced → System → Firmware Upgrade** or the corresponding firmware update section.

If an online update option is available, check for updates and follow the on-screen instructions.

Can't open the management page? Use our [router settings access guide](https://routeriphub.com/howto/access-my-router-settings-page/) to find the current address before resetting anything.

### Install firmware manually

Routers without TP-Link Cloud support need a manual firmware update. Follow the [manufacturer’s firmware instructions](https://www.tp-link.com/us/support/faq/2796/) for your exact model.

Download it from the official TP-Link support website for the router's purchase region. Select the correct hardware revision and read the release notes.

Back up your configuration if the router supports it and keep the file private. Check any prerequisite firmware in the release notes. Extract the downloaded archive and select the firmware file specified in the manufacturer's instructions, not your configuration backup.

Upload the file through the firmware upgrade page. Do not disconnect power or Ethernet while the installation is running.

Wait for the router to restart completely before trying to access its settings again.

## 4. Tether says your router is up to date. Is it secure?

There are several reasons why an update might not appear in the app.

| What you see | What to check next |
| --- | --- |
| Tether reports the latest version is installed | Compare the full build number with the relevant security advisory. |
| A newer version appears on TP-Link’s website | Confirm the hardware revision, purchase region and release notes. |
| Your router rejects the firmware file | Stop and verify compatibility. Don't force the installation. |
| No firmware updates have appeared for years | Check whether the model has reached end of support. |
| Your ISP supplied the TP-Link router | Ask the provider whether it manages firmware updates. |

A security patch may require manual installation on some older devices. Check the manufacturer's instructions rather than assuming every update will arrive through Tether.

## 5. Should you replace an old TP-Link router?

Some older routers continue providing internet access long after regular security maintenance ends.

In its [advisory for CVE-2023-50224](https://www.tp-link.com/us/support/faq/5058/), TP-Link identified several legacy products outside their normal maintenance lifecycle. Some received additional patches, while others remained unpatched.

Installing an exceptional security patch doesn't mean the router has returned to regular security support.

If your model is no longer maintained, consider replacing it with a supported device. While arranging a replacement, install any applicable official updates, disable unnecessary remote management and use a strong administrator password.

Our guide to [checking router security support](https://routeriphub.com/howto/check-router-security-updates/) explains how to distinguish the newest available firmware from ongoing manufacturer support. For CVE-2026-79062, use the [model and firmware lookup](https://routeriphub.com/howto/tp-link-mediatek-wifi-firmware-update/).

## 6. Check your router after the security update

Once the router has restarted, open its settings again.

Confirm that the installed firmware matches the version you intended to install. Then check that your internet connection works, your usual Wi-Fi networks are available and connected devices can access the internet.

Review administrator access and DNS settings for unexpected changes.

If you suspect someone previously gained unauthorized access to your router, installing an update alone may not be sufficient. Contact TP-Link or your internet provider for recovery instructions and change potentially exposed passwords from a trusted device.

Avoid restoring an old configuration automatically if you suspect it contains unauthorized settings.

## Frequently asked questions

### Does every TP-Link router need the same security update?

No. Security updates depend on the exact model, hardware revision, firmware branch and sometimes the region where the router was purchased. Always check the affected-products table in the relevant advisory.

### Can I install US firmware on an Indian TP-Link router?

Don't assume the files are interchangeable. TP-Link advises customers to use firmware intended for their device's purchase region and hardware version. Contact support if the regional designation is unclear.

### Will updating TP-Link firmware delete my settings?

It depends on the firmware release. Some updates preserve the existing configuration, while others require settings to be recreated. Read the release notes and save a compatible configuration backup before installing.

### Do I need to reset my router after a security update?

Not normally. First verify the installed firmware and test your connection. Only perform a factory reset when the manufacturer recommends it or when a specific recovery procedure requires it.

### Are TP-Link Deco security updates installed through Tether?

Deco mesh systems generally use the Deco app for firmware management. Follow the instructions for your exact Deco model rather than applying Archer or Tether update procedures.

Manufacturer documentation and security advisories checked. The images are visual guides rather than device captures. No physical router was tested.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources TP-Link security advisories and firmware release notes

Updated Dec 25, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [1. Find your router’s hardware and firmware version](https://routeriphub.com/howto/tp-link-router-security-update/#1-find-your-routers-hardware-and-firmware-version)
- [2. Check whether TP-Link has released a security patch](https://routeriphub.com/howto/tp-link-router-security-update/#2-check-whether-tp-link-has-released-a-security-patch)
- [3. Update your TP-Link router safely](https://routeriphub.com/howto/tp-link-router-security-update/#3-update-your-tp-link-router-safely)
- [4. Tether says your router is up to date. Is it secure?](https://routeriphub.com/howto/tp-link-router-security-update/#4-tether-says-your-router-is-up-to-date-is-it-secure)
- [5. Should you replace an old TP-Link router?](https://routeriphub.com/howto/tp-link-router-security-update/#5-should-you-replace-an-old-tp-link-router)
- [6. Check your router after the security update](https://routeriphub.com/howto/tp-link-router-security-update/#6-check-your-router-after-the-security-update)
- [Frequently asked questions](https://routeriphub.com/howto/tp-link-router-security-update/#frequently-asked-questions)

### Top Gateway Logins

- [Netgear / Asus / Linksys 192.168.1.1](https://routeriphub.com/ip/192-168-1-1/)
- [TP-Link / D-Link 192.168.0.1](https://routeriphub.com/ip/192-168-0-1/)
- [Xfinity xFi / Comcast 10.0.0.1](https://routeriphub.com/ip/10-0-0-1/)
- [AT&T Fiber (BGW) 192.168.1.254](https://routeriphub.com/ip/192-168-1-254/)
- [Sagemcom / Bell 192.168.2.1](https://routeriphub.com/ip/192-168-2-1/)

### Diagnostic Tools

- [Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)
- [CIDR Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)
- [Find My Router Gateway IP →](https://routeriphub.com/find-router-ip/)
- [DNS Propagation Checker →](https://routeriphub.com/tools/dns-propagation/)

### Related Guides

- [TP-Link Archer AX12 Security Update: Check Your Firmware →](https://routeriphub.com/howto/tp-link-archer-ax12-security-update/)
- [How to Update GL.iNet Beryl AX Firmware Safely →](https://routeriphub.com/howto/update-gl-inet-beryl-ax-firmware/)
- [GL.iNet Router Security Update →](https://routeriphub.com/howto/gl-inet-router-security-update-cve-2026-156901/)
