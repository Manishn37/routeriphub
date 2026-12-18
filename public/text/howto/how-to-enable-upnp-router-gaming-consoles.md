# How Do I Enable UPnP on My Router for Gaming Consoles?

Canonical HTML: https://routeriphub.com/howto/how-to-enable-upnp-router-gaming-consoles/

Security & DNS 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


If one console can't host a lobby or join party chat, run its NAT test before changing your router. Try Universal Plug and Play (UPnP) only on a trusted home network you manage. Enable it on the router doing NAT, retest the console, and turn it back off if the problem doesn't improve.

**Quick Answer: How to Enable UPnP for Gaming Consoles**

Open your own router's admin page or app and find its UPnP switch, often under NAT or advanced settings. Save the change, relaunch the affected game, and compare the console's NAT result and the feature that was failing. If both worked before, leave the setting alone.

## What UPnP Does

When a compatible game or console needs a direct incoming connection, it can ask a router with UPnP enabled for a port mapping. The router translates traffic arriving at that port to a particular device on your home network. Without the mapping, the router normally has no way to know which device should receive an unsolicited connection.

This matters most when you're hosting a session or connecting directly to another player. Some games use dedicated servers or relay traffic instead, and may work fine with UPnP off. A mapping on your home router doesn't change the Wi-Fi signal, make downloads faster, or alter settings at your internet provider.

## When to Enable UPnP

Test the thing that's failing before changing anything. It's possible to download an update and still have trouble hosting. It's also possible to see a less permissive NAT result while the games and chat you use work normally.

| What you see | What to check first |
| --- | --- |
| One game can't connect, but others work | Check the game's service status and try another lobby. A router-wide change is a poor first move for a single outage. |
| Matchmaking or party chat repeatedly fails, and the console flags restrictive NAT | Note the current NAT result. A short UPnP test on your own trusted network can help separate a mapping issue from other causes. |
| Games lag or the console loses Wi-Fi | Try Ethernet if available and repeat the same activity. If drops stop on the cable, investigate Wi-Fi before changing NAT. |
| Xbox reports Double NAT, or you have an ISP gateway plus your own router | Identify which boxes are in router mode. A mapping on just one may not reach through the other. |

If you're gaming in a dorm, hotel, or on another network you don't administer, leave its settings alone and ask the network operator what it supports.

## How to Enable UPnP on a Standard Router

### Connect to Your Local Network

Join your main home Wi-Fi or use Ethernet. If the console is on a guest network, check which network it is actually connected to. Don't disable guest isolation to force the test. On a trusted home network, connect the console to the main network for a like-for-like test.

### Open Your Router Management Portal

Use your router's official app, or check the **Router** or **Default Gateway** address on a connected device and enter it in the browser address bar. See [how to find your router IP](https://routeriphub.com/find-router-ip/) if you don't know it. Before entering a password, confirm that the login page or status page matches your device.

### Sign In with Admin Credentials

Use the router admin credentials you set or the provider account for the official app. Your Wi-Fi password may be different. If the expected local page doesn't open, use the [router login troubleshooting guide](https://routeriphub.com/howto/why-is-192-168-1-1-not-working/) rather than guessing a different address or skipping an unexpected certificate warning.

### Navigate to the UPnP Menu

Use the NAT router, which may be the ISP gateway even when your mesh provides the Wi-Fi. A mesh in bridge or access-point mode normally isn't the device doing NAT. Consult the manual for the exact model if the setting isn't where you expect it.

### Turn UPnP On and Save

Note its starting state, turn the switch on and save. Reopen the screen to check that it stayed on. Keep the firewall and remote administration settings as they were. If UPnP was already enabled, don't add manual rules on top of it to see what sticks; move to the troubleshooting checks below.

### Reboot the Router and Gaming Console

Fully close the game and restart the console if the first retest is unchanged. Restart the router only if its instructions require it or you need to rule out a stale state; doing so briefly disconnects everyone. Wait for internet access to return, then rerun the NAT test and retry the same lobby or chat.

## Enable UPnP on Popular Router Brands

