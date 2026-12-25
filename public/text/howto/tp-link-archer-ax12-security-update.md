# TP-Link Archer AX12 Security Update: Check Your Firmware

Canonical HTML: https://routeriphub.com/howto/tp-link-archer-ax12-security-update/

Router Security 6 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: TP-Link Archer router beside a laptop displaying the firmware upgrade panel.]

If you own a TP-Link Archer AX12, check the hardware version on its label before downloading firmware. TP-Link lists **1.5.4 Build 20261118** as the fix for **Archer AX12 (EU) V1**. Use the support page for the country where you bought the router, especially if the region code differs.

Using a different TP-Link router? See our [TP-Link router security update guide](https://routeriphub.com/howto/tp-link-router-security-update/) to check the correct model, region and firmware.

## What did TP-Link fix on the Archer AX12?

TP-Link’s [December 21, 2026 security advisory](https://www.tp-link.com/us/support/faq/5442/) covers **CVE-2026-114172**, a flaw in the Archer AX12 V1 VPN controller. TP-Link rates it High. Someone on the local network who is already signed in as a router administrator could use the flaw to take full control of the device.

Knowing the Wi-Fi password alone doesn’t meet those conditions. If you shared the router’s admin password with someone who no longer manages your network, change it as well as installing the update.

## How to check your Archer AX12 firmware

Turn the router over and look for **Ver** next to the model number. Copy the full hardware revision, including the digits after the decimal point. You’ll find the installed software version on a different screen.

[Image: Close-up of an Archer AX12 EU label showing model and Ver 1.0.]

Read the model, region and Ver fields on the router label before choosing firmware.

1. Connect to the Archer AX12 by Ethernet or its main Wi-Fi network. Open **tplinkwifi.net** in the browser address bar.
2. Sign in with the local admin password or the TP-Link ID linked to this router. If the page won’t open, [find the router’s current settings address](https://routeriphub.com/howto/access-my-router-settings-page/).
3. Go to **Advanced → System → Firmware Upgrade**. Copy the hardware version and the entire firmware line, including the number after **Build**.
4. Click **Check for Upgrades**. Compare the installed version with the update offered for that device.

Here’s how to read the name TP-Link gives the fixed release, **AX12(EU)_V1_1.5.4 Build 20261118**.

| Part of the name | What it tells you |
| --- | --- |
| AX12 | Match the exact Archer model. AX1500 on the box describes a speed class shared by several routers. |
| (EU) | This file belongs to the EU firmware line. |
| V1 | This is the hardware version named in the advisory. |
| 1.5.4 Build 20261118 | These two numbers identify the software release and build. |

TP-Link’s [Archer AX12 V1 download page](https://www.tp-link.com/en/support/download/archer-ax12/v1/) lists the EU file with a publication date of **December 19, 2026**. That’s why the November number on your screen can match the December download.

## Why does the download page show a different version?

TP-Link distributes different firmware files by market. An Archer AX12 bought in India is a good example. On December 23, 2026, [TP-Link India’s V1 page](https://www.tp-link.com/in/support/download/archer-ax12/v1/) listed **Archer AX12(US)_V1_1.5.1 Build 20260721**. That US label can appear even when you bought the router in India.

| What you find | What to do next |
| --- | --- |
| EU V1 running 1.5.3 Build 20261008 | This is an earlier EU release. Look for 1.5.4 Build 20261118 or the newer update TP-Link offers for your device. |
| EU V1 running 1.5.4 Build 20261118 | You have the release named in the advisory. Keep checking for subsequent updates. |
| A US label, a different region code or an unclear hardware revision | Use the local support page for the purchase country. Ask TP-Link which build covers the advisory for your unit. |

**What if you’re in the United States?** The advisory says TP-Link didn’t sell AX12 V1 in the US. If you imported one, check where it was originally sold. Your current location and the country shown in a search result can both point you to the wrong file.

## Install the update and verify the build

If **Online Upgrade** offers a matching update, use that option first. Before starting, save a copy of your configuration. The AX12 manual puts **Backup & Restore** under **Advanced → System Tools**. Keep the backup private.

[Image: Laptop firmware upgrade panel showing Archer AX12 v1.0 and firmware version 1.5.4 Build 20261118.]

For the named EU fix, confirm both 1.5.4 and Build 20261118 after the reboot.

1. Connect your computer to a LAN port with an Ethernet cable if possible. Pause large transfers and leave the router plugged in.
2. On the **Firmware Upgrade** page, select **Upgrade** under **Online Upgrade**. Let the router finish installing and restarting.
3. Sign in again and read the installed firmware line. For the named EU fix, confirm both **1.5.4** and **Build 20261118**. If TP-Link supplied a newer release, check against that release instead.
4. Open a website. If you use the router’s VPN, reconnect and check that it works.

For a manual update, first [select the country of purchase](https://www.tp-link.com/en/choose-your-location/). Find the Archer AX12 under Support, choose the matching hardware revision and read the notes for that exact release. For example, the India listing for 1.5.1 requires 1.4.1 Build 20260410 or later. Check each release separately.

Extract the download if it’s a ZIP file. Under **Local Upgrade**, click **Browse**, choose the extracted firmware file and confirm **Upgrade**. Keep the backup file separate. A configuration backup can also have a .bin extension.

## What if the router says it’s up to date?

| What the router shows | Next step |
| --- | --- |
| No update, but the matching regional page has a newer build | Recheck the hardware selector and release notes before using Local Upgrade. |
| No matching fix on the local site | Ask TP-Link whether CVE-2026-114172 applies to your exact firmware line and which build resolves it. |
| The router rejects the file | Stop and compare the model, region, hardware revision and prerequisites. Don’t rename the file to force it through. |

Send support the model, full hardware revision, country of purchase and installed build. Leave your passwords and configuration backup out of the message. If several updates seem to be missing, [check whether your router still receives security updates](https://routeriphub.com/howto/check-router-security-updates/).

## Frequently asked questions

### Can I install EU firmware on a US-labeled Archer AX12?

Use the release TP-Link approves for your specific unit. A similar model name doesn’t establish compatibility across regions. If your purchase country’s site lists a US file and you’re unsure which version applies, get confirmation from TP-Link before uploading anything.

### Does disabling the VPN fix this vulnerability?

TP-Link recommends a firmware update for affected routers. Its advisory doesn’t identify switching off the VPN as a fix. Even if you never use the VPN feature, check the installed software and follow the update instructions for your hardware and region.

### Will a factory reset install the security update?

No. A reset clears the router’s configuration. The installed firmware stays on the device. To get back to the firmware screen, use the [TP-Link login guide](https://routeriphub.com/brands/tp-link/). You can check the version without erasing any of your settings.

*Advisory and regional firmware listings checked on December 23, 2026. This guide uses TP-Link’s documentation. No physical router was tested.*

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources TP-Link security advisory and regional firmware listings

Updated Dec 23, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [What did TP-Link fix on the Archer AX12?](https://routeriphub.com/howto/tp-link-archer-ax12-security-update/#what-did-tp-link-fix-on-the-archer-ax12)
- [How to check your Archer AX12 firmware](https://routeriphub.com/howto/tp-link-archer-ax12-security-update/#how-to-check-your-archer-ax12-firmware)
- [Why does the download page show a different version?](https://routeriphub.com/howto/tp-link-archer-ax12-security-update/#why-does-the-download-page-show-a-different-version)
- [Install the update and verify the build](https://routeriphub.com/howto/tp-link-archer-ax12-security-update/#install-the-update-and-verify-the-build)
- [What if the router says it’s up to date?](https://routeriphub.com/howto/tp-link-archer-ax12-security-update/#what-if-the-router-says-its-up-to-date)
- [Frequently asked questions](https://routeriphub.com/howto/tp-link-archer-ax12-security-update/#frequently-asked-questions)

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

- [How to Update GL.iNet Beryl AX Firmware Safely →](https://routeriphub.com/howto/update-gl-inet-beryl-ax-firmware/)
- [GL.iNet Router Security Update →](https://routeriphub.com/howto/gl-inet-router-security-update-cve-2026-156901/)
- [Update Nighthawk Firmware →](https://routeriphub.com/howto/update-netgear-nighthawk-firmware/)
