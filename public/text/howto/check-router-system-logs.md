# How to Check Router System Logs After an Internet Outage

Canonical HTML: https://routeriphub.com/howto/check-router-system-logs/

Troubleshooting 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


Save your router’s system log before restarting it. Note when the outage began and ended, then compare the router’s clock with your phone. Read the entries just before the drop through the first successful reconnection. A warning that appears after service returns may be part of recovery.

[Image: Laptop showing a generic router System Log and Save button beside a router]

Save a copy of the available log before restarting the router.

## Get a copy before making changes

Log retention varies by router model and firmware; some models lose entries when they restart or lose power. Export what you can before rebooting. If the internet is still down but the network is visible, stay connected to your home Wi-Fi. Many routers let you [open local settings](https://routeriphub.com/howto/access-my-router-settings-page/) during an outage. If the app needs a cloud connection, try the local interface documented for your model.

1. Write down the time and time zone from your phone. Note whether Wi-Fi disappeared or stayed connected without internet.
2. Open the router’s status page. Record **System Time** and **Uptime** together. If possible, take a private screenshot.
3. Find **System Log**. Choose all relevant event types and include informational entries so you can see successful reconnections.
4. Save the file locally and open it. Check that it contains entries from the period you need. Avoid **Clear** while you investigate.

| Router interface | Where to save a copy |
| --- | --- |
| ASUS web interface | **System Log → General Log → Save**. Look for `syslog.txt` in downloads. |
| TP-Link web interface with a System menu | **Advanced → System → System Log → Save to Local** |
| Provider app with no export button | Record visible event times or ask support for the connection history. |

[Image: Laptop showing router System Time and Uptime beside a phone clock]

Compare both clocks and time zones before interpreting event times.

## Match router time to the outage

Suppose the internet dropped at 8:12 PM. At 8:30 PM your phone shows the right time, but the router reads 7:30 PM. Start at 7:12 PM in the log if that one-hour difference stayed constant.

| Time clue | How to read it |
| --- | --- |
| Every entry is off by the same amount | Check time zone and daylight saving settings. |
| Dates jump from an old date to today | The router may have synchronized its clock after reconnecting. Follow the event order across the jump. |
| Uptime is only a few minutes | Compare the estimated start time with the [router restart checks](https://routeriphub.com/howto/router-keeps-restarting/). |

ASUS documents that some routers can show May 5 before they synchronize with a time server. A May entry in the middle of a December outage can belong to the same incident.

## Look for the first change

Here’s an illustrative timeline. The wording on your router will vary.

| Time | Event in plain English | What it suggests |
| --- | --- | --- |
| 8:12:04 PM | Ethernet WAN link down | The router lost its physical link to the upstream device. |
| 8:12:21 PM | WAN link up | The link returned. Internet service may still be unavailable. |
| 8:12:27 PM | WAN DHCP lease obtained | The router received an address again. |
| 8:12:31 PM | A webpage loads on the laptop | A separate observation confirms service returned for that device. |

That sequence gives you a reason to check the Ethernet cable and upstream equipment. It doesn’t establish which one failed. A routine successful DHCP renewal by itself tells you even less.

### What if the log shows nothing?

Check the date range and log level. Some routers keep only recent events. If only one room lost Wi-Fi, compare the main router with the [mesh node serving that room](https://routeriphub.com/howto/mesh-wifi-backhaul-optimization/). The main router can keep its WAN connection throughout a local wireless interruption.

[Image: Notebook with blank fields for outage time time zone router model and WAN status]

Record these details privately before preparing a sanitized support excerpt.

### What should I send to support?

Send a short, sanitized excerpt with the outage date, time zone, equipment model, affected devices and WAN link status through the provider’s official support channel. Keep the original file private. Before sharing even with official support, redact public IPs, MAC addresses, hostnames, account details and credentials. Avoid posting the raw log publicly.

## Sources

[ASUS system log, retention and time synchronization](https://www.asus.com/us/support/faq/1044954/) · [ASUS RT-BE96U model manual, System Log](https://dlcdnets.asus.com/pub/ASUS/wireless/RT-BE96U/E22794_RT-BE96U_UM_WEB.pdf?model=RT-BE96U#page=57) · [TP-Link router guide, System Log](https://www.tp-link.com/us/document/111858/)

No hands-on hardware test results are claimed.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources ASUS system-log FAQ and model manual, TP-Link router log documentation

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

- [Get a copy before making changes](https://routeriphub.com/howto/check-router-system-logs/#get-a-copy-before-making-changes)
- [Match router time to the outage](https://routeriphub.com/howto/check-router-system-logs/#match-router-time-to-the-outage)
- [Look for the first change](https://routeriphub.com/howto/check-router-system-logs/#look-for-the-first-change)
- [Sources](https://routeriphub.com/howto/check-router-system-logs/#sources)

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

- [Why Does My Router Show 0.0.0.0 as Its WAN IP? →](https://routeriphub.com/howto/router-wan-ip-0-0-0-0/)
- [How to Fix an IP Address Conflict on Your Home Network →](https://routeriphub.com/howto/fix-ip-address-conflict/)
- [How to Run a Bell Home Hub Speed Test →](https://routeriphub.com/howto/bell-home-hub-speed-test/)
