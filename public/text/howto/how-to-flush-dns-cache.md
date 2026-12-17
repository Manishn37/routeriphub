# How to Flush DNS Cache on Windows, Mac, and Chrome

Canonical HTML: https://routeriphub.com/howto/how-to-flush-dns-cache/

Security & DNS 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


If one website fails to open on your computer but works on another device on the same Wi-Fi, a stale DNS entry is one possibility. On Windows, run `ipconfig /flushdns`. If only Chrome fails, clear its host cache first. On a Mac that uses `mDNSResponder`, see the Terminal steps below.

| Where it fails | What to clear | What you should see |
| --- | --- | --- |
| Several Windows apps | Windows DNS resolver cache: `ipconfig /flushdns` | Windows confirms that the DNS Resolver Cache was flushed. |
| Several Mac apps | Follow the Mac steps below if your version uses `mDNSResponder` | Check for errors, then retry the same hostname. |
| Only Chrome on this device | Chrome host cache: `chrome://net-internals/#dns` | The **Clear host cache** button may not show a success message. Retry the site. |

DNS is how your device looks up the address for a hostname. A local cache can remember an old answer or a failed lookup. Clearing the cache makes that device or app drop what it remembered; the DNS service it asks next may still have its own cached answer. That’s why flushing won’t correct a typo, publish a missing record, or bring an offline website back.

## Windows

### Windows 11 and Windows 10

1. Open Start, search for **Command Prompt**, and select **Run as administrator**. If this is a managed computer, don’t bypass the administrator prompt.
2. Run `ipconfig /flushdns` and press Enter.
3. Look for **Successfully flushed the DNS Resolver Cache**. Open the exact hostname again and see whether the browser still shows the same error. If Chrome alone still fails, follow the Chrome steps below.

[Microsoft’s ipconfig documentation](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig) explains that the command clears cached entries, including negative entries (cached failed lookups). It doesn’t change adapter settings, choose a different DNS server or clear the caches of other devices. If your command shows an error, don’t assume the cache was cleared.

[Image: Example of Windows Command Prompt showing ipconfig /flushdns and the DNS Resolver Cache success message]

Example: Windows confirms the resolver cache flush. Test the site separately.

### Windows 8 and Windows 7

On these older Windows versions, open Start, find **Command Prompt**, right-click it, and select **Run as administrator**. Use `ipconfig /flushdns` and look for the confirmation. Reopen the same site. The command won’t fix a browser that can no longer connect to a modern site, and it isn’t a reason to keep using an unsupported Windows release online.

## Mac

### macOS with mDNSResponder

Check **Apple menu → About This Mac** so you know which version you’re troubleshooting. If only one app fails, quit and reopen that app before changing anything system-wide. If several apps on this Mac disagree with another device on the same Wi-Fi, a local cache check makes more sense.

If your Mac uses `mDNSResponder` as its system resolver and you have administrator access, open **Terminal** and run:

```
sudo killall -HUP mDNSResponder
```

