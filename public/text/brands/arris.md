# Arris Router Login Directory

Canonical HTML: https://routeriphub.com/brands/arris/

Brand Directory


Dominant DOCSIS cable modem and gateway manufacturer behind the SURFboard SB8200 and G36 series.

Standard Arris Default Settings

Default IP: **192.168.0.1, 192.168.100.1** • Credentials: **admin / password**

Web Domains: N/A (Direct IP)

[Open Arris Admin (192.168.0.1) →](http://192.168.0.1)   [Get SURFboard Central App](https://apps.apple.com/app/surfboard-central/id1454519659)

## Arris Hardware Models Database

| Model Name | Default IP | Username | Password | Action |
| --- | --- | --- | --- | --- |
| [**Arris SURFboard G54**](https://routeriphub.com/routers/arris-surfboard-g54/) | 192.168.0.1 | admin | password | [Setup Sheet →](https://routeriphub.com/routers/arris-surfboard-g54/) |
| [**Arris SURFboard G36**](https://routeriphub.com/routers/arris-surfboard-g36/) | 192.168.0.1 | admin | password | [Setup Sheet →](https://routeriphub.com/routers/arris-surfboard-g36/) |
| [**Arris SURFboard G34**](https://routeriphub.com/routers/arris-surfboard-g34/) | 192.168.0.1 | admin | password | [Setup Sheet →](https://routeriphub.com/routers/arris-surfboard-g34/) |
| [**Arris SURFboard SBG8300**](https://routeriphub.com/routers/arris-surfboard-sbg8300/) | 192.168.0.1 | admin | password | [Setup Sheet →](https://routeriphub.com/routers/arris-surfboard-sbg8300/) |
| [**Arris SURFboard SBG7600AC2**](https://routeriphub.com/routers/arris-surfboard-sbg7600ac2/) | 192.168.0.1 | admin | password | [Setup Sheet →](https://routeriphub.com/routers/arris-surfboard-sbg7600ac2/) |
| [**Arris SURFboard SBG7400AC2**](https://routeriphub.com/routers/arris-surfboard-sbg7400ac2/) | 192.168.0.1 | admin | password | [Setup Sheet →](https://routeriphub.com/routers/arris-surfboard-sbg7400ac2/) |
| [**Arris SURFboard SBG6900-AC**](https://routeriphub.com/routers/arris-surfboard-sbg6900-ac/) | 192.168.0.1 | admin | password | [Setup Sheet →](https://routeriphub.com/routers/arris-surfboard-sbg6900-ac/) |
| [**Arris SURFboard SBG10**](https://routeriphub.com/routers/arris-surfboard-sbg10/) | 192.168.0.1 | admin | password | [Setup Sheet →](https://routeriphub.com/routers/arris-surfboard-sbg10/) |
| [**Arris NVG589**](https://routeriphub.com/routers/arris-nvg589/) | 192.168.1.254 | admin | Sticker password | [Setup Sheet →](https://routeriphub.com/routers/arris-nvg589/) |
| [**Arris BGW210-700**](https://routeriphub.com/routers/arris-bgw210-700/) | 192.168.1.254 | admin | Sticker Access Code | [Setup Sheet →](https://routeriphub.com/routers/arris-bgw210-700/) |

## Arris Login Workflow, Firmware Recovery & Subnet Notes

### Local Web Portal vs. SURFboard Central App

While the **SURFboard Central App** handles quick Wi-Fi password updates and device blocking via cloud sync, direct access to `192.168.0.1, 192.168.100.1` or `N/A (Direct IP)` unlocks full LAN DHCP reservations, port forwarding, QoS, and offline emergency recovery when internet connectivity is down.

### Reset & Firmware Recovery

DOCSIS SURFboard modems pull ISP configuration files automatically on coax boot; holding Reset for 15 seconds wipes local Wi-Fi/admin customizations while retaining carrier DOCSIS provisioning.

### Avoiding Arris IP Collisions Behind ISP Modems

If your ISP modem operates on the same `192.168.0.1` subnet, connecting a Arris router to the modem's LAN port triggers an IP collision or forces the router onto a secondary subnet (such as `192.168.0.1` or `10.0.0.1`). Resolve this permanently by setting your ISP gateway to **Bridge / [IP Passthrough](https://routeriphub.com/howto/fiber-ont-bridge-mode-setup/) Mode** or switching the Arris unit to **Access Point Mode** before wiring Ethernet.

## Arris First-Time Login & Password Checklist

1. **Verify Physical Network Path:** Connect directly to the Arris primary LAN port or SSID and temporarily pause VPN tunnels or custom private DNS profiles that intercept local LAN resolution (`N/A (Direct IP)`).
2. **Enter Verified Gateway Credentials:** Open `http://192.168.0.1` in Chrome, Safari, or Firefox and sign in with factory preset `admin / password` unless a randomized password is printed on the chassis sticker.
3. **Inspect Chassis & Port Status Before Resetting:** Confirm the Power, WAN/Internet, and Wi-Fi LEDs are steady. If custom admin credentials were lost, perform a timed hardware reset while powered on and wait 2–3 minutes for DHCP services on `192.168.0.1, 192.168.100.1` to reinitialize.
4. **Use Wired Ethernet Fallback When Unreachable:** If Wi-Fi drops during password updates or gateway pages time out over wireless, plug a laptop directly into LAN Port 1 with a patch cable before browsing to `http://192.168.0.1`.
5. **Harden Firmware & Management Access:** Immediately replace default factory passwords, disable remote WAN administration unless VPN-protected, and check for signed firmware patches inside the web UI or **SURFboard Central App**.

### Reachability Check for Arris Subnets

Test if your computer or smartphone is currently connected to Arris's primary gateway (192.168.0.1):

### Arris Setup & Configuration Guides

Complete how-to articles for accessing administration consoles, changing SSIDs, and recovering credentials:

[Access Arris Settings →](https://routeriphub.com/howto/access-my-router-settings-page/)[Change Wi-Fi Password →](https://routeriphub.com/howto/change-wifi-password/)[Hard Reset Procedure →](https://routeriphub.com/howto/30-second-hard-factory-reset/)[Why 192.168.1.1 Fails →](https://routeriphub.com/howto/why-is-192-168-1-1-not-working/)[Change Router DNS →](https://routeriphub.com/howto/change-router-dns/)[Guest Wi-Fi Setup →](https://routeriphub.com/howto/guest-wifi-network-setup/)[Two Routers / AP Mode →](https://routeriphub.com/howto/two-routers-access-point-mode/)

### Default Gateway Subnets for Arris

Explore dedicated gateway technical sheets and diagnostic consoles for Arris routers:

[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[192.168.100.1 Gateway Hub →](https://routeriphub.com/ip/192-168-100-1/)[192.168.1.1 Standard Hub →](https://routeriphub.com/ip/192-168-1-1/)[10.0.0.1 Standard Hub →](https://routeriphub.com/ip/10-0-0-1/)[All Gateway IPs →](https://routeriphub.com/ip/)

### Other Leading Router Manufacturers

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[All Brands Directory →](https://routeriphub.com/brands/)[All Router Models →](https://routeriphub.com/routers/)
