# ap.setup: Wavlink Extender Setup and Login

Canonical HTML: https://routeriphub.com/extenders/ap-setup/

Quick Answer

For a new Wavlink extender, join the extender’s setup Wi-Fi and type the address on its label or in the matching manual. Some units use `ap.setup` or `192.168.10.1`; others use a different address. If it already works as an access point or bridge, check the main router’s device list before resetting.

A browser can fail to open the management page even when the extender still passes traffic. Keep those problems separate: a working internet connection through the extender points you toward its current administration address, not a fresh Wi-Fi setup.

## Which Wavlink Devices Use ap.setup?

The device label is more useful than a list of possible Wavlink addresses. Find the **WL-WN** model code and check the instructions that match that unit. Wavlink publishes different login paths, including for the same product name across its support pages.

| Wavlink example | Address in manufacturer documentation | How to use that information |
| --- | --- | --- |
| Repeater workflow in Wavlink’s support FAQ | `ap.setup` or `192.168.10.1` | Use this path when the setup label or manual for your device agrees. |
| AERIAL S2 WL-WN578R2 | `waplogin.link` or `192.168.10.1` in its product FAQ | The FAQ says to use the upstream router’s assigned IP if the device is in AP mode and the setup address no longer opens. |
| Outdoor AERIAL HD2 WL-WN570HA1 | Its product FAQ lists `waplogin.link` and `192.168.30.1`; a separate Wavlink bridge walkthrough demonstrates `ap.setup` or `192.168.10.1`. | Don’t assume both examples apply to your unit. Check the printed information and matching manual first; in AP mode look for the current IP in your router’s device list. |

