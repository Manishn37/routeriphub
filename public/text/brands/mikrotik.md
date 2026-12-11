# MikroTik Router Login Directory

Canonical HTML: https://routeriphub.com/brands/mikrotik/

Brand Directory


Latvian networking powerhouse running RouterOS, beloved by network engineers for WireGuard, BGP, and VLAN flexibility on 192.168.88.1.

Standard MikroTik Default Settings

Default IP: **192.168.88.1** • Credentials: **admin / \[empty\]**

Web Domains: router.lan

[Open MikroTik Admin (192.168.88.1) →](http://192.168.88.1)   [Get MikroTik App (WinBox)](https://apps.apple.com/app/mikrotik/id1323064830)

## MikroTik Hardware Models Database

| Model Name | Default IP | Username | Password | Action |
| --- | --- | --- | --- | --- |
| [**MikroTik hEX (RB750Gr3)**](https://routeriphub.com/routers/mikrotik-hex-rb750gr3/) | 192.168.88.1 | admin | \[empty\] | [Setup Sheet →](https://routeriphub.com/routers/mikrotik-hex-rb750gr3/) |
| [**MikroTik hEX S (RB760iGS)**](https://routeriphub.com/routers/mikrotik-hex-s-rb760igs/) | 192.168.88.1 | admin | \[empty\] | [Setup Sheet →](https://routeriphub.com/routers/mikrotik-hex-s-rb760igs/) |
| [**MikroTik hEX PoE (RB960PGS)**](https://routeriphub.com/routers/mikrotik-hex-poe-rb960pgs/) | 192.168.88.1 | admin | \[empty\] | [Setup Sheet →](https://routeriphub.com/routers/mikrotik-hex-poe-rb960pgs/) |
| [**MikroTik hAP ax2 (C52iG-5HaxD2HaxD-TC)**](https://routeriphub.com/routers/mikrotik-hap-ax2/) | 192.168.88.1 | admin | Unique sticker password | [Setup Sheet →](https://routeriphub.com/routers/mikrotik-hap-ax2/) |
| [**MikroTik hAP ax3 (C53UiG+5HPaxD2HPaxD)**](https://routeriphub.com/routers/mikrotik-hap-ax3/) | 192.168.88.1 | admin | Unique sticker password | [Setup Sheet →](https://routeriphub.com/routers/mikrotik-hap-ax3/) |
| [**MikroTik hAP ac2 (RBD52G-5HacD2HnD-TC)**](https://routeriphub.com/routers/mikrotik-hap-ac2/) | 192.168.88.1 | admin | \[empty\] | [Setup Sheet →](https://routeriphub.com/routers/mikrotik-hap-ac2/) |
| [**MikroTik hAP ac3 (RBD53iG-5HacD2HnD)**](https://routeriphub.com/routers/mikrotik-hap-ac3/) | 192.168.88.1 | admin | \[empty\] | [Setup Sheet →](https://routeriphub.com/routers/mikrotik-hap-ac3/) |
| [**MikroTik hAP lite (RB941-2nD)**](https://routeriphub.com/routers/mikrotik-hap-lite/) | 192.168.88.1 | admin | \[empty\] | [Setup Sheet →](https://routeriphub.com/routers/mikrotik-hap-lite/) |
| [**MikroTik RB4011iGS+5HacQ2HnD-IN**](https://routeriphub.com/routers/mikrotik-rb4011/) | 192.168.88.1 | admin | \[empty\] | [Setup Sheet →](https://routeriphub.com/routers/mikrotik-rb4011/) |
| [**MikroTik RB5009UG+S+IN**](https://routeriphub.com/routers/mikrotik-rb5009/) | 192.168.88.1 | admin | \[empty\] | [Setup Sheet →](https://routeriphub.com/routers/mikrotik-rb5009/) |
| [**MikroTik L009UiGS-2HaxD-IN**](https://routeriphub.com/routers/mikrotik-l009uigs/) | 192.168.88.1 | admin | \[empty\] | [Setup Sheet →](https://routeriphub.com/routers/mikrotik-l009uigs/) |
| [**MikroTik CCR2004-16G-2S+**](https://routeriphub.com/routers/mikrotik-ccr2004/) | 192.168.88.1 | admin | \[empty\] | [Setup Sheet →](https://routeriphub.com/routers/mikrotik-ccr2004/) |
| [**MikroTik Chateau 5G ax**](https://routeriphub.com/routers/mikrotik-chateau-5g-ax/) | 192.168.88.1 | admin | Unique sticker password | [Setup Sheet →](https://routeriphub.com/routers/mikrotik-chateau-5g-ax/) |
| [**MikroTik Chateau LTE12**](https://routeriphub.com/routers/mikrotik-chateau-lte12/) | 192.168.88.1 | admin | Unique sticker password | [Setup Sheet →](https://routeriphub.com/routers/mikrotik-chateau-lte12/) |
| [**MikroTik Cloud Router Switch (CRS305-1G-4S+IN)**](https://routeriphub.com/routers/mikrotik-crs305/) | 192.168.88.1 | admin | \[empty\] | [Setup Sheet →](https://routeriphub.com/routers/mikrotik-crs305/) |
| [**MikroTik RouterBOARD 3011UiAS-RM**](https://routeriphub.com/routers/mikrotik-rb3011/) | 192.168.88.1 | admin | \[empty\] | [Setup Sheet →](https://routeriphub.com/routers/mikrotik-rb3011/) |

## MikroTik Login Workflow, Firmware Recovery & Subnet Notes

### Local Web Portal vs. MikroTik App (WinBox)

While the **MikroTik App (WinBox)** handles quick Wi-Fi password updates and device blocking via cloud sync, direct access to `192.168.88.1` or `router.lan` unlocks full LAN DHCP reservations, port forwarding, QoS, and offline emergency recovery when internet connectivity is down.

### Reset & Firmware Recovery

RouterBOARD and hAP hardware supports official **MikroTik Netinstall** recovery over Ether1 when the Reset button is held until the ACT/USR LED stops flashing.

### Avoiding MikroTik IP Collisions Behind ISP Modems

If your ISP modem operates on the same `192.168.88.1` subnet, connecting a MikroTik router to the modem's LAN port triggers an IP collision or forces the router onto a secondary subnet (such as `192.168.0.1` or `10.0.0.1`). Resolve this permanently by setting your ISP gateway to **Bridge / [IP Passthrough](https://routeriphub.com/howto/fiber-ont-bridge-mode-setup/) Mode** or switching the MikroTik unit to **Access Point Mode** before wiring Ethernet.

## MikroTik First-Time Login & Password Checklist

1. **Verify Physical Network Path:** Connect directly to the MikroTik primary LAN port or SSID and temporarily pause VPN tunnels or custom private DNS profiles that intercept local LAN resolution (`router.lan`).
2. **Enter Verified Gateway Credentials:** Open `http://192.168.88.1` in Chrome, Safari, or Firefox and sign in with factory preset `admin / [empty]` unless a randomized password is printed on the chassis sticker.
3. **Inspect Chassis & Port Status Before Resetting:** Confirm the Power, WAN/Internet, and Wi-Fi LEDs are steady. If custom admin credentials were lost, perform a timed hardware reset while powered on and wait 2–3 minutes for DHCP services on `192.168.88.1` to reinitialize.
4. **Use Wired Ethernet Fallback When Unreachable:** If Wi-Fi drops during password updates or gateway pages time out over wireless, plug a laptop directly into LAN Port 1 with a patch cable before browsing to `http://192.168.88.1`.
5. **Harden Firmware & Management Access:** Immediately replace default factory passwords, disable remote WAN administration unless VPN-protected, and check for signed firmware patches inside the web UI or **MikroTik App (WinBox)**.

### Reachability Check for MikroTik Subnets

Test if your computer or smartphone is currently connected to MikroTik's primary gateway (192.168.88.1):

### MikroTik Setup & Configuration Guides

Complete how-to articles for accessing administration consoles, changing SSIDs, and recovering credentials:

[Access MikroTik Settings →](https://routeriphub.com/howto/access-my-router-settings-page/)[Change Wi-Fi Password →](https://routeriphub.com/howto/change-wifi-password/)[Hard Reset Procedure →](https://routeriphub.com/howto/30-second-hard-factory-reset/)[Change Router DNS →](https://routeriphub.com/howto/change-router-dns/)[Guest Wi-Fi Setup →](https://routeriphub.com/howto/guest-wifi-network-setup/)[Two Routers / AP Mode →](https://routeriphub.com/howto/two-routers-access-point-mode/)

### Default Gateway Subnets for MikroTik

Explore dedicated gateway technical sheets and diagnostic consoles for MikroTik routers:

[192.168.88.1 Gateway Hub →](https://routeriphub.com/ip/192-168-88-1/)[192.168.1.1 Standard Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Standard Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Standard Hub →](https://routeriphub.com/ip/10-0-0-1/)[All Gateway IPs →](https://routeriphub.com/ip/)

### Other Leading Router Manufacturers

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[All Brands Directory →](https://routeriphub.com/brands/)[All Router Models →](https://routeriphub.com/routers/)
