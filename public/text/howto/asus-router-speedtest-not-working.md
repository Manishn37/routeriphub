# ASUS Router Speedtest Not Working: Causes and Fixes

Canonical HTML: https://routeriphub.com/howto/asus-router-speedtest-not-working/

Wi-Fi & Mesh 5 min read • [All Setup Guides](https://routeriphub.com/howto/)


[Image: A router beside a laptop with an unavailable Internet Speed test on screen.]

When the built-in router test fails, check whether an independent speed test still works.

If your ASUS router’s Speedtest won’t start but websites load normally, check your model’s support status before resetting the router. On October 1, 2026, ASUS discontinued the built-in test on end-of-life routers and began requiring compatible firmware on supported models. The change doesn’t affect Wi-Fi or internet access.

## Check which test is failing

Connect your phone to your ASUS router’s Wi-Fi and turn off mobile data for this check. Open a new website. If several sites won’t load on two devices, check the router’s internet connection and your provider’s outage notices first.

If browsing works, run Ookla’s Speedtest in your phone’s browser. Then try **Internet Speed** in the ASUS Router app. The first test includes the Wi-Fi connection to your phone. The second runs on the router itself.

| Where you start the test | What it measures |
| --- | --- |
| ASUS Router app Settings → QoS → Internet Speed → Go | From the router to the test server |
| Router settings in a browser Adaptive QoS → Internet Speed → Go | From the router to the test server |
| A speed-test website in your phone’s browser | From your phone to the server, including the Wi-Fi link |

For the web interface, sign in at your router’s current gateway address. On many ASUS networks it’s [192.168.50.1](https://routeriphub.com/ip/192-168-50-1/). If that page won’t open, [find the address your device is using](https://routeriphub.com/howto/access-my-router-settings-page/).

**If only the app fails, leave the router settings alone.** Update the ASUS Router app, reopen it and make sure you’ve selected the same router. Turn mobile data back on after the comparison.

## Does your ASUS model still support Speedtest?

Copy the full model and hardware revision from the label. Open the [ASUS Speedtest service notice](https://www.asus.com/us/support/faq/1057454/) and follow the **End-of-Life Product List** link. Match the full name, including **Pro** or **V2**, and check any regional restrictions.

| What you find | What to do |
| --- | --- |
| The end-of-life entry covers your router | Run a speed test on a computer connected by Ethernet. Check whether your [router still gets security updates](https://routeriphub.com/howto/check-router-security-updates/). |
| Your model is supported and the notes mention Speedtest | Compare your installed version with the release notes. |
| Internet Speed is missing from both menus | If it was never there, check the manual for feature support. If it disappeared, check the firmware notes. |

### RT-AX86U and RT-AX86U Pro have different listings

The [US firmware notes for the RT-AX86U and RT-AX86S](https://www.asus.com/us/supportonly/rtax86u/helpdesk_bios/) mention a Speedtest change in version `3.0.0.4.388_24648`, dated December 16, 2026. ASUS makes the Speedtest note conditional: a firmware download appearing on the support page is not proof the built-in test still works on an end-of-life router.

ASUS lists both models as end of life. The **RT-AX86U Pro** has a separate entry marked **only EU**. If you own a Pro outside the EU, check its regional support page before assuming the test is gone.

## How to update the router and check the result

1. In the router’s web interface, open **Administration → Firmware Upgrade**. Copy the full version number.
2. On the ASUS product page for your exact model, open **Support → Driver & Utility → BIOS & Firmware**. Search the release notes for **Speedtest**. Don’t downgrade to an older version just because it mentions the test.
3. Back up your settings before updating. If the router shows **Update now**, select it and follow the prompts. In the ASUS Router app, the equivalent check is **Settings → Firmware Upgrade → Check Firmware Version**. Leave the router powered on until it finishes restarting.
4. Reconnect and confirm the new version appears. Select **Internet Speed → Go**. Look for fresh download and upload results.

If the test stalls after it picks a server, select another nearby server if you can. If the list stays empty in both the app and the web interface, try again later before changing any settings.

## What if Speedtest finishes but the speed looks wrong?

Plug a laptop into a LAN port on the main router. Turn off the laptop’s Wi-Fi and pause large transfers. Run the laptop’s browser test and the router test one at a time, using the same server if both tests let you choose it. Turn the laptop’s Wi-Fi back on when you’re done.

| What you see | Where to look next |
| --- | --- |
| The router and wired laptop are fast, but the phone is slow | [Test Wi-Fi in two locations](https://routeriphub.com/howto/wifi-slow-in-one-room/) with the same phone. |
| Only the router test is slow | Repeat both tests on another nearby server before reporting a line fault. |
| Only the wired laptop is slow | Check the laptop’s adapter, cable and [Ethernet link speed](https://routeriphub.com/howto/ethernet-stuck-at-100-mbps/). |
| Both wired and router results are low | On models that show it, open **Network Map → Status**. Under **Ethernet ports**, check the WAN link to your modem or fiber box. |

[Image: Close-up of a router with Ethernet cables in the labeled WAN and LAN ports]

The WAN cable goes toward the modem or fiber box. The wired test device connects to a LAN port.

Suppose you pay for 500 Mbps and see **100 Mbps** beside a port. A 100 Mbps link on the laptop’s LAN port can limit the laptop alone. The same reading on the WAN port can limit both tests. If both ends support gigabit Ethernet, swap the cable on that link and check the port speed again.

## Frequently asked questions

### Do I need to enable Adaptive QoS for a browser speed test?

No. You can run a test in your browser without changing any QoS settings. On supported ASUS firmware, the built-in tool is listed under Adaptive QoS, but that menu location does not change how your browser test works.

### Why does ASUS say my firmware is up to date if Speedtest still fails?

The updater checks for a newer firmware version. An older router can have its final release installed and still lose Speedtest support. Check the end-of-life list separately. If the support status is unclear, ask ASUS to confirm it for your region and hardware revision.

### Will a factory reset bring Speedtest back?

A reset can’t restore a service ASUS has retired. It can also erase working internet and Wi-Fi settings. If your model is still supported and both router menus fail, save the error message and check with ASUS before clearing the configuration.

### Who should I contact if the server list stays empty?

If a wired browser test works and only the router test fails, contact ASUS with the model, region, firmware version and exact error. If multiple devices also lose internet or repeatedly get poor wired speeds, give your provider the results and the times you tested.

*This guide is based on ASUS documentation. It includes no hands-on router test results.*

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources ASUS Support, the ASUS end-of-life list and model firmware release notes

Updated Dec 22, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

### Table of Contents

- [Check which test is failing](https://routeriphub.com/howto/asus-router-speedtest-not-working/#check-which-test-is-failing)
- [Does your ASUS model still support Speedtest?](https://routeriphub.com/howto/asus-router-speedtest-not-working/#does-your-asus-model-still-support-speedtest)
- [How to update the router and check the result](https://routeriphub.com/howto/asus-router-speedtest-not-working/#how-to-update-the-router-and-check-the-result)
- [What if Speedtest finishes but the speed looks wrong?](https://routeriphub.com/howto/asus-router-speedtest-not-working/#what-if-speedtest-finishes-but-the-speed-looks-wrong)
- [Frequently asked questions](https://routeriphub.com/howto/asus-router-speedtest-not-working/#frequently-asked-questions)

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

- [Windows 11 Wi-Fi After Sleep →](https://routeriphub.com/howto/windows-11-wifi-disconnects-after-sleep/)
- [Internet Slow at Night →](https://routeriphub.com/howto/why-is-my-internet-slow-at-night/)
- [TP-Link Extender Not Working →](https://routeriphub.com/howto/tp-link-extender-not-working/)