| Router or app | Where to look on supported models | What to confirm |
| --- | --- | --- |
| TP-Link Archer | **Advanced → NAT Forwarding → UPnP** | Match your Archer model and hardware revision. If there's a service list, it shows what the router has mapped, not whether a friend can join. |
| TP-Link Deco | **More → Advanced → NAT Forwarding → UPnP** in the Deco app | If your Deco is an access point, check the upstream router instead. |
| NETGEAR Nighthawk or Orbi | **Advanced → Advanced Setup → UPnP** on models that expose it | Leave advertisement settings at their existing values while testing. Change only the UPnP switch. |
| ASUS RT-Series or ROG Rapture | **WAN → Internet Connection → Enable UPnP** in supported ASUS web interfaces | Look in the WAN internet connection settings, not the separate Virtual Server page. |
| Linksys Velop or Hydra | **Connectivity → Administration** on supported Smart WiFi web interfaces | Menu availability varies. Don't turn on unrelated options such as allowing local devices to disable internet access. |
| Spectrum Wi-Fi 6 routers | **Advanced Settings** for the assigned router in **My Spectrum**, where available | If the switch is missing, check Spectrum's documentation for your equipment. Don't assume all Spectrum gateways offer it. |

## How to Verify NAT Type on Gaming Consoles

| Console | Where to run the test | How to interpret it |
| --- | --- | --- |
| PlayStation 5 (PS5) | **Settings → Network → Connection Status → Test Internet Connection** | Type 3 can interfere with some connection features. Type 2 can work behind a home router and doesn't prove UPnP is on. Don't chase Type 1 by taking the console outside the firewall. |
| Xbox Series X\|S & Xbox One | **Settings → General → Network settings → Test NAT type** | Record Open, Moderate, or Strict, and note any separate **Double NAT** or **UPnP not successful** message. Test multiplayer or party chat separately. |
| Nintendo Switch | **System Settings → Internet → Test Connection** | Record the letter-grade NAT result. Results don't translate directly to Xbox or PlayStation labels; compare before and after on the same Switch. |

**A fair before-and-after test:** Keep the console on the same Wi-Fi network or Ethernet connection for both runs. Write down the NAT result and error message, then use the same game account and try the same activity with the same friend if possible. If you changed the Wi-Fi connection, switched game servers, and toggled UPnP all at once, you won't know which change mattered.

A console's network test can tell you whether it got online and what kind of NAT result it saw. It can't confirm every game's lobby or chat behavior. PlayStation Network sign-in failing, for example, is a different observation from signing in successfully and not being able to join just one friend's lobby.

If the NAT label improves but the original symptom is still there, check the game or platform's status and the exact error message. Conversely, if the feature works even though the label didn't change, a different label isn't a reason by itself to make more changes.

## UPnP vs. Manual Port Forwarding: Which Should You Use?

| Question | UPnP | Manual port forwarding |
| --- | --- | --- |
| Who chooses what gets mapped? | A compatible app or device asks the router for a mapping. | You specify the service and device yourself. |
| What happens after the session? | Lifetime and cleanup depend on the client and router; don't assume the entry disappears immediately. | The rule generally stays configured until you remove or disable it. |
| What if two consoles need the same external port? | A router can't send one external port and protocol to two devices at once. A game that uses alternatives may still work. | A fixed rule points to one destination. Don't duplicate it for another console. |
| Does it fix NAT outside your home router? | No. | No. |

Leave both off when your games already work. If the console's test and your symptoms point to NAT, try one change at a time. [Manual port forwarding](https://routeriphub.com/howto/port-forwarding-gaming-servers/) is a separate option for a documented service, not an automatic substitute when the UPnP switch is missing.

## Troubleshooting UPnP & NAT Issues

