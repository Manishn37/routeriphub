# PLDT Home Wi-Fi Settings Missing After Login?

Canonical HTML: https://routeriphub.com/howto/pldt-home-wifi-settings-missing/

Wi-Fi & Mesh 6 min read • [All Setup Guides](https://routeriphub.com/howto/)


If the PLDT dashboard opens at [192.168.1.1](https://routeriphub.com/ip/192-168-1-1/) but Wi-Fi settings are missing, first check which device broadcasts the network you use. For PLDT Fiber, look under **Basic → Wireless LAN (WLAN) Settings** or first-time Account Management. Separate mesh and Smart-powered Home WiFi products have different controls.

[Image: Person viewing a PLDT Fiber gateway dashboard on a laptop]

Confirm the dashboard belongs to the device whose settings you need.

## Which device broadcasts your Wi-Fi?

Check the model label on the device that broadcasts the Wi-Fi name you see on your phone.

- **PLDT Home Fiber:** The modem may have WLAN controls in its local dashboard. Use the screen check below.
- **Separate mesh:** If you configured the Wi-Fi name using a mesh app, check that app. PLDT’s [mesh help](https://www.pldthome.com/support-wifi-mesh-system) distinguishes the mesh and modem networks.
- **PLDT Home WiFi prepaid or wireless broadband:** This is a [Smart-powered service](https://www.pldthome.com/support-homewifi/) rather than the ordinary Fiber dashboard. Follow the manual for the exact model. For instance, the FX-ID4 guide uses **Basic Settings → WiFi Settings**.

[Image: Fiber gateway connected by Ethernet to a separate mesh unit]

The fiber gateway and mesh can manage different Wi-Fi networks.

## What’s on your screen right now?

For a Fiber dashboard, use the first heading after you sign in to choose the next step.

| Screen you can see | Where to look next |
| --- | --- |
| Account Management with fields for a new username or password | Check the entire first-time setup screen for separate SSID and Wi-Fi password fields. |
| Basic, Status or Network tabs | Expand **Basic** and look for **Wireless LAN**, **WLAN** or **Wi-Fi**. |
| Billing, payments or account details | You’re in the customer account portal. Open the local modem dashboard on your home network. |
| A mesh system or a different router brand | Identify the network that your phone actually joined. |

If you can’t reach the local page, [check the PLDT login instructions](https://routeriphub.com/routers/pldt/) for the equipment in your home. Changing your online account password won’t make a missing WLAN tab appear.

## Find the network name and password fields on the Fiber modem

1. On your phone, open Wi-Fi settings and note the exact network name beside the connected indicator.
2. Connect to the PLDT modem’s network. For models covered by PLDT’s fiber guide, type `https://192.168.1.1` into the browser. Verify the page before signing in.
3. Use your current modem admin login. On a small screen, open the full navigation menu and scroll through the first-time setup form before leaving it.
4. On models covered by PLDT’s [Fiber Wi-Fi instructions](https://www.pldthome.com/change-wifi-password), select **Basic → Wireless LAN (WLAN) Settings** where available. Look for **SSID Name**. For the Wi-Fi password, check **Security → Pre-shared Key** under WLAN.
5. Compare the SSID on screen with the name you recorded. Save only after confirming you have the right network.

| Field | What changing it affects |
| --- | --- |
| Administrator username or password | Who can sign in to the modem |
| SSID Name | The network name phones and laptops see |
| Pre-shared Key | The password devices use to join that Wi-Fi network |

If the page offers separate bands, check each name before making changes. A saved password change can disconnect the phone you’re using. Keep the new details ready so you can [reconnect your devices](https://routeriphub.com/howto/change-wifi-password/).

[Image: Phone showing a mesh Wi-Fi settings screen with a masked password]

Compare the name managed in the mesh app with the name your devices actually join.

## The modem lists one name, but everyone uses another

Imagine the PLDT dashboard shows **PLDT_HOME_A1**, while your TV and phones use **SantosHome**. If SantosHome is the network you created in the Deco app, changing PLDT_HOME_A1 may have no effect on the TV.

| What you find | What to do |
| --- | --- |
| Deco lists the name your family uses | Open that network’s Wi-Fi settings in the Deco app. |
| The modem and mesh use identical names | Check the connected-device view in the mesh app to see whether your phone is listed there. |
| You can see only modem status | Check the model label and ask PLDT which Wi-Fi controls your customer login includes. |

### Is the Wi-Fi name hidden or is the menu missing?

A hidden SSID affects what nearby devices see when scanning. A missing menu concerns what you can manage after signing in. If phones can’t find a Deco network, check the hide-network option in the app. If the mesh unit is offline, use the [Deco status-light guide](https://routeriphub.com/howto/tp-link-deco-red-light/).

### Should I reset the modem to restore WLAN settings?

A reset may erase a working setup without changing which menus the provider makes available. If you still can’t find WLAN on the correct device, give [PLDT support](https://www.pldthome.com/contact) the exact modem model, the menu headings you can see, which setting you need and whether a separate mesh system is connected. PLDT lists 171 for assistance. Keep account passwords and photos of the full label private.

Menu guidance was checked against PLDT’s support documentation and the [FX-ID4 user guide](https://pldthome.com/docs/default-source/default-document-library/id4-web-ui-user-guide.pdf#page=10). Example network names are illustrative.

No hands-on hardware test results are claimed.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources PLDT’s Fiber, Home WiFi and mesh support documentation

Updated Dec 30, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [Which device broadcasts your Wi-Fi?](https://routeriphub.com/howto/pldt-home-wifi-settings-missing/#which-device-broadcasts-your-wi-fi)
- [What’s on your screen right now?](https://routeriphub.com/howto/pldt-home-wifi-settings-missing/#whats-on-your-screen-right-now)
- [Find the network name and password fields on the Fiber modem](https://routeriphub.com/howto/pldt-home-wifi-settings-missing/#find-the-network-name-and-password-fields-on-the-fiber-modem)
- [The modem lists one name, but everyone uses another](https://routeriphub.com/howto/pldt-home-wifi-settings-missing/#the-modem-lists-one-name-but-everyone-uses-another)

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

- [Xfinity Wi-Fi Settings Grayed Out at 10.0.0.1? →](https://routeriphub.com/howto/xfinity-wifi-settings-grayed-out/)
- [How to See Who Is Connected to Your Wi-Fi Router →](https://routeriphub.com/howto/see-who-is-connected-to-wifi/)
- [How to Access TP-Link Deco Without the App →](https://routeriphub.com/howto/access-tp-link-deco-without-app/)
