# GL.iNet Router Login Directory

Canonical HTML: https://routeriphub.com/brands/gl-inet/

Brand Directory


Pocket travel routers and IoT gateways running OpenWrt with native VPN kill-switches and Tor integration on 192.168.8.1.

Standard GL.iNet Default Settings

Default IP: **192.168.8.1** • Credentials: **root / admin (or set on setup)**

Web Domains: N/A (Direct IP)

[Open GL.iNet Admin (192.168.8.1) →](http://192.168.8.1)   [Get GL.iNet App](https://apps.apple.com/app/gl-inet/id1459424849)

## GL.iNet Hardware Models Database

| Model Name | Default IP | Username | Password | Action |
| --- | --- | --- | --- | --- |
| [**GL.iNet Slate AX (GL-AXT1800)**](https://routeriphub.com/routers/gl-inet-slate-ax-gl-axt1800/) | 192.168.8.1 | root | admin (created on setup) | [Setup Sheet →](https://routeriphub.com/routers/gl-inet-slate-ax-gl-axt1800/) |
| [**GL.iNet Beryl AX (GL-MT3000)**](https://routeriphub.com/routers/gl-inet-beryl-ax-gl-mt3000/) | 192.168.8.1 | root | admin (created on setup) | [Setup Sheet →](https://routeriphub.com/routers/gl-inet-beryl-ax-gl-mt3000/) |
| [**GL.iNet Beryl (GL-MT1300)**](https://routeriphub.com/routers/gl-inet-beryl-gl-mt1300/) | 192.168.8.1 | root | admin (created on setup) | [Setup Sheet →](https://routeriphub.com/routers/gl-inet-beryl-gl-mt1300/) |
| [**GL.iNet Opal (GL-SFT1200)**](https://routeriphub.com/routers/gl-inet-opal-gl-sft1200/) | 192.168.8.1 | root | admin (created on setup) | [Setup Sheet →](https://routeriphub.com/routers/gl-inet-opal-gl-sft1200/) |
| [**GL.iNet Slate (GL-AR750S-Ext)**](https://routeriphub.com/routers/gl-inet-slate-gl-ar750s/) | 192.168.8.1 | root | admin (created on setup) | [Setup Sheet →](https://routeriphub.com/routers/gl-inet-slate-gl-ar750s/) |
| [**GL.iNet Shadow (GL-AR300M16)**](https://routeriphub.com/routers/gl-inet-shadow-gl-ar300m/) | 192.168.8.1 | root | admin (created on setup) | [Setup Sheet →](https://routeriphub.com/routers/gl-inet-shadow-gl-ar300m/) |
| [**GL.iNet Flint (GL-AX1800)**](https://routeriphub.com/routers/gl-inet-flint-gl-ax1800/) | 192.168.8.1 | root | admin (created on setup) | [Setup Sheet →](https://routeriphub.com/routers/gl-inet-flint-gl-ax1800/) |
| [**GL.iNet Flint 2 (GL-MT6000)**](https://routeriphub.com/routers/gl-inet-flint-2-gl-mt6000/) | 192.168.8.1 | root | admin (created on setup) | [Setup Sheet →](https://routeriphub.com/routers/gl-inet-flint-2-gl-mt6000/) |
| [**GL.iNet Spitz AX (GL-X3000)**](https://routeriphub.com/routers/gl-inet-spitz-ax-gl-x3000/) | 192.168.8.1 | root | admin (created on setup) | [Setup Sheet →](https://routeriphub.com/routers/gl-inet-spitz-ax-gl-x3000/) |
| [**GL.iNet Mudi (GL-E750)**](https://routeriphub.com/routers/gl-inet-mudi-gl-e750/) | 192.168.8.1 | root | admin (created on setup) | [Setup Sheet →](https://routeriphub.com/routers/gl-inet-mudi-gl-e750/) |

## GL.iNet Login Workflow, Firmware Recovery & Subnet Notes

### Local Web Portal vs. GL.iNet App

While the **GL.iNet App** handles quick Wi-Fi password updates and device blocking via cloud sync, direct access to `192.168.8.1` or `N/A (Direct IP)` unlocks full LAN DHCP reservations, port forwarding, QoS, and offline emergency recovery when internet connectivity is down.

### Reset & Firmware Recovery

GL.iNet OpenWrt travel routers expose a clean U-Boot web failsafe UI at `192.168.1.1` when powered on while holding the Reset button for 5 seconds until the LED blinks rapidly.

### Avoiding GL.iNet IP Collisions Behind ISP Modems

If your ISP modem operates on the same `192.168.8.1` subnet, connecting a GL.iNet router to the modem's LAN port triggers an IP collision or forces the router onto a secondary subnet (such as `192.168.0.1` or `10.0.0.1`). Resolve this permanently by setting your ISP gateway to **Bridge / [IP Passthrough](https://routeriphub.com/howto/fiber-ont-bridge-mode-setup/) Mode** or switching the GL.iNet unit to **Access Point Mode** before wiring Ethernet.

## GL.iNet First-Time Login & Password Checklist

1. **Verify Physical Network Path:** Connect directly to the GL.iNet primary LAN port or SSID and temporarily pause VPN tunnels or custom private DNS profiles that intercept local LAN resolution (`N/A (Direct IP)`).
2. **Enter Verified Gateway Credentials:** Open `http://192.168.8.1` in Chrome, Safari, or Firefox and sign in with factory preset `root / admin (or set on setup)` unless a randomized password is printed on the chassis sticker.
3. **Inspect Chassis & Port Status Before Resetting:** Confirm the Power, WAN/Internet, and Wi-Fi LEDs are steady. If custom admin credentials were lost, perform a timed hardware reset while powered on and wait 2–3 minutes for DHCP services on `192.168.8.1` to reinitialize.
4. **Use Wired Ethernet Fallback When Unreachable:** If Wi-Fi drops during password updates or gateway pages time out over wireless, plug a laptop directly into LAN Port 1 with a patch cable before browsing to `http://192.168.8.1`.
5. **Harden Firmware & Management Access:** Immediately replace default factory passwords, disable remote WAN administration unless VPN-protected, and check for signed firmware patches inside the web UI or **GL.iNet App**. Check the [four older GL.iNet models affected by the December security alerts](https://routeriphub.com/howto/gl-inet-cve-2026-160464-160465/).

### Reachability Check for GL.iNet Subnets

Test if your computer or smartphone is currently connected to GL.iNet's primary gateway (192.168.8.1):

### GL.iNet Setup & Configuration Guides

Complete how-to articles for accessing administration consoles, changing SSIDs, and recovering credentials:

[Access GL.iNet Settings →](https://routeriphub.com/howto/access-my-router-settings-page/)[Change Wi-Fi Password →](https://routeriphub.com/howto/change-wifi-password/)[Hard Reset Procedure →](https://routeriphub.com/howto/30-second-hard-factory-reset/)[Change Router DNS →](https://routeriphub.com/howto/change-router-dns/)[Guest Wi-Fi Setup →](https://routeriphub.com/howto/guest-wifi-network-setup/)[Two Routers / AP Mode →](https://routeriphub.com/howto/two-routers-access-point-mode/)

### Default Gateway Subnets for GL.iNet

Explore dedicated gateway technical sheets and diagnostic consoles for GL.iNet routers:

[192.168.8.1 Gateway Hub →](https://routeriphub.com/ip/192-168-8-1/)[192.168.1.1 Standard Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Standard Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Standard Hub →](https://routeriphub.com/ip/10-0-0-1/)[All Gateway IPs →](https://routeriphub.com/ip/)

### Other Leading Router Manufacturers

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[All Brands Directory →](https://routeriphub.com/brands/)[All Router Models →](https://routeriphub.com/routers/)