**Two routers in a row:** An ISP gateway can still be routing even when you use a separate mesh for Wi-Fi. Check the operating mode of both devices and whether the downstream router's internet address is coming from the ISP gateway. There's no need to reset either box to identify that arrangement. If you only need the second device for coverage, check whether it supports [access-point mode](https://routeriphub.com/howto/two-routers-access-point-mode/) and which features it loses in that mode. Ask your provider before changing its equipment.

**One console works, a second doesn't:** Test each console on its own, then test both at the same time. If the failure appears only when both are playing, look for a game or console option documented for that situation. Note which device fails and avoid stacking manual rules on top of UPnP; that makes it harder to tell which mapping the router is using.

**Provider-side NAT:** If there is no second home router and your gateway shows a shared WAN address, ask the provider whether your service uses carrier-grade NAT (CGNAT). A local port mapping doesn't change provider-side NAT. Give the provider your console result and error message rather than assuming you need to pay for a static address.

**UPnP is already on but doesn't help:** Confirm the console is on the network of that router, check for a manufacturer firmware update, and retest after restarting the console. If your router shows a mapping list, a relevant entry tells you the router accepted a request, not that external peers can reach it. An empty list while the game is closed says very little.

**You're done testing:** Restore the original setting if there was no clear improvement. Keep remote admin and DMZ off for this test, and don't disable the router's firewall. On routers with a properly [isolated guest network](https://routeriphub.com/howto/guest-wifi-network-setup/), keep visitors and devices you don't trust separate from the main network.

### Manufacturer references

- [TP-Link: UPnP on Archer and Deco](https://www.tp-link.com/us/blog/2531/)
- [NETGEAR: UPnP settings](https://kb.netgear.com/24306/What-is-UPnP-and-how-do-I-enable-it-on-my-NETGEAR-router)
- [ASUS: WAN settings](https://www.asus.com/us/support/faq/1011715/)
- [Linksys: Smart WiFi Connectivity settings](https://support.linksys.com/kb/article/292-en/)
- [Spectrum: Advanced settings in My Spectrum](https://www.spectrum.net/support/internet/managing-advanced-settings-my-spectrum-app)
- [PlayStation: PS5 connection test](https://www.playstation.com/en-au/support/error-codes/ps5/np-104627-0/)
- [Nintendo: connection test](https://en-americas-support.nintendo.com/app/answers/detail/a_id/22462/~/how-to-use-the-internet-connection-test-on-nintendo-switch)

## FAQs

### What is UPnP on a router and why is it important for gaming?

On supported routers, UPnP lets a console request an incoming port mapping automatically. It can matter for certain peer-to-peer features, such as hosting or joining a particular lobby. A game that uses a relay or dedicated server may work fine with the feature off.

### Does enabling UPnP give my console an Open NAT type?

It can change the result, but there's no guarantee. The game, router and any upstream NAT all matter. Compare the same console's report before and after, and check whether the specific multiplayer or chat feature now works.

### Is UPnP safe to enable on a home router?

There's a trade-off: local apps that can reach the router's UPnP service may be able to request mappings too. Leave it off when you don't need it. If you use it, keep the router updated, use a trusted home network, and review what the router has mapped if it shows a list.

### Should I use UPnP or manual port forwarding for console gaming?

Neither is needed for a game that works. For a specific NAT problem, start with the console maker's diagnostic guidance. On a home router you administer, a reversible UPnP test is easier to compare than adding a bundle of rules. Try only one method at a time.

### What should I do if my router does not have a UPnP setting?

Look up its exact model and operating mode, then check the official app or provider support page. An access point may not show the switch because a different box handles routing. If the provider doesn't offer the setting, ask what it supports rather than looking for a hidden menu.

### Why is my NAT type still Strict even with UPnP enabled?

The router might have accepted a local mapping while another router or the ISP still controls the upstream connection. Check for two routing devices first, and ask the provider about shared addressing if there's only one. Don't disable the firewall to see whether the label changes.

## The Bottom Line

Run the console's network test before and after changing UPnP, then retry the exact task that failed. Keep the change only if it helps on a trusted home network. If it doesn't, restore the original setting and use the error message to decide what to check next.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

SourcesRouter manufacturer and console support documentation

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

- [What UPnP Does](https://routeriphub.com/howto/how-to-enable-upnp-router-gaming-consoles/#what-upnp-does)
- [When to Enable UPnP](https://routeriphub.com/howto/how-to-enable-upnp-router-gaming-consoles/#when-to-enable-upnp)
- [How to Enable UPnP on a Standard R&hellip;](https://routeriphub.com/howto/how-to-enable-upnp-router-gaming-consoles/#how-to-enable-upnp)
- [Enable UPnP on Popular Router Brands](https://routeriphub.com/howto/how-to-enable-upnp-router-gaming-consoles/#popular-routers)
- [How to Verify NAT Type on Gaming C&hellip;](https://routeriphub.com/howto/how-to-enable-upnp-router-gaming-consoles/#console-setup)
- [UPnP vs. Manual Port Forwarding: W&hellip;](https://routeriphub.com/howto/how-to-enable-upnp-router-gaming-consoles/#upnp-vs-port-forwarding)
- [Troubleshooting UPnP & NAT Issues](https://routeriphub.com/howto/how-to-enable-upnp-router-gaming-consoles/#troubleshooting)
- [Frequently Asked Questions](https://routeriphub.com/howto/how-to-enable-upnp-router-gaming-consoles/#faqs)
- [The Bottom Line](https://routeriphub.com/howto/how-to-enable-upnp-router-gaming-consoles/#bottom-line)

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

Based on manufacturer and provider documentation.
