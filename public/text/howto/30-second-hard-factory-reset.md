# How to Perform a Clean Router Hard Factory Reset

Canonical HTML: https://routeriphub.com/howto/30-second-hard-factory-reset/

Resets & Recovery 4 min read • [All Setup Guides](https://routeriphub.com/howto/)


If you forgot a custom administrator password or misconfigured bridge/firewall rules caused a total lockout, a factory reset returns the hardware to its out-of-the-box configuration so sticker defaults work again.

## Checklist Before Pressing Reset

A hard factory reset erases everything stored in NVRAM: custom Wi-Fi SSIDs, guest networks, static DHCP reservations, port forwarding rules, VPN keys, and ISP PPPoE or VLAN 201 authentication details. Before resetting, confirm you are simply locked out due to credentials—not a wrong gateway IP ([check your gateway IP first](https://routeriphub.com/find-router-ip/)).

## Step-by-Step Reset Procedure

- **Locate the Reset Button:** Look for a small recessed pinhole labeled *Reset* on the rear port panel or bottom chassis sticker.
- **Keep Power Connected:** Ensure the router is plugged into wall power and fully booted (usually 90 seconds after power-on).
- **Depress with Paperclip:** Insert an unfolded paperclip or SIM ejector pin straight into the hole until you feel the internal micro-switch click.
- **Hold for Model-Specific Timing:** Hold the button down continuously for **10 to 15 seconds** (older DD-WRT hardware may require the classic 30-30-30 cycle) until all front status LEDs flash simultaneously or blink amber.
- **Release and Wait:** Release the pin without unplugging power. Wait 2 to 3 full minutes for DHCP and Wi-Fi radios to initialize before connecting.

## What Happens After Reboot?

After rebooting, the original factory SSID and passphrase printed on the router’s chassis sticker become active again, and you can sign in to its [default management address](https://routeriphub.com/howto/access-my-router-settings-page/) using the printed preset username and password. Look up exact button timing on your unit inside our [252-model hardware directory](https://routeriphub.com/routers/).

## FAQs

### How long should I hold the router reset button?

Most modern Netgear, TP-Link, ASUS, and ISP gateways reset after holding the recessed button for 10 to 15 seconds while powered on until LEDs flash rapidly.

### Will a factory reset disconnect my internet service?

If your ISP uses automatic DHCP (most cable providers), internet usually resumes after reboot. If your provider requires PPPoE credentials or VLAN tagging (DSL and some fiber services), you must re-enter them after the reset.

## The Bottom Line

Only factory reset after verifying the gateway IP and ruling out a Wi-Fi vs. admin password mix-up; keep power connected, hold Reset 10–15 seconds until LEDs blink, and wait 2–3 minutes before signing in with chassis sticker credentials.

VB

Written & Tested by [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Reviewed by [RouterIPHub Technical Lab](https://routeriphub.com/about/) ✓ Hardware Verified

Updated Nov 11, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [Checklist Before Pressing Reset](https://routeriphub.com/howto/30-second-hard-factory-reset/#checklist-before-pressing-reset)
- [Step-by-Step Reset Procedure](https://routeriphub.com/howto/30-second-hard-factory-reset/#step-by-step-reset-procedure)
- [What Happens After Reboot?](https://routeriphub.com/howto/30-second-hard-factory-reset/#what-happens-after-reboot)
- [Frequently Asked Questions](https://routeriphub.com/howto/30-second-hard-factory-reset/#faqs)
- [The Bottom Line](https://routeriphub.com/howto/30-second-hard-factory-reset/#bottom-line)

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

- [Fiber ONT Bridging →](https://routeriphub.com/howto/fiber-ont-bridge-mode-setup/)
- [IPv6 Gateway Discovery →](https://routeriphub.com/howto/ipv6-default-gateway-discovery/)
- [AT&T Gateway Router Ports →](https://routeriphub.com/howto/which-port-plug-router-att-gateway/)

VB

[Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Network Support Engineer • 12+ Yrs

Verified against physical gateway hardware in the **RouterIPHub Engineering Lab**.
