# How to Block a Device From Your Home Wi-Fi

Canonical HTML: https://routeriphub.com/howto/block-device-from-wifi/

Security 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


On a router that supports a network access **Deny List**, open **Access Control** and add the device’s current MAC address to that list. If you only need to stop internet access for a while, look for **Pause** in the router app. The Wi-Fi icon may stay visible during a pause.

[Image: Phone showing distinct Pause internet and Block device controls beside a home router]

A pause and a network block can have different effects; check your router’s control description.

## Choose what you want to stop

A tablet can stay connected to the router and still lose internet access. That’s a useful result at bedtime. It’s a poor way to tell whether a former guest can still reach equipment inside your home.

| Your goal | Control to look for |
| --- | --- |
| Take a break from streaming | Pause internet for that device or set a schedule |
| Stop a particular device joining the network | A network access rule that explicitly denies connections |
| Retire a password you shared | [Change the password](https://routeriphub.com/howto/change-wifi-password/) on the network you shared |
| Remove an old offline listing | Forget or remove the saved record |

Read the control’s description before you save. Some apps use **Block** for internet access only. A deleted history entry won’t revoke a saved password.

[Image: Laptop displaying a generic router Access Control and Deny List page]

A supported router’s deny list matches a particular device; menu labels vary.

## Block one device on a supported TP-Link router

Use another phone or computer to manage the router. Check the selected device’s MAC address against its current network details. If the name looks unfamiliar, [identify the device first](https://routeriphub.com/howto/unknown-devices-on-router/). Avoid selecting an extender or a smart home hub, since multiple devices may depend on it.

1. [Sign in to the router](https://routeriphub.com/howto/access-my-router-settings-page/) that manages your home network. Open **Advanced → Security → Access Control**.
2. Check whether rules already exist. If the router uses an allow list, review that policy before changing its mode. Switching modes can affect everyone.
3. For a new policy, enable **Access Control**, choose **Change Mode → Deny List** and save.
4. Select **Add** and choose the matching device from the online list. If necessary, enter its name and current MAC address manually.
5. Select **OK**. Confirm the address appears in the deny list and a second trusted device still works.

| TP-Link mode | Effect on other devices |
| --- | --- |
| Deny List | Devices outside the list can still connect if they meet the usual login requirements. |
| Allow List | Devices missing from the list can lose access. |

On the TP-Link interface described here, access rules can affect wired devices too. Check which connection you selected before assuming the Ethernet port will still work.

## Pause a device on Google Nest Wifi

In Google Home, open **Home → Wi-Fi → Devices**, select the device and tap **Pause device**. Select the time period, then tap **Save**. To reverse it, return to the same device and tap **Paused device**.

Google warns that Family Wi-Fi controls may fail on devices using private or randomized MAC addresses. If a rule stops working, compare the current address with the saved entry before adding more rules.

### How do I check whether it worked?

| What you see | How to interpret it |
| --- | --- |
| A paused phone still plays video | It may be using buffered content or cellular data. Turn cellular data off briefly, open a fresh site and restore cellular data. |
| The device connects on another Wi-Fi name | Check whether it knows the [guest network](https://routeriphub.com/howto/guest-wifi-network-setup/) password. |
| The wrong device went offline | Remove that deny entry or undo the pause immediately, then verify the address. |

[Image: Family reconnecting phones and laptops to home Wi-Fi]

When changing a shared password, reconnect only authorized devices in small groups.

### Is blocking enough if someone knows my password?

A rule tied to one address won’t cover a different device using that password. Replace the shared password and reconnect the people and equipment you trust. Keep the router’s admin password separate.

## Sources

[TP-Link access control](https://www.tp-link.com/us/support/faq/1535/) · [Google Home device pause](https://support.google.com/googlehome/answer/7535858?hl=en) · [Xfinity device controls](https://www.xfinity.com/support/articles/xfinity-xfi-faqs)

No hands-on hardware test results are claimed.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources TP-Link and Google Nest device control guidance

Updated Dec 31, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [Choose what you want to stop](https://routeriphub.com/howto/block-device-from-wifi/#choose-what-you-want-to-stop)
- [Block one device on a supported TP-Link router](https://routeriphub.com/howto/block-device-from-wifi/#block-one-device-on-a-supported-tp-link-router)
- [Pause a device on Google Nest Wifi](https://routeriphub.com/howto/block-device-from-wifi/#pause-a-device-on-google-nest-wifi)
- [Sources](https://routeriphub.com/howto/block-device-from-wifi/#sources)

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

- [MediaTek Wi-Fi Flaw: Which TP-Link Routers Need an Update? →](https://routeriphub.com/howto/tp-link-mediatek-wifi-firmware-update/)
- [GL.iNet Router Security Alert: Four Older Models Affected →](https://routeriphub.com/howto/gl-inet-cve-2026-160464-160465/)
- [Linksys E5600 Critical Vulnerability: What Owners Should Do →](https://routeriphub.com/howto/linksys-e5600-cve-2026-160180/)
