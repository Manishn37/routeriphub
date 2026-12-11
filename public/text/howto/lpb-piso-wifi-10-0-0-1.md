# LPB Piso Wifi 10.0.0.1: Admin Login, Pause Time & Portal Fix

Canonical HTML: https://routeriphub.com/howto/lpb-piso-wifi-10-0-0-1/

Login & Access 6 min read • [All Setup Guides](https://routeriphub.com/howto/)


**Quick Summary:** LPB Piso Wifi isn’t a typical home router. It’s coin-operated captive-portal software running on an Orange Pi or Raspberry Pi board at [`10.0.0.1`](https://routeriphub.com/ip/10-0-0-1/). Customers open `http://10.0.0.1` to tap **Insert Coin** or **Pause Time**, while vendo owners sign in at `http://10.0.0.1/admin` using the default username `admin` and password `123456789`.

[Image: LPB Piso Wifi 10.0.0.1 customer captive portal showing Insert Coin and Pause Time buttons]

The LPB Piso Wifi customer portal at `http://10.0.0.1` showing Insert Coin, voucher entry, and Pause Time controls.

## Customer Portal vs. Vendo Admin: Know Which URL You Need

Don’t type `/admin` if you just dropped a five-peso coin into a machine at a sari-sari store. LPB splits user billing and machine management onto two separate paths on the same local IP:

| Who You Are | Exact URL to Open | Default Login | What It Lets You Do |
| --- | --- | --- | --- |
| **Wi-Fi User / Customer** | `http://10.0.0.1` | None required | Tap **Insert Coin**, enter voucher codes, view remaining minutes, or click **Pause Time**. |
| **Machine Owner / Admin** | `http://10.0.0.1/admin` | `admin` / `123456789` | Set peso-to-minute rates, enable/disable **Pause Time**, manage bandwidth limits, and check sales logs. |

If the page shows a big **Insert Coin** button instead of a password box, you’re on the customer portal. Add `/admin` to the end of the address (`http://10.0.0.1/admin`) to reach the operator dashboard.

## How to Use `10.0.0.1` for Pause Time & Insert Coin (Customers)

Connect to the Piso Wifi hotspot first, ignoring any “Sign in to network” or “No Internet” popup until you’re ready to open a browser. If the captive portal doesn’t pop up automatically after joining the SSID:

1. Turn off **Mobile / Cellular Data** completely. Phones routinely try loading `10.0.0.1` over 4G/5G instead of the local Wi-Fi, which fails immediately.
2. Disable any active VPN, iCloud Private Relay, or Android **Private DNS** (**Settings &gt; Network & internet &gt; Private DNS &gt; Off**). Encrypted DNS blocks the local captive-portal redirect.
3. Open Chrome or Safari, click the top **address bar**, and type `http://10.0.0.1` explicitly. Don’t use `https://10.0.0.1` or Google search.
4. Still stuck on a blank page? Visit a plain unencrypted site like `http://neverssl.com` or `http://captive.apple.com` to force the LPB redirect engine to throw `10.0.0.1` onto your screen.
5. Tap **Pause Time** when you want to freeze your remaining minutes before walking away, or tap **Resume Time** when you return.

**Don’t see a Pause Time button?** Either the vendo owner disabled session pausing in the admin dashboard, or your phone changed its MAC address. Modern iPhones and Android phones turn on **Randomized MAC Address** by default; if that rotates while you’re away, LPB treats your phone as a brand-new stranger and hides your saved time. Open your Wi-Fi settings for that Piso Wifi SSID and switch **Privacy / MAC Address Type** from **Randomized** to **Phone MAC / Device MAC**.

[Image: Phone Wi-Fi privacy settings showing how to switch from Randomized MAC Address to Phone or Device MAC for LPB Piso Wifi]

Switching Wi-Fi privacy from Randomized MAC to Phone/Device MAC keeps LPB Piso Wifi from losing your Pause Time session.

## How to Log In at `10.0.0.1/admin` (Machine Owners)

Operator access lives on the `/admin` subpath, never on the root `10.0.0.1` screen. Join your own Piso Wifi SSID (or plug a laptop straight into the Ethernet switch wired to your Orange Pi or Raspberry Pi) before opening the browser.

1. Open Chrome or Edge and type `http://10.0.0.1/admin` straight into the URL bar.
2. Enter the factory username `admin` and default password `123456789`.
3. Verify you land on the LPB Operator Dashboard showing active users and income logs, then change `123456789` immediately under **Account / Admin Settings** so customers can’t log into your machine.

### Enabling or Disabling Pause Time in LPB Admin

1. Sign in at `http://10.0.0.1/admin`.
2. Open the sidebar menu and click **Portal Settings**.
3. Scroll to **Insert Coin Mode** (or **Voucher Code Mode**) and toggle **Pause Time** on or off, plus set any cooldown or minimum-minute rules.
4. Save your changes and test on a phone to confirm the **Pause Time** button updates on `10.0.0.1`.

[Image: LPB Piso Wifi 10.0.0.1/admin Portal Settings screen showing the Pause Time toggle and Insert Coin options]

Enabling or disabling Pause Time inside the LPB Operator Dashboard under Portal Settings at `10.0.0.1/admin`.

## Why `10.0.0.1` Won’t Load on LPB Piso Wifi (Client vs. Hardware Fixes)

Most “site can’t be reached” errors trace back to phone settings, though coin-operated Orange Pi and Raspberry Pi builds suffer hardware hiccups too. Check your phone’s Wi-Fi details first: your phone should show an assigned IP like `10.0.0.x` and **Router / Gateway** `10.0.0.1`. If it shows `169.254.x.x` or `192.168.1.x`, your vendo machine’s DHCP server stopped talking to the access point.

- **Phone stuck on “Obtaining IP address”:** Your external AP (like a Comfast or TP-Link EAP outdoor access point) lost its LAN link to the Orange Pi, or the LPB `hostapd` / network service froze. Power-cycle the vendo box for 30 seconds.
- **Vendo machine boots, yet `10.0.0.1` stays dead:** Sudden neighborhood brownouts frequently corrupt the **MicroSD card** inside Raspberry Pi and Orange Pi units. If the board’s power LED stays solid while the activity LED never blinks, reflash your LPB OS image onto a fresh, high-endurance MicroSD card.
- **Random Wi-Fi drops under heavy user load:** Cheap 5V phone chargers cause under-voltage throttling on Raspberry Pi and Orange Pi boards, silently dropping USB Wi-Fi adapters or Ethernet links. Swap to a regulated 5V 3A+ power supply.
- **Typo check:** Watch out for `https://10.0.0.1` (forcing HTTPS breaks local captive redirects), `10.0.0.l` (lowercase `L`), or `10.0.01` (missing dot).

## Wait Before Resetting: LPB Has No “Router Reset Button”

Forget generic guides telling you to poke a tiny black reset button on the back for ten seconds. Because LPB Piso Wifi runs as custom software on an **Orange Pi**, **Raspberry Pi**, or x86 mini-PC wired to an external access point, holding a pinhole button on your *access point* only wipes your AP’s bridge settings and breaks the whole vendo hotspot without resetting your LPB admin password.

If you changed `123456789` and lost your `/admin` login:

- Check whether you saved SSH access or an LPB cloud backup license linked to your machine ID first.
- If SSH (`22`) is reachable over Ethernet, inspect your LPB service status (`sudo systemctl status lpb`) or check your local gateway interface (`ip addr show`) before wiping anything.
- Otherwise, pull the **MicroSD card** from the Orange Pi or Raspberry Pi and reflash a clean LPB OS image, remembering to re-enter your LPB license key and coin-slot GPIO pins afterward.

## FAQs

### What is the default admin login and password for LPB Piso Wifi 10.0.0.1?

The default operator portal lives at http://10.0.0.1/admin with username admin and password 123456789. Change that default password right after initial setup so customers connected to your hotspot can't access your rates or sales logs.

### Why won't 10.0.0.1 open on my phone when connected to Piso Wifi?

Mobile data, active VPNs, or Android Private DNS block local 10.0.0.1 captive redirects. Turn off cellular data and VPNs, disable Private DNS, and open http://10.0.0.1 or http://neverssl.com directly in your browser's address bar.

### Why did my Pause Time button or remaining minutes disappear?

Either the machine owner turned Pause Time off under Portal Settings, or your phone rotated its Randomized MAC Address. Switch Wi-Fi privacy for that Piso Wifi network to Device MAC / Phone MAC so the portal recognizes your session.

### Is 10.0.0.1 the same for customers and vendo owners?

Both use the same 10.0.0.1 gateway IP, yet they open different pages: http://10.0.0.1 opens the customer Insert Coin / Pause Time page, whereas http://10.0.0.1/admin opens the owner login panel.

### Can I reset LPB Piso Wifi by pressing a reset pinhole on the Wi-Fi antenna?

No. Pressing the reset button on an external access point (like a Comfast or TP-Link unit) only wipes the AP's bridge configuration. Resetting LPB software requires SSH recovery or reflashing the LPB OS image on the Orange Pi or Raspberry Pi's MicroSD card.

## The Bottom Line

Use http://10.0.0.1 for customer Insert Coin and Pause Time controls, and http://10.0.0.1/admin (default admin / 123456789) for machine management. If Pause Time vanishes, disable Randomized MAC on your phone; if the portal won't load, turn off mobile data and Private DNS before testing http://neverssl.com.

VB

Written & Tested by [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Reviewed by [RouterIPHub Technical Lab](https://routeriphub.com/about/) ✓ Hardware Verified

Updated Dec 9, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [Customer Portal vs. Vendo Admin: K&hellip;](https://routeriphub.com/howto/lpb-piso-wifi-10-0-0-1/#customer-portal-vs-vendo-admin-know-which-url-you-need)
- [How to Use 10.0.0.1 for Pause Time&hellip;](https://routeriphub.com/howto/lpb-piso-wifi-10-0-0-1/#how-to-use-10-0-0-1-for-pause-time-and-insert-coin-customers)
- [How to Log In at 10.0.0.1/admin (M&hellip;](https://routeriphub.com/howto/lpb-piso-wifi-10-0-0-1/#how-to-log-in-at-10-0-0-1-admin-machine-owners)
- [Why 10.0.0.1 Won't Load on LPB Pis&hellip;](https://routeriphub.com/howto/lpb-piso-wifi-10-0-0-1/#why-10-0-0-1-wont-load-on-lpb-piso-wifi-client-vs-hardware-fixes)
- [Wait Before Resetting: LPB Has No&hellip;](https://routeriphub.com/howto/lpb-piso-wifi-10-0-0-1/#wait-before-resetting-lpb-has-no-ldquo-router-reset-button-rdquo)
- [Frequently Asked Questions](https://routeriphub.com/howto/lpb-piso-wifi-10-0-0-1/#faqs)
- [The Bottom Line](https://routeriphub.com/howto/lpb-piso-wifi-10-0-0-1/#bottom-line)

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

- [Access Router Settings Page →](https://routeriphub.com/howto/access-my-router-settings-page/)
- [192.168.1.1 Not Working →](https://routeriphub.com/howto/why-is-192-168-1-1-not-working/)
- [BT Hub Manager Fixes →](https://routeriphub.com/howto/why-cant-i-access-my-bt-hub-manager/)

VB

[Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Network Support Engineer • 12+ Yrs

Verified against physical gateway hardware in the **RouterIPHub Engineering Lab**.
