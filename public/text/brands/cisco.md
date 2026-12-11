# Cisco Router Login Directory

Canonical HTML: https://routeriphub.com/brands/cisco/

Brand Directory


The global standard for enterprise routing and switching, including Cisco RV Small Business series and Catalyst managed switches.

Standard Cisco Default Settings

Default IP: **192.168.1.1, 192.168.1.254, 10.0.0.1** • Credentials: **cisco / cisco (or admin / admin)**

Web Domains: N/A (IP access or Cisco Business Dashboard)

[Open Cisco Admin (192.168.1.1) →](http://192.168.1.1)   [Get Cisco Business App](https://apps.apple.com/app/cisco-business-dashboard/id1453229871)

## Cisco Hardware Models Database

| Model Name | Default IP | Username | Password | Action |
| --- | --- | --- | --- | --- |
| [**Cisco Business RV340**](https://routeriphub.com/routers/cisco-business-rv340/) | 192.168.1.1 | cisco | cisco | [Setup Sheet →](https://routeriphub.com/routers/cisco-business-rv340/) |
| [**Cisco Business RV345**](https://routeriphub.com/routers/cisco-business-rv345/) | 192.168.1.1 | cisco | cisco | [Setup Sheet →](https://routeriphub.com/routers/cisco-business-rv345/) |
| [**Cisco Business RV260**](https://routeriphub.com/routers/cisco-business-rv260/) | 192.168.1.1 | cisco | cisco | [Setup Sheet →](https://routeriphub.com/routers/cisco-business-rv260/) |
| [**Cisco Business RV160**](https://routeriphub.com/routers/cisco-business-rv160/) | 192.168.1.1 | cisco | cisco | [Setup Sheet →](https://routeriphub.com/routers/cisco-business-rv160/) |
| [**Cisco Business RV130**](https://routeriphub.com/routers/cisco-business-rv130/) | 192.168.1.1 | cisco | cisco | [Setup Sheet →](https://routeriphub.com/routers/cisco-business-rv130/) |
| [**Cisco Business RV042**](https://routeriphub.com/routers/cisco-business-rv042/) | 192.168.1.1 | admin | admin | [Setup Sheet →](https://routeriphub.com/routers/cisco-business-rv042/) |
| [**Cisco Meraki Go GX20**](https://routeriphub.com/routers/cisco-meraki-go-gx20/) | [192.168.128.1](https://routeriphub.com/ip/192-168-128-1/) | admin (Meraki Account) | admin | [Setup Sheet →](https://routeriphub.com/routers/cisco-meraki-go-gx20/) |
| [**Cisco Meraki Go GX50**](https://routeriphub.com/routers/cisco-meraki-go-gx50/) | 192.168.128.1 | admin (Meraki Account) | admin | [Setup Sheet →](https://routeriphub.com/routers/cisco-meraki-go-gx50/) |
| [**Cisco Catalyst 1000-8T-2G-L**](https://routeriphub.com/routers/cisco-catalyst-1000/) | 192.168.1.254 | cisco | cisco | [Setup Sheet →](https://routeriphub.com/routers/cisco-catalyst-1000/) |
| [**Cisco ISR 1100 (C1111-8P)**](https://routeriphub.com/routers/cisco-isr-1100/) | 192.168.1.1 | cisco | cisco | [Setup Sheet →](https://routeriphub.com/routers/cisco-isr-1100/) |
| [**Cisco ISR 4331**](https://routeriphub.com/routers/cisco-isr-4331/) | 10.0.0.1 | cisco | cisco | [Setup Sheet →](https://routeriphub.com/routers/cisco-isr-4331/) |
| [**Cisco C921-4P**](https://routeriphub.com/routers/cisco-c921-4p/) | 192.168.1.1 | cisco | cisco | [Setup Sheet →](https://routeriphub.com/routers/cisco-c921-4p/) |

## Cisco Login Workflow, Firmware Recovery & Subnet Notes

### Local Web Portal vs. Cisco Business App

While the **Cisco Business App** handles quick Wi-Fi password updates and device blocking via cloud sync, direct access to `192.168.1.1, 192.168.1.254, 10.0.0.1` or `N/A (IP access or Cisco Business Dashboard)` unlocks full LAN DHCP reservations, port forwarding, QoS, and offline emergency recovery when internet connectivity is down.

### Reset & Firmware Recovery

Cisco Small Business RV routers use HTTP/TFTP recovery or dual-image rollback inside Administration › File Management; enterprise Catalyst/ISR lines recover via console serial ROMMON.

### Avoiding Cisco IP Collisions Behind ISP Modems

If your ISP modem operates on the same `192.168.1.1` subnet, connecting a Cisco router to the modem's LAN port triggers an IP collision or forces the router onto a secondary subnet (such as `192.168.0.1` or `10.0.0.1`). Resolve this permanently by setting your ISP gateway to **Bridge / [IP Passthrough](https://routeriphub.com/howto/fiber-ont-bridge-mode-setup/) Mode** or switching the Cisco unit to **Access Point Mode** before wiring Ethernet.

## Cisco First-Time Login & Password Checklist

1. **Verify Physical Network Path:** Connect directly to the Cisco primary LAN port or SSID and temporarily pause VPN tunnels or custom private DNS profiles that intercept local LAN resolution (`N/A (IP access or Cisco Business Dashboard)`).
2. **Enter Verified Gateway Credentials:** Open `http://192.168.1.1` in Chrome, Safari, or Firefox and sign in with factory preset `cisco / cisco (or admin / admin)` unless a randomized password is printed on the chassis sticker.
3. **Inspect Chassis & Port Status Before Resetting:** Confirm the Power, WAN/Internet, and Wi-Fi LEDs are steady. If custom admin credentials were lost, perform a timed hardware reset while powered on and wait 2–3 minutes for DHCP services on `192.168.1.1, 192.168.1.254, 10.0.0.1` to reinitialize.
4. **Use Wired Ethernet Fallback When Unreachable:** If Wi-Fi drops during password updates or gateway pages time out over wireless, plug a laptop directly into LAN Port 1 with a patch cable before browsing to `http://192.168.1.1`.
5. **Harden Firmware & Management Access:** Immediately replace default factory passwords, disable remote WAN administration unless VPN-protected, and check for signed firmware patches inside the web UI or **Cisco Business App**.

### Reachability Check for Cisco Subnets

Test if your computer or smartphone is currently connected to Cisco's primary gateway (192.168.1.1):

### Cisco Setup & Configuration Guides

Complete how-to articles for accessing administration consoles, changing SSIDs, and recovering credentials:

[Access Cisco Settings →](https://routeriphub.com/howto/access-my-router-settings-page/)[Change Wi-Fi Password →](https://routeriphub.com/howto/change-wifi-password/)[Hard Reset Procedure →](https://routeriphub.com/howto/30-second-hard-factory-reset/)[Why 192.168.1.1 Fails →](https://routeriphub.com/howto/why-is-192-168-1-1-not-working/)[BT Hub Manager Fix →](https://routeriphub.com/howto/why-cant-i-access-my-bt-hub-manager/)[Change Router DNS →](https://routeriphub.com/howto/change-router-dns/)[Guest Wi-Fi Setup →](https://routeriphub.com/howto/guest-wifi-network-setup/)[Two Routers / AP Mode →](https://routeriphub.com/howto/two-routers-access-point-mode/)

### Default Gateway Subnets for Cisco

Explore dedicated gateway technical sheets and diagnostic consoles for Cisco routers:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.0.1 Standard Hub →](https://routeriphub.com/ip/192-168-0-1/)[All Gateway IPs →](https://routeriphub.com/ip/)

### Other Leading Router Manufacturers

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brands Directory →](https://routeriphub.com/brands/)[All Router Models →](https://routeriphub.com/routers/)
