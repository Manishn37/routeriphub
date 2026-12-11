# Synology Router Login Directory

Canonical HTML: https://routeriphub.com/brands/synology/

Brand Directory


Makers of the acclaimed SRM operating system, delivering enterprise security, VLAN isolation, and traffic analysis for homes.

Standard Synology Default Settings

Default IP: **192.168.1.1** • Credentials: **admin / set on setup**

Web Domains: router.synology.com

[Open Synology Admin (192.168.1.1) →](http://192.168.1.1)   [Get DS router App](https://apps.apple.com/app/ds-router/id854964653)

## Synology Hardware Models Database

| Model Name | Default IP | Username | Password | Action |
| --- | --- | --- | --- | --- |
| [**Synology RT6600ax**](https://routeriphub.com/routers/synology-rt6600ax/) | 192.168.1.1 | admin (created on setup) | admin (created on setup) | [Setup Sheet →](https://routeriphub.com/routers/synology-rt6600ax/) |
| [**Synology RT2600ac**](https://routeriphub.com/routers/synology-rt2600ac/) | 192.168.1.1 | admin (created on setup) | admin (created on setup) | [Setup Sheet →](https://routeriphub.com/routers/synology-rt2600ac/) |
| [**Synology WRX560**](https://routeriphub.com/routers/synology-wrx560/) | 192.168.1.1 | admin (created on setup) | admin (created on setup) | [Setup Sheet →](https://routeriphub.com/routers/synology-wrx560/) |
| [**Synology MR2200ac**](https://routeriphub.com/routers/synology-mr2200ac/) | 192.168.1.1 | admin (created on setup) | admin (created on setup) | [Setup Sheet →](https://routeriphub.com/routers/synology-mr2200ac/) |
| [**Synology RT1900ac**](https://routeriphub.com/routers/synology-rt1900ac/) | 192.168.1.1 | admin | admin | [Setup Sheet →](https://routeriphub.com/routers/synology-rt1900ac/) |
| [**Synology DS-Gateway**](https://routeriphub.com/routers/synology-ds-gateway/) | 192.168.1.1 | admin | admin | [Setup Sheet →](https://routeriphub.com/routers/synology-ds-gateway/) |

## Synology Login Workflow, Firmware Recovery & Subnet Notes

### Local Web Portal vs. DS router App

While the **DS router App** handles quick Wi-Fi password updates and device blocking via cloud sync, direct access to `192.168.1.1` or `router.synology.com` unlocks full LAN DHCP reservations, port forwarding, QoS, and offline emergency recovery when internet connectivity is down.

### Reset & Firmware Recovery

Synology SRM supports dual-stage soft/hard reset: hold Reset for 4 seconds to clear only the admin password and network IP back to DHCP/192.168.1.1 without wiping SRM packages.

### Avoiding Synology IP Collisions Behind ISP Modems

If your ISP modem operates on the same `192.168.1.1` subnet, connecting a Synology router to the modem's LAN port triggers an IP collision or forces the router onto a secondary subnet (such as `192.168.0.1` or `10.0.0.1`). Resolve this permanently by setting your ISP gateway to **Bridge / [IP Passthrough](https://routeriphub.com/howto/fiber-ont-bridge-mode-setup/) Mode** or switching the Synology unit to **Access Point Mode** before wiring Ethernet.

## Synology First-Time Login & Password Checklist

1. **Verify Physical Network Path:** Connect directly to the Synology primary LAN port or SSID and temporarily pause VPN tunnels or custom private DNS profiles that intercept local LAN resolution (`router.synology.com`).
2. **Enter Verified Gateway Credentials:** Open `http://192.168.1.1` in Chrome, Safari, or Firefox and sign in with factory preset `admin / set on setup` unless a randomized password is printed on the chassis sticker.
3. **Inspect Chassis & Port Status Before Resetting:** Confirm the Power, WAN/Internet, and Wi-Fi LEDs are steady. If custom admin credentials were lost, perform a timed hardware reset while powered on and wait 2–3 minutes for DHCP services on `192.168.1.1` to reinitialize.
4. **Use Wired Ethernet Fallback When Unreachable:** If Wi-Fi drops during password updates or gateway pages time out over wireless, plug a laptop directly into LAN Port 1 with a patch cable before browsing to `http://192.168.1.1`.
5. **Harden Firmware & Management Access:** Immediately replace default factory passwords, disable remote WAN administration unless VPN-protected, and check for signed firmware patches inside the web UI or **DS router App**.

### Reachability Check for Synology Subnets

Test if your computer or smartphone is currently connected to Synology's primary gateway (192.168.1.1):

### Synology Setup & Configuration Guides

Complete how-to articles for accessing administration consoles, changing SSIDs, and recovering credentials:

[Access Synology Settings →](https://routeriphub.com/howto/access-my-router-settings-page/)[Change Wi-Fi Password →](https://routeriphub.com/howto/change-wifi-password/)[Hard Reset Procedure →](https://routeriphub.com/howto/30-second-hard-factory-reset/)[Why 192.168.1.1 Fails →](https://routeriphub.com/howto/why-is-192-168-1-1-not-working/)[Change Router DNS →](https://routeriphub.com/howto/change-router-dns/)[Guest Wi-Fi Setup →](https://routeriphub.com/howto/guest-wifi-network-setup/)[Two Routers / AP Mode →](https://routeriphub.com/howto/two-routers-access-point-mode/)

### Default Gateway Subnets for Synology

Explore dedicated gateway technical sheets and diagnostic consoles for Synology routers:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Standard Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Standard Hub →](https://routeriphub.com/ip/10-0-0-1/)[All Gateway IPs →](https://routeriphub.com/ip/)

### Other Leading Router Manufacturers

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[All Brands Directory →](https://routeriphub.com/brands/)[All Router Models →](https://routeriphub.com/routers/)
