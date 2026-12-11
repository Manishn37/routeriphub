# How to Flush DNS Cache on Windows, Mac, and Chrome

Canonical HTML: https://routeriphub.com/howto/how-to-flush-dns-cache/

Security & DNS 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


Flushing the DNS cache removes outdated or incorrect website-address records stored on your device or browser. Use it when a website will not load, shows the wrong server, or you recently changed DNS settings.

Quick Answer: How to Flush DNS Cache Across Operating Systems

Windows: `ipconfig /flushdns` • Mac: `sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder` • Chrome: `chrome://net-internals/#dns` → Clear host cache

Flushing the DNS cache purges cached domain-to-IP address translations stored locally by your operating system and web browser. This forces your system to retrieve fresh records from your DNS servers, instantly fixing `DNS_PROBE_FINISHED_NXDOMAIN` and server mismatch errors.

| Operating System / Browser | Tool to Open | Command or Navigation Path | Expected Output |
| --- | --- | --- | --- |
| **Windows 11 & 10** | Command Prompt (Admin) | `ipconfig /flushdns` | *Successfully flushed the DNS Resolver Cache.* |
| **Windows 8 & 7** | Command Prompt (Admin) | `ipconfig /flushdns` | *Successfully flushed the DNS Resolver Cache.* |
| **macOS (Modern)** | Terminal | `sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder` | Password prompt → Silent clean exit |
| **macOS (Legacy)** | Terminal | `sudo killall -HUP mDNSResponder` | Silent daemon reload |
| **Google Chrome DNS** | Chrome Omnibox | `chrome://net-internals/#dns` | Click **Clear host cache** |
| **Google Chrome Sockets** | Chrome Omnibox | `chrome://net-internals/#sockets` | Click **Flush socket pools** |

[Image: Technical diagram showing how to flush DNS cache on Windows via Command Prompt, macOS via Terminal, and Google Chrome via net-internals]

Overview: How to purge the local DNS resolver cache on Windows, macOS, and Google Chrome to resolve host unreachable and DNS timeout errors.

## Windows

### Windows 11 and Windows 10

1. Press **Windows + R** on your keyboard to open the Run dialog.
2. Type `cmd` and press **Ctrl + Shift + Enter** to open Command Prompt with administrator privileges.
3. Type the command below and press **Enter**:
   ```
   ipconfig /flushdns
   ```
4. Wait for the confirmation message:
   ```
   Successfully flushed the DNS Resolver Cache.
   ```
5. Close Command Prompt and reopen the website in your browser.

[Image: Windows 11 Command Prompt running ipconfig /flushdns with successful resolver cache flush confirmation]

Figure 1: Executing ipconfig /flushdns with elevated administrator privileges in Windows 11.

### Windows 8 and Windows 7

1. Click **Start**.
2. Type `cmd` in the search box.
3. Right-click **Command Prompt** and choose **Run as administrator**.
4. Enter:
   ```
   ipconfig /flushdns
   ```
5. Press **Enter**.

## Mac

### macOS Ventura, Monterey, Big Sur, Catalina

1. Open **Terminal** from **Applications &gt; Utilities** or via Spotlight (Cmd + Space).
2. Enter this command:
   ```
   sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder
   ```
3. Press **Enter**.
4. Enter your Mac login password when prompted (characters will not show on screen for security).
5. Press **Enter** again.

The command does not always display a confirmation message. Once it completes and returns to the prompt, the DNS cache has been cleared.

### Older macOS Versions

For older macOS versions (macOS Sierra, El Capitan, Yosemite), use:

```
sudo killall -HUP mDNSResponder
```

If that does not work (OS X Yosemite 10.10.0–10.10.3), try:

```
sudo discoveryutil mdnsflushcache
```

## Google Chrome

Chrome keeps its own internal DNS cache, separate from Windows or macOS.

1. Open Chrome.
2. Type this into the address bar:
   ```
   chrome://net-internals/#dns
   ```
3. Press **Enter**.
4. Click **Clear host cache**.
5. Open a new tab and test the website again.

[Image: Google Chrome net-internals DNS settings page showing Clear host cache and Flush socket pools buttons]

Figure 2: Clearing Chrome's internal host resolver cache and flushing socket pools in chrome://net-internals.

Chrome may also store open socket connections to previous IP addresses. To clear those as well:

1. Type this in the address bar:
   ```
   chrome://net-internals/#sockets
   ```
2. Click **Flush socket pools**.
3. Restart Chrome.

## When to Flush DNS

Flush your DNS cache if:

