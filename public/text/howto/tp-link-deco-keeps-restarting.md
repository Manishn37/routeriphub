# TP-Link Deco Keeps Restarting? Check Power and Boot Loops

Canonical HTML: https://routeriphub.com/howto/tp-link-deco-keeps-restarting/

Wi-Fi & Mesh 7 min read • [All Setup Guides](https://routeriphub.com/howto/)


Quick Answer

If your TP-Link Deco keeps restarting, watch the light on the same unit through one outage. A return to a solid yellow startup light suggests a reboot. A satellite that stays powered and pulses red on supported models may have lost its link. Check the reboot schedule and power supply before resetting anything.

[Image: White cylindrical Deco-style mesh unit with a small yellow startup indicator at its lower front edge]

Observe the same unit’s indicator during an outage; solid yellow is a startup clue on supported Deco models.

## Is it restarting, reconnecting or stuck during startup?

A video call freezing every few minutes can feel like the whole mesh is restarting. Watch the main Deco and one satellite during the next interruption. Record which light changes first and whether the unit ever returns to its usual connected color.

| What the light does | Likely explanation | What to check |
| --- | --- | --- |
| Goes dark, returns to steady yellow, then comes back online | The unit went through startup. | Check the timing and power source. |
| Pulses red on a satellite while the main unit stays online | On supported models, the satellite may have lost its link. | Check its signal source or Ethernet cable. |
| Stays yellow without reaching the connected state | Startup may have stalled. | Check for a recent update or power interruption. |
| Pulses green on a model such as the X55 | Firmware may be installing. | Check update status and let it finish. Don’t interrupt power. |

The normal connected light is white on an M4 and green on an M5. Check [TP-Link’s model-specific LED chart](https://www.tp-link.com/us/support/faq/1464/) for your unit. A dark light by itself is inconclusive if you use an LED schedule. For link-loss symptoms, see our [Deco red light troubleshooting guide](https://routeriphub.com/howto/tp-link-deco-red-light/).

A boot loop means the unit starts up repeatedly without staying usable. If it comes online each morning and runs until exactly the same time the next day, check the clock first.

## Does the restart happen at the same time every day?

In the Deco app, open **More → System → Reboot Schedule** if available. TP-Link [documents the setting](https://www.tp-link.com/us/support/faq/3478/) on supported models, including the M5. Compare the selected days as well as the time with your outage notes.

If a scheduled restart explains the timing, turn off the schedule temporarily or move it to a quiet hour. Check again when the next interruption would normally happen. If it continues at the old time, look for another timer, such as a smart plug controlling the outlet.

If you can see system uptime, check it as soon as service returns. An uptime reading that spans the outage makes a full restart of that particular unit less likely. Check which box supplied the reading. The provider's gateway and the Deco have separate clocks. See our [router uptime troubleshooting guide](https://routeriphub.com/howto/router-keeps-restarting/) for how to compare system and WAN uptime.

[Image: Black power adapter seated in a household wall outlet, with its cable running along the wall]

Keep each Deco with its own compatible adapter. Test one power condition at a time, after ruling out an update in progress.

## One satellite keeps rebooting

Keep the main Deco running. A working network elsewhere gives you a reference point for each test, and other people can stay online.

1. Confirm the affected unit is using its original power adapter. Mixed Deco kits may have similar-looking adapters with different ratings. Avoid swapping them based on plug fit.
2. If the unit is on a timer or power strip, try a known-working wall outlet with the original adapter, once you’ve ruled out an update in progress. Stop using damaged cables or adapters.
3. Keep the unit in the new location long enough to cover its usual restart interval. If you move it to another room, remember that wireless conditions have changed too.
4. If you have a second satellite, swap the two locations while keeping each unit with its own adapter. Record the startup lights again.

| What changed? | How to interpret it |
| --- | --- |
| The same Deco restarts in both rooms | The unit or its adapter is suspect. Ask TP-Link about a compatible replacement supply or warranty service. |
| Either unit restarts at one outlet | Stop using that outlet for the test. Check what controls power there. |
| The satellite stays powered but flashes red in one room | Check the satellite link instead of continuing the power test. |

[Image: Two white cylindrical mesh units in different locations in the same home]

Compare the affected satellite with a working unit without changing the rest of the network.

## When the main Deco restarts, several rooms can go offline

If the main unit restarts, its satellites may lose their connection and show red. That doesn’t mean every satellite lost power. Compare which unit went through startup with the units that simply waited to reconnect. For satellites connected by cable, follow our [Deco Ethernet backhaul checks](https://routeriphub.com/howto/tp-link-deco-ethernet-backhaul/).

If the main Deco becomes reachable again, note the model, hardware version, firmware and time of the incident. Save a system log before another manual restart if the interface supports it. Include whether the modem or provider gateway restarted too. TP-Link's [instability checklist](https://www.tp-link.com/us/support/faq/2428/) explains which evidence to gather.

## A firmware update stopped halfway through

A reboot during a successful update is expected. A unit that remains unreachable afterward needs a different decision. Check whether the app still reports an update in progress. Once you know installation has stopped, check the product label before considering recovery.

| Model or situation | Which instructions apply? |
| --- | --- |
| Deco M5 or P7 | TP-Link describes a TFTP recovery procedure for these models. |
| Other supported Deco models | TP-Link describes a browser-based recovery procedure. Verify your exact hardware revision first. |
| Provider-supplied Deco or unclear hardware version | Ask the provider or TP-Link to identify the correct firmware before attempting recovery. |

Use the [official Deco recovery guide](https://www.tp-link.com/us/support/faq/2958/) only for a unit that needs recovery. A red light alone is a poor reason to install a firmware file. Some revisions require a specific recovery version before updating further; do not substitute a file from another model or region. If the unit can’t maintain power, resolve that problem first.

## Frequently asked questions

### Will pressing Reset reboot the Deco?

The reset button can erase the unit’s configuration. Use the app’s reboot control for a normal restart when the unit is responsive. TP-Link [explains both actions](https://www.tp-link.com/us/support/faq/1457/). Save the current settings and evidence before taking any step that could erase them. Read our [factory reset precautions](https://routeriphub.com/howto/30-second-hard-factory-reset/) first.

### What should I send support if the fault comes and goes?

Share the exact time, whether it recovered on its own and a short clip of the startup sequence. Add the original adapter details and the result from the second outlet. Supply the serial number and proof of purchase privately if TP-Link support asks. Don’t post device labels or account details publicly.

## How we checked this guide

We reviewed TP-Link’s startup indicators, scheduled restart controls and model-specific recovery instructions. We didn’t perform hands-on hardware tests.

VB

Site Owner [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Sources TP-Link support documentation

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

- [Is it restarting, reconnecting or stuck during startup?](https://routeriphub.com/howto/tp-link-deco-keeps-restarting/#is-it-restarting-reconnecting-or-stuck-during-startup)
- [Does the restart happen at the same time every day?](https://routeriphub.com/howto/tp-link-deco-keeps-restarting/#does-the-restart-happen-at-the-same-time-every-day)
- [One satellite keeps rebooting](https://routeriphub.com/howto/tp-link-deco-keeps-restarting/#one-satellite-keeps-rebooting)
- [When the main Deco restarts, several rooms can go offline](https://routeriphub.com/howto/tp-link-deco-keeps-restarting/#when-the-main-deco-restarts-several-rooms-can-go-offline)
- [A firmware update stopped halfway through](https://routeriphub.com/howto/tp-link-deco-keeps-restarting/#a-firmware-update-stopped-halfway-through)
- [Frequently asked questions](https://routeriphub.com/howto/tp-link-deco-keeps-restarting/#frequently-asked-questions)
- [How we checked this guide](https://routeriphub.com/howto/tp-link-deco-keeps-restarting/#how-we-checked-this-guide)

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

- [How to Connect 2.4 GHz Smart Devices to TP-Link Deco →](https://routeriphub.com/howto/connect-2-4-ghz-smart-devices-tp-link-deco/)
- [TP-Link Deco Slow Speed? Find the Bottleneck First →](https://routeriphub.com/howto/tp-link-deco-slow-speed/)
- [TP-Link Deco App Not Working? Fix Login and Setup Errors →](https://routeriphub.com/howto/tp-link-deco-app-not-working/)
