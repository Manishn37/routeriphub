# Ubiquiti Router Login Directory

Canonical HTML: https://routeriphub.com/brands/ubiquiti/

Brand Directory


Enterprise-grade prosumer SDN platform spanning UniFi Dream Machines, Cloud Gateways, and AmpliFi mesh routers.

Standard Ubiquiti Default Settings

Default IP: **192.168.1.1** • Credentials: **UI Account / root**

Web Domains: unifi.ui.com, amplifi.lan

[Open Ubiquiti Admin (192.168.1.1) →](http://192.168.1.1)   [Get UniFi Network App](https://apps.apple.com/app/unifi-network/id1057750338)

## Ubiquiti Hardware Models Database

| Model Name | Default IP | Username | Password | Action |
| --- | --- | --- | --- | --- |
| [**Ubiquiti UniFi Dream Machine Pro (UDM-Pro)**](https://routeriphub.com/routers/ubiquiti-unifi-dream-machine-pro/) | 192.168.1.1 | UI Account / root | UI Account / root | [Setup Sheet →](https://routeriphub.com/routers/ubiquiti-unifi-dream-machine-pro/) |
| [**Ubiquiti UniFi Dream Machine Special Edition (UDM-SE)**](https://routeriphub.com/routers/ubiquiti-unifi-dream-machine-se/) | 192.168.1.1 | UI Account / root | UI Account / root | [Setup Sheet →](https://routeriphub.com/routers/ubiquiti-unifi-dream-machine-se/) |
| [**Ubiquiti UniFi Dream Machine (UDM)**](https://routeriphub.com/routers/ubiquiti-unifi-dream-machine/) | 192.168.1.1 | UI Account / root | UI Account / root | [Setup Sheet →](https://routeriphub.com/routers/ubiquiti-unifi-dream-machine/) |
| [**Ubiquiti UniFi Dream Router (UDR)**](https://routeriphub.com/routers/ubiquiti-unifi-dream-router/) | 192.168.1.1 | UI Account / root | UI Account / root | [Setup Sheet →](https://routeriphub.com/routers/ubiquiti-unifi-dream-router/) |
| [**Ubiquiti UniFi Cloud Gateway Ultra (UCG-Ultra)**](https://routeriphub.com/routers/ubiquiti-unifi-cloud-gateway-ultra/) | 192.168.1.1 | UI Account / root | UI Account / root | [Setup Sheet →](https://routeriphub.com/routers/ubiquiti-unifi-cloud-gateway-ultra/) |
| [**Ubiquiti UniFi Cloud Gateway Max (UCG-Max)**](https://routeriphub.com/routers/ubiquiti-unifi-cloud-gateway-max/) | 192.168.1.1 | UI Account / root | UI Account / root | [Setup Sheet →](https://routeriphub.com/routers/ubiquiti-unifi-cloud-gateway-max/) |
| [**Ubiquiti UniFi Express (UX)**](https://routeriphub.com/routers/ubiquiti-unifi-express/) | 192.168.1.1 | UI Account / root | UI Account / root | [Setup Sheet →](https://routeriphub.com/routers/ubiquiti-unifi-express/) |
| [**Ubiquiti UniFi Security Gateway (USG-3P)**](https://routeriphub.com/routers/ubiquiti-unifi-security-gateway/) | 192.168.1.1 | root | ubnt | [Setup Sheet →](https://routeriphub.com/routers/ubiquiti-unifi-security-gateway/) |
| [**Ubiquiti UniFi Security Gateway Pro (USG-PRO-4)**](https://routeriphub.com/routers/ubiquiti-unifi-security-gateway-pro/) | 192.168.1.1 | root | ubnt | [Setup Sheet →](https://routeriphub.com/routers/ubiquiti-unifi-security-gateway-pro/) |
| [**Ubiquiti UniFi Dream Wall (UDW)**](https://routeriphub.com/routers/ubiquiti-unifi-dream-wall/) | 192.168.1.1 | UI Account / root | UI Account / root | [Setup Sheet →](https://routeriphub.com/routers/ubiquiti-unifi-dream-wall/) |
| [**Ubiquiti EdgeRouter X (ER-X)**](https://routeriphub.com/routers/ubiquiti-edgerouter-x/) | 192.168.1.1 | ubnt | ubnt | [Setup Sheet →](https://routeriphub.com/routers/ubiquiti-edgerouter-x/) |
| [**Ubiquiti EdgeRouter X SFP (ER-X-SFP)**](https://routeriphub.com/routers/ubiquiti-edgerouter-x-sfp/) | 192.168.1.1 | ubnt | ubnt | [Setup Sheet →](https://routeriphub.com/routers/ubiquiti-edgerouter-x-sfp/) |
| [**Ubiquiti EdgeRouter 4 (ER-4)**](https://routeriphub.com/routers/ubiquiti-edgerouter-4/) | 192.168.1.1 | ubnt | ubnt | [Setup Sheet →](https://routeriphub.com/routers/ubiquiti-edgerouter-4/) |
| [**Ubiquiti EdgeRouter 6P (ER-6P)**](https://routeriphub.com/routers/ubiquiti-edgerouter-6p/) | 192.168.1.1 | ubnt | ubnt | [Setup Sheet →](https://routeriphub.com/routers/ubiquiti-edgerouter-6p/) |
| [**Ubiquiti EdgeRouter 12 (ER-12)**](https://routeriphub.com/routers/ubiquiti-edgerouter-12/) | 192.168.1.1 | ubnt | ubnt | [Setup Sheet →](https://routeriphub.com/routers/ubiquiti-edgerouter-12/) |
| [**Ubiquiti EdgeRouter Infinity (ER-8-XG)**](https://routeriphub.com/routers/ubiquiti-edgerouter-infinity/) | 192.168.1.1 | ubnt | ubnt | [Setup Sheet →](https://routeriphub.com/routers/ubiquiti-edgerouter-infinity/) |
| [**Ubiquiti AmpliFi Alien (AFi-ALN)**](https://routeriphub.com/routers/ubiquiti-amplifi-alien/) | 192.168.112.1 | admin | admin | [Setup Sheet →](https://routeriphub.com/routers/ubiquiti-amplifi-alien/) |
| [**Ubiquiti AmpliFi HD (AFi-R)**](https://routeriphub.com/routers/ubiquiti-amplifi-hd/) | 192.168.112.1 | admin | admin | [Setup Sheet →](https://routeriphub.com/routers/ubiquiti-amplifi-hd/) |

## Ubiquiti Login Workflow, Firmware Recovery & Subnet Notes

### Local Web Portal vs. UniFi Network App

While the **UniFi Network App** handles quick Wi-Fi password updates and device blocking via cloud sync, direct access to `192.168.1.1` or `unifi.ui.com, amplifi.lan` unlocks full LAN DHCP reservations, port forwarding, QoS, and offline emergency recovery when internet connectivity is down.

### Reset & Firmware Recovery

Ubiquiti EdgeRouter and UniFi gateways drop into TFTP Recovery Mode at `192.168.1.20` (hold Reset while connecting power until LEDs cycle alternately) or recover via UniFi OS SSH.

### Avoiding Ubiquiti IP Collisions Behind ISP Modems

If your ISP modem operates on the same `192.168.1.1` subnet, connecting a Ubiquiti router to the modem's LAN port triggers an IP collision or forces the router onto a secondary subnet (such as `192.168.0.1` or `10.0.0.1`). Resolve this permanently by setting your ISP gateway to **Bridge / [IP Passthrough](https://routeriphub.com/howto/fiber-ont-bridge-mode-setup/) Mode** or switching the Ubiquiti unit to **Access Point Mode** before wiring Ethernet.

## Ubiquiti First-Time Login & Password Checklist

1. **Verify Physical Network Path:** Connect directly to the Ubiquiti primary LAN port or SSID and temporarily pause VPN tunnels or custom private DNS profiles that intercept local LAN resolution (`unifi.ui.com, amplifi.lan`).
2. **Enter Verified Gateway Credentials:** Open `http://192.168.1.1` in Chrome, Safari, or Firefox and sign in with factory preset `UI Account / root` unless a randomized password is printed on the chassis sticker.
3. **Inspect Chassis & Port Status Before Resetting:** Confirm the Power, WAN/Internet, and Wi-Fi LEDs are steady. If custom admin credentials were lost, perform a timed hardware reset while powered on and wait 2–3 minutes for DHCP services on `192.168.1.1` to reinitialize.
4. **Use Wired Ethernet Fallback When Unreachable:** If Wi-Fi drops during password updates or gateway pages time out over wireless, plug a laptop directly into LAN Port 1 with a patch cable before browsing to `http://192.168.1.1`.
5. **Harden Firmware & Management Access:** Immediately replace default factory passwords, disable remote WAN administration unless VPN-protected, and check for signed firmware patches inside the web UI or **UniFi Network App**.

### Reachability Check for Ubiquiti Subnets

Test if your computer or smartphone is currently connected to Ubiquiti's primary gateway (192.168.1.1):

### Ubiquiti Setup & Configuration Guides

Complete how-to articles for accessing administration consoles, changing SSIDs, and recovering credentials:

[Access Ubiquiti Settings →](https://routeriphub.com/howto/access-my-router-settings-page/)[Change Wi-Fi Password →](https://routeriphub.com/howto/change-wifi-password/)[Hard Reset Procedure →](https://routeriphub.com/howto/30-second-hard-factory-reset/)[Why 192.168.1.1 Fails →](https://routeriphub.com/howto/why-is-192-168-1-1-not-working/)[Change Router DNS →](https://routeriphub.com/howto/change-router-dns/)[Guest Wi-Fi Setup →](https://routeriphub.com/howto/guest-wifi-network-setup/)[Two Routers / AP Mode →](https://routeriphub.com/howto/two-routers-access-point-mode/)

### Default Gateway Subnets for Ubiquiti

Explore dedicated gateway technical sheets and diagnostic consoles for Ubiquiti routers:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Standard Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Standard Hub →](https://routeriphub.com/ip/10-0-0-1/)[All Gateway IPs →](https://routeriphub.com/ip/)

### Other Leading Router Manufacturers

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[All Brands Directory →](https://routeriphub.com/brands/)[All Router Models →](https://routeriphub.com/routers/)