- A website will not load even though it works on another device.
- You changed DNS servers, such as moving to Google DNS or Cloudflare DNS.
- A website recently changed servers but still opens the old version.
- You see DNS-related errors such as `DNS_PROBE_FINISHED_NXDOMAIN`.
- You changed hosting, domain settings, or website DNS records.

| Browser Error Code | Root Cause | Recommended Fix |
| --- | --- | --- |
| `DNS_PROBE_FINISHED_NXDOMAIN` | Negative DNS cache or unpropagated A-record | Run `ipconfig /flushdns` & test in Chrome Incognito |
| `ERR_NAME_NOT_RESOLVED` | Operating system resolver cannot resolve host | Flush DNS & reboot your home router |
| `DNS_PROBE_STARTED` | DNS lookup request is timing out | Disconnect VPN/proxy & switch to Cloudflare (1.1.1.1) |
| `DNS_PROBE_FINISHED_BAD_CONFIG` | Invalid DNS IP entered in network adapter | Set DNS to Automatic (DHCP) or Google (8.8.8.8) |

## If the Problem Continues

If flushing DNS does not fix the issue:

1. **Restart your router:** Power cycle your router by disconnecting its power adapter for 30 seconds. Routers maintain an internal DNS proxy cache that can serve stale translations to all connected home devices (see our [30-Second Hard Reset Guide](https://routeriphub.com/howto/30-second-hard-factory-reset/)).
2. **Restart your computer or phone:** Reboots system-level networking services and cleans temporary socket bindings.
3. **Change your DNS servers to Cloudflare DNS or Google DNS:** Switch from your ISP's default resolver to Cloudflare (`1.1.1.1` and `1.0.0.1`) or Google (`8.8.8.8` and `8.8.4.4`) using our complete [How to Change Router DNS Guide](https://routeriphub.com/howto/change-router-dns/).
4. **Disable VPN, proxy, or browser extensions temporarily:** VPN clients (such as NordVPN or ExpressVPN) and proxy extensions reroute DNS traffic through encrypted virtual network interfaces, bypassing your local DNS resolver cache.
5. **Test the website in another browser:** Open the target URL in Firefox, Microsoft Edge, or Safari to determine if the issue is restricted to Chrome's local profile.
6. **Check whether the website works on another device:** Connect your smartphone to cellular data or verify with our [DNS Propagation Checker](https://routeriphub.com/tools/dns-propagation/) to confirm whether the issue is local or server-side.

## FAQs

### What does flushing the DNS cache actually do?

Flushing the DNS cache erases your operating system and web browser's local database of recently resolved domain-to-IP address translations. This forces your device to perform a fresh DNS lookup from configured resolvers (e.g. Cloudflare 1.1.1.1, Google 8.8.8.8, or your ISP gateway).

### When should I flush my DNS cache?

You should flush your DNS cache whenever a website fails to load with errors like DNS_PROBE_FINISHED_NXDOMAIN or ERR_NAME_NOT_RESOLVED, after changing your router or computer DNS servers, or when a recently migrated domain still displays its old server content.

### Does flushing DNS delete my browsing history or saved passwords?

No. Flushing the DNS cache only deletes IP resolution records in the operating system resolver and browser host cache. It does not affect cookies, browsing history, form autofill data, or saved login credentials.

### What does 'Successfully flushed the DNS Resolver Cache' mean?

This confirmation message means that Windows has wiped all cached A, AAAA, and CNAME records from memory. Your next web request will immediately query your active DNS server for current routing information.

### Why do I need to clear Chrome's DNS cache separately from Windows or Mac?

Google Chrome maintains an internal, independent socket pool and host resolver cache designed to speed up browsing. Even if you clear your OS cache, Chrome may continue serving stale IP mappings until you clear chrome://net-internals/#dns and restart the browser.

### What if flushing DNS does not fix my connection error?

If flushing DNS fails to restore access, power cycle your router to clear its internal DNS forwarding proxy, switch your router DNS to Cloudflare (1.1.1.1) or Google (8.8.8.8), disable any active VPN or proxy software, and test the website on another device connected to the same network.

## The Bottom Line

Use `ipconfig /flushdns` on Windows, the Terminal command on Mac, and **Clear host cache** in Chrome. These steps remove stored DNS records and force your device or browser to request fresh information.

**Fastest fix:** Flush DNS on your operating system first, then clear Chrome’s host cache if the website still fails to load.

VB

Written & Tested by [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Reviewed by [RouterIPHub Technical Lab](https://routeriphub.com/about/) ✓ Hardware Verified

Updated Nov 13, 2026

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

Verified against physical gateway hardware in the **RouterIPHub Engineering Lab**.
