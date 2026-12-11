# Virgin Media (UK) Gateway Login — 192.168.0.1 Admin Access

Canonical HTML: https://routeriphub.com/isp/virgin-media-hub-login-admin-access/

ISP Gateway Hub


If you searched `192.168.0.1` expecting your Virgin Media Hub’s settings page, you have the right address. The important detail is the password: Virgin Media Hubs use a **Hub settings password**, which is separate from the Wi-Fi password.

Open `192.168.0.1` from a device connected to your Virgin Media home network. When prompted, enter the settings password printed on the base of the Hub.

## Quick Answer

| Setting | What to use |
| --- | --- |
| **Hub settings address** | `http://192.168.0.1` |
| **Modem Mode address** | `http://192.168.100.1` |
| **Login credential** | Hub settings password |
| **Default settings password location** | Label on the base of the Hub |
| **Wi-Fi password** | Separate from the Hub settings password |
| **Previously changed password** | Use your custom settings password |
| **Generic admin / password login** | Do not assume this applies |

The Hub settings password allows you to make changes to the Hub. The Wi-Fi password connects devices to your wireless network.

[Open 192.168.0.1 →](http://192.168.0.1)   [Open 192.168.100.1 (Modem Mode)](http://192.168.100.1)

[Image: Virgin Media Hub gateway login guide showing 192.168.0.1 and 192.168.100.1 admin access with Hub settings password]

Virgin Media Hub admin login: connect locally, open 192.168.0.1 (or 192.168.100.1 in Modem Mode), and enter your Hub settings password.

## Virgin Media Hub Login Details

| Setting | What to use |
| --- | --- |
| **Hub settings address** | `192.168.0.1` |
| **Secure address** | `https://192.168.0.1` |
| **Login credential** | Hub settings password |
| **Default password location** | Label on the base of the Hub |
| **Wi-Fi password location** | Label on the base of the Hub |
| **Custom settings password** | Use the password you created |
| **Modem Mode address** | `192.168.100.1` |

The settings password is the credential needed to access and change Hub settings. It is not the same as the Wi-Fi password.

## How to Log In to Your Virgin Media Hub

### 1. Connect to the Hub’s network

Connect your phone, tablet, or computer to the Virgin Media Hub’s Wi-Fi network. For a more reliable connection, use an Ethernet cable between your computer and one of the Hub’s LAN ports.

Do not use mobile data. The Hub settings page is a local interface and must be accessed from the home network.

### 2. Open the management address

Enter this directly into your browser’s address bar:

`192.168.0.1`

Do not enter the address into a search engine. You need the local Hub settings page, not a web search result.

### 3. Enter the Hub settings password

When prompted, enter the settings password printed on the base of the Hub.

If you changed the settings password previously, use your custom password instead. Do not assume the original label password will override a changed credential.

### 4. Open the settings you need

Once signed in, select the section related to your task. Virgin Media Hubs support settings such as Wi-Fi network names and passwords, guest networks, diagnostics, and Modem Mode.

## Change Your Virgin Media Wi-Fi Name and Password

To change the wireless network details:

1. Sign in to the Hub at `192.168.0.1`.
2. Select **Advanced settings**.
3. Select **Wireless**.
4. Select **Security**.
5. Change the **Wi-Fi Network Name (SSID)** and/or **Wi-Fi password (security key)**.
6. Select **Apply changes**.

Changing the Wi-Fi name or password disconnects devices using the old credentials. Reconnect them using the updated details.

## Hub Settings Password vs. Wi-Fi Password

The **Hub settings password** opens the router’s management interface. The **Wi-Fi password** connects phones, computers, TVs, and other devices to the wireless network.

Both may appear on the label on the base of the Hub, so read the field names carefully. The settings password is specifically used to access and change Hub settings.

If your phone is connected to Wi-Fi but the Hub rejects your login, that does not necessarily mean the Wi-Fi password is wrong. Check that you are entering the Hub settings password in the login form.

[Image: Virgin Media Hub base sticker showing Hub settings password separated from Wi-Fi password]

Locating the Hub settings password on the base sticker of a Virgin Media Hub, distinctly separate from the Wi-Fi network key.

## If 192.168.0.1 Will Not Open

### 1. Confirm the connection

Make sure your device is connected to the correct Virgin Media Hub. If you have a mesh system, extender, powerline adapter, or separate router, you may be connected to a different device.

Use a direct Ethernet connection to the Virgin Media Hub when possible. This removes Wi-Fi signal issues from the troubleshooting process.

### 2. Check the address carefully

Use:

`http://192.168.0.1`

Avoid incorrect entries such as:

- `192.168.o.1`
- `192.168.0.l`
- `192.168.0.1.com`
- `192.168.0.1 router login`
- `192.168.0.01`

Enter the address directly into the browser’s address bar rather than a search engine.

### 3. Try the secure address

Use:

`https://192.168.0.1`

If your browser shows a security warning, it may be because the Hub uses a self-signed certificate for its local HTTPS page. Only proceed if you entered the address yourself and are connected to your own home network.

### 4. Disable VPN or proxy temporarily

A VPN, proxy, or privacy-focused browser setting can interfere with access to a local Hub address. Disconnect the VPN and disable proxy settings, then try again.

### 5. Try another browser or device

Try Chrome, Firefox, Edge, or Safari. If one browser fails, test the page from another phone, tablet, or computer connected to the same Virgin Media network.

### 6. Restart the Hub

Turn the Hub off, wait about 30 seconds, then turn it back on. Wait for the lights to stabilize, reconnect your device, and try `192.168.0.1` again.

A restart preserves your Hub settings. Do not confuse it with a factory reset.

## If the Settings Password Is Rejected

### Check the correct password field

Look for the **Hub settings password**, not the Wi-Fi password. Virgin Media separates these two credentials.

### Check the label on the base of the Hub

The default settings password is printed on the label on the base of the Hub. The Wi-Fi password may appear nearby, so read the field names carefully.

### Consider whether the password was changed

If you previously changed the Hub settings password, use that custom password. The original label password will no longer work.

If you cannot remember the changed settings password, you may need to reset the Hub to restore the default settings password.

## Modem Mode Changes the Login Address

If you enabled Modem Mode on your Virgin Media Hub, `192.168.0.1` may no longer open the Hub settings page.

Use:

`http://192.168.100.1`

Modem Mode changes the Hub’s management address. The Hub settings password is still separate from the Wi-Fi password.

[Image: Virgin Media Hub Modem Mode diagram showing IP address shift from 192.168.0.1 to 192.168.100.1]

Virgin Media Hub Modem Mode transition: Wi-Fi turns off, base light turns magenta, and management IP shifts to 192.168.100.1.

## When to Factory Reset the Hub

Do not factory reset the Hub as the first fix.

Before resetting:

- Confirm you are connected to the Virgin Media Hub.
- Try `http://192.168.0.1` and `192.168.100.1` if Modem Mode is enabled.
- Disable VPN and proxy settings.
- Try another browser or device.
- Restart the Hub.
- Check the correct settings password.

A factory reset can remove custom Hub settings, including Wi-Fi names, passwords, and the settings password. Record anything you need before resetting, and follow the reset instructions for your exact Hub model.

## Common Mistakes

- Using mobile data instead of connecting to the Virgin Media Hub.
- Entering the Wi-Fi password into the Hub settings login form.
- Assuming the Hub settings password and Wi-Fi password are always the same.
- Trying `192.168.100.1` when Modem Mode has not been enabled.
- Typing the management address into a search engine.
- Factory resetting before trying the simpler access fixes.

## FAQs

What is the Virgin Media Hub login address?

The standard Hub settings address is `192.168.0.1`. If Modem Mode is enabled, use `192.168.100.1`.

What is the default Virgin Media Hub password?

Use the Hub settings password printed on the base of the Hub. It is separate from the Wi-Fi password.

Is the Virgin Media Hub settings password the same as the Wi-Fi password?

No. The settings password opens the Hub’s management interface; the Wi-Fi password connects devices to the wireless network.

Can I change my Wi-Fi password from the Hub page?

Yes. Sign in, go to **Advanced settings**, select **Wireless**, then **Security**, and update the Wi-Fi password before selecting **Apply changes**.

Why can’t I open 192.168.0.1?

You may not be connected to the Hub, or you may have Modem Mode enabled. If Modem Mode is enabled, use `192.168.100.1` instead.

Can I manage the Hub without opening the browser page?

Yes. The My Virgin Media app can manage Hub settings, including Wi-Fi network details and the Hub settings password, once the Hub is linked to your account.

## The Bottom Line

Open `192.168.0.1` from your Virgin Media home network and enter the Hub settings password from the base of the Hub. Do not confuse it with the Wi-Fi password. If Modem Mode is enabled, use `192.168.100.1` instead.

Diagnostic Connection Probe

Quickly test whether your device can reach the Virgin Media Hub Gateway IP on your local home network.

VB

Written & Tested by [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) 12+ Yrs Exp

Senior Technical Support & Network Engineer

Reviewed by [RouterIPHub Technical Lab](https://routeriphub.com/about/) ✓ Hardware Verified

Last Updated December 2026

### Step-by-Step Gateway Setup & Troubleshooting Guides

Guides for logging into administration panels, configuring Wi-Fi, enabling bridge mode, and hard resets:

[Access Router Settings →](https://routeriphub.com/howto/access-my-router-settings-page/)[Change Wi-Fi Password →](https://routeriphub.com/howto/change-wifi-password/)[Modem Bridge & Passthrough →](https://routeriphub.com/howto/fiber-ont-bridge-mode-setup/)[Connect 2nd Router (AP Mode) →](https://routeriphub.com/howto/two-routers-access-point-mode/)[Factory Reset Procedure →](https://routeriphub.com/howto/30-second-hard-factory-reset/)[Change DNS Settings →](https://routeriphub.com/howto/change-router-dns/)[Why 192.168.1.1 Fails →](https://routeriphub.com/howto/why-is-192-168-1-1-not-working/)

### Related Gateway IP Subnets

[192.168.0.1 Gateway Hub →](https://routeriphub.com/ip/192-168-0-1/)[192.168.100.1 Alt Gateway →](https://routeriphub.com/ip/192-168-100-1/)[192.168.1.1 Gateway →](https://routeriphub.com/ip/192-168-1-1/)[10.0.0.1 Gateway →](https://routeriphub.com/ip/10-0-0-1/)[All Gateway IPs →](https://routeriphub.com/ip/)

### ISP Portals & Networking Utilities

[All ISP Gateway Portals →](https://routeriphub.com/isp/)[Auto-Detect Gateway →](https://routeriphub.com/tools/detect-gateway/)[Password Generator →](https://routeriphub.com/tools/router-password-generator/)

### Table of Contents

- [→ Quick Answer](https://routeriphub.com/isp/virgin-media-hub-login-admin-access/#quick-answer)
- [→ Virgin Media Hub Login Details](https://routeriphub.com/isp/virgin-media-hub-login-admin-access/#virgin-media-hub-login-details)
- [→ How to Log In to Your Virgin Media Hub](https://routeriphub.com/isp/virgin-media-hub-login-admin-access/#how-to-log-in-to-your-virgin-media-hub)
- [→ Change Your Virgin Media Wi-Fi Name and Password](https://routeriphub.com/isp/virgin-media-hub-login-admin-access/#change-your-virgin-media-wi-fi-name-and-password)
- [→ Hub Settings Password vs. Wi-Fi Password](https://routeriphub.com/isp/virgin-media-hub-login-admin-access/#hub-settings-password-vs-wi-fi-password)
- [→ If 192.168.0.1 Will Not Open](https://routeriphub.com/isp/virgin-media-hub-login-admin-access/#if-192-168-0-1-will-not-open)
- [→ If the Settings Password Is Rejected](https://routeriphub.com/isp/virgin-media-hub-login-admin-access/#if-the-settings-password-is-rejected)
- [→ Modem Mode Changes the Login Address](https://routeriphub.com/isp/virgin-media-hub-login-admin-access/#modem-mode-changes-the-login-address)
- [→ When to Factory Reset the Hub](https://routeriphub.com/isp/virgin-media-hub-login-admin-access/#when-to-factory-reset-the-hub)
- [→ Common Mistakes](https://routeriphub.com/isp/virgin-media-hub-login-admin-access/#common-mistakes)
- [→ FAQs](https://routeriphub.com/isp/virgin-media-hub-login-admin-access/#faqs)
- [→ The Bottom Line](https://routeriphub.com/isp/virgin-media-hub-login-admin-access/#the-bottom-line)

### Gateway Specs

- Provider::; Virgin Media (UK)
- Gateway Model::; Virgin Media Hub 3, Hub 4, Hub
- Default Gateway::; 192.168.0.1
- Default IP::; 192.168.0.1
- Default Admin::; admin
- Default Password::; Settings password on bottom sticker

### Related ISP Guides

- [→ All ISP Gateway Guides](https://routeriphub.com/isp/)
- [→ 192.168.0.1 Gateway Guide](https://routeriphub.com/ip/192-168-0-1/)
- [→ Detect My Gateway IP](https://routeriphub.com/tools/detect-gateway/)
- [→ Subnet Calculator](https://routeriphub.com/tools/subnet-calculator/)
- [→ Xfinity (Comcast) Login](https://routeriphub.com/isp/xfinity-gateway-login-admin-access/)
- [→ AT&T Fiber Login](https://routeriphub.com/isp/att-fiber-gateway-login-admin-access/)

### Editorial Verification

Verified and maintained by **Vikas Behl** and the RouterIPHub Technical Testing Lab. Tested on Virgin Media (UK) Virgin Media Hub 3, Hub 4, Hub hardware under controlled lab conditions.
