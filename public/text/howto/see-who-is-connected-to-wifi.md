# How to See Who Is Connected to Your Wi-Fi Router

Canonical HTML: https://routeriphub.com/howto/see-who-is-connected-to-wifi/

Wi-Fi & Mesh 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


Open your router’s app or local settings and look for **Connected Devices**, **Clients** or **Attached Devices**. Choose the online view and filter for Wi-Fi if available. The list shows devices, not individual people. Compare the connection details with the phone, laptop or appliance in front of you to identify an entry.

[Image: Router attached devices table showing Wi-Fi bands, Ethernet, IP addresses and status]

The device list can contain both wireless and wired equipment.

## Open the live device list

1. Connect to your main home network and [find your router’s address](https://routeriphub.com/find-router-ip/). If your gateway is [192.168.1.1](https://routeriphub.com/ip/192-168-1-1/), enter it in the browser’s address bar.
2. Confirm you recognize the router and sign in. Stop before entering your password if the page is unfamiliar or a browser warning cannot be verified. If a mesh system provides your Wi-Fi, open its app as well.
3. Look for the device list. On many NETGEAR routers, open **BASIC → Attached Devices** (see [NETGEAR’s device-list instructions](https://kb.netgear.com/000060614/How-do-I-find-the-IP-address-of-a-device-connected-to-my-router)). On some models the list is called **Device Manager**.
4. Refresh the list and check the connection type. Count active wireless entries if you want to know how many devices are using Wi-Fi right now.

If you use Google Nest Wifi, go to **Home → Wifi → Devices** in Google Home. [Google’s device list guidance](https://support.google.com/googlehome/answer/6263633/see-wifi-points-and-connected-devices) says its list can include devices that used the network in the last 30 days, so check each device’s connection status rather than counting every entry.

| List or filter | What it can tell you |
| --- | --- |
| Online or active devices | Which devices the router currently sees, sometimes after a short delay |
| DHCP leases | Which devices received local addresses, including some that may have left |
| Saved or offline devices | Which devices the system remembers |
| Wired devices | Equipment connected by Ethernet, including a mesh unit or switch |

## Match one entry to your phone

Start with a device you recognize. If a Deco smart device never joins, [check its 2.4 GHz setup](https://routeriphub.com/howto/connect-2-4-ghz-smart-devices-tp-link-deco/). It’s easier to identify an unfamiliar name once you know how your router displays your own phone.

On an iPhone, open **Settings → Wi-Fi** and tap the information icon beside your current network. Look for the IP address and Wi-Fi address shown there. On Android, open **Settings → Network & internet → Internet** and the settings for the connected network. Look for its IP or MAC address, including the randomized MAC address when shown. Labels vary by manufacturer.

| Example field | Phone | Router entry |
| --- | --- | --- |
| Name | Sam’s phone | Unknown |
| Current IP | `192.168.1.36` | `192.168.1.36` |
| Wi-Fi address | Ends in `A2:74` | Ends in `A2:74` |

The sample hides most of the hardware address. Compare the full value on your own screens. A matching current IP and Wi-Fi address give you a much better identification than the word “Unknown.” For unfamiliar entries and older device records, see [why a router shows unknown connected devices](https://routeriphub.com/howto/unknown-devices-on-router/).

[Image: Phone Wi-Fi network details beside a router client list showing matching IP and Wi-Fi address]

Compare the network-specific address with the corresponding router entry. The displayed values are sample addresses.

### Why is the Wi-Fi address different from the one in About?

[Apple devices can use a private Wi-Fi address](https://support.apple.com/en-us/102509) for each network, and recent Android phones can use a randomized address. Compare the network-specific address while connected. You can leave the privacy setting enabled. If that address changes, your router may display a new entry while retaining the previous one in its history.

## Why the count looks wrong

| What you notice | What to check |
| --- | --- |
| The provider’s gateway lists only one router | A second router may be managing the household devices. Open its client list. |
| A device appears twice | Compare online status, timestamps and whether it uses both Ethernet and Wi-Fi. |
| A visitor’s phone is missing | Check the [guest Wi-Fi network](https://routeriphub.com/howto/guest-wifi-network-setup/) and its device list. |

For a simple confirmation, turn Wi-Fi off on your own phone while watching the list from a second device. Refresh, wait a couple of minutes if the status hasn’t updated, reconnect and check which entry returns. Leave medical, security and other essential equipment online during this test.

[Image: Living room with smart TV, printer and a person checking a phone]

Check the connected appliances around your home before assuming an unfamiliar entry is an intruder.

## What if I still can’t identify a device?

Check household TVs, speakers, cameras and printers. A product may show the name of its network chip manufacturer. If your app allows nicknames, label the entries you confirm by room.

If someone has access without permission, plan a [Wi-Fi password change](https://routeriphub.com/howto/change-wifi-password/) when you can reconnect trusted devices. Keep the admin password separate. Afterward, check the active list again before drawing conclusions from old saved entries. To pause a known device or deny its network access, see [how to block a device](https://routeriphub.com/howto/block-device-from-wifi/).

The menu paths and address behavior are based on NETGEAR, Google and Apple documentation. The matching addresses shown above are a worked example, not a device test.

No hands-on hardware test results are claimed.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources NETGEAR, Google, Android and Apple support documentation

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

- [Open the live device list](https://routeriphub.com/howto/see-who-is-connected-to-wifi/#open-the-live-device-list)
- [Match one entry to your phone](https://routeriphub.com/howto/see-who-is-connected-to-wifi/#match-one-entry-to-your-phone)
- [Why the count looks wrong](https://routeriphub.com/howto/see-who-is-connected-to-wifi/#why-the-count-looks-wrong)
- [What if I still can’t identify a device?](https://routeriphub.com/howto/see-who-is-connected-to-wifi/#what-if-i-still-cant-identify-a-device)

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

- [How to Access TP-Link Deco Without the App →](https://routeriphub.com/howto/access-tp-link-deco-without-app/)
- [Can You Access Router Settings Without Internet? →](https://routeriphub.com/howto/access-router-settings-without-internet/)
- [How to Find Your Extender’s IP After Setup →](https://routeriphub.com/howto/find-extender-ip-after-setup/)
