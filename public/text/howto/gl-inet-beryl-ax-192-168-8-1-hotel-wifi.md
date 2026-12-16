# GL.iNet Beryl AX: 192.168.8.1 Won’t Open on Hotel Wi‑Fi

Canonical HTML: https://routeriphub.com/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/

Wi-Fi & Mesh 4 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: A compact blue travel router on a hotel desk.]

The Beryl’s local admin page and the hotel's Wi-Fi sign-in are two different pages. Generated photo example.

**Join your Beryl AX’s Wi-Fi, not the hotel’s Wi-Fi, before opening [192.168.8.1](https://routeriphub.com/ip/192-168-8-1/).** That address is for your own travel router’s settings. The hotel sign-in is a separate page that lets the router get online. You can open the Beryl’s settings even before the hotel gives it internet access.

| What you see | What to do first |
| --- | --- |
| Your phone shows the hotel network name | Switch to the Beryl AX’s own Wi-Fi. |
| You are on the Beryl, but 192.168.8.1 times out | Check the Router or Default Gateway address on that connection. |
| The Beryl admin page opens, but websites do not | Check the Repeater connection and the hotel’s sign-in. |

## 1. Reconnect to the Beryl AX before opening the admin page

1. Confirm the model on your own router is **GL-MT3000 (Beryl AX)**. On your phone or laptop, open Wi-Fi settings and join the Beryl network. Use the name and password you set, or the router’s label if they are unchanged.
2. If your device says the Beryl network has no internet, stay connected while you open its local settings. If your phone keeps switching away, turn off mobile data briefly for this check, then turn it back on.
3. Type `192.168.8.1` in the browser’s address bar, not its search box. Use the administrator password you created for the router, not your hotel sign-in or your Wi-Fi password. First-time setup asks you to create the admin password.

If you can’t stay on the Beryl’s Wi-Fi, connect your laptop to the port marked **LAN**, not WAN. Temporarily turn off Wi-Fi on the laptop so the check uses the cable. The [GL.iNet admin access guide](https://docs.gl-inet.com/router/en/4/faq/cannot_access_web_admin_panel/) shows what to verify on a local connection.

[Image: An Ethernet cable connects a compact blue travel router to a laptop.]

For a direct check, use the port labeled LAN on your own router. Generated photo example.

## 2. If 192.168.8.1 still won’t open, find the current address

On an iPhone, open **Settings → Wi-Fi** and tap the info button next to the Beryl network. Look for **Router**. On Windows, look for **IPv4 Default Gateway** on the active Beryl Wi-Fi or Ethernet connection. Our [guide to finding your router IP](https://routeriphub.com/find-router-ip/) shows where to check on other devices.

If the address is different and you’ve confirmed you’re connected to your own Beryl in its usual router mode, it may have been changed. Use that verified local address. If the gateway belongs to another router, or the browser shows an unexpected login or security warning, don’t enter your password. Confirm the network and the address first. If you changed the Beryl’s operating mode, use the address documented for that setup instead of assuming the gateway is the Beryl.

## 3. If the admin page opens but the hotel internet doesn’t

1. In the Beryl’s admin panel, go to **Internet → Repeater**. Select the hotel’s official network using the name provided at check-in, if the hotel permits travel routers.
2. Once the Beryl joins, use a device still connected to the Beryl to open the hotel’s sign-in page. It may ask you to accept terms or enter a code from the hotel. Only use those details on the hotel’s verified portal; never put your Beryl admin password there.
3. Open an ordinary website after sign-in to see whether internet access is working. If the portal never appears or the hotel rejects the connection, check with the front desk about supported devices and sign-in. Don’t reset the Beryl or try to bypass the hotel’s device limits.

See GL.iNet’s [Repeater guide](https://docs.gl-inet.com/router/en/4/interface_guide/internet_repeater/) for the menu on your firmware. Its public-hotspot login mode can temporarily suspend some router services and change DNS behavior. Avoid sensitive activity until you verify your usual protections are active again.

## FAQs

### Does 192.168.8.1 need internet access?

No. The Beryl’s admin page is local. Your device needs a connection to your router, but the router doesn’t need a working hotel internet connection for its local settings to open.

### Which password do I use at 192.168.8.1?

Use the Beryl AX administrator password you set. The password used to join your Beryl’s Wi-Fi and the hotel’s sign-in details are separate.

### Should I reset the Beryl if the hotel sign-in never appears?

Not as a first step. If the admin page opens, check the Repeater status and ask the hotel how to authorize your connection. A factory reset erases settings but won’t fix an account or access restriction.

## The Bottom Line

Get into the Beryl AX locally first. Once its admin page opens, check the hotel connection separately. Resetting is not the first fix for either problem.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources GL.iNet Admin Panel and Repeater documentation

Updated Dec 16, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [1. Reconnect to the Beryl AX befor&hellip;](https://routeriphub.com/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/#1-reconnect-to-the-beryl-ax-before-opening-the-admin-page)
- [2. If 192.168.8.1 still won’t open&hellip;](https://routeriphub.com/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/#2-if-192-168-8-1-still-won-t-open-find-the-current-address)
- [3. If the admin page opens but the&hellip;](https://routeriphub.com/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/#3-if-the-admin-page-opens-but-the-hotel-internet-doesn-t)
- [Frequently Asked Questions](https://routeriphub.com/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/#faqs)
- [The Bottom Line](https://routeriphub.com/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/#bottom-line)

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

- [TP-Link Deco Red Light →](https://routeriphub.com/howto/tp-link-deco-red-light/)
- [Smart Plug 2.4 GHz Wi-Fi →](https://routeriphub.com/howto/smart-plug-wont-connect-2-4-ghz-wifi/)
- [Windows Wi-Fi: No Internet →](https://routeriphub.com/howto/wifi-connected-no-internet-windows/)
