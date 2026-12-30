# How to Access Wireless Settings at 192.168.1.1

Canonical HTML: https://routeriphub.com/howto/wireless-settings-192-168-1-1/

Login & Access 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


Join your own main Wi-Fi and open [192.168.1.1](https://routeriphub.com/ip/192-168-1-1/) in a browser if that’s your router’s address. Sign in with the router’s admin credentials, then look for **Wireless**, **Wi-Fi** or **WLAN**. Before changing anything, match the network name on that screen to the one your devices use.

[Image: Browser displaying local Wireless Settings at 192.168.1.1, with network name and masked password]

Look for the network name in the wireless menu before editing it.

## Open the Wi-Fi menu

1. Connect to your main network. If you plan to change the password, an Ethernet connection to a LAN port can keep the settings page accessible while Wi-Fi reconnects, although the router may restart when saving.
2. [Check your current gateway](https://routeriphub.com/find-router-ip/). On an iPhone, open **Settings → Wi-Fi** and tap the information icon beside the connected network. Read **Router**. On Windows, run `ipconfig` and read **Default Gateway** under the active adapter.
3. Type the address into a new browser tab. If your gateway shows [192.168.0.1](https://routeriphub.com/ip/192-168-0-1/), use that number instead. Use the HTTP or HTTPS address documented for your exact model. Check the router identity before entering the admin password, and stop if an unexpected security warning or unfamiliar page opens.
4. Find the wireless menu. On a phone, you may need to expand the menu at the top of the page first.

| Interface | Where to look |
| --- | --- |
| NETGEAR Nighthawk with the BASIC home screen | Select **Wireless**. |
| TP-Link with an Advanced tab | Open **Advanced → Wireless → Wireless Settings**. On newer Wi-Fi 8 models, use **Wi-Fi → Main Network** instead. |
| PLDT Home dashboard with a Basic tab | Choose **Basic → Wireless LAN (WLAN) Settings** on the documented fiber dashboard. |

Menus vary by model. See the [NETGEAR wireless menu guide](https://kb.netgear.com/24095/) or [TP-Link wireless settings guide](https://www.tp-link.com/us/support/faq/3085/) for those documented interfaces. If your page shows a Wi-Fi summary, look for an edit control beside the network name. A table of connected devices usually takes you to individual devices, so go back to the main menu to change the network itself. If your model only supports app management, use its official app; a gateway address is not a guarantee of web access.

[Image: Blue Ethernet cable connected to the router LAN 1 port]

Use a LAN connection if you need to stay connected while changing Wi-Fi.

## Which field should you edit?

| What you want to do | Field to look for |
| --- | --- |
| Change the name that appears on phones | SSID or Network Name |
| Change the password people use to join | Wi-Fi Password, Network Key or Pre-Shared Key |
| Check whether a band is broadcasting | Enable Wireless Radio and the band name |
| Make a separate network for visitors | Guest Network |

If you only need a new password, leave the radio, channel and security mode alone. If the goal is separate names, follow the dedicated [2.4 GHz and 5 GHz Wi-Fi guide](https://routeriphub.com/howto/separate-2-4-ghz-and-5-ghz-wifi/). Follow the [Wi-Fi password change guide](https://routeriphub.com/howto/change-wifi-password/) for help updating devices afterward.

### Why is there only one network name?

A router can use one name for both 2.4 GHz and 5 GHz. On TP-Link models with Smart Connect, one set of fields can apply to both bands. Check the band labels before you save. You can keep a shared name if both bands are working.

## I’m signed in, but the network I use is missing

Suppose your phone is connected to **MapleHouse**, while the gateway lists **MapleHouse-Old**. If you recently added a mesh system, you may be looking at the Wi-Fi built into your provider’s gateway. Changing its password could leave every device on MapleHouse untouched.

| What you see | Next check |
| --- | --- |
| The network name belongs to another box | Look in the mesh or access point’s own controls. |
| A status page with no editing options | Check the [provider’s gateway instructions](https://routeriphub.com/isp/) for app-based management. |
| A guest network with a similar name | Return to the primary Wi-Fi section before saving. |

[Image: Phone joined to MapleHouse while router browser shows MapleHouse-Old]

Compare the connected Wi-Fi name with the network shown in the router’s settings.

### What if the browser disconnects when I save?

Open your phone’s Wi-Fi list. If you changed the name, join the new one. If you kept the name and changed the password, update the saved connection. Confirm your phone is on Wi-Fi rather than mobile data. When one device reconnects successfully, reopen the wireless menu and confirm the saved name before updating the rest.

Menu paths were checked against NETGEAR, TP-Link and PLDT documentation; the MapleHouse network names are examples.

No hands-on hardware test results are claimed.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources NETGEAR, TP-Link and PLDT support documentation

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

- [Open the Wi-Fi menu](https://routeriphub.com/howto/wireless-settings-192-168-1-1/#open-the-wi-fi-menu)
- [Which field should you edit?](https://routeriphub.com/howto/wireless-settings-192-168-1-1/#which-field-should-you-edit)
- [I’m signed in, but the network I use is missing](https://routeriphub.com/howto/wireless-settings-192-168-1-1/#im-signed-in-but-the-network-i-use-is-missing)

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

- [Why Does My Router’s IP Address Keep Changing? →](https://routeriphub.com/howto/router-ip-address-keeps-changing/)
- [192.168.0.1 vs 192.168.1.1: Which Should You Use? →](https://routeriphub.com/howto/192-168-0-1-vs-192-168-1-1/)
- [Router Login Works on Phone but Not Computer →](https://routeriphub.com/howto/router-login-works-on-phone-not-computer/)