The `-HUP` part matters. It sends a signal to the named service; it is not a command to force it to quit. [Apple’s published macOS resolver source](https://github.com/apple-oss-distributions/mDNSResponder/blob/mDNSResponder-2559.40.32/mDNSMacOSX/daemon.c#L621-L634) shows the handler purging cached records and restarting DNS queries in that release. Don’t assume all older releases use the same service.

If Terminal asks for your password, it won’t echo what you type. Only proceed on a Mac you administer. A quiet return to the prompt doesn’t confirm that the site is fixed. Reopen the same hostname. If Terminal reports that no matching process was found or you don’t have permission, stop rather than trying a different service name.

### Older macOS Versions

Don’t assume the same Terminal instructions apply to every old Mac. Some past releases used different services. Confirm instructions for the exact version before using an administrator command. For a lower-risk first step, quit and reopen the affected apps, or restart the Mac if the problem affects multiple apps and you can interrupt your work. Retry the same hostname before changing DNS settings.

## Google Chrome

If another browser on the same device opens the site but Chrome doesn’t, start with Chrome rather than the router.

1. Enter `chrome://net-internals/#dns` in Chrome’s address bar.
2. Click **Clear host cache**. It may do nothing visible when clicked.
3. Open the same hostname again. If you’re comparing browsers, make sure both use the same hostname, including any `www.` prefix.

The **Sockets** tab at `chrome://net-internals/#sockets` has a separate **Flush socket pools** control. You generally don’t need it to clear Chrome’s host cache. If you still suspect a reused connection, save active browser work and quit and reopen Chrome. Flushing open connections can interrupt tabs in use. Don’t clear your cookies, browsing history or saved passwords just to troubleshoot a hostname.

On a managed browser, the internal page may be unavailable. If it doesn’t open, compare with another browser and ask your administrator rather than changing policies or installing an extension.

## When to Flush DNS

DNS can also be working when a site shows **HTTP 403**, **404** or a certificate warning. Those are different failure modes. A cache flush isn’t a reason to bypass a browser warning. If a router login fails at a numeric address such as [192.168.1.1](https://routeriphub.com/ip/192-168-1-1/), the numeric address itself doesn’t need DNS lookup. Start with the [router access checks](https://routeriphub.com/howto/access-my-router-settings-page/) instead.

The cleanest clues are a recently moved website still opening on its old server on just one device, or a hostname that used to fail but now works on another device. Check the exact URL first. If almost everything fails, see whether the device has internet access before assuming DNS is at fault.

| Symptom | First check | What the result tells you |
| --- | --- | --- |
| `DNS_PROBE_FINISHED_NXDOMAIN` | Check the spelling and compare the same hostname on another device. | If both devices fail, a missing record or upstream answer is possible. Repeated local flushes are unlikely to help. |
| `ERR_NAME_NOT_RESOLVED` | Try the exact address in a second browser. | If only Chrome fails, clear Chrome’s host cache. If both fail, compare another device before changing settings. |
| `DNS_PROBE_STARTED` doesn’t go away | Try an unrelated known-working site. | If multiple sites fail, troubleshoot the connection or resolver first. The message alone doesn’t identify the cause. |
| `DNS_PROBE_FINISHED_BAD_CONFIG` | Check whether this is a work/VPN network or a home device with manually configured DNS. | Don’t overwrite required settings. On a home device, compare with a working device first. |

## If the Problem Continues

- **Only this device fails:** Try a second browser and compare with another device on the same network. If you recently changed a browser setting, check that before making router-wide changes.
- **Everything on home Wi-Fi fails, but cellular works:** Check whether other websites work on Wi-Fi. If none do, start with [Wi-Fi connected but no internet](https://routeriphub.com/howto/wifi-connected-no-internet-android-iphone/). If you reboot the router, use its power control or unplug and reconnect it. Expect a brief outage for everyone on the network. Wait for the internet indicator to return to its usual state before retesting. Don’t press the factory-reset button, which can erase its configuration.
- **The same domain fails on unrelated networks:** If you own the domain, compare DNS answers using the [DNS Propagation Checker](https://routeriphub.com/tools/dns-propagation/). A result there is a comparison point, not proof of what your browser is using. If you don’t own the site and other sites work, the site operator may need to fix the record. When a record has just changed, an upstream resolver may keep the previous answer until its cache lifetime expires. A local flush doesn’t shorten that wait.
- **The problem only occurs on a VPN or work network:** Ask the network administrator before changing DNS or disabling required protections. Some private hostnames only resolve through the approved connection. For your own home equipment, review the [router DNS guide](https://routeriphub.com/howto/change-router-dns/) before making a change that affects everyone.

## FAQs

### What does flushing the DNS cache actually do?

It removes the cached lookup entries for the layer you clear. Windows’ command clears the Windows DNS resolver cache. Chrome’s button clears its host cache. Neither clears the DNS service’s cache or updates a website’s records.

### When should I flush my DNS cache?

Try it when one device or browser still cannot resolve an address that works elsewhere, especially after a hostname change. A comparison with another device is more useful than repeatedly flushing when the same error appears everywhere.

### Does flushing DNS delete my browsing history or saved passwords?

No. The cache commands in this guide don’t clear browser history, saved passwords or cookies. You don’t need to use Chrome’s Delete browsing data control.

### What does 'Successfully flushed the DNS Resolver Cache' mean?

It means the Windows cache command completed. It doesn’t confirm that the hostname now resolves or that the website is reachable. Reopen the address to check that separately.

### Why do I need to clear Chrome's DNS cache separately from Windows or Mac?

You may not need to. Try Chrome’s host cache if the problem appears in Chrome but the same address already works in another browser, or if the operating-system flush did not change what Chrome shows.

### What if flushing DNS does not fix my connection error?

Compare the same hostname in another browser, on another device, then on a different network. The pattern helps distinguish a browser, home connection or website problem. Don’t factory-reset your router for a single failing website.

## The Bottom Line

Clear the cache where the problem shows up, then retry the same address. If a single hostname fails from multiple networks, a local cache flush is unlikely to fix it. If every site fails only on your Wi-Fi, troubleshoot the connection before changing DNS.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources Microsoft ipconfig documentation, Apple mDNSResponder source, and Chromium net-internals source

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

- [Windows](https://routeriphub.com/howto/how-to-flush-dns-cache/#windows-dns-flush)
- [Mac](https://routeriphub.com/howto/how-to-flush-dns-cache/#mac-dns-flush)
- [Google Chrome](https://routeriphub.com/howto/how-to-flush-dns-cache/#google-chrome-dns-flush)
- [When to Flush DNS](https://routeriphub.com/howto/how-to-flush-dns-cache/#when-to-flush-dns)
- [If the Problem Continues](https://routeriphub.com/howto/how-to-flush-dns-cache/#if-the-problem-continues)
- [Frequently Asked Questions](https://routeriphub.com/howto/how-to-flush-dns-cache/#faqs)
- [The Bottom Line](https://routeriphub.com/howto/how-to-flush-dns-cache/#bottom-line)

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

- [Port Forwarding Guide →](https://routeriphub.com/howto/port-forwarding-gaming-servers/)
- [Change Router DNS →](https://routeriphub.com/howto/change-router-dns/)
- [Guest Wi-Fi Setup →](https://routeriphub.com/howto/guest-wifi-network-setup/)

VB

[Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Network Support Engineer • 12+ Yrs

Commands and terminology checked against documentation; no physical hardware test is claimed.