Sources: [Wavlink repeater setup-address FAQ](https://www.wavlink.com/en_us/faq/details/Why_describes_the_transmission_distance.html), [WL-WN578R2 product support](https://www.wavlink.com/index.php/en_us/product/WL-WN578R2.html), [WL-WN570HA1 product support](https://www.wavlink.com/en_us/product/WL-WN570HA1), and [Wavlink bridge and AP walkthrough](https://www.wavlink.com/en_us/faq/details/How_to_set_your_WAVLINK_Wi-Fi_range_extender_to_the_same_network_segment_as_your_main_router.html).

## Network Role: Extender vs. Router

| Mode or role | Connection back to the main network | Where to look for management |
| --- | --- | --- |
| Main router or gateway | Internet service or upstream network | The main router’s admin screen and connected-device list. |
| Wireless repeater in Bridge mode, where offered | Wi-Fi | Check the main router’s client list for the Wavlink unit if it obtains its address there. |
| Wired Access Point (AP) mode | Ethernet uplink; supported outdoor units may use a specified PoE adapter | Check the main router’s assigned address after the AP joins it. |
| Gateway or Router mode, where offered | Depends on the model and setup | Join the Wavlink device’s network and use its documented management method. It can manage a separate subnet. |

If a Wavlink device is acting as a bridge, the gateway shown in your phone’s Wi-Fi details usually belongs to the main router. In Gateway mode the Wavlink device may itself be the gateway for clients on its network. Don’t assume that the same IP applies in either mode.

## Diagnostic: What Are You Trying to Do?

| What you see | Start here | What confirms it |
| --- | --- | --- |
| The new extender broadcasts a setup Wi-Fi name | Join that Wi-Fi and type the address documented for your unit. | The expected Wavlink setup or login screen appears. |
| The extended Wi-Fi works, but the old setup page fails | Check the router’s device list for a bridged repeater or wired AP. | Its current IP opens the Wavlink settings. |
| The extended Wi-Fi is visible but has no internet | Check that the main router’s Wi-Fi can get online first, then check the Wavlink uplink. | The chosen host Wi-Fi shows as connected, or the wired link is active, and a known website loads from the extended network. |
| The admin screen rejects the password | Identify whether the screen asks for the extender’s admin password or the home network’s Wi-Fi password. | You see the expected setup or management screen; do not enter passwords on an unexpected page. |
| You see multiple Wavlink entries | Match the label’s model or MAC rather than opening devices by guesswork. | The device you open reports the expected model. |

## Why ap.setup May Not Load

`ap.setup` is a local setup name on supported equipment. It is not a public place to enter a Wi-Fi password. During initial setup, the extender’s network may have no internet yet. If your phone leaves that network for its usual Wi-Fi, the settings page can stop responding even though the extender is still powered up.

After setup, check the operation mode before retrying any factory IP. AP and Bridge modes can put the extender on the main network with an assigned address. A model operating as a separate router may still need you to join its own network. If you can get to the Wavlink page by the correct IP, there’s no need to make the older shortcut work.

## Step-by-Step: Set Up a Wavlink Extender

### Plug in the extender

For a wireless setup, start within reach of your router and give the extender time to boot. An outdoor unit may require its specified power-over-Ethernet injector. Follow the diagram for the exact unit and cable ports. On the documented outdoor AP example, the injector’s **PoE** side goes to the unit’s **PoE IN**, and **LAN/DATA IN** is used for the AP uplink to the router.

### Connect to the extender

Select the Wi-Fi name on the label or in the model’s setup instructions. Keep your phone connected if it reports no internet while the wizard is still waiting for an uplink. Use a direct Ethernet setup connection only if the instructions show an appropriate data port for it.

### Open the setup page

Enter the printed hostname or IP in the browser address bar, including `http://` if the manual specifies it. Check what loaded before you enter a password. If your browser shows a search result, a public site, a different network vendor, or an unexpected security warning, stop and verify the address and network.

### Log in

For an existing setup, use the admin password previously set on the extender. For a factory-state unit, use only the first-login instructions for that model. Some documented Wavlink wizards use one password field; a generic router login example may show two. Don’t infer a username from the other screen or use an example password from a different device. Set a unique admin password if the wizard permits it.

### Choose your home Wi-Fi network

For wireless repeating, select Repeater mode and choose your own router’s Wi-Fi from the wizard. If the model offers **Bridge** and **Gateway**, Bridge is the documented path when you want the main router to keep managing connected devices on the same subnet. Confirm the host network name before applying changes, especially if nearby networks have similar names.

Choose a wired AP workflow only if you plan to connect the uplink cable; see the model’s instructions and the [wired access point setup guide](https://routeriphub.com/howto/two-routers-access-point-mode/). After a rename or reboot, reconnect to the final Wi-Fi and confirm a website loads over that network. On a phone, temporarily turn off mobile data for the check.

### Move the extender to its final location

For a wireless uplink, place the extender where it still receives a reliable signal, not at the far edge of the dead zone. If a phone shows strong bars beside the extender but pages stall, retest with the extender closer to the router. Those bars measure the phone’s connection to the extender, not whether the extender can hear the router well. With a wired AP, check the cable link instead.

## If ap.setup Will Not Load

### 1. Connect directly to the extender

For initial setup, verify the active Wi-Fi name is the extender’s setup network. If you’re using a computer that’s also wired into the main router, disconnect that unrelated link long enough to test the intended setup connection. Don’t disconnect the extender’s own AP uplink on a working installation just to test a hostname.

### 2. Turn off mobile data long enough to test

If a phone keeps switching away from the setup network because it lacks internet, turn off cellular data for the test, then restore it. Use a personal device if a required VPN or managed network control prevents access; don’t bypass workplace security settings.

### 3. Use the browser address bar

Copy the address from the label exactly. Enter it into the browser’s address bar rather than a search field. A page advertising Wavlink support or asking you to install anything is not evidence that you reached your own extender.

### 4. Try the documented fallback IP

Use `192.168.10.1` only where documented for your unit and setup state. If the correct model lists a different address, follow that instead. On a previously configured device, check the live address before assuming any factory fallback is still active.

### 5. Try the alternate Wavlink URL only if your documentation lists it

Wavlink distinguishes addresses including `ap.setup`, `waplogin.link`, and `wavlogin.link` in its guidance. They aren’t interchangeable on every model. Use the exact spelling and verify the page is actually for your equipment before signing in.

### 6. Check your device IP address

For supported initial setup workflows Wavlink recommends automatic IP addressing. Switch back to automatic settings if your adapter was manually configured for a different network, then reconnect. A self-assigned `169.254.x.x` address indicates it did not get a normal IPv4 lease on that adapter. Check the setup Wi-Fi or correct Ethernet port instead of applying a generic static-IP recipe.

### 7. Try another browser or private window

Try a second browser or phone if the correct local site starts to load but the interface is blank or incomplete. If no device reaches it, verify the model’s documented address, operating mode and active network before spending time clearing browser data.

### 8. Find the extender’s new IP

Open your [main router’s settings](https://routeriphub.com/howto/access-my-router-settings-page/) and find the attached-device or DHCP list. When the Wavlink device is in AP or Bridge mode and online there, open its current IP. Match the model or a device identifier from the label. If the extender runs its own gateway network, follow the exact model’s login steps from that network instead of assuming a home-router entry is its management address.

## Factory Reset a Wavlink Extender

Reset only when the existing setup can’t be recovered and you can reconfigure it. A reset removes the saved Wi-Fi and operation mode settings. A working extender with an inaccessible shortcut does not need a reset just for that reason.

For the **WL-WN578R2**, the product FAQ calls for pressing Reset for **six seconds** while the device is powered on. Use the documented duration and restart cue for your own model. After the unit has rebooted, find the setup Wi-Fi again and use the original label address; the previously assigned IP may no longer apply.

## Wavlink Extender vs. Router Login

The Wavlink extender page is where you change the extender’s operation mode, Wi-Fi and related settings. The main router controls the home network’s upstream connection and is where you can look up an AP’s assigned address. If you aren’t sure which router address to open, [find your main gateway](https://routeriphub.com/find-router-ip/) first.

## Common Mistakes

- Using one factory IP for every Wavlink model instead of checking the label.
- Selecting Gateway when you intended a bridge and wanted clients to stay on the same home network.
- Testing on cellular data or expecting access to devices across separated networks.
- Sharing screenshots of login fields, password labels, or QR codes. Keep setup credentials private.
- Resetting before checking the assigned address of an otherwise working extender.

## Common Typos to Watch Out For

Type `ap.setup`, not `apsetup` or `ap.setup.com`, when the device calls for that name. In `192.168.10.1`, use digits, not a lowercase “l”. Keep the spelling of `waplogin.link` or `wavlogin.link` exactly as printed on your unit.

## Frequently Asked Questions

### Is ap.setup a real website?

It’s a local management address on some Wavlink devices. Use it on your own network in the documented setup state. If that hostname takes you to a public page or search results, don’t enter credentials there. Check the device label or find its current IP.

### What is the default password for a Wavlink extender?

Use the first-login instructions for your exact model when it is at factory settings. If it was previously configured, use the admin password set at that time. Your home Wi-Fi password is the value you supply when the wizard asks to join the host network, not necessarily the extender’s login password.

### Why does ap.setup not work?

You could be on the wrong network, your unit may expect another address, or the extender may be using a new IP after pairing. If the extender is otherwise working, start with the assigned address rather than resetting it.

### How do I find my Wavlink extender after setup?

For a bridged or AP-mode unit, open the main router’s connected-device list and match the Wavlink entry before trying its IP. If your model is operating in Gateway mode, join the Wavlink network and use the model’s specified login method.

### Can I use ap.setup on a phone?

Yes, if that is your model’s documented address. Join the extender’s setup Wi-Fi and type the full address into a browser. Leave the phone connected to that Wi-Fi during setup even if it temporarily has no internet.

### The Bottom Line

Start with the address on your unit, then check its current address after pairing. Choose the correct uplink mode before troubleshooting Wi-Fi placement, and save factory reset for a real recovery need.

[Browse other extender setup addresses](https://routeriphub.com/extenders/).

VB

Site owner[Vikas Behl](https://routeriphub.com/authors/vikas-behl/)12+ Yrs Exp

Senior Technical Support & Network Engineer

**Sources:** Wavlink product support for WL-WN578R2 and WL-WN570HA1, and Wavlink repeater, Bridge and AP setup documentation. Steps were checked against documentation; this revision does not claim hardware testing.

Last UpdatedDec 18, 2026

### Table of Contents

- [Which Wavlink Devices Use ap.setup?](https://routeriphub.com/extenders/ap-setup/#which-wavlink-devices-use-ap-setup)
- [Network Role: Extender vs. Router](https://routeriphub.com/extenders/ap-setup/#network-role-extender-vs-router)
- [Diagnostic: What Are You Trying to Do?](https://routeriphub.com/extenders/ap-setup/#diagnostic-what-are-you-trying-to-do)
- [Why ap.setup May Not Load](https://routeriphub.com/extenders/ap-setup/#why-ap-setup-may-not-load)
- [Step-by-Step: Set Up a Wavlink Extender](https://routeriphub.com/extenders/ap-setup/#step-by-step-set-up-a-wavlink-extender)
- [If ap.setup Will Not Load](https://routeriphub.com/extenders/ap-setup/#if-ap-setup-will-not-load)
- [Factory Reset a Wavlink Extender](https://routeriphub.com/extenders/ap-setup/#factory-reset-a-wavlink-extender)
- [Wavlink Extender vs. Router Login](https://routeriphub.com/extenders/ap-setup/#wavlink-extender-vs-router-login)
- [Common Mistakes](https://routeriphub.com/extenders/ap-setup/#common-mistakes)
- [Common Typos to Watch Out For](https://routeriphub.com/extenders/ap-setup/#common-typos-to-watch-out-for)
- [Frequently Asked Questions](https://routeriphub.com/extenders/ap-setup/#frequently-asked-questions)

### Extender login details

**Setup address:** Read the label and exact model manual

**After pairing:** Check the router device list

### Related Wavlink Guides

- [→ All Wi-Fi Extenders](https://routeriphub.com/extenders/)
- [→ 192.168.10.1 Login Guide](https://routeriphub.com/ip/192-168-10-1/)
- [→ Detect Gateway IP](https://routeriphub.com/tools/detect-gateway/)
- [→ Subnet Calculator](https://routeriphub.com/tools/subnet-calculator/)
- [→ mywifiext.net Setup](https://routeriphub.com/extenders/mywifiext-net/)
- [→ tplinkrepeater.net Setup](https://routeriphub.com/extenders/tplinkrepeater-net/)
