# How to Access Huawei Fiber Router Settings

Canonical HTML: https://routeriphub.com/howto/access-huawei-fiber-router-settings/

Login & Access 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


Check the **WEB address** on the Huawei fiber unit’s label or in your internet provider’s setup guide. Some Huawei optical network terminals use [192.168.100.1](https://routeriphub.com/ip/192-168-100-1/). Connect to the unit’s Wi-Fi or a customer-accessible LAN port, open the documented address and use the login supplied for your device.

[Image: White optical network terminal and browser with local 192.168.100.1 login]

Use the web address and customer login documented for your installed ONT.

## Which box should you sign in to?

Follow the fiber cable with your eyes and leave it connected. The box where it ends is the optical network terminal, often called an ONT. Some Huawei ONTs also provide Wi-Fi. In other homes, an Ethernet cable leads from the ONT to a separate Wi-Fi router.

| What you want to do | Device to check first |
| --- | --- |
| Change the network broadcast by the Huawei unit | Huawei ONT or the provider’s management app |
| Change the Wi-Fi name used by a separate mesh system | The mesh system’s own controls |
| Check a fiber warning light or optical status | The ONT and your provider’s service instructions |

If your phone shows [192.168.1.1](https://routeriphub.com/ip/192-168-1-1/) as its gateway, that could be the separate router. Compare its model with the Huawei label before typing a password.

[Image: Fiber cable remains connected to ONT and Ethernet links ONT to separate router]

Identify which unit handles Wi-Fi without unplugging the fiber connector.

## Open the Huawei ONT web page

1. Read the model number and hardware label. Look for a web address, login username and login password. Some providers issue these separately.
2. Join the Huawei unit’s current Wi-Fi network or connect a computer to a customer-accessible LAN port. Leave any cables for television or phone service in place.
3. Type the provider’s documented web address into the browser. If your computer has multiple active connections, confirm which one you’re using. Huawei’s [EG8145V5-V2 quick start](https://www.terrakom.hr/api/v3/public/documents/13/huawei_echolife_eg8145v5.pdf#page=13) describes a wired setup with the computer in the same subnet as the ONT. Use the provider’s exact guidance for a temporary manual address if needed and restore the computer’s original settings afterward.
4. Check the page against the provider’s instructions. Stop if you reach an unfamiliar site or cannot verify a browser security warning.
5. Enter your customer login. Look for **Status** or **WLAN**, depending on what you need and which settings the provider makes available.

### Which password on the label should I use?

| Label | Purpose |
| --- | --- |
| SSID | Name of the Wi-Fi network |
| WLAN Key or Wi-Fi Password | Connects a phone or computer to that network |
| WEB Password or Login Password | Signs in to the local management page when the provider allows it |

If the form says the login failed, check whether the installer set a new password. Avoid trying credentials copied from a different provider’s setup guide.

## Example for a Huawei EG8145V5

[Cheetah’s guide for its EG8145V5 installation](https://support.cheetah.com.ph/hc/en-us/articles/12789467591577-How-to-change-WiFi-Settings-Huawei-EG8145V5) lists `192.168.100.1` first and `192.168.18.1` as an alternative. Use those addresses only when they match your provider’s instructions. The same Huawei model can arrive with different settings from another ISP.

In that provider’s documented interface, open **Advanced → WLAN**. Choose **2.4G Basic Network** or **5G Basic Network**. The **SSID Name** field controls the network name. **WPA PreSharedKey** holds the Wi-Fi password. Here, 5G means the 5 GHz Wi-Fi band.

Check which band your devices use before applying a change. Cheetah documents a one-minute lockout after three consecutive failed logins on this model. If you see a lockout, wait for the displayed interval rather than guessing further. If the browser disconnects, [rejoin with the new Wi-Fi details](https://routeriphub.com/howto/change-wifi-password/) and confirm the saved settings.

[Image: Local WLAN menu with 2.4G Basic Network, SSID Name and masked WPA PreSharedKey]

The WLAN labels are shown for orientation; availability depends on the provider and model.

## When the page looks different

| Result | What to check |
| --- | --- |
| Another router’s page appears | Check which unit supplies Wi-Fi and [find its current gateway](https://routeriphub.com/find-router-ip/). |
| The Huawei page opens with no WLAN menu | Confirm whether this unit provides Wi-Fi and which settings your provider makes available. |
| The page times out through your own router | Ask the provider which local management method it supports for this ONT and operating mode. |

### Should I switch to bridge mode to get the missing controls?

Switching modes can move routing responsibilities to another device and interrupt service. If your only goal is a Wi-Fi change, first confirm which box broadcasts the network. Leave optical registration, VLAN and WAN settings intact. Contact the provider if customer access is restricted. Don’t try to obtain service-level credentials or factory reset an ONT to make the menu appear; Huawei warns that a reset can leave the ONT unable to access the internet.

*By RouterIPHub · Site owner Vikas Behl. This guide uses Huawei’s EG8145V5-V2 quick-start manual and the provider-specific Cheetah EG8145V5 setup guide. No hands-on hardware test results are claimed.*

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources Huawei quick-start and Cheetah ISP setup documentation

Updated Dec 29, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [Which box should you sign in to?](https://routeriphub.com/howto/access-huawei-fiber-router-settings/#which-box-should-you-sign-in-to)
- [Open the Huawei ONT web page](https://routeriphub.com/howto/access-huawei-fiber-router-settings/#open-the-huawei-ont-web-page)
- [Example for a Huawei EG8145V5](https://routeriphub.com/howto/access-huawei-fiber-router-settings/#example-for-a-huawei-eg8145v5)
- [When the page looks different](https://routeriphub.com/howto/access-huawei-fiber-router-settings/#when-the-page-looks-different)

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

- [AT&T Device Access Code Not Working? →](https://routeriphub.com/howto/att-device-access-code-not-working/)
- [192.168.1.1 Admin Password Incorrect? What to Try →](https://routeriphub.com/howto/192-168-1-1-admin-password-incorrect/)
- [How to Access Wireless Settings at 192.168.1.1 →](https://routeriphub.com/howto/wireless-settings-192-168-1-1/)
