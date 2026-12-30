# TP-Link Deco Keeps Disconnecting? Find Which Unit Is Failing

Canonical HTML: https://routeriphub.com/howto/tp-link-deco-keeps-disconnecting/

Wi-Fi & Mesh 12 min read • [All Setup Guides](https://routeriphub.com/howto/)


Quick Answer

If your TP-Link Deco keeps disconnecting, leave one device connected to the main Deco and check a second device in the room where Wi-Fi drops. When it happens again, try loading a new page on both. Which device stays online tells you where to look first.

[Image: White mesh Wi-Fi unit with a red status light on a hallway console]

A red status light is a clue; check the exact model and whether other devices still work.

## What went offline?

| During the dropout | Where to start |
| --- | --- |
| The wired laptop and the phone both lose internet | [Check the connection feeding the main Deco](https://routeriphub.com/howto/tp-link-deco-keeps-disconnecting/#the-whole-house-loses-internet). |
| The laptop stays online but several devices drop in one room | [Test the satellite in that room](https://routeriphub.com/howto/tp-link-deco-keeps-disconnecting/#only-one-room-keeps-disconnecting). |
| The unit goes dark or turns yellow | [Watch for a restart](https://routeriphub.com/howto/tp-link-deco-keeps-disconnecting/#the-lights-change-just-before-the-drop). |
| Only one phone drops while moving | [Check the switch between units](https://routeriphub.com/howto/tp-link-deco-keeps-disconnecting/#one-phone-drops-while-other-devices-work). |
| Browsing works but the app reports an outage | [Refresh the network map](https://routeriphub.com/howto/tp-link-deco-keeps-disconnecting/#why-does-the-deco-app-say-offline-when-the-internet-works). |

**Before you reboot the main Deco**, note the time and its light color. For an unstable main Deco, [TP-Link asks for a system log](https://www.tp-link.com/us/support/faq/2428/) within one hour of the outage, before you restart the unit. [Save the log now](https://routeriphub.com/howto/tp-link-deco-keeps-disconnecting/#save-a-log-before-the-next-restart) if you’re collecting evidence for support.

## Make sure you’re testing two different Decos

Standing next to the bedroom Deco doesn’t mean your phone has switched to it. The phone may still be using the unit downstairs. If both test devices are connected to the same Deco, you can miss the fault in the other room.

1. Find the **main Deco**. In a typical home, it’s the one connected by cable to your modem, fiber terminal or internet provider’s gateway. The other units are satellites.
2. Leave a laptop connected to a spare LAN port on the main Deco and turn off the laptop’s Wi-Fi. If you’re using Wi-Fi on both devices, check which unit each one has joined.
3. In the Deco app, tap **Online Clients**, select the device and look for **Linked Deco** or **Connected to**. You can also open the network map and check each unit’s client list. [TP-Link shows both methods](https://www.tp-link.com/us/support/faq/3036/) on supported models.
4. Turn off mobile data on your test phone so it can’t switch to cellular. When the connection drops, open two unrelated websites on both devices. Turn mobile data and the laptop’s Wi-Fi back on afterward.

If your app doesn’t show the linked unit, record the test by room. You can still narrow down the problem, but hold off on blaming a particular Deco. See [Deco app login and discovery troubleshooting](https://routeriphub.com/howto/tp-link-deco-app-not-working/).

[Image: Ethernet cable connected between a laptop and white mesh Wi-Fi unit]

Use a wired device as your reference while a second device tests the room where Wi-Fi drops.

## The whole house loses internet

If the wired laptop and the phone both stop loading pages, check the connection feeding the main Deco. A phone can keep its Wi-Fi icon even when the provider’s connection has gone down.

| What you can test during the outage | What the result tells you |
| --- | --- |
| Your provider’s gateway has its own Wi-Fi. Join it and try the same sites with mobile data off. | If they load there, the problem may be in the Deco path; check the cable first. If they fail there too, the gateway or provider connection may be at fault. Check for a provider outage. |
| The wired laptop still works but Wi-Fi devices in several rooms fail. | The main Deco’s wired connection worked in this test. Check whether the affected devices share a satellite or lose Wi-Fi while moving. |
| The modem or fiber terminal has a new fault light. | Record its label and the outage time for your provider. Leave the fiber cable connected. |

Skip the separate Wi-Fi test if you have a plain modem or a gateway in bridge mode. After saving the log, try a known-good Ethernet cable between the same two ports. Wait through the period when the connection usually drops before deciding the cable fixed it.

## Only one room keeps disconnecting

Open the network map and tap the satellite in that room. Check how it connects to the rest of the mesh. That link is called *backhaul*. Your phone’s Wi-Fi bars tell you very little about it.

### If the satellite uses Wi-Fi

Move the satellite toward a working Deco. An open landing often gives you a better test than the far corner of a bedroom. [TP-Link recommends two bars](https://www.tp-link.com/us/support/faq/1446/) for the signal the satellite receives from its source Deco. Check that reading in the app.

Go back to the original trouble spot with the phone. Confirm the phone is still using the satellite, then repeat the activity that usually fails. If you only test beside the relocated unit, you won’t know whether the bedroom still has coverage.

[Image: Person moving a white mesh Wi-Fi unit from a cabinet to an open console]

Move a wireless satellite into an open location nearer a working Deco, then test the original trouble spot.

### Does the problem follow the unit or stay in the room?

If you have two wireless satellites, label them A and B. Swap their locations, keeping each one with its own power adapter. Leave the main Deco in place. Remember that the room names in the app may still describe the old locations.

| After the swap | What to check next |
| --- | --- |
| A drops again in its new room. B works in the old trouble spot. | The trouble followed A and its adapter. Check power and share the result with TP-Link before replacing hardware. |
| B now drops in the original room. A stays online. | The location is the common factor. Try another outlet there and check the satellite’s signal back to the mesh. |
| Both stay online for now. | Repeat the test at the usual trouble time. Moving the units also restarted them, so a short improvement can be misleading. |

If you have only one satellite, try it in the same room as the main Deco first. A stable connection there gives you a reason to experiment with placement before spending money on a replacement.

### If the satellite uses Ethernet

Check the map for **Ethernet**. If the app shows Wi-Fi despite a connected cable, temporarily bypass the wall jack and switch with a known-good cable between the two Decos. Disconnect the satellite’s old cable first. Leave the main Deco’s internet cable in place.

In router mode, keep wired satellites on the LAN side of the main Deco. Access point mode also allows connections through the upstream router’s LAN. [TP-Link’s wiring guide](https://www.tp-link.com/us/support/faq/1794/) shows both layouts.

If the direct connection stays online, put the original cable, wall run and switch back into the path one at a time. Check the map after each change. If it still shows Wi-Fi, follow the [Deco Ethernet backhaul checks](https://routeriphub.com/howto/tp-link-deco-ethernet-backhaul/) for port and switch issues.

## The lights change just before the drop

Watch a full cycle. A light that goes out and then turns solid yellow during startup points toward power or a restart; a scheduled LED-off period alone does not. A satellite that stays powered and pulses red calls for a different test.

| Deco model | Light to watch | First check |
| --- | --- | --- |
| M4 | Pulsing red | Check the link to the main Deco. Steady white is the normal connected state. |
| M5 | Solid red | This is a general fault indication. Test a second device and check the main Deco before moving anything. |
| X20, X55, XE75 and BE85 | Pulsing red on a satellite | Check its wireless source or Ethernet path. Solid red alone gives less information. |

Use the [Deco red-light guide](https://routeriphub.com/howto/tp-link-deco-red-light/) if the light stays red. The M5’s light behavior can differ between hardware revisions, so consult the exact unit’s manual before drawing conclusions. Check the [LED chart for your model](https://www.tp-link.com/us/support/faq/1464/) and hardware revision before interpreting a different pattern.

For repeated restarts, check the original power adapter and try a known-working wall outlet. If the unit is installing firmware, let it finish before unplugging anything.

## One phone drops while other devices work

If a call cuts out on the stairs, try the same call while standing still at each end of the route. Then walk the route again with a second phone. Check which Deco each phone uses before and after the drop.

A phone that works in both rooms but drops during the walk may be struggling to switch between units. If only one phone does it, start with that phone’s software and Wi-Fi settings. Leave the rest of the mesh unchanged while you compare.

For a stationary camera that connects to a distant Deco, look for **Online Clients → camera → Connection Preference**. On [supported systems](https://www.tp-link.com/us/support/faq/3480/), try a closer unit. Confirm that the camera actually switches and stays online. Return to Auto if the change doesn’t help.

## Save a log before the next restart

On a Deco that supports web management, connect locally and open `tplinkdeco.net` or [192.168.68.1](https://routeriphub.com/ip/192-168-68-1/) if that’s still its address. In access point mode, check the upstream router’s client list for the Deco’s assigned address.

1. Confirm you’re on your own Deco’s login page. Stop before entering a password if you encounter an unexpected privacy or certificate warning, and verify the address and the model’s instructions. Sign in with the owner’s TP-Link ID password.
2. Open **Advanced → System → System Log**. Set **Log Type** to **ALL** and choose **Save to Local**.
3. Look in Downloads for the [exported log](https://www.tp-link.com/us/support/faq/4825/). Share it privately through your support case. If the page won’t open, follow the [Deco web access guide](https://routeriphub.com/howto/access-tp-link-deco-without-app/).

If the local dashboard and app are unavailable, collect the time, light pattern, affected rooms and what kept working instead. Do not restart just to obtain a log.

A useful support note describes what kept working. For example, “At 8:10 p.m. Eastern, both bedroom devices lost internet for 45 seconds. The laptop wired to the main Deco kept loading pages. The bedroom X55 pulsed red and reconnected on its own.”

## Common questions about Deco dropouts

### Why does the Deco app say offline when the internet works?

The map can be out of date. Check that a working device is actually connected through the unit marked offline. Then tap that unit in the app and choose **Check Again** if available. [TP-Link also suggests](https://www.tp-link.com/us/support/faq/1898/) pulling down to refresh the map or reopening the app.

### Should I update Deco firmware or factory reset it?

Save the log first. Once the network and power are stable, check **More → System → Update Deco** in the app and follow the prompts for any [available firmware update](https://www.tp-link.com/us/support/faq/1599/). A factory reset erases settings and can make an intermittent problem harder to reproduce. Leave it for a specific recovery step. Do not interrupt power or networking while firmware is installing.

**How we checked this guide**

We checked the status lights, client lists and log instructions against TP-Link’s Deco support guides. We didn’t perform hands-on hardware tests.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources TP-Link Deco support documentation

Updated Dec 30, 2026

### Default Gateway Directories & Subnets

Access login sheets and diagnostic consoles for major RFC 1918 private gateway subnets:

[192.168.1.1 Gateway Hub →](https://routeriphub.com/ip/192-168-1-1/)[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[10.0.0.1 Gateway Hub →](https://routeriphub.com/ip/10-0-0-1/)[192.168.1.254 Gateway Hub →](https://routeriphub.com/ip/192-168-1-254/)[All Gateway IPs Directory →](https://routeriphub.com/ip/)

### Router Manufacturer Portals

Browse factory default credentials, setup guides, and model databases by brand:

[Netgear Routers →](https://routeriphub.com/brands/netgear/)[TP-Link Routers →](https://routeriphub.com/brands/tp-link/)[ASUS Routers →](https://routeriphub.com/brands/asus/)[Linksys Routers →](https://routeriphub.com/brands/linksys/)[Cisco Routers →](https://routeriphub.com/brands/cisco/)[D-Link Routers →](https://routeriphub.com/brands/d-link/)[All Brand Hubs →](https://routeriphub.com/brands/)

### Free Networking Diagnostics & Tools

[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Subnet Calculator →](https://routeriphub.com/tools/subnet-calculator/)[Wi-Fi QR Code Generator →](https://routeriphub.com/tools/wifi-qr-code/)[Find Router IP →](https://routeriphub.com/find-router-ip/)

[Browse all TP-Link Deco fixes by symptom](https://routeriphub.com/howto/tp-link-deco-troubleshooting/)

### Table of Contents

- [What went offline?](https://routeriphub.com/howto/tp-link-deco-keeps-disconnecting/#what-went-offline)
- [Make sure you’re testing two different Decos](https://routeriphub.com/howto/tp-link-deco-keeps-disconnecting/#make-sure-youre-testing-two-different-decos)
- [The whole house loses internet](https://routeriphub.com/howto/tp-link-deco-keeps-disconnecting/#the-whole-house-loses-internet)
- [Only one room keeps disconnecting](https://routeriphub.com/howto/tp-link-deco-keeps-disconnecting/#only-one-room-keeps-disconnecting)
- [The lights change just before the drop](https://routeriphub.com/howto/tp-link-deco-keeps-disconnecting/#the-lights-change-just-before-the-drop)
- [One phone drops while other devices work](https://routeriphub.com/howto/tp-link-deco-keeps-disconnecting/#one-phone-drops-while-other-devices-work)
- [Save a log before the next restart](https://routeriphub.com/howto/tp-link-deco-keeps-disconnecting/#save-a-log-before-the-next-restart)
- [Common questions about Deco dropouts](https://routeriphub.com/howto/tp-link-deco-keeps-disconnecting/#common-questions-about-deco-dropouts)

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

- [PLDT Home Wi-Fi Settings Missing After Login? →](https://routeriphub.com/howto/pldt-home-wifi-settings-missing/)
- [Xfinity Wi-Fi Settings Grayed Out at 10.0.0.1? →](https://routeriphub.com/howto/xfinity-wifi-settings-grayed-out/)
- [How to See Who Is Connected to Your Wi-Fi Router →](https://routeriphub.com/howto/see-who-is-connected-to-wifi/)
