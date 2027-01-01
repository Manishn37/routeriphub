# Fiber ONT Setup & ISP Gateway Bridge / IP Passthrough Guide

Canonical HTML: https://routeriphub.com/howto/fiber-ont-bridge-mode-setup/

Resets & ISP Bridge 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


**Quick answer:** If you only need better Wi-Fi, keep the ISP gateway routing and use your own router in access-point mode. If your router needs to manage the connection itself, check which mode your provider supports. AT&T IP Passthrough, a separate Fios ONT, and a cable gateway’s Bridge Mode work differently.

An optical network terminal (ONT) converts the fiber connection to a form your network equipment can use. It can be a separate box or part of a gateway. Bridge Mode typically turns off routing in the provider’s gateway; IP Passthrough hands the connection’s IPv4 address to one router while the provider gateway stays in the setup. Neither setting promises a public IP, and the ISP’s equipment and service rules still apply. For a shared or private WAN address, [check for provider CGNAT](https://routeriphub.com/howto/check-if-isp-uses-cgnat/) before changing modes.

| Provider | Equipment or address to check | What to confirm |
| --- | --- | --- |
| [AT&T Fiber](https://routeriphub.com/isp/att-fiber-gateway-login-admin-access/) | BGW320 or BGW210; [192.168.1.254](https://routeriphub.com/ip/192-168-1-254/) on an unchanged gateway | Use IP Passthrough if supported. The BGW remains connected to the line. |
| [Verizon Fios](https://routeriphub.com/isp/verizon-fios-gateway-login-admin-access/) | Separate ONT and Fios router; the router commonly uses [192.168.1.1](https://routeriphub.com/ip/192-168-1-1/) | Confirm whether ONT Ethernet is active and whether your service configuration supports a personal router. Ask about TV equipment and other bundled services before changing cables. |
| [CenturyLink / Quantum Fiber](https://routeriphub.com/isp/centurylink-modem-login-admin-access/) | Look up the gateway or SmartNID model; use its documented local address | Confirm whether transparent bridging is supported and where the provider expects any VLAN tagging. [CenturyLink’s WAN guide](https://www.centurylink.com/home/help/internet/modems-and-routers/advanced-setup/wan-settings.html) directs users to support for the transport setting in their area. Don’t assume a single VLAN works for all lines. |
| [Xfinity xFi](https://routeriphub.com/isp/xfinity-gateway-login-admin-access/) | Cable gateway in this example; [10.0.0.1](https://routeriphub.com/ip/10-0-0-1/) is a common local address | [Xfinity documents Bridge Mode](https://www.xfinity.com/support/articles/wireless-gateway-enable-disable-bridge-mode) separately. It turns off gateway routing and the private Wi-Fi network. Check service and equipment limitations before changing modes. |

Before you start, record the working cable layout and gateway settings. Check that you have the required equipment and that you know how to restore the old configuration. If the provider manages the box or the necessary option isn’t visible, contact the provider rather than changing unrelated settings. Leave the optical connection alone. Before changing modes, [identify the Huawei ONT’s available local settings](https://routeriphub.com/howto/access-huawei-fiber-router-settings/) if that is your equipment.

## How to Configure AT&T Fiber BGW320 IP Passthrough

Use this section for an AT&T gateway you’re authorized to manage. If you only want your new router to broadcast Wi-Fi, [set it up as an access point](https://routeriphub.com/howto/two-routers-access-point-mode/) instead.

1. Keep the BGW connected as it is. Run Ethernet from a BGW **LAN** port to the **WAN** port of your own router. Confirm the Ethernet link before making a setting change.
2. Open the BGW’s local admin page from its network and check that the screen is the expected gateway. Open **Firewall → IP Passthrough** and use the gateway’s Device Access Code if prompted.
3. For a gateway with those options, choose **Passthrough** and **DHCPS-fixed**. [AT&T’s IP Passthrough instructions](https://www.att.com/support/smallbusiness/article-modal/internet/KM1188700/) describe selecting the one device that should receive the IPv4 lease. Match the entry to your router’s **WAN** MAC address shown on its status page. Don’t select a laptop, switch, or the router’s Wi-Fi interface.
4. Save the setting and let your router obtain or renew its automatic WAN lease. If needed, follow the provider’s restart guidance. Check the WAN status page, then confirm that a phone or computer connected **to your router** can browse.
5. Leave the gateway’s Wi-Fi alone for that first test. After both access and service work, you can decide whether to keep it for a device that still depends on it or turn it off to avoid broadcasting an extra network. Don’t disable packet filters or turn off your own router’s firewall for this setup.

If your router receives a private address from the AT&T gateway, first check that you selected the correct WAN interface and that the lease has updated. If it still doesn’t look right, ask AT&T to confirm the expected address for your line rather than changing firewall rules or assuming all plans behave the same. If internet access is lost, revert the setting you changed using the gateway’s documented steps and return to the known-working cable layout. Avoid a factory reset just to undo a single change. If the new router never obtains an IPv4 address, follow the [missing WAN IP checks](https://routeriphub.com/howto/router-wan-ip-0-0-0-0/) before changing more settings.

## FAQs

### What happens if I don't enable Bridge Mode when plugging in my own router?

If both devices are acting as routers, your home can have two layers of NAT. Normal browsing may still work, but some games and incoming connections might not. If your main goal is Wi-Fi coverage, use access-point mode on your own device and leave the existing gateway in charge of routing.

### Should I turn off Wi-Fi on the ISP gateway after enabling IP Passthrough?

It’s optional with AT&T IP Passthrough. First verify your own router’s Wi-Fi and internet access, and check whether anything still uses the ISP gateway network. A different mode can behave differently: Xfinity Bridge Mode disables the gateway’s private Wi-Fi as part of the switch.

## The Bottom Line

Keep the provider’s working setup if all you need is better coverage. If your own router needs to take over routing, confirm your exact equipment and the provider-supported mode, make one change at a time, and verify a wired or wireless client on your router can browse before removing the old network.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

SourcesAT&T, Verizon, CenturyLink, Quantum Fiber and Xfinity documentation

Updated Dec 18, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [How to Configure AT&T Fiber BGW320&hellip;](https://routeriphub.com/howto/fiber-ont-bridge-mode-setup/#how-to-configure-atandt-fiber-bgw320-ip-passthrough)
- [Frequently Asked Questions](https://routeriphub.com/howto/fiber-ont-bridge-mode-setup/#faqs)
- [The Bottom Line](https://routeriphub.com/howto/fiber-ont-bridge-mode-setup/#bottom-line)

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

- [Router Factory Reset →](https://routeriphub.com/howto/30-second-hard-factory-reset/)
- [IPv6 Gateway Discovery →](https://routeriphub.com/howto/ipv6-default-gateway-discovery/)
- [AT&T Gateway Router Ports →](https://routeriphub.com/howto/which-port-plug-router-att-gateway/)

VB

[Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Network Support Engineer • 12+ Yrs

Based on manufacturer and provider documentation.
