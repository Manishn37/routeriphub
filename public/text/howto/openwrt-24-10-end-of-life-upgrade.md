# OpenWrt 24.10 End of Life: How to Upgrade Safely

Canonical HTML: https://routeriphub.com/howto/openwrt-24-10-end-of-life-upgrade/

Security & DNS 4 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: Home router connected by Ethernet beside the headline OpenWrt 24.10 End of Life: How to Upgrade Safely]

If your router runs OpenWrt 24.10, look up its exact model and hardware revision before downloading anything. Upgrade only if OpenWrt offers a maintained image and a documented path for that device. Back up your settings first, and stop if the firmware check flags an unexpected mismatch.

The [December 8 OpenWrt security policy announcement](https://lists.openwrt.org/pipermail/openwrt-announce/2026-December/000091.html) confirms that 24.10 reached end of life in September 2026 and identifies 25.12 as the maintained stable series at that date. The project planned one final 24.10.9 build that would leave some known issues unfixed. Even if that build appears in Downloads, it doesn’t bring back regular security updates for 24.10.

## 1. Match the device before you download anything

Look at the label on the router for the full model and revision. Then sign in to LuCI, OpenWrt’s web interface, and note the installed version, device model, and target from the status overview. You’re checking the hardware **and** the build already running on it.

Enter the full model in the [OpenWrt Firmware Selector](https://firmware-selector.openwrt.org/). Pick the maintained stable series and confirm the exact hardware entry. If the selector shows separate V1 and V2 results, don’t choose the first one by habit. If you can’t map your label and installed target to one entry, pause and check the device’s installation notes.

Before you proceed, compare the model, revision and target in the selector with what the router reports. Similar product names can refer to different hardware. If the exact model has no maintained image, don't download one from a neighboring entry.

| What you have | What to do before downloading |
| --- | --- |
| OpenWrt 24.10 and an exact supported match | Open that device’s instructions and check the upgrade image and any model-specific exceptions. |
| OpenWrt 23.05 or earlier | Don't assume a direct upgrade to 25.12 is supported. Find the documented path for the device and current release. |
| Vendor firmware or no exact supported match | Vendor firmware needs its own installation instructions. Stop if the hardware has no maintained image, and plan a supported replacement if it's your main router. |

For a typical router already running OpenWrt, the upgrade image is labeled **SYSUPGRADE**. A **FACTORY** image is commonly intended for a first installation from vendor firmware. Some devices have a different upgrade path or storage layout, so use the device notes to settle any uncertainty before flashing.

## 2. Decide what to keep before you flash

Download a configuration backup from **System → Backup / Flash Firmware** and save it somewhere other than the router. A backup of settings won’t reinstall the old firmware. Separately record anything you’d need to get the household back online: the router’s LAN address, WAN connection type, ISP VLAN if one is required, Wi-Fi names, and any packages you added. Keep passwords and backups private. Have the model’s recovery instructions available offline before starting; you may not have internet access while the router is down. If you can’t recover the connection yourself, arrange a fallback before flashing.

Now read the release notes for the version you chose and the instructions for your device. Check them for any exception to carrying over your configuration. OpenWrt says most devices can carry their configuration from 24.10 to 25.12, but there are exceptions. The Bananapi BPI-R4, for example, has changed network interface names and requires upgrading without preserving the configuration. That’s the kind of detail the **Keep settings** checkbox can’t decide for you.

- **Keep settings** if the device and release notes say the upgrade supports it.
- **Start fresh** if the notes tell you to. Re-enter your settings selectively; don’t immediately restore the full old backup and bring the incompatible network configuration back with it.
- **Check extra packages separately.** Keeping settings doesn’t mean every add-on is installed afterward. OpenWrt 25.12 uses `apk`; commands written for `opkg` on 24.10 aren’t interchangeable.

[Image: Before you flash: match the hardware, back up settings, and connect by Ethernet.]

## 3. Flash by Ethernet and verify the result

Use a computer connected to a LAN port and choose a time when a brief internet outage is tolerable. Check the downloaded file against the published SHA-256 checksum if one is provided. In LuCI’s **Backup / Flash Firmware** screen, upload the correct upgrade image and review the compatibility check before confirming. If LuCI rejects the image, stop and check the device instructions again. Don’t use a force option to get past an unexplained mismatch. Leave power and Ethernet connected while the router flashes and reboots. A dropped browser connection during the restart is not, by itself, a failed flash. Wait for the model’s normal status indicators before trying to sign in again.

After it comes back, sign in from the wired computer and check the **firmware version** in LuCI. Then test that a client can reach the internet, open a website by name, and join the intended Wi-Fi network. If you have a guest network, VLAN, or VPN, test what you actually use before ending the maintenance window. Seeing a new version number alone doesn’t tell you those services came back.

If the router comes up but the old login address doesn’t answer, check the wired computer’s current gateway first. If it has changed, use the active wired connection’s [current gateway](/find-router-ip/) and verify that LuCI identifies your router. If the wired computer gets no usable address or the router doesn’t finish starting, follow the exact device’s recovery instructions. Don’t reset or try a different firmware image to see what happens.

## FAQs

### Is OpenWrt 24.10 still safe if it says no updates are available?

No update being offered tells you nothing about ongoing security support. The December policy says 24.10 is out of regular maintenance. Check the current supported series and whether it provides a supported image for your exact router.

### Can I use the factory image to upgrade from 24.10?

Usually you use the sysupgrade image when OpenWrt is already installed. Follow your device’s instructions if they specify a different method.

### Will the upgrade keep my installed packages?

Not necessarily. Back up your configuration and keep a list of packages you installed. Check the essential add-ons against the target release before you start. Once the basic connection is working again, restore or reinstall only the add-ons you need and test that each starts.

### Can I jump from OpenWrt 23.05 straight to 25.12?

OpenWrt does not officially support that direct sysupgrade. Use the documented upgrade path for your device rather than applying these 24.10 instructions to an older release.

### What if my router has no supported stable image?

Don’t flash an image for another model or revision. Check the device notes for a supported path. If there isn’t one, plan to replace your main router with a supported device.

## The Bottom Line

Not sure whether your router runs OpenWrt or its manufacturer’s original firmware? Start with [Is Your Router Still Getting Security Updates?](https://routeriphub.com/howto/check-router-security-updates/) to work out which support source applies to your device. For an OpenWrt upgrade, check the exact model before choosing the file, the release notes before keeping settings, and both the version and your normal network tasks after reboot.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources OpenWrt Firmware Selector and release notes

Updated Dec 18, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [1. Match the device before you dow&hellip;](https://routeriphub.com/howto/openwrt-24-10-end-of-life-upgrade/#1-match-the-device-before-you-download-anything)
- [2. Decide what to keep before you&hellip;](https://routeriphub.com/howto/openwrt-24-10-end-of-life-upgrade/#2-decide-what-to-keep-before-you-flash)
- [3. Flash by Ethernet and verify th&hellip;](https://routeriphub.com/howto/openwrt-24-10-end-of-life-upgrade/#3-flash-by-ethernet-and-verify-the-result)
- [Frequently Asked Questions](https://routeriphub.com/howto/openwrt-24-10-end-of-life-upgrade/#faqs)
- [The Bottom Line](https://routeriphub.com/howto/openwrt-24-10-end-of-life-upgrade/#bottom-line)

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

- [Check Router Security Updates →](https://routeriphub.com/howto/check-router-security-updates/)
- [Port Forwarding Guide →](https://routeriphub.com/howto/port-forwarding-gaming-servers/)
- [Change Router DNS →](https://routeriphub.com/howto/change-router-dns/)
