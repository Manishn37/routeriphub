# How to Change Your Wi-Fi Name (SSID) & Password

Canonical HTML: https://routeriphub.com/howto/change-wifi-password/

Wi-Fi & Mesh 4 min read • [All Setup Guides](https://routeriphub.com/howto/)


Open your router or internet provider’s app, or sign in to the router’s local settings page. Under **Wi-Fi** or **Wireless**, choose the network you want to change, enter the new password, and save. Devices using that network will need the new password. Changing Wi-Fi credentials does not change your router’s admin login.

## Step-by-Step SSID & Passphrase Update

1. **Choose the right network.** Decide whether you’re updating the main Wi-Fi, the guest network or a separately named band. If you’re only changing the password, leave **Network Name (SSID)** alone. Renaming it causes devices to look for a new network as well as requiring them to authenticate.
2. **Open the router settings.** For equipment managed through an app, start there. For a browser-managed router, connect to the main network or plug into one of the router’s LAN ports and open the address it actually uses. [Find your router’s management address](https://routeriphub.com/howto/access-my-router-settings-page/) rather than assuming it’s [192.168.1.1](https://routeriphub.com/ip/192-168-1-1/). Confirm the expected router screen before entering credentials.
3. **Sign in as the administrator.** Use the admin password you set or the individual setup instructions supplied with your equipment. The label may list multiple passwords; look for the one specifically for management. If you don’t have it, use the manufacturer or provider’s recovery instructions instead of guessing or resetting the router first.
4. **Find the wireless password field.** Go to the settings for the network name you chose in step one. Depending on your equipment, the setting may be called **Wi-Fi Password**, **Passphrase** or **Network Key**. Don’t change the Internet/WAN login or the password under **Administration**.
5. **Keep the security mode unless you have a reason to change it.** If it already uses supported WPA2-AES or WPA3 settings, changing only the passphrase is easier to verify. If you are upgrading, use WPA3-Personal where all devices support it, the WPA2/WPA3 transition mode when appropriate, or WPA2-Personal with AES for compatible older devices. Avoid WEP, TKIP and open security on a private home network. [Apple’s router guidance](https://support.apple.com/en-us/102766#security) explains the compatibility trade-offs. A device that struggles after a security-mode change may need a compatible mode rather than a different password.
6. **Enter a long, unique passphrase and save.** Use a password manager or choose a passphrase you don’t reuse. Store it securely before you apply the setting. If the router’s minimum rules reject it, check the message for permitted length and characters. Applying changes over Wi-Fi may disconnect the device you’re using; a wired LAN connection helps maintain access, although the router might still restart.
7. **Test one device first.** Rejoin the intended network on your phone or laptop with the new password. Check that it really is on Wi-Fi rather than falling back to mobile data, then open a site. If it keeps trying the old credentials, use **Forget This Network** or the equivalent, select the network again and enter the new passphrase. Once that works, reconnect everything else.

| Router setup | Where to look | What to check before saving |
| --- | --- | --- |
| Browser-managed router | **Wi-Fi** or **Wireless** in the local settings. On the Archer AXE75 example in [TP-Link’s guide](https://www.tp-link.com/us/support/faq/1217/), choose the wireless settings for the corresponding band. | The SSID shown is the one your devices actually use. |
| App-managed router or mesh | Open the manufacturer or provider app and select the home network. Google Nest Wifi and Google Wifi use the Wi-Fi network settings in Google Home. | You’ve selected the right home/network and are editing Wi-Fi, not your app account password. |
| Separately named bands or guest network | Open the relevant network’s own settings. Some routers group bands under one shared name. | Updating one SSID may not change the others. Leave unrelated settings as they are unless you mean to change those networks too. |

## Before & After Changing Credentials

- **Plan for devices that won’t prompt.** A phone usually offers to reconnect. A printer, camera, smart plug or extender may need its app or setup screen to learn the new credentials. Start by checking how to update Wi-Fi on the device, rather than factory-resetting it. Check the device’s status again after you connect it; being able to join from a phone doesn’t mean the other device has already rejoined.
- **Keep guests separate if you can.** Use a [guest network](https://routeriphub.com/howto/guest-wifi-network-setup/) for visitors instead of sharing the main passphrase. If you use a [Wi-Fi QR code](https://routeriphub.com/tools/wifi-qr-code/), regenerate it after changing that network’s password and retire the old printout. Treat the new code like the password: anyone with a copy can read or use the credentials.
- **Deal with one change at a time.** If you also switch security modes or merge separate bands, it’s harder to tell why an older device stopped joining. Finish and verify the password change first, then decide whether another change is needed.
- **If only one device won’t reconnect, leave the rest alone.** Make sure it is selecting the right SSID, forget the saved network on that device where appropriate, and retry the new password. If every device fails, use the manufacturer app or a wired LAN connection to recheck which network you edited before trying broader changes.

## FAQs

### Will changing my Wi-Fi password disconnect all devices?

Devices using the Wi-Fi network you changed need to reconnect with the new passphrase. Devices using a different unchanged network don't need new credentials. Wired devices aren't authenticated with the Wi-Fi password, although they can briefly lose service if the router restarts while applying the change.

### Does changing the Wi-Fi password change the router login password?

No. The Wi-Fi password lets devices join a network. The router login controls who can change the settings. Use separate passwords and check which one a prompt asks for before entering it.

## The Bottom Line

Change the passphrase under the intended network’s Wi-Fi settings, save it securely and reconnect one device before updating the rest. Leave other settings alone unless you need to change them. If you can’t find the menu, see [where wireless settings are on 192.168.1.1 routers](https://routeriphub.com/howto/wireless-settings-192-168-1-1/). On PLDT equipment, see [missing Wi-Fi controls after login](https://routeriphub.com/howto/pldt-home-wifi-settings-missing/). If your goal is to give visitors access, change or create a guest network rather than handing out the main password. If a new name prompted the change, [identify the unfamiliar device](https://routeriphub.com/howto/unknown-devices-on-router/) first.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources Apple router security guidance, TP-Link wireless settings, and Google Home support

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

- [Step-by-Step SSID & Passphrase Upd&hellip;](https://routeriphub.com/howto/change-wifi-password/#step-by-step-ssid-and-passphrase-update)
- [Before & After Changing Credentials](https://routeriphub.com/howto/change-wifi-password/#before-and-after-changing-credentials)
- [Frequently Asked Questions](https://routeriphub.com/howto/change-wifi-password/#faqs)
- [The Bottom Line](https://routeriphub.com/howto/change-wifi-password/#bottom-line)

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

- [Windows Wi-Fi: No Internet →](https://routeriphub.com/howto/wifi-connected-no-internet-windows/)
- [Install a WiFi Extender →](https://routeriphub.com/howto/install-wifi-extender/)
- [Change Tenda WiFi Password →](https://routeriphub.com/howto/change-tenda-wifi-password-without-previous-password/)

VB

[Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Network Support Engineer • 12+ Yrs

Wi-Fi settings and compatibility guidance checked against vendor documentation.
