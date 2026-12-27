# Access Your Cable Modem Behind a Router (192.168.100.1)

Canonical HTML: https://routeriphub.com/howto/access-cable-modem-behind-router/

Network Access 6 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: Separate cable modem connected to a Wi-Fi router by Ethernet with the coaxial line entering the modem]

Leave the cable modem connected to your router. If your modem’s manual lists [192.168.100.1](https://routeriphub.com/ip/192-168-100-1/) as its status address, join your main Wi-Fi and open that address in a browser. Your router can use a different gateway address and still let you reach the modem.

## Try this before unplugging the router

Follow the round coaxial cable from the wall. In a two-box setup, it goes into the cable modem. An Ethernet cable then runs from the modem to the **Internet** or **WAN** port on the Wi-Fi router. Read the model number on the box with the coaxial cable.

If that same box also provides your Wi-Fi, you may have a combined gateway. Check the [login instructions for your internet provider](https://routeriphub.com/isp/) first. Its address can depend on whether it’s operating as a router or in bridge mode.

For a separate cable modem, try opening two tabs on the same device. The first tab is a quick check that you can reach the router. You can skip it if you already know the router works.

1. Connect to the router’s main Wi-Fi or plug a computer into a LAN port on the router.
2. In the first tab, [open your router’s settings page](https://routeriphub.com/howto/access-my-router-settings-page/). Leave it open so you can compare the two screens.
3. In the second tab, type the modem’s documented address. For a supported NETGEAR CM1000, [NETGEAR documents access through a router](https://kb.netgear.com/000059644/How-do-I-log-in-to-my-NETGEAR-cable-modem/): enter `http://192.168.100.1` in the address bar.
4. Check the product name and model. If you’ve confirmed it’s your modem and it asks you to sign in, use the modem’s admin credentials.

For example, a laptop at `192.168.1.26` might reach its router at [192.168.1.1](https://routeriphub.com/ip/192-168-1-1/) and its cable modem at `192.168.100.1`. You don’t need to change the laptop’s address simply because the third number differs.

## What does each tab show?

[Image: Laptop showing separate router and modem browser tabs and modem channel headings]

| Result | Next check |
| --- | --- |
| Router settings in one tab and cable information in the other | You’ve reached both devices. Leave the cables in place. |
| Router opens, modem times out | Confirm the exact modem model and see whether its manual supports access through a router. |
| Both tabs show the router | Compare the final addresses in the browser. Check whether the router itself uses `192.168.100.1`. |
| Neither page opens | Confirm you’re on the home network. If the router is app-managed, check its status in the app. |

If your router already uses `192.168.100.1`, a request to that address from your home network can end at the router. A subtler problem occurs if your router uses `192.168.100.254` with a subnet mask of `255.255.255.0`. A computer on that network normally expects to find the modem address on the home side of the router. Give support both numbers so they can check for an overlap.

Stop at an unexpected certificate warning or an unfamiliar login. Confirm the model’s documented connection method before entering credentials.

## Where to find the modem readings

A modem can show a login form or take you straight to its status screen. The same model may behave differently after a firmware update.

| Cable modem | Where to look |
| --- | --- |
| NETGEAR CM1000 | From **BASIC Home**, choose **Cable Connection** to view the cable link. |
| ARRIS SURFboard SB8200 | Look for **Connection**. Some earlier firmware opens it directly, while other versions ask you to sign in. |

If you’re troubleshooting a dropout, take a screenshot before restarting anything. For help interpreting the fields, see our [192.168.100.1 modem signal guide](https://routeriphub.com/howto/check-modem-signal-levels/). Record the time on your phone as well. The modem’s log clock may differ from your local time.

| Information to save | What to compare |
| --- | --- |
| Downstream channel lock, power and signal-to-noise ratio | The same channels during normal service and during a dropout |
| Upstream channel status and transmit power | Which channels remain in use when the connection drops |
| Event log, if available | Messages that repeat near the outage time |

If you need to share a screenshot publicly, hide serial numbers, MAC addresses and public IP addresses. For a whole-home outage, also [check your router’s system uptime](https://routeriphub.com/howto/router-keeps-restarting/) before you unplug it. That reading helps distinguish a router reboot from a loss of cable service.

## Will plugging into the router help?

[Image: A second Ethernet cable in a router LAN port while the modem stays connected to the WAN port.]

Before disconnecting the modem, check access over a wired connection to the router. Leave the Ethernet cable between the modem and router plugged in. Connect a laptop to a LAN port on the router, not its Internet or WAN port. Turn the laptop’s Wi-Fi off temporarily and retry the modem’s documented address.

If the modem page opens, collect the readings there. Check whether the wireless device was connected to a [guest Wi-Fi network](https://routeriphub.com/howto/guest-wifi-network-setup/) or another network that restricts access to local devices. There is no need to weaken guest isolation just to open the status page.

If the page still times out, check the model’s instructions before moving to the direct-modem test below. Restore the laptop’s Wi-Fi after the check.

## When is a direct Ethernet test worth it?

Use a direct connection when the modem’s documentation recommends it and you still can’t open the page through the router. Disconnecting the router can take the whole household offline. If someone is on a call, save the test for later.

1. Save the modem instructions for offline use. Photograph the cable connections and note any custom Ethernet settings on the computer.
2. Follow the instructions for your model’s Ethernet port. Keep the computer’s firewall on and switch off its Wi-Fi so you know which connection you’re testing. Do not disable the firewall or enable file sharing for this test; a directly connected computer may have a public internet address.
3. Open the documented status address. If the manufacturer calls for a temporary manual IP, follow its procedure for that model and record the result.
4. Restore the computer’s original network settings, reconnect the router’s WAN cable and turn Wi-Fi back on. Check that a device on the home Wi-Fi can load a new website.

[ARRIS documents a specific status-page workaround](https://arris.my.salesforce-sites.com/consumers/articles/Knowledge/Workaround-Accessing-the-Cable-Modem-Status-Page/) for several SURFboard modems. It includes restoring automatic addressing afterward on computers that normally use DHCP. Avoid changing a working router’s internet settings just to read a signal table.

## Frequently asked questions

### Can I check the modem while the internet is down?

Often, yes. The modem can display local diagnostics while it’s trying to reconnect to the provider. If you’re using a phone, keep it on the main Wi-Fi. If the modem is rebooting, wait for its lights to settle before trying again.

### Can I use a spare Ethernet port on my modem?

Check the model instructions. ARRIS documents a second-port diagnostic procedure for the SB8200 and certain other models. A spare Ethernet socket alone doesn’t guarantee a second internet connection. Your provider controls how many devices can receive internet addresses.

### What should I tell my provider if the page still won’t open?

Give support the modem model, the address you tried and whether it worked over direct Ethernet. Mention whether the router page opened at the same time. Ask whether your firmware allows local status access and whether support can check the signal history around your outage.

*RouterIPHub independent reference. This guide uses manufacturer support documentation and an example two-device network, not a hands-on hardware test.*

*Checked against official support documentation. Photos are generated visual guides for the documented steps; no hands-on device tests or measured results are claimed.*

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources ARRIS and NETGEAR support documentation

Updated Dec 27, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [Try this before unplugging the router](https://routeriphub.com/howto/access-cable-modem-behind-router/#try-this-before-unplugging-the-router)
- [What does each tab show?](https://routeriphub.com/howto/access-cable-modem-behind-router/#what-does-each-tab-show)
- [Where to find the modem readings](https://routeriphub.com/howto/access-cable-modem-behind-router/#where-to-find-the-modem-readings)
- [Will plugging into the router help?](https://routeriphub.com/howto/access-cable-modem-behind-router/#will-plugging-into-the-router-help)
- [When is a direct Ethernet test worth it?](https://routeriphub.com/howto/access-cable-modem-behind-router/#when-is-a-direct-ethernet-test-worth-it)
- [Frequently asked questions](https://routeriphub.com/howto/access-cable-modem-behind-router/#frequently-asked-questions)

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

- [Why Does 192.168.0.1 Open the Wrong Router? →](https://routeriphub.com/howto/192-168-0-1-opens-wrong-router/)
- [How to Open 192.168.1.1 on Your Phone →](https://routeriphub.com/howto/open-192-168-1-1-on-phone/)
- [Synology QuickConnect Not Working Outside Your Home Network →](https://routeriphub.com/howto/synology-quickconnect-not-working/)
