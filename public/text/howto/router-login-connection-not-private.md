# Router Login Page Shows “Your Connection Is Not Private”

Canonical HTML: https://routeriphub.com/howto/router-login-connection-not-private/

Login & Access 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


If you see “Your connection is not private” when opening [192.168.1.1](https://routeriphub.com/ip/192-168-1-1/), stop before entering a password. Check the address against your current gateway and read the browser’s error code. Some routers use a self-signed certificate, but the warning alone can’t tell you which device answered.

[Image: Chrome privacy warning for https://192.168.1.1 with NET::ERR_CERT_AUTHORITY_INVALID]

Stop before entering credentials when the browser cannot establish trusted HTTPS.

## Is this the same as the HTTP “Not secure” label?

No. An ordinary HTTP page can load with a **Not secure** label because its connection is unencrypted. A full-page HTTPS privacy error can mean the browser could not verify the site's identity. Neither should be treated as proof that you reached your router. A [red unsafe-site warning](https://support.google.com/chrome/answer/95617) is another reason to leave immediately.

[Image: iPhone Wi-Fi details showing the Router field 192.168.1.1]

Check the current gateway on the trusted home network; the address alone does not verify the certificate.

## Check where the browser took you

Suppose you normally sign in at home using a bookmark. You take the same laptop to a relative’s house, click the bookmark and get a certificate warning. Both routers can use the same local IP. Your bookmark still points to the same number, but you’ve reached a different network.

1. Close any login page you opened through a search result. Join your own main Wi-Fi network or connect directly to your router by Ethernet.
2. [Find the gateway on the active connection](https://routeriphub.com/find-router-ip/). On an iPhone, check **Router** in the current Wi-Fi network’s details. On Windows, look for **Default Gateway** under the active adapter in `ipconfig`.
3. Check the local login instructions for your exact router model. Enter the documented address directly and look at the address bar again once the page settles.

| Where you land | What to do |
| --- | --- |
| An unrelated website or public Wi-Fi sign-in | Close it. Check which network you joined. |
| Your provider’s gateway when you expected a mesh router | Use the mesh system’s app or find its management address. |
| The expected local address with a warning | Read the error details before deciding how to sign in. |

## What the certificate error means

[Chrome's help for certificate errors](https://support.google.com/chrome/answer/95669?hl=en) explains that several problems can produce the same headline. Expand the details to read the code. You can do that without continuing to the login form.

| Error contains | What to check first |
| --- | --- |
| `DATE_INVALID` | Check your device’s clock. If it’s correct, the certificate may be expired or not yet valid. |
| `COMMON_NAME_INVALID` | Compare the hostname in the manufacturer’s instructions with the address you entered. |
| `AUTHORITY_INVALID` | The browser can’t establish trust in the issuer. A locally generated certificate is one possible reason. |

[ASUS documents a self-signed certificate](https://www.asus.com/us/support/faq/1034294/) on its routers and shows `https://www.asusrouter.com:8443` in its HTTPS example. That port belongs to the example. Adding it to an unrelated router’s address won’t fix a certificate error.

[Image: Person reading the router model label with sensitive fields obscured]

Check the exact router model against its official support instructions.

## When the warning is new

A warning that starts after replacing a gateway deserves a fresh check, even if you kept the old Wi-Fi name. Open the manufacturer’s app if it was already paired. Compare the router model it shows with the label on your equipment.

| Where the warning appears | Next step |
| --- | --- |
| One work laptop, including on ordinary websites | Ask the IT administrator about the device’s certificate settings. |
| Only the router page, on two devices | Check the maker’s HTTPS instructions and [available router updates](https://routeriphub.com/howto/check-router-security-updates/). |
| A page asking you to install a certificate from an unfamiliar source | Close it and contact the manufacturer through its official support site. |

### Should I switch to HTTP or click through?

Avoid sending an admin password over an unencrypted connection. Knowing the gateway number is only one check; it doesn't establish that the certificate belongs to your router. If your router has a documented method to establish trusted HTTPS, follow the exact model's official instructions. Otherwise, use the official app or ask your provider to confirm the supported login method. Keep your browser’s certificate checks enabled. Don’t install a certificate from the warning page or turn off security software just to get past it.

### What if there’s no warning and the page just times out?

The browser may never have reached the router. Follow the [192.168.1.1 connection checks](https://routeriphub.com/howto/why-is-192-168-1-1-not-working/) before changing any security settings.

*RouterIPHub editorial guidance checked against browser and router manufacturer support documentation; the scenarios are illustrative, not device test results.*

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources Google Chrome and ASUS browser-security support documentation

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

- [Is this the same as the HTTP “Not secure” label?](https://routeriphub.com/howto/router-login-connection-not-private/#is-this-the-same-as-the-http-not-secure-label)
- [Check where the browser took you](https://routeriphub.com/howto/router-login-connection-not-private/#check-where-the-browser-took-you)
- [What the certificate error means](https://routeriphub.com/howto/router-login-connection-not-private/#what-the-certificate-error-means)
- [When the warning is new](https://routeriphub.com/howto/router-login-connection-not-private/#when-the-warning-is-new)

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

- [How to Change Your Router’s LAN IP Address Safely →](https://routeriphub.com/howto/change-router-lan-ip-address/)
- [How to Access Huawei Fiber Router Settings →](https://routeriphub.com/howto/access-huawei-fiber-router-settings/)
- [AT&T Device Access Code Not Working? →](https://routeriphub.com/howto/att-device-access-code-not-working/)
