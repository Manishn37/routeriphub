# Sky Broadband (UK) Gateway Login — 192.168.0.1 Admin Access

Canonical HTML: https://routeriphub.com/isp/sky-broadband-hub-login-admin-access/

ISP Gateway Hub


If you searched `192.168.0.1` expecting your Sky Broadband hub’s settings page, you have the right address for many Sky hubs. The password depends on the hub model: some older Sky hubs use `sky`, while newer Sky Broadband Hubs use the Wi-Fi password printed on the hub label.

Open `192.168.0.1` from a device connected to your Sky home network. Sign in with `admin` and the correct password for your hub.

## Quick Answer

| Setting | What to use |
| --- | --- |
| **Hub settings address** | `192.168.0.1` |
| **Secure hub settings address** | `https://192.168.0.1` |
| **Default username** | `admin` |
| **Older Sky Hub password** | `sky` |
| **Newer Sky Broadband Hub password** | Wi-Fi password on the hub label |
| **Previously changed password** | Your custom hub administrator password |
| **Wi-Fi password** | Separate from the hub administrator password |

The hub login password is different from the Wi-Fi password. The exact credential depends on the hub you have.

[Open 192.168.0.1 →](http://192.168.0.1)   [Open https://192.168.0.1](https://192.168.0.1)

[Image: Sky Broadband Hub gateway login guide showing 192.168.0.1 admin access credentials and model password differences]

Sky Broadband Hub admin login overview: access 192.168.0.1 locally, enter admin, and use the correct password for your Sky hub generation.

## Sky Hub Login Details

| Hub type | Default username | Default password |
| --- | --- | --- |
| **Older Sky Hub** | `admin` | `sky` |
| **Sky Q Hub** | `admin` | `sky` |
| **Newer Sky Broadband Hub** | `admin` | Wi-Fi password on the hub label |
| **Sky Router 4** | `admin` | Wi-Fi password on the hub label |
| **Previously configured hub** | `admin` | Your custom administrator password |

Do not assume `sky` works on every Sky hub. Newer models commonly use the default Wi-Fi password shown on the hub’s label instead.

## How to Log In to Your Sky Hub

### 1. Connect to the Sky home network

Connect your phone, tablet, or computer to the Sky hub’s Wi-Fi network. For a more reliable connection, use an Ethernet cable between your computer and one of the hub’s LAN ports.

Do not use mobile data. The hub settings page is a local interface and must be accessed from the home network.

### 2. Open the management address

Enter this directly into your browser’s address bar:

`192.168.0.1` or `https://192.168.0.1`

Do not enter the address into a search engine. You need the local hub interface, not a web search result.

### 3. Accept the HTTPS warning if it appears

If your browser shows a message such as **“Your connection is not private,”** select **Advanced**, then choose the option to proceed to `192.168.0.1`.

This warning can appear because the hub uses a self-signed certificate for its local HTTPS page. Only proceed if you entered the address yourself and are connected to your own home network.

[Image: Browser HTTPS certificate warning screen when opening 192.168.0.1 showing how to click Advanced and proceed]

Bypassing the self-signed local SSL certificate prompt in Chrome/Edge when accessing https://192.168.0.1.

### 4. Enter the administrator credentials

Use:

- **Username:** `admin`
- **Password:** `sky` for older Sky hubs, or the Wi-Fi password on the hub label for newer models

If you changed the hub administrator password previously, use your current custom password instead.

### 5. Open the settings you need

Once signed in, open the section related to your task. Common options include Wi-Fi settings, connected devices, security settings, and advanced hub configuration.

## Change Your Sky Wi-Fi Name and Password

To change the wireless network details:

1. Sign in to the hub at `192.168.0.1`.
2. Open **Wireless**, **WiFi**, or **Wireless Settings**.
3. Find the Wi-Fi network name and password fields.
4. Enter your preferred Wi-Fi name and password.
5. Select **Apply** or **Save**.

Changing the Wi-Fi password disconnects devices using the old password. Reconnect them using the new password.

## Admin Password vs. Wi-Fi Password

The **hub administrator password** opens the Sky hub’s settings page. The **Wi-Fi password** connects devices to the wireless network.

On newer Sky Broadband Hubs, the default administrator password may be the same as the original Wi-Fi password. That does not mean they remain the same after either password is changed.

If you changed the Wi-Fi password but not the administrator password, use the original hub-label password to sign in. If you changed the administrator password, use that custom password instead.

[Image: Sky Broadband Hub rear label showing default Wi-Fi password used as admin login password on newer models]

Locating the default Wi-Fi password on the Sky Hub label used as the administrator password on newer Sky Broadband models.

## If 192.168.0.1 Will Not Open

### 1. Confirm the connection

Make sure your device is connected to the correct Sky hub. If you have a mesh system, extender, powerline adapter, or separate router, you may be connected to a different device.

Use a direct Ethernet connection to the Sky hub when possible. This removes Wi-Fi signal issues from the troubleshooting process.

### 2. Check the address carefully

Use:

`http://192.168.0.1` or `https://192.168.0.1`

Avoid incorrect entries such as:

- `192.168.o.1`
- `192.168.0.l`
- `192.168.0.1.com`
- `192.168.0.1 router login`

Enter the address directly into the browser’s address bar rather than a search engine.

### 3. Try the secure address

If the standard address does not load, use:

`https://192.168.0.1`

Sky’s hub-settings guidance specifies using `https` rather than `http` for the hub address.

### 4. Disable VPN or proxy temporarily

A VPN, proxy, or privacy-focused browser setting can interfere with access to a local hub address. Disconnect the VPN and disable proxy settings, then try again.

### 5. Try another browser or device

Try Chrome, Firefox, Edge, or Safari. If one browser fails, test the page from another phone, tablet, or computer connected to the same Sky network.

### 6. Restart the hub

Turn the hub off, wait about 30 seconds, then turn it back on. Wait for the lights to stabilize, reconnect your device, and try `192.168.0.1` again.

A restart preserves your hub settings. Do not confuse it with a factory reset.

## If the Password Is Rejected

### Check the hub model

The default password changes by hub type:

| What you have | Password to try |
| --- | --- |
| **Older Sky Hub** | `sky` |
| **Sky Q Hub** | `sky` |
| **Newer Sky Broadband Hub** | Wi-Fi password on the hub label |
| **Sky Router 4** | Wi-Fi password on the hub label |
| **Previously configured hub** | Your custom administrator password |

### Check the correct password field

Do not automatically enter your current Wi-Fi password. For newer hubs, the default administrator password is the **original** Wi-Fi password printed on the hub label—not necessarily the password currently used to connect devices.

### Check whether the password was changed

If you or someone else changed the administrator password, the original label password will no longer work. Use the current custom password instead.

## When to Factory Reset the Hub

Do not factory reset the hub as the first fix.

Before resetting:

- Confirm you are connected to the Sky hub.
- Try `http://192.168.0.1` and `https://192.168.0.1`.
- Disable VPN and proxy settings.
- Try another browser or device.
- Restart the hub.
- Check the correct default or custom administrator password.

A factory reset can remove custom settings, including Wi-Fi names, passwords, and other configuration. Record anything you need before resetting, and follow the reset instructions for your exact hub model.

## Common Mistakes

- Using mobile data instead of connecting to the Sky home network.
- Assuming every Sky hub uses `sky` as the password.
- Using your current Wi-Fi password when the hub expects the original label password.
- Treating the Wi-Fi password and administrator password as permanently identical.
- Trying `192.168.1.1` when your Sky hub uses `192.168.0.1`.
- Factory resetting before trying the simpler access fixes.

## FAQs

What is the Sky Broadband hub login address?

The standard address is `192.168.0.1`. You can also use `https://192.168.0.1`.

What is the default Sky hub username?

The default username is `admin`.

What is the default Sky hub password?

For older Sky hubs, use `sky`. For newer Sky Broadband Hubs, use the Wi-Fi password printed on the hub label.

Why does sky not work on my hub?

Your hub may be a newer model that uses the Wi-Fi password on its label instead. Alternatively, the administrator password may have been changed.

Can I change my Wi-Fi password from the hub page?

Yes. Sign in, open **Wireless** or **WiFi**, update the Wi-Fi name and password, then select **Apply** or **Save**.

Is the Sky hub admin password the same as the Wi-Fi password?

On newer Sky hubs, the default administrator password may be the original Wi-Fi password. They are separate settings and can be changed independently.

## The Bottom Line

Open `192.168.0.1` from your Sky home network and sign in as `admin`. Use `sky` for older Sky hubs, the Wi-Fi password on the hub label for newer models, and your custom password if you changed it. If the page will not open, check the connection and disable VPN or proxy settings before restarting the hub.

Diagnostic Connection Probe

Quickly test whether your device can reach the Sky Hub Gateway IP on your local home network.

VB

Written & Tested by [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Reviewed by [RouterIPHub Technical Lab](https://routeriphub.com/about/) ✓ Hardware Verified

Last Updated December 2026

### Step-by-Step Gateway Setup & Troubleshooting Guides

Guides for logging into administration panels, configuring Wi-Fi, enabling bridge mode, and hard resets:

[Access Router Settings →](https://routeriphub.com/howto/access-my-router-settings-page/)[Change Wi-Fi Password →](https://routeriphub.com/howto/change-wifi-password/)[Modem Bridge & Passthrough →](https://routeriphub.com/howto/fiber-ont-bridge-mode-setup/)[Connect 2nd Router (AP Mode) →](https://routeriphub.com/howto/two-routers-access-point-mode/)[Factory Reset Procedure →](https://routeriphub.com/howto/30-second-hard-factory-reset/)[Change DNS Settings →](https://routeriphub.com/howto/change-router-dns/)[Why 192.168.1.1 Fails →](https://routeriphub.com/howto/why-is-192-168-1-1-not-working/)

### Related Gateway IP Subnets

[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[192.168.1.1 Alt Gateway →](https://routeriphub.com/ip/192-168-1-1/)[10.0.0.1 Gateway →](https://routeriphub.com/ip/10-0-0-1/)[All Gateway IPs →](https://routeriphub.com/ip/)

### ISP Portals & Networking Utilities

[All ISP Gateway Portals →](https://routeriphub.com/isp/)[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Password Generator →](https://routeriphub.com/tools/router-password-generator/)

### Table of Contents

- [→ Quick Answer](https://routeriphub.com/isp/sky-broadband-hub-login-admin-access/#quick-answer)
- [→ Sky Hub Login Details](https://routeriphub.com/isp/sky-broadband-hub-login-admin-access/#sky-hub-login-details)
- [→ How to Log In to Your Sky Hub](https://routeriphub.com/isp/sky-broadband-hub-login-admin-access/#how-to-log-in-to-your-sky-hub)
- [→ Change Your Sky Wi-Fi Name and Password](https://routeriphub.com/isp/sky-broadband-hub-login-admin-access/#change-your-sky-wi-fi-name-and-password)
- [→ Admin Password vs. Wi-Fi Password](https://routeriphub.com/isp/sky-broadband-hub-login-admin-access/#admin-password-vs-wi-fi-password)
- [→ If 192.168.0.1 Will Not Open](https://routeriphub.com/isp/sky-broadband-hub-login-admin-access/#if-192-168-0-1-will-not-open)
- [→ If the Password Is Rejected](https://routeriphub.com/isp/sky-broadband-hub-login-admin-access/#if-the-password-is-rejected)
- [→ When to Factory Reset the Hub](https://routeriphub.com/isp/sky-broadband-hub-login-admin-access/#when-to-factory-reset-the-hub)
- [→ Common Mistakes](https://routeriphub.com/isp/sky-broadband-hub-login-admin-access/#common-mistakes)
- [→ FAQs](https://routeriphub.com/isp/sky-broadband-hub-login-admin-access/#faqs)
- [→ The Bottom Line](https://routeriphub.com/isp/sky-broadband-hub-login-admin-access/#the-bottom-line)

### Gateway Specs

- Provider::; Sky Broadband (UK)
- Gateway Model::; Sky Broadband Hub
- Default Gateway::; 192.168.0.1
- Default IP::; 192.168.0.1
- Default Admin::; admin
- Default Password::; sky (or Wi-Fi password in lowercase)

### Related ISP Guides

- [→ All ISP Gateway Guides](https://routeriphub.com/isp/)
- [→ 192.168.0.1 Gateway Guide](https://routeriphub.com/ip/192-168-0-1/)
- [→ Detect My Gateway IP](https://routeriphub.com/tools/detect-gateway/)
- [→ Subnet Calculator](https://routeriphub.com/tools/subnet-calculator/)
- [→ Xfinity (Comcast) Login](https://routeriphub.com/isp/xfinity-gateway-login-admin-access/)
- [→ AT&T Fiber Login](https://routeriphub.com/isp/att-fiber-gateway-login-admin-access/)

### Editorial Verification

Verified and maintained by **Vikas Behl** and the RouterIPHub Technical Testing Lab. Tested on Sky Broadband (UK) Sky Broadband Hub hardware under controlled lab conditions.
