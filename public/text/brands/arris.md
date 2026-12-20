# ARRIS Router Login: Find the Right IP for Your Model

Canonical HTML: https://routeriphub.com/brands/arris/

Brand Directory


Check the model printed on your ARRIS device before opening a login page. Many SURFboard Wi-Fi gateways use `192.168.0.1`. The SB8200 cable modem uses `192.168.100.1` for its status page instead. AT&T gateways such as the NVG589 use `192.168.1.254`. If you have a separate Wi-Fi router, use that router to change Wi-Fi settings.

## Find your ARRIS login address by model

Look for **Model** on the underside or back of the unit. The Wi-Fi network name can be changed, so it’s not a reliable way to identify the hardware.

| Model on the label | Where to start | What you should see |
| --- | --- | --- |
| SURFboard G34, G36, G54 | [192.168.0.1](https://routeriphub.com/ip/192-168-0-1/) | ARRIS Web Manager login or first-time setup wizard |
| SURFboard SBG8300, SBG10, SBG7400AC2, SBG7600AC2, SBG6900-AC | `192.168.0.1` | ARRIS gateway settings. The login method depends on the model and how it was set up. |
| SURFboard SB8200 | [192.168.100.1](https://routeriphub.com/ip/192-168-100-1/) | Cable modem Web Manager login or connection status, depending on firmware. No Wi-Fi settings. |
| AT&T BGW210-700 or NVG589 | [192.168.1.254](https://routeriphub.com/ip/192-168-1-254/) | AT&T gateway page. Some changes prompt for the Device Access Code. |

These are starting addresses, not promises. If a gateway’s LAN address was changed, use the current address from your device’s network settings. If your internet provider supplied the gateway, follow its instructions for the exact model.

## Sign in to an ARRIS Wi-Fi gateway

1. Connect to your gateway’s main Wi-Fi network or use an Ethernet cable. Start there even if the internet is down; you’re trying to reach a device on your own network.
2. Enter the address for your model in the browser’s address bar. Confirm that the page identifies the device you expect before typing any credentials. If another brand appears, check whether you’re connected to a different router.
3. Follow the screen you actually see:

| Screen | What to do |
| --- | --- |
| First-time setup wizard | Follow the wizard to create an admin password. ARRIS documents this setup for the [G34 and G36](https://arris.my.salesforce-sites.com/consumers/articles/Knowledge/G34-G36-Web-Manager-First-Time-Login/). |
| Username and password | Use the gateway admin credentials set during installation. The password you use to join Wi-Fi may be different. If nobody knows the original settings, check the manual for that model rather than guessing. |
| Email and password on an SBG8300 after app setup | ARRIS documents using the email and password used in the [SBG8300 app setup](https://arris.my.salesforce-sites.com/consumers/articles/knowledge/SBG8300-Troubleshooting-Internet-Connection). Use this route if the screen asks for email. |
| AT&T Device Access Code prompt | Use the configured access code. If it hasn’t been changed, check the label for the Device Access Code, not the Wi-Fi password. |

Once you’re in the right gateway, follow the [Wi-Fi password change guide](https://routeriphub.com/howto/change-wifi-password/) if that’s all you came to do. Expect connected devices to need the new password.

## Check the status of an ARRIS cable modem

If coax goes into the SB8200 and an Ethernet cable runs from it to a separate Wi-Fi router, you have two devices with different jobs. The modem handles the cable connection; the router manages your Wi-Fi. Open `192.168.100.1` to check the modem, not to change the wireless password.

[ARRIS’s SB8200 instructions](https://arris.my.salesforce-sites.com/consumers/articles/Knowledge/SB8200-Web-Manager-Access/) distinguish firmware that opens the connection page directly from firmware that shows a sign-in prompt. A connection page without a prompt can be normal. If the address won’t open through your router, consult the SB8200 instructions before disconnecting anything; moving the Ethernet cable interrupts the connection for other users.

## ARRIS login page won’t open?

| What happens | What to check next |
| --- | --- |
| The address times out | Rejoin your main network. For a gateway in router mode, find the current **Router** or **Default Gateway** address using the [router settings guide](https://routeriphub.com/howto/access-my-router-settings-page/). That address identifies the router your device uses; it won’t necessarily identify a separate cable modem. |
| Another router’s page opens | Look at which device your Wi-Fi connects to. If there’s an ISP gateway and an extra router or mesh system, find out which is routing and which is in [access point mode](https://routeriphub.com/howto/two-routers-access-point-mode/) before changing either. |
| The correct page opens but won’t accept the password | Check whether the prompt says username, email, or Device Access Code. Match it to the table above. Finding the right IP won’t recover a changed admin password. |
| The browser shows an unexpected security warning | Stop before entering credentials. Verify that you’re on your own network, check the address, and follow the instructions for your exact model. |

### When is a factory reset worth considering?

A reboot can clear a temporary connection problem, but it won’t restore a forgotten password. A factory reset can erase local settings. Before you press Reset, confirm the recovery instructions for the exact model and check with your provider if it supplied the equipment. Keep your Wi-Fi settings and any custom network configuration where you can find them.

## ARRIS model setup sheets

| Model | Starting address | Sign-in method |
| --- | --- | --- |
| [Arris SURFboard G54](https://routeriphub.com/routers/arris-surfboard-g54/) | `192.168.0.1` | Follow the first-time wizard or use your configured sign-in |
| [Arris SURFboard G36](https://routeriphub.com/routers/arris-surfboard-g36/) | `192.168.0.1` | Follow the first-time wizard or use your configured sign-in |
| [Arris SURFboard G34](https://routeriphub.com/routers/arris-surfboard-g34/) | `192.168.0.1` | Follow the first-time wizard or use your configured sign-in |
| [Arris SURFboard SBG8300](https://routeriphub.com/routers/arris-surfboard-sbg8300/) | `192.168.0.1` | Follow the first-time wizard or use your configured sign-in |
| [Arris SURFboard SBG7600AC2](https://routeriphub.com/routers/arris-surfboard-sbg7600ac2/) | `192.168.0.1` | Use the admin sign-in for your exact model |
| [Arris SURFboard SBG7400AC2](https://routeriphub.com/routers/arris-surfboard-sbg7400ac2/) | `192.168.0.1` | Use the admin sign-in for your exact model |
| [Arris SURFboard SBG6900-AC](https://routeriphub.com/routers/arris-surfboard-sbg6900-ac/) | `192.168.0.1` | Use the admin sign-in for your exact model |
| [Arris SURFboard SBG10](https://routeriphub.com/routers/arris-surfboard-sbg10/) | `192.168.0.1` | Use the admin sign-in for your exact model |
| [Arris NVG589](https://routeriphub.com/routers/arris-nvg589/) | `192.168.1.254` | AT&T Device Access Code if prompted |
| [Arris BGW210-700](https://routeriphub.com/routers/arris-bgw210-700/) | `192.168.1.254` | AT&T Device Access Code if prompted |

### Reachability check for 192.168.0.1

Use this check if your ARRIS Wi-Fi gateway is expected at 192.168.0.1. It does not test the SB8200 status address or an AT&T gateway.

### Arris Setup & Configuration Guides

Complete how-to articles for accessing administration consoles, changing SSIDs, and recovering credentials:

[Access Arris Settings →](https://routeriphub.com/howto/access-my-router-settings-page/)[Change Wi-Fi Password →](https://routeriphub.com/howto/change-wifi-password/)[Hard Reset Procedure →](https://routeriphub.com/howto/30-second-hard-factory-reset/)[Why 192.168.1.1 Fails →](https://routeriphub.com/howto/why-is-192-168-1-1-not-working/)[Change Router DNS →](https://routeriphub.com/howto/change-router-dns/)[Guest Wi-Fi Setup →](https://routeriphub.com/howto/guest-wifi-network-setup/)[Two Routers / AP Mode →](https://routeriphub.com/howto/two-routers-access-point-mode/)

### Default Gateway Subnets for Arris

Explore dedicated gateway technical sheets and diagnostic consoles for Arris routers:

[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[192.168.100.1 Gateway Hub →](https://routeriphub.com/ip/192-168-100-1/)[192.168.1.1 Standard Hub →](https://routeriphub.com/ip/192-168-1-1/)[10.0.0.1 Standard Hub →](https://routeriphub.com/ip/10-0-0-1/)[All Gateway IPs →](https://routeriphub.com/ip/)

### Other Leading Router Manufacturers

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[All Brands Directory →](https://routeriphub.com/brands/)[All Router Models →](https://routeriphub.com/routers/)
