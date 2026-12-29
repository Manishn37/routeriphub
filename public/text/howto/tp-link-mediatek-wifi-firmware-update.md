# MediaTek Wi-Fi Flaw: Which TP-Link Routers Need an Update?

Canonical HTML: https://routeriphub.com/howto/tp-link-mediatek-wifi-firmware-update/

Router Security 10 min read • [All Setup Guides](https://routeriphub.com/howto/)


TP-Link lists firmware fixes for **CVE-2026-79062** on specific Archer, TL-MR, WR850N and EC220-F5 variants. Match your model, region and hardware version below. If you’re checking the separate December 19 MediaTek Wi-Fi alert, TP-Link is still assessing which devices it affects.

[Image: Older home router and compact gateway beside a laptop]

Identify your exact model and hardware revision before checking the advisory table.

## Which MediaTek Wi-Fi warning did you see?

Two TP-Link notices appeared five days apart. If the headline you read mentioned **SAEnguine** or **mt_wifi**, start with the December 19 notice. A router can have the December 14 fix installed while its status under the December 19 notice remains open.

| TP-Link advisory | What TP-Link confirmed | What to check |
| --- | --- | --- |
| [December 14 · CVE-2026-79062](https://www.tp-link.com/us/support/faq/5434/) | A Wi-Fi driver can corrupt memory while putting parts of a transmission back together. | Compare your exact product with the table below. |
| [December 19 · SAEnguine / mt_wifi](https://www.tp-link.com/us/support/faq/5441/) | Depending on the device, flaws could let someone join a network without permission or disconnect devices. Model checks are ongoing. | Keep official firmware current and check that notice for additions. |

Both reports concern someone within wireless range. For CVE-2026-79062, TP-Link says the person doesn’t need to sign in. Changing your Wi-Fi password alone won’t correct the way the driver handles incoming wireless data.

## Check the whole model name before downloading

If you bought your router in the U.S., look closely at **Archer C20&lt;W&gt;(US1)**. TP-Link lists it with hardware **V6.40/6.0** and firmware **3.17.0 0.9.1 v605c.0 Build 261208 Rel.12684n**. If your label only says Archer C20, confirm the variant with support before choosing a file.

The Archer C20(INACT) entry also starts with 3.17.0 and has the same build date. Its release number ends in **11343n**, while the US1 version ends in **12684n**. Matching the date alone could lead you to the wrong download.

1. Read the model and the **Ver** field on the back or underside. Copy every digit, including decimals. Look for the regional code on the label or in the product details.
2. Connect to your router and sign in locally. Use [192.168.0.1](https://routeriphub.com/ip/192-168-0-1/) only if that’s the router’s current address. If you’re unsure, [find your gateway address](https://routeriphub.com/find-router-ip/) first.
3. On many models, open **Advanced → System → Firmware Upgrade**. Some menus use **System Tools**. Write down the complete version, including the characters after **Build**.

[Image: Finger pointing to the Ver field on a generic router label]

Match the model and Ver field on your own label; generic label shown for orientation.

## Find your TP-Link model and fixed firmware

The tables cover all 27 entries in [TP-Link’s December 14 advisory](https://www.tp-link.com/us/support/faq/5434/), checked December 29, 2026. They show the releases TP-Link identifies as fixing CVE-2026-79062. A newer official release for your exact variant may be available. A fixed build listed in an advisory isn’t necessarily a downloadable retail package for every region or ISP-managed unit; confirm availability through your device updater, TP-Link or your provider before installing.

### Archer C20, WR850N and EC220-F5

| Model and region | Hardware | Fixed firmware for CVE-2026-79062 |
| --- | --- | --- |
| Archer C20&lt;W&gt;(US1) | V6.40/6.0 | 3.17.0 0.9.1 v605c.0 Build 261208 Rel.12684n |
| Archer C20(INACT) | V6.48/6.8 | 3.17.0 0.9.1 v60ca.0 Build 261208 Rel.11343n |
| WR850N(IN) | V3.48/3.8 | 3.16.0 0.9.1 v6031.0 Build 261127 Rel.27211n |
| WR850N(CO) / WR850N(AR) / WR850N(MX) / WR850N(PE) | V3.40/3.0 | 3.16.0 0.9.1 v6031.0 Build 261202 Rel.21412n |
| WR850N(UA) | V3.40/3.0 | 3.16.0 0.9.1 v6040.0 Build 261201 Rel.7533n |
| WR850N(ZA) | V3.40/3.0 | 3.16.0 0.9.1 v6031.0 Build 261203 Rel.28032n |
| WR850N(EU1) | V2.40/2.0 | 3.16.0 0.9.1 v6011.0 Build 261207 Rel.28060n |
| EC220-F5(EU1) | V1.0 | 3.17.0 0.9.1 v605c.0 Build 261208 Rel.8398n |

### Archer MR200, MR202 and MR402

| Model and region | Hardware | Fixed firmware for CVE-2026-79062 |
| --- | --- | --- |
| Archer MR200(EN) | V8 | 1.6.0 0.9.1 v0001.0 Build 261125 RC.72335n |
| Archer MR200(EU) | V9.0 | 1.2.0 0.9.1 v0001.0 Build 261127 RC.63179n |
| Archer MR202(EU) | V1.0 | 1.6.0 0.9.1 v0001.0 Build 261125 RC.72335n |
| Archer MR402(EU) | V1.0 | 1.6.0 0.9.1 v0001.0 Build 261118 RC.71280n |
| Archer MR402-Outdoor(EU) | V1.0 | 1.2.0 0.9.1 v0001.0 Build 261119 RC.42754n |

### TL-MR100, TL-MR101, TL-MR105, TL-MR110 and TL-MR150

| Model and region | Hardware | Fixed firmware for CVE-2026-79062 |
| --- | --- | --- |
| TL-MR100(EN) | V4.0 | 1.2.0 0.9.1 v0001.0 Build 261118 RC.57327n |
| TL-MR100(EU) | V3 | 1.5.0 0.9.1 v0001.0 Build 261118 Rel.57993n |
| TL-MR100(EU) | V5.0 | 1.4.0 0.9.1 v0001.0 Build 261118 Rel.57318n |
| TL-MR100-Outdoor(EU) | V1.0 | 1.2.0 0.9.1 v0001.0 Build 261119 RC.43292n |
| TL-MR101(EU) | V1.0 | 1.2.0 0.9.1 v0001.0 Build 261127 RC.57372n |
| TL-MR105(EU) | V1.20 | 1.2.0 0.9.1 v0001.0 Build 261118 RC.58803n |
| TL-MR110(EU) | V3 | 1.5.0 0.9.1 v0001.0 Build 261118 Rel.57993n |
| TL-MR150(EN) | V4.0 | 1.6.0 0.9.1 v0001.0 Build 261208 Rel.45346n |
| TL-MR150(EU) | V3.20 | 1.4.0 0.9.1 v0001.0 Build 261208 Rel.44461n |
| TL-MR150(EU) | V5.0 | 1.4.0 0.9.1 v0001.0 Build 261119 Rel.40765n |

### TL-MR3020 and TL-MR6400

| Model and region | Hardware | Fixed firmware for CVE-2026-79062 |
| --- | --- | --- |
| TL-MR3020(EU) | V3.40 | 1.11.0 0.9.1 v0001.0 Build 261126 RC.35505n |
| TL-MR6400(EN) | V8.0 | 1.6.0 0.9.1 v0001.0 Build 261208 Rel.45346n |
| TL-MR6400(EU) | V7.20 | 1.4.0 0.9.1 v0001.0 Build 261208 Rel.44461n |
| TL-MR6400(EU) | V9.0 | 1.4.0 0.9.1 v0001.0 Build 261119 Rel.40765n |

## My model is listed. Do I need to update it?

If you already have the fixed build for your exact variant, you don’t need to reinstall it. For example, a TL-MR6400(EU) V7.20 running the full build ending in **261208 Rel.44461n** already matches its row. The V9.0 entry belongs to another hardware revision.

| What you see | Next step |
| --- | --- |
| Exact product match, older firmware | Install the matching security update or a later official release that includes it. |
| Same model name, different suffix or hardware | Find the correct regional support page. Don’t use the file from the neighboring row. |
| A newer firmware version | Check the release history or ask support to confirm the fix. Avoid downgrading just to match this table. |
| No matching row | This list can’t confirm your status under the December 19 alert. Check the interim notice separately. |

Use the [U.S. Download Center](https://www.tp-link.com/us/support/download/) for U.S. products or select the appropriate region on [TP-Link’s global support site](https://www.tp-link.com/en/support/download/). If your internet provider supplied and manages the router, ask the provider to confirm the installed build before attempting a manual update.

### If the update isn’t available in the app

The support team can give you a more precise answer when you include the version from your router. Here’s a message you can copy.

I have a \[model and region\] with hardware \[Ver\] running \[full firmware string\]. Does this build fix CVE-2026-79062? If I need a different build, which update is approved for this unit? Is there a separate update for the December 19 mt_wifi advisory?

Leave passwords and wireless keys out of the message. If support needs a label photo, cover the Wi-Fi password and QR code first.

[Image: Laptop showing a generic firmware version panel connected to a router by Ethernet]

Use the documented wired update procedure for your specific model; screen shown for orientation.

## How to confirm the update worked

Read the [TP-Link upgrade instructions](https://www.tp-link.com/us/support/faq/2796/) and the release notes for your device. If the release notes mention a reset, save the connection details you need to get online again.

Use the built-in update option if it offers the correct release. For a manual upgrade, connect by Ethernet where available and follow the instructions for your model. Keep the router powered throughout.

After it restarts, sign in again and compare the full installed version with the release you selected. If nothing changed, check your hardware revision and the update prerequisites in the [TP-Link firmware guide](https://routeriphub.com/howto/tp-link-router-security-update/) before trying again.

## MediaTek Wi-Fi questions

### Does this affect every TP-Link Archer or Deco?

TP-Link hasn’t said that every Archer or Deco is affected. The December 14 list covers certain variants and names no Deco systems. The December 19 notice says the outcome depends on the driver and wireless functions each device uses. A shared brand or chip supplier alone can’t establish whether your router is affected.

### My router says it’s current. What should I do about the December 19 alert?

Keep the installed version handy and check the interim notice again when TP-Link adds product details. In the meantime, limit access to trusted devices and investigate unexpected connections. There’s no model-specific target version in that notice to compare against yet.

### Will turning off remote management protect me?

Turning it off can help limit access to your admin page from the internet. These issues involve the Wi-Fi radio and its driver. Install the relevant firmware fix when available and disable any wireless networks you don’t use while you wait.

**How we checked this guide**

We compared TP-Link’s two December notices and checked each model, hardware revision and build against the December 14 list. The lookup covers CVE-2026-79062 only. We used public documentation and did not test physical routers.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources TP-Link FAQ 5434, FAQ 5441 and firmware upgrade instructions

Updated Dec 29, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [Which MediaTek Wi-Fi warning did you see?](https://routeriphub.com/howto/tp-link-mediatek-wifi-firmware-update/#which-mediatek-wi-fi-warning-did-you-see)
- [Check the whole model name before downloading](https://routeriphub.com/howto/tp-link-mediatek-wifi-firmware-update/#check-the-whole-model-name-before-downloading)
- [Find your TP-Link model and fixed firmware](https://routeriphub.com/howto/tp-link-mediatek-wifi-firmware-update/#find-your-tp-link-model-and-fixed-firmware)
- [My model is listed. Do I need to update it?](https://routeriphub.com/howto/tp-link-mediatek-wifi-firmware-update/#my-model-is-listed-do-i-need-to-update-it)
- [How to confirm the update worked](https://routeriphub.com/howto/tp-link-mediatek-wifi-firmware-update/#how-to-confirm-the-update-worked)
- [MediaTek Wi-Fi questions](https://routeriphub.com/howto/tp-link-mediatek-wifi-firmware-update/#mediatek-wi-fi-questions)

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

- [GL.iNet Router Security Alert: Four Older Models Affected →](https://routeriphub.com/howto/gl-inet-cve-2026-160464-160465/)
- [Linksys E5600 Critical Vulnerability: What Owners Should Do →](https://routeriphub.com/howto/linksys-e5600-cve-2026-160180/)
- [PS5 Remote Play Works at Home but Not Away? Check NAT Type →](https://routeriphub.com/howto/ps5-remote-play-works-home-not-away/)
