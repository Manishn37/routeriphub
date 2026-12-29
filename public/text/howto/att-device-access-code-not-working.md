# AT&T Device Access Code Not Working?

Canonical HTML: https://routeriphub.com/howto/att-device-access-code-not-working/

Login & Access 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


If your AT&T gateway rejects the Device Access Code at [192.168.1.254](https://routeriphub.com/ip/192-168-1-254/), read the label on the gateway that’s connected now. Look for **Device Access Code** or the equivalent administrator-code label on your model. If someone changed that code, the printed value may no longer work.

[Image: Local gateway screen at 192.168.1.254 with invalid Device Access Code message]

Reaching the gateway page does not mean the protected setting accepts the code.

## Why can I open the gateway but still get a password prompt?

Some AT&T gateways let you view connection information before asking for a code. You may see the prompt only when you open a protected setting or try to save a change. Reaching the status page tells you the connection works. The gateway still needs permission to make the edit. AT&T’s [BGW210 and BGW320 passthrough instructions](https://www.att.com/support/article/internet/KM1322413/) document an access-code prompt for that particular advanced setting.

| Where the prompt appears | What to use |
| --- | --- |
| Your phone asks to join the home network | Current Wi-Fi password |
| The gateway asks for Device Access Code | Current code for that particular gateway |
| Smart Home Manager asks you to sign in | The AT&T account associated with the internet service |

If you just want to connect a new TV, check the Wi-Fi password first. Changing the gateway’s access code won’t update the password the TV needs.

## Check the code against the right gateway

1. Connect to the main AT&T gateway’s Wi-Fi or an available LAN port. If you use a separate mesh system, check where the cable from the mesh router leads.
2. Open the local address and use the HTTP or HTTPS method documented for your gateway. If the page shows an unexpected brand or a browser security warning you can’t verify, stop before entering the code and [identify the gateway you’re connected to](https://routeriphub.com/find-router-ip/).
3. Find the access-code label on the current unit; its placement varies by model. If AT&T replaced the gateway, put aside any photograph of the previous label.
4. Clear any value the browser filled in. Type the code exactly as printed if it’s unchanged. Otherwise, use the one you set. Watch for similar characters and extra spaces if you copied it.
5. If the gateway displays a lockout message, follow the waiting period on screen. Keep the code and any photograph of the label private.

[Image: Person checking the current BGW320-style gateway label with the device code obscured]

Use the label on the installed gateway. Keep the codes private.

### The replacement gateway kept my Wi-Fi name. Is the code the same?

A familiar Wi-Fi name doesn’t establish which device code is valid. Your phones may reconnect automatically while the replacement unit has its own printed code. Check the model and label on the installed unit before using an old saved entry.

## Can I finish the task another way?

| What you need | Next step |
| --- | --- |
| Change the Wi-Fi name or password | For a BGW320, AT&T documents opening Smart Home Manager, selecting **My Wi-Fi** and choosing **Edit** beside the setting. Menus can differ on other equipment. |
| Check which router manages your Wi-Fi | Compare the Wi-Fi name in the app with the one your phone joined. |
| Set up your own router | Check the [AT&T gateway connection guide](https://routeriphub.com/howto/which-port-plug-router-att-gateway/) before changing passthrough settings. |

Smart Home Manager can handle some routine tasks. If the local interface requires a Device Access Code for a specific advanced change, follow the [AT&T gateway guide](https://routeriphub.com/isp/att-fiber-gateway-login-admin-access/) for that model.

[Image: Person holding a phone showing Smart Home Manager My Wi-Fi and Edit controls]

Some routine Wi-Fi changes can be made through Smart Home Manager.

## What if the code was changed and nobody knows it?

AT&T’s [access-code recovery guidance](https://www.att.com/support/article/internet/KM1049866/) documents a factory reset as a way to restore the original settings, including the access code, when a custom one is lost. Before doing that, ask the person who installed the gateway whether they saved the updated code. If the label is damaged or unreadable, contact AT&T first.

| Before a reset | Why it matters |
| --- | --- |
| Record the Wi-Fi name and any custom network settings you can still view. | You may need to reconnect devices afterward. |
| Check whether you use IP Passthrough or forwarding rules. | Your own router or services may need those settings restored. |
| Choose a time when the connection can go offline. | Resetting removes custom settings and interrupts service. If an alarm, medical device or home-phone service relies on the gateway, arrange help first. |

### Will unplugging the gateway restore the printed code?

An ordinary restart preserves saved settings. If you need to restore the factory code, use [AT&T’s documented reset procedure](https://www.att.com/support/article-modal/internet/KM1010361/) for the exact gateway model and confirm you can read its label first. After you regain access, store the new code separately from your Wi-Fi password.

*By RouterIPHub · Site owner Vikas Behl. This guide follows AT&T’s published gateway and Smart Home Manager instructions. No hands-on hardware test results are claimed.*

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources AT&T gateway and Smart Home Manager support documentation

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

- [Why can I open the gateway but still get a password prompt?](https://routeriphub.com/howto/att-device-access-code-not-working/#why-can-i-open-the-gateway-but-still-get-a-password-prompt)
- [Check the code against the right gateway](https://routeriphub.com/howto/att-device-access-code-not-working/#check-the-code-against-the-right-gateway)
- [Can I finish the task another way?](https://routeriphub.com/howto/att-device-access-code-not-working/#can-i-finish-the-task-another-way)
- [What if the code was changed and nobody knows it?](https://routeriphub.com/howto/att-device-access-code-not-working/#what-if-the-code-was-changed-and-nobody-knows-it)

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

- [192.168.1.1 Admin Password Incorrect? What to Try →](https://routeriphub.com/howto/192-168-1-1-admin-password-incorrect/)
- [How to Access Wireless Settings at 192.168.1.1 →](https://routeriphub.com/howto/wireless-settings-192-168-1-1/)
- [Why Does My Router’s IP Address Keep Changing? →](https://routeriphub.com/howto/router-ip-address-keeps-changing/)
