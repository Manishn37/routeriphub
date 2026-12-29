# -*- coding: utf-8 -*-
"""
Structured Guide / Blog Posts Catalog for /howto/ Index & Individual /howto/<slug>/ Pages
"""

ACCESS_SETTINGS_BODY = '<p>Connect to the main Wi-Fi or a LAN port on the router you manage. Find its local management address, type it into your browser’s address bar, and check that the expected router login or status page opens before entering the admin password. If your provider uses an app instead, follow its instructions.</p>\n<p>The settings page may be called the admin panel, web interface, or gateway interface. Once you’re in, use it to check connected devices, change Wi-Fi settings, or review the router’s security options. You don’t have to change anything to confirm that you’re on the right device.</p>\n<figure class="guide-figure">\n        <img src="/images/howto/access-router-settings-page-steps.webp" width="1200" height="675" fetchpriority="high" alt="Three-step diagram to access your router settings page: connect over Wi-Fi or Ethernet, enter 192.168.1.1 or 192.168.0.1 in browser address bar, and sign in to the router admin panel">\n        <figcaption>Example workflow for a router with browser-based management. Use the address documented for your model or configured for your network.</figcaption>\n      </figure>\n\n<h2 id="quick-answer">Quick Answer</h2>\n<div class="table-responsive"><table class="data-table">\n<thead>\n<tr class="header">\n<th>Step</th>\n<th>What to do</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td><strong>1</strong></td>\n<td>Connect your phone or computer to the router’s Wi-Fi network, or use an Ethernet cable</td>\n</tr>\n<tr class="even">\n<td><strong>2</strong></td>\n<td>Open a browser such as Chrome, Firefox, Edge, or Safari</td>\n</tr>\n<tr class="odd">\n<td><strong>3</strong></td>\n<td>Enter the router’s management address in the browser’s address bar</td>\n</tr>\n<tr class="even">\n<td><strong>4</strong></td>\n<td>Check that the page belongs to your router, then use the sign-in method your model requests</td>\n</tr>\n<tr class="odd">\n<td><strong>5</strong></td>\n<td>Open the settings section you need</td>\n</tr>\n</tbody>\n</table></div>\n<p>Common router management addresses include <a href="/ip/192-168-1-1/"><code>192.168.1.1</code></a>, <a href="/ip/192-168-0-1/"><code>192.168.0.1</code></a>, and <a href="/ip/10-0-0-1/"><code>10.0.0.1</code></a>. The correct address depends on the router brand, model, and network configuration.</p>\n<h2 id="find-your-routers-management-address">Find Your Router’s Management Address</h2>\n<p>Start with the network you’re connected to. The <strong>Default Gateway</strong> or <strong>Router</strong> value usually points to the device routing traffic for that network. If you’re trying to manage a separate access point or a mesh node, the gateway may belong to the main router. Look for that other device in the main router’s connected-device list or in the manufacturer’s app.</p>\n<div class="table-responsive"><table class="data-table">\n<thead>\n<tr class="header">\n<th>Your setup</th>\n<th>Where to start</th>\n<th>What confirms you found the right device</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>A home router you set up yourself</td>\n<td>Look up the active connection’s gateway. <a href="/ip/192-168-1-1/">192.168.1.1</a> and <a href="/ip/192-168-0-1/">192.168.0.1</a> are examples, not addresses to cycle through.</td>\n<td>The page identifies the expected brand, model or provider.</td>\n</tr>\n<tr class="even">\n<td>An ASUS router with web management</td>\n<td>Follow <a href="https://www.asus.com/support/faq/1005263/" rel="nofollow noopener" target="_blank">ASUS’s Web GUI instructions</a> for its documented hostname or current LAN address.</td>\n<td>The ASUS sign-in or setup screen loads.</td>\n</tr>\n<tr class="odd">\n<td>An Xfinity gateway</td>\n<td>If your model supports the Admin Tool access toggle, check it in the Xfinity app before trying <a href="/ip/10-0-0-1/">10.0.0.1</a>. Older models do not necessarily have this toggle.</td>\n<td>The Xfinity Admin Tool appears; don’t change an access setting unless you manage the gateway and need it.</td>\n</tr>\n<tr class="even">\n<td>Separate router and access point</td>\n<td>Use the main router’s connected-device list or the secondary unit’s documented discovery method. See <a href="/howto/two-routers-access-point-mode/">two-router access point mode</a>.</td>\n<td>The device name or model matches the unit you want, even if the address differs from your default gateway.</td>\n</tr>\n</tbody>\n</table></div>\n<p>The factory address printed on a label may no longer apply if someone changed the router’s LAN address or its operating mode.</p>\n<h2 id="check-the-router-label">Check the Router Label</h2>\n<p>Turn the router over or look at its back panel. The label often lists:</p>\n<ul>\n<li>The router’s default management IP address.</li>\n<li>The default administrator username.</li>\n<li>The default administrator password.</li>\n<li>The Wi-Fi network name.</li>\n<li>The Wi-Fi password.</li>\n</ul>\n<p>Look for fields specifically marked <strong>Admin</strong>, <strong>Login</strong>, or <strong>Device Access Code</strong>. The label may only list the Wi-Fi name and key. Don’t assume the fields in the example below will appear on yours, or share a photo of the sticker. Use the model’s documentation to tell which credential belongs on the login screen. Some models ask you to create it during first-time setup.</p>\n<figure class="guide-figure">\n        <img src="/images/howto/router-bottom-label-admin-ip-password.webp" width="1200" height="675" loading="lazy" alt="Diagram of a router underside sticker label highlighting the difference between Router Admin Login fields (Default IP, Username, Admin Password) and the Wi-Fi Key">\n        <figcaption>Example label only. The pictured address and username are not defaults to try. Check your model’s documentation for its admin sign-in and keep the Wi-Fi key separate.</figcaption>\n      </figure>\n\n<h2 id="step-by-step-open-router-settings">Step-by-Step: Open Router Settings</h2>\n<h3 id="1-connect-to-the-router">1. Connect to the router</h3>\n<p>Connect your device to the router’s Wi-Fi network. For more reliable access, use an Ethernet cable between your computer and one of the router’s LAN ports.</p>\n<p>Use your main Wi-Fi rather than a guest network, which may block the local interface. On Ethernet, use a LAN port, not the WAN or Internet port. If your computer is still using Wi-Fi, briefly switch it off to check whether the page opens over the wired connection. Turn Wi-Fi back on when you’re done.</p>\n<h3 id="2-open-a-browser">2. Open a browser</h3>\n<p>Use Chrome, Firefox, Edge, or Safari. Open a new tab and find the address bar at the top of the browser window.</p>\n<h3 id="3-enter-the-management-address">3. Enter the management address</h3>\n<p>Type your confirmed address in the top address bar and press Enter. Follow the model’s instructions for the hostname and whether to use HTTP or HTTPS. If you end up on a search results page, retype the address as a URL in the address bar.</p>\n<p>Confirm that the router login or status page you expect actually loads. If the brand is wrong, the address leads to a public website, or the browser presents an unexpected certificate warning, stop before entering a password. Recheck the network, the exact address and the model documentation.</p>\n<h3 id="4-sign-in">4. Sign in</h3>\n<p>The label, setup record and manual have different jobs. The manual tells you what the screen expects; the setup record tells you whether someone changed the factory credential.</p>\n<div class="table-responsive"><table class="data-table">\n<thead>\n<tr class="header">\n<th>What the screen asks for</th>\n<th>What to use</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>Administrator password or password-only prompt</td>\n<td>The current admin password for this router. Add a username only if the model asks for one.</td>\n</tr>\n<tr class="even">\n<td>A device access code before changing a setting</td>\n<td>The current device code, as documented by your provider. An original label code won’t work if it was changed.</td>\n</tr>\n<tr class="odd">\n<td>A new password during confirmed first-time setup</td>\n<td>Create a unique admin password and save it in your password manager. If an already configured router unexpectedly asks for setup, verify the device before continuing.</td>\n</tr>\n<tr class="even">\n<td>The provider’s app or a provider account</td>\n<td>Follow the official instructions for that gateway. <a href="https://www.xfinity.com/support/articles/admin-tool-access" rel="nofollow noopener" target="_blank">Xfinity’s Admin Tool instructions</a> explain which models use an app setting.</td>\n</tr>\n</tbody>\n</table></div>\n<p>If the expected screen rejects your password, skip the list of common defaults. Trying a guessed credential doesn’t tell you whether you’re on the correct device or whether someone changed its password.</p>\n<h3 id="5-open-the-setting-you-need">5. Open the setting you need</h3>\n<p>After signing in, look for menus such as:</p>\n<ul>\n<li>Wireless or Wi-Fi</li>\n<li>LAN</li>\n<li>WAN or Internet</li>\n<li>Security</li>\n<li>Administration</li>\n<li>Connected Devices</li>\n<li>Parental Controls</li>\n<li>Port Forwarding</li>\n<li>Firmware Update</li>\n</ul>\n<p>Menu names vary by brand and model. Do not change settings you do not recognize.</p>\n<h2 id="find-the-router-ip-if-common-addresses-fail">Find the Router IP If Common Addresses Fail</h2>\n<p>Use the operating system’s network details rather than assuming a common IP. Pick the adapter that is actually connected to the router; a disconnected Ethernet interface or a virtual adapter can show a different address.</p>\n<h3 id="on-windows">On Windows</h3>\n<ol type="1">\n<li>Open <strong>Settings</strong>.</li>\n<li>Go to <strong>Network &amp; Internet</strong>.</li>\n<li>Open your active Wi-Fi or Ethernet connection.</li>\n<li>Find the <strong>Default gateway</strong> or <strong>IPv4 Default Gateway</strong>.</li>\n<li>If that label isn’t visible, open Command Prompt and run <code>ipconfig</code>. Under the active adapter, note the IPv4 value next to <strong>Default Gateway</strong>.</li>\n</ol>\n<h3 id="on-mac">On Mac</h3>\n<ol type="1">\n<li>Open <strong>System Settings</strong>.</li>\n<li>Go to <strong>Wi-Fi</strong> or <strong>Network</strong>.</li>\n<li>Open the details for your active connection.</li>\n<li>Find <strong>Router</strong> or <strong>Gateway</strong>.</li>\n<li>Enter that address in your browser.</li>\n</ol>\n<h3 id="on-android">On Android</h3>\n<ol type="1">\n<li>Open <strong>Settings</strong>.</li>\n<li>Go to <strong>Network &amp; internet</strong> or <strong>Connections</strong>.</li>\n<li>Open <strong>Wi-Fi</strong>.</li>\n<li>Tap your connected network.</li>\n<li>Look for <strong>Gateway</strong> or <strong>Router</strong>.</li>\n</ol>\n<h3 id="on-iphone-or-ipad">On iPhone or iPad</h3>\n<ol type="1">\n<li>Open <strong>Settings</strong>.</li>\n<li>Go to <strong>Wi-Fi</strong>.</li>\n<li>Tap the information icon next to your connected network.</li>\n<li>Find <strong>Router</strong>.</li>\n<li>Enter that address in your browser.</li>\n</ol>\n<p>Enter the address in the browser and verify the expected login page or status screen before signing in. If Android doesn’t show a gateway on your model, use another device on the same network or the <a href="/find-router-ip/">router IP discovery guide</a>. Some gateways can route traffic without exposing a local web interface.</p>\n<h2 id="if-the-settings-page-will-not-open">If the Settings Page Will Not Open</h2>\n<h3 id="1-confirm-the-connection">1. Confirm the connection</h3>\n<p>Make sure your device is connected to the correct router. If you have a modem, mesh system, extender, or separate router, you may be reaching a different device.</p>\n<p>Use a direct Ethernet connection to the router when possible. This removes Wi-Fi signal problems from the troubleshooting process.</p>\n<h3 id="2-check-the-address">2. Check the address</h3>\n<p>Enter the IP address exactly. Do not add <code>.com</code> to an IP address.</p>\n<p>Correct examples</p>\n<ul>\n<li><code>http://192.168.1.1</code></li>\n<li><code>http://192.168.0.1</code></li>\n</ul>\n<p>Incorrect examples</p>\n<ul>\n<li><code>192.168.l.1</code> (lowercase letter l)</li>\n<li><code>192.168.1.l</code></li>\n<li><code>192.168.1.1.com</code></li>\n<li><code>192.168.1.1 router login</code></li>\n</ul>\n<h3 id="3-confirm-the-address-before-trying-another">3. Confirm the address before trying another</h3>\n<p>If the page times out, check whether the active connection still has the expected gateway. If it belongs to a different router, connect to the right network or use the separately assigned management address for the device you want. For a confirmed <code>192.168.1.1</code> timeout, use the <a href="/howto/why-is-192-168-1-1-not-working/">address-specific troubleshooting guide</a>.</p>\n<h3 id="4-check-whether-your-vpn-or-proxy-blocks-local-access">4. Check whether your VPN or proxy blocks local access</h3>\n<p>A VPN or managed browser may restrict local connections. Use another personal device on your own network if it’s available. Don’t disconnect a required work VPN, change a managed proxy, or bypass a browser security warning to access the page.</p>\n<h3 id="5-restart-the-router">5. Restart the router</h3>\n<p>If the router also seems unresponsive from another device and no update is running, restart it according to the manual. Other users will briefly lose their connection. Wait until its normal lights or app status return, reconnect, and check the gateway again before retrying.</p>\n<p>Restarting is different from factory resetting. A restart preserves your settings; a factory reset removes them.</p>\n<h2 id="if-the-router-password-is-rejected">If the Router Password Is Rejected</h2>\n<h3 id="check-the-correct-password-field">Check the correct password field</h3>\n<p>The router administrator password is not necessarily the same as the Wi-Fi password. Check the label field labeled Admin Password, Router Password, or Network Settings Password.</p>\n<h3 id="check-whether-the-password-was-changed">Check whether the password was changed</h3>\n<p>If you or someone else changed the administrator password, the label’s original password will no longer work.</p>\n<p>Use the password created during setup. If you cannot recover it, follow the recovery procedure for your exact router model.</p>\n<h3 id="do-not-reset-immediately">Do not reset immediately</h3>\n<p>A factory reset can erase custom Wi-Fi names, passwords, parental controls, port-forwarding rules, and other configuration. Before considering a reset, check that you can restore internet service afterward. Depending on your provider, you may need activation, an account sign-in, or settings you can’t recover from the router label. If the router is provider-managed, ask the provider before resetting.</p>\n<p>Use a reset only after checking the exact instructions for your router model. When a reset is genuinely required, see our <a href="/howto/30-second-hard-factory-reset/">30-Second Factory Reset Guide</a>.</p>\n<h2 id="common-mistakes">Common Mistakes</h2>\n<ul>\n<li>Using mobile data instead of connecting to the router’s network.</li>\n<li>Typing the management address into a search engine.</li>\n<li>Entering the Wi-Fi password as the router administrator password.</li>\n<li>Assuming every router uses <code>192.168.1.1</code>.</li>\n<li>Adding <code>.com</code> to an IP address.</li>\n<li>Factory resetting before checking model-specific recovery instructions.</li>\n</ul>'

WHY_192_168_1_1_NOT_WORKING_BODY = '<p><strong>Quick answer:</strong> Join your router’s main Wi-Fi or connect to a LAN port. Check the IPv4 gateway on that connection before trying <a href="/ip/192-168-1-1/"><code>192.168.1.1</code></a> again. If the expected admin screen opens but rejects your password, the address is working. Use your model’s admin-password recovery steps before considering a reset.</p>\n<figure class="guide-figure">\n        <img src="/images/howto/access-router-settings-page-steps.webp" width="1200" height="675" fetchpriority="high" alt="Connect to your own router, enter your gateway address in the browser, and verify the router login screen">\n        <figcaption>Connect to your own network and verify your router’s gateway before signing in.</figcaption>\n      </figure>\n\n<h2>Quick Answer</h2>\n<div class="table-responsive"><table class="data-table">\n<thead>\n<tr class="header">\n<th>Likely cause</th>\n<th>What to check</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>Wrong network connection</td>\n<td>Connect to the router’s Wi-Fi or use an Ethernet cable</td>\n</tr>\n<tr class="even">\n<td>Router uses a different address</td>\n<td>Read your <a href="/find-router-ip/">gateway address</a> first. If the device you need is an access point, check its assigned management address.</td>\n</tr>\n<tr class="odd">\n<td>Same address works in another browser</td>\n<td>Check the original browser’s settings for this address, not the router.</td>\n</tr>\n<tr class="even">\n<td>Typing mistake</td>\n<td>Enter <code>192.168.1.1</code> exactly, without <code>.com</code></td>\n</tr>\n<tr class="odd">\n<td>Gateway is blank on the active connection</td>\n<td>Check Wi-Fi or the Ethernet link before retrying an address.</td>\n</tr>\n<tr class="even">\n<td>An unexpected sign-in page appears</td>\n<td>Stop. Verify the network and device before entering anything.</td>\n</tr>\n</tbody>\n</table></div>\n<p><code>192.168.1.1</code> is a private IP address used by many routers. It is not a public website address, so it must be opened from a device connected to the router’s local network.</p>\n<h2>First: Confirm You Are on the Right Network</h2>\n<p>Connect your phone, tablet, or computer to the Wi-Fi network broadcast by the router you want to manage. For a more reliable test, connect a computer directly to one of the router’s LAN ports using Ethernet.</p>\n<p>Use the main Wi-Fi, not mobile data or a guest network that may block management access. During a direct Ethernet test, briefly turn off Wi-Fi on the computer and confirm that the Ethernet adapter shows a gateway. That tells you you’re testing the cable connection rather than the old Wi-Fi path.</p>\n<p>The gateway is usually the router that handles traffic for your current network. A mesh node, extender, or second router in access-point mode may have a different management address. If you own or manage the network, look up that device’s assigned address in the main router’s device list or follow the manufacturer’s management instructions. See <a href="/howto/two-routers-access-point-mode/">what changes in access-point mode</a>.</p>\n<h2>Check the Address First</h2>\n<p>Enter the address directly into your browser’s address bar:</p>\n<p><code>http://192.168.1.1</code></p>\n<p>Do not type it into a search engine. A search result page is not your router’s login page.</p>\n<p>Correct entry</p>\n<ul>\n<li><code>http://192.168.1.1</code></li>\n</ul>\n<p>Common incorrect entries</p>\n<ul>\n<li><code>192.168.l.1</code></li>\n<li><code>192.168.1.l</code></li>\n<li><code>192.168.1.1.com</code></li>\n<li><code>192.168.1.1 router login</code></li>\n<li><code>192.168.1.1/admin</code> when you only need the main login page</li>\n</ul>\n<p>The lowercase letter <code>l</code> looks like the number <code>1</code>, so double-check the digits. Use the address and HTTP or HTTPS scheme your model documents. Some browsers try HTTPS automatically. If you see a certificate warning or land on an unexpected page, stop and check the address, network and manufacturer’s instructions before entering credentials.</p>\n<figure class="guide-figure">\n        <img src="/images/howto/browser-address-bar-vs-search-bar-192-168-1-1.webp" width="1200" height="675" loading="lazy" alt="Browser UI comparison showing http://192.168.1.1 entered directly in the top address bar instead of typing 192.168.1.1.com into a web search box, with VPN and proxy turned off">\n        <figcaption>Type the confirmed router address into the browser address bar. The graphic’s VPN and proxy settings are examples, not steps you need to follow.</figcaption>\n      </figure>\n\n<h2>Try Another Common Router Address</h2>\n<p>These are examples, not a list to guess from. Check the gateway or your exact model’s documentation before opening a different address. If you’re looking for an extender or access point, use its assigned management address when the manual calls for it.</p>\n<div class="table-responsive"><table class="data-table">\n<thead>\n<tr class="header">\n<th>Address</th>\n<th>Common use</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td><a href="/ip/192-168-0-1/"><code>http://192.168.0.1</code></a></td>\n<td>Common on <a href="/brands/tp-link/">TP-Link</a>, <a href="/brands/d-link/">D-Link</a>, and some other routers</td>\n</tr>\n<tr class="even">\n<td><a href="/ip/192-168-1-1/"><code>http://192.168.1.1</code></a></td>\n<td>Common on <a href="/brands/linksys/">Linksys</a>, <a href="/brands/asus/">ASUS</a>, <a href="/brands/netgear/">Netgear</a>, and many other routers</td>\n</tr>\n<tr class="odd">\n<td><a href="/ip/10-0-0-1/"><code>http://10.0.0.1</code></a></td>\n<td>Common on <a href="/isp/xfinity-gateway-login-admin-access/">Xfinity gateways</a> and some other networks</td>\n</tr>\n<tr class="even">\n<td><a href="/ip/192-168-1-254/"><code>http://192.168.1.254</code></a></td>\n<td>Common on <a href="/isp/att-fiber-gateway-login-admin-access/">AT&amp;T gateways</a></td>\n</tr>\n<tr class="odd">\n<td><code>http://192.168.1.253</code></td>\n<td>Used by some repeaters and <a href="/extenders/">extenders</a></td>\n</tr>\n</tbody>\n</table></div>\n<p>Do not assume that every device in your home uses the same address. A repeater, extender, mesh node, or separate router may have its own management address.</p>\n<h2>Find Your Router’s Real Gateway Address</h2>\n<p>Read the gateway for the network you’re actually connected to. This check works even if the internet is down. The <a href="/tools/detect-gateway/">Gateway Auto-Detector</a> can help, but use the active adapter’s settings to confirm any result.</p>\n<h3>On Windows</h3>\n<ol type="1">\n<li>Open <strong>Command Prompt</strong> and run <code>ipconfig</code>.</li>\n<li>Find the <strong>Wi-Fi</strong> or <strong>Ethernet</strong> adapter that’s connected to the router. Ignore disconnected and VPN adapters.</li>\n<li>Read the IPv4 address next to <strong>Default Gateway</strong> and try it in the browser. If the field is blank, check the connection first. <a href="https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig" rel="nofollow noopener" target="_blank">Microsoft’s ipconfig reference</a> explains what the command reports.</li>\n</ol>\n<figure class="guide-figure"><img src="/images/howto/windows-ipconfig-default-gateway-example.webp" width="1200" height="446" loading="lazy" decoding="async" alt="Windows ipconfig example with the Wi-Fi adapter Default Gateway row highlighted at 192.168.1.1."><figcaption>Example: use the Default Gateway value for your active adapter. Your address may differ.</figcaption></figure>\n<h3>On Mac</h3>\n<ol type="1">\n<li>Open <strong>System Settings</strong>.</li>\n<li>Go to <strong>Wi-Fi</strong> or <strong>Network</strong>.</li>\n<li>Open the details for your active connection.</li>\n<li>Find <strong>Router</strong> or <strong>Gateway</strong>.</li>\n<li>Enter that address in your browser.</li>\n</ol>\n<h3>On Android</h3>\n<ol type="1">\n<li>Open <strong>Settings</strong>.</li>\n<li>Go to <strong>Network &amp; internet</strong> or <strong>Connections</strong>.</li>\n<li>Open <strong>Wi-Fi</strong>.</li>\n<li>Tap your connected network.</li>\n<li>Look in the network details for <strong>Gateway</strong> or <strong>Router</strong>. Labels vary by device. If neither is listed, check from another device on the same Wi-Fi instead of changing the phone to a static IP.</li>\n</ol>\n<h3>On iPhone or iPad</h3>\n<ol type="1">\n<li>Open <strong>Settings</strong>.</li>\n<li>Go to <strong>Wi-Fi</strong>.</li>\n<li>Tap the information icon next to your connected network.</li>\n<li>Find <strong>Router</strong>.</li>\n<li>Enter that address in your browser.</li>\n</ol>\n<p>Enter the verified IPv4 address directly. If it shows the expected admin or status page, the browser reached the device. If it shows another router, you may have found the main gateway rather than the device you’re trying to configure.</p>\n<h2>Fix Browser and Network Settings</h2>\n<h3>1. Try another browser</h3>\n<p>Open the address in Chrome, Firefox, Edge, or Safari. If it works in another browser, clear the cache and site data in the original browser.</p>\n<h3>2. Disable VPN temporarily</h3>\n<p>Some VPNs restrict local network access. For your own router, try another trusted device that isn’t using the VPN, or use the VPN’s documented local-network option. If you briefly pause a personal VPN to compare the result, turn it back on after the check. Leave workplace or school settings alone.</p>\n<h3>3. Disable proxy settings</h3>\n<p>If you use a proxy you set up yourself, compare with a device that isn’t using it. If only the proxied device fails, check your proxy’s documentation for handling local addresses. Don’t turn off a managed proxy to reach the page.</p>\n<h3>4. Check private DNS</h3>\n<p>Private DNS resolves names, not a numeric IP typed directly into the address bar. Leave it enabled while checking a local IP. If only a setup hostname fails, verify the name or alternate address in your model’s manual.</p>\n<h3>5. Disable browser extensions</h3>\n<p>Try a private window or another browser first. If the page works there, check extensions and site data for that local address. Private windows can still run extensions you explicitly allowed, so use a second browser if the result isn’t clear.</p>\n<h2>Restart the Router</h2>\n<p>If the router page still will not open:</p>\n<ol type="1">\n<li>If nobody is relying on the connection, use the normal restart option or follow your model’s power-cycle instructions. Don’t press the reset button.</li>\n<li>Wait for the normal startup indicators for your model. You don’t need to wait for internet service to test the local page.</li>\n<li>Reconnect to the main Wi-Fi or LAN. Confirm the IPv4 gateway again, then open that address.</li>\n</ol>\n<p>A restart preserves your router settings. Do not confuse it with a factory reset.</p>\n<h2>Check the Router Status Lights</h2>\n<div class="table-responsive"><table class="data-table">\n<thead>\n<tr class="header">\n<th>Light behavior</th>\n<th>What it may mean</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>No power light</td>\n<td>Check the power adapter and outlet</td>\n</tr>\n<tr class="even">\n<td>Wi-Fi light off</td>\n<td>Wi-Fi may be disabled or the router may need a restart</td>\n</tr>\n<tr class="odd">\n<td>Internet light off</td>\n<td>The router may be connected but not receiving service</td>\n</tr>\n<tr class="even">\n<td>Lights flashing normally</td>\n<td>The router may be working; check the management address</td>\n</tr>\n<tr class="odd">\n<td>Lights stuck or unusual</td>\n<td>Restart the router and check its manual</td>\n</tr>\n</tbody>\n</table></div>\n<p>A router can be online without its settings page opening. The issue may be the address, connection, or browser rather than the internet service itself.</p>\n<h2>If the Page Opens but Login Fails</h2>\n<p>If the expected router sign-in form opens at the verified address, the local connection is working. Check which kind of sign-in the router wants before typing a password. Some models use a local admin password, while others use a manufacturer or ISP account.</p>\n<div class="table-responsive"><table class="data-table">\n<thead>\n<tr class="header">\n<th>Login situation</th>\n<th>What to use</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>Router label lists admin credentials</td>\n<td>Use them only if your model says they’re for administration and they haven’t been changed.</td>\n</tr>\n<tr class="even">\n<td>You created a password during setup</td>\n<td>Use your custom administrator password</td>\n</tr>\n<tr class="odd">\n<td>The page asks you to create a password</td>\n<td>Create and save a strong new password</td>\n</tr>\n<tr class="even">\n<td>The page asks for Wi-Fi credentials</td>\n<td>Check whether you are on the correct login page</td>\n</tr>\n</tbody>\n</table></div>\n<p>The router administrator password is not necessarily the Wi-Fi password. Check the label field labeled Admin Password, Router Password, or Network Settings Password, or review our <a href="/howto/access-my-router-settings-page/">Router Settings Login Guide</a>.</p>\n<h2>When to Factory Reset the Router</h2>\n<p>Before a factory reset, confirm the device and address, test another local connection, and try the model’s account or password recovery if available. For an ISP-managed gateway, ask the provider first. A factory reset can erase:</p>\n<ul>\n<li>Custom Wi-Fi names and passwords.</li>\n<li>Administrator passwords.</li>\n<li>Parental-control settings.</li>\n<li>Port-forwarding rules.</li>\n<li>Other custom router configuration.</li>\n</ul>\n<p>Before resetting, record the settings you need to restore. Follow the reset instructions for your exact router model, because reset-button timing and recovery behavior vary (<a href="/howto/30-second-hard-factory-reset/">see factory reset steps</a>).</p>\n<h2>Common Mistakes</h2>\n<ul>\n<li>Using mobile data instead of connecting to the router’s network.</li>\n<li>Typing <code>192.168.1.1</code> into a search engine.</li>\n<li>Adding <code>.com</code> to an IP address.</li>\n<li>Assuming every router uses <code>192.168.1.1</code>.</li>\n<li>Using the Wi-Fi password as the administrator password.</li>\n<li>Factory resetting before checking the router’s exact recovery instructions.</li>\n</ul>'

WHY_BT_HUB_BODY = """
      <p style="font-size: 1.075rem; color: var(--text-secondary); line-height: 1.75;">
        The most common reason is that your device is not connected to the BT Hub&rsquo;s network, or the browser is blocking the Hub&rsquo;s secure HTTPS connection. <a href="/isp/bt-smart-hub-manager-login-admin-access/">BT Hub Manager</a> is normally opened at <a href="/ip/192-168-1-254/"><code>192.168.1.254</code></a> or <code>http://bthomehub.home</code>, and changing settings requires the Hub&rsquo;s admin password.
      </p>
      <p style="color: var(--text-secondary); line-height: 1.75;">
        Start with the connection and address before changing any Hub settings. Do not factory reset the Hub until you have ruled out the simpler causes.
      </p>

      <figure class="guide-figure">
        <img src="/images/howto/bt-hub-manager-192-168-1-254-access-guide.webp" width="1200" height="675" fetchpriority="high" alt="BT Hub Manager access diagram showing a BT Hub connected to a laptop opening 192.168.1.254 or bthomehub.home alongside the pull-out rear Settings Card listing the Hub Admin Password">
        <figcaption>Connect locally to your BT Hub to reach 192.168.1.254 or bthomehub.home, and locate the Hub Admin Password on the pull-out rear Settings Card.</figcaption>
      </figure>

      <h2>Quick Answer</h2>
      <div class="table-responsive">
        <table class="data-table">
          <thead>
            <tr>
              <th>Likely cause</th>
              <th>What to do</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td class="cell-brand">Not connected to the BT Hub</td>
              <td>Connect to the Hub&rsquo;s Wi-Fi or use an Ethernet cable</td>
            </tr>
            <tr>
              <td class="cell-brand">Browser shows a security warning</td>
              <td>Continue to the HTTPS Hub Manager page</td>
            </tr>
            <tr>
              <td class="cell-brand">VPN or proxy is active</td>
              <td>Disconnect the VPN and disable proxy settings</td>
            </tr>
            <tr>
              <td class="cell-brand">Wrong address entered</td>
              <td>Use <a href="/ip/192-168-1-254/"><code>192.168.1.254</code></a> or <code>bthomehub.home</code></td>
            </tr>
            <tr>
              <td class="cell-brand">Admin password rejected</td>
              <td>Use the current admin password, not the Wi-Fi password</td>
            </tr>
            <tr>
              <td class="cell-brand">Hub is unresponsive</td>
              <td>Restart the Hub</td>
            </tr>
          </tbody>
        </table>
      </div>
      <p style="color: var(--text-secondary); line-height: 1.7;">
        BT Hub Manager is a local management page. It must be opened from a device connected to the Hub&rsquo;s network, not through mobile data.
      </p>

      <h2>BT Hub Manager Login Details</h2>
      <div class="table-responsive">
        <table class="data-table">
          <thead>
            <tr>
              <th>Setting</th>
              <th>What to use</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td class="cell-brand">Hub Manager address</td>
              <td><a href="/ip/192-168-1-254/"><code>192.168.1.254</code></a></td>
            </tr>
            <tr>
              <td class="cell-brand">Alternative address</td>
              <td><code>http://bthomehub.home</code></td>
            </tr>
            <tr>
              <td class="cell-brand">Secure address</td>
              <td><code>https://192.168.1.254</code></td>
            </tr>
            <tr>
              <td class="cell-brand">Admin password location</td>
              <td>Hub settings card on the back of the Hub</td>
            </tr>
            <tr>
              <td class="cell-brand">Wi-Fi password</td>
              <td>Separate from the Hub admin password</td>
            </tr>
            <tr>
              <td class="cell-brand">Custom admin password</td>
              <td>Use the password you created, if changed</td>
            </tr>
          </tbody>
        </table>
      </div>
      <p style="color: var(--text-secondary); line-height: 1.7;">
        The Hub admin password is not the same as your wireless password. It is printed on the Hub settings card unless you changed it.
      </p>

      <h2>Step-by-Step: Open BT Hub Manager</h2>

      <h3>1. Connect to the BT Hub</h3>
      <p style="color: var(--text-secondary); line-height: 1.7;">
        Connect your phone, tablet, or computer to the BT Hub&rsquo;s Wi-Fi network. For a more reliable test, connect a computer directly to one of the Hub&rsquo;s Ethernet ports.
      </p>
      <p style="color: var(--text-secondary); line-height: 1.7;">
        Do not use mobile data. Hub Manager is a local management page, so your device must be connected to the Hub&rsquo;s network.
      </p>

      <h3>2. Open the Hub Manager address</h3>
      <p style="color: var(--text-secondary); line-height: 1.7;">
        In a new browser tab, enter <code>192.168.1.254</code>. You can also use <code>http://bthomehub.home</code>. Type the address directly into the browser&rsquo;s address bar, not into a search engine.
      </p>

      <h3>3. Verify an unexpected browser warning</h3>
      <p>Stop before entering credentials. Confirm the address in BT’s instructions for your exact Hub and make sure you’re connected to your own network. Ask BT support if you can’t verify the warning.</p>

      <h3>4. Enter the admin password</h3>
      <p style="color: var(--text-secondary); line-height: 1.7;">
        When prompted, enter the Hub admin password:
      </p>
      <ul>
        <li>If you have not changed it, use the password on the Hub settings card on the back of the Hub.</li>
        <li>If you changed it previously, use your current custom admin password.</li>
        <li>Do not use the Wi-Fi password unless it is the same password you deliberately set for Hub Manager.</li>
      </ul>

      <h2>If the Page Will Not Open</h2>

      <h3>1. Confirm the connection</h3>
      <p style="color: var(--text-secondary); line-height: 1.7;">
        Make sure you are connected to the correct BT Hub. If you have a mesh system, extender, powerline adapter, or another router, you may be connected to a different network device.
      </p>
      <p style="color: var(--text-secondary); line-height: 1.7;">
        Use an Ethernet cable directly to the BT Hub when possible. This removes Wi-Fi signal issues from the troubleshooting process.
      </p>

      <h3>2. Try the alternative address</h3>
      <p style="color: var(--text-secondary); line-height: 1.7;">
        If <code>192.168.1.254</code> does not open, try <code>http://bthomehub.home</code>. This is an alternative way to reach Hub Manager.
      </p>

      <h3>3. Check the address carefully</h3>
      <p style="color: var(--text-secondary); line-height: 1.7;">
        Enter the address directly in the browser&rsquo;s address bar rather than searching for it.
      </p>
      <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 1rem; margin: 1rem 0 1.5rem 0;">
        <div style="background: var(--success-bg); border: 1px solid var(--border-color); padding: 1rem; border-radius: var(--radius-md);">
          <div style="font-weight: 700; color: var(--success-text); margin-bottom: 0.4rem;">Use this address</div>
          <ul style="margin: 0; padding-left: 1.25rem;">
            <li><code>http://192.168.1.254</code></li>
            <li><code>http://bthomehub.home</code></li>
          </ul>
        </div>
        <div style="background: var(--warning-bg); border: 1px solid var(--border-color); padding: 1rem; border-radius: var(--radius-md);">
          <div style="font-weight: 700; color: var(--warning-text); margin-bottom: 0.4rem;">Avoid incorrect entries</div>
          <ul style="margin: 0; padding-left: 1.25rem;">
            <li><code>192.168.l.254</code></li>
            <li><code>192.168.1.254.com</code></li>
            <li><code>192.168.1.254 router login</code></li>
            <li><code>192.168.1.254/admin</code> when you only want the main Hub Manager page</li>
          </ul>
        </div>
      </div>

      <h3>4. Disconnect VPN and proxy</h3>
      <p style="color: var(--text-secondary); line-height: 1.7;">
        A VPN, proxy, or privacy-focused browser setting can prevent access to a local Hub address. Disconnect the VPN and temporarily disable proxy settings, then try again.
      </p>

      <h3>5. Try another browser or device</h3>
      <p style="color: var(--text-secondary); line-height: 1.7;">
        Try Chrome, Firefox, Edge, or Safari. If one browser fails, test the page from another phone, tablet, or computer connected to the same BT Hub.
      </p>

      <h3>6. Restart the Hub</h3>
      <p style="color: var(--text-secondary); line-height: 1.7;">
        Turn the Hub off, wait about 30 seconds, then turn it back on. Wait for the lights to stabilize, reconnect your device, and try <code>192.168.1.254</code> again.
      </p>
      <p style="color: var(--text-secondary); line-height: 1.7;">
        A restart preserves your Hub settings. Do not confuse it with a factory reset.
      </p>

      <h2>If the Admin Password Is Rejected</h2>

      <h3>Check the correct password field</h3>
      <p style="color: var(--text-secondary); line-height: 1.7;">
        Look for the <strong>admin password</strong>, not the Wi-Fi password. The admin password opens Hub Manager settings; the Wi-Fi password connects devices to the wireless network.
      </p>

      <h3>Check the Hub model</h3>
      <p style="color: var(--text-secondary); line-height: 1.7;">
        The location of the default password depends on the Hub version (see our <a href="/isp/bt-smart-hub-manager-login-admin-access/">BT Smart Hub Gateway Portal guide</a> for more model notes):
      </p>
      <div class="table-responsive">
        <table class="data-table">
          <thead>
            <tr>
              <th>Hub model</th>
              <th>Default admin password location</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td class="cell-brand">BT Smart Hub 2</td>
              <td>Hub settings card on the back</td>
            </tr>
            <tr>
              <td class="cell-brand">BT Smart Hub</td>
              <td>Hub settings card on the back</td>
            </tr>
            <tr>
              <td class="cell-brand">BT Home Hub 4 or Hub 5</td>
              <td>Hub settings card or label on the base</td>
            </tr>
            <tr>
              <td class="cell-brand">BT Home Hub 3</td>
              <td>Hub settings card or label on the base</td>
            </tr>
          </tbody>
        </table>
      </div>

      <h3>Consider whether the password was changed</h3>
      <p style="color: var(--text-secondary); line-height: 1.7;">
        If you previously changed the admin password, the original password on the settings card will no longer work. Use the current password instead.
      </p>

      <h3>Use the password-reset option if available</h3>
      <p style="color: var(--text-secondary); line-height: 1.7;">
        If you cannot remember the changed admin password, check the password-reset guidance for your Hub model. Do not reset the Hub until you understand what settings may be lost.
      </p>

      <h2>Why You May Reach a Different Router Page</h2>
      <p style="color: var(--text-secondary); line-height: 1.7;">
        If you have another router, mesh system, or extender, your device may be connected to a network that uses a different gateway address. In that case, <code>192.168.1.254</code> may not be the address of the device you are trying to manage. Check your device&rsquo;s <a href="/find-router-ip/">gateway address</a> and use that instead. A Hub Manager page should only be reached from within your local home network.
      </p>

      <h2>When to Factory Reset the BT Hub</h2>
      <p style="color: var(--text-secondary); line-height: 1.7;">
        Do not factory reset the Hub as the first fix. Before resetting:
      </p>
      <ul>
        <li>Confirm you are connected to the BT Hub.</li>
        <li>Try <code>192.168.1.254</code> and <code>bthomehub.home</code>.</li>
        <li>Disable VPN and proxy settings.</li>
        <li>Try another browser or device.</li>
        <li>Restart the Hub.</li>
        <li>Check the correct admin password.</li>
      </ul>
      <p style="color: var(--text-secondary); line-height: 1.7;">
        A factory reset can remove custom Hub settings, including Wi-Fi names, passwords, and other configuration. Record anything you need before resetting, and follow the reset instructions for your exact Hub model (<a href="/howto/30-second-hard-factory-reset/">review safe reset practices</a>).
      </p>

      <h2>Common Mistakes</h2>
      <ul>
        <li>Using mobile data instead of connecting to the BT Hub.</li>
        <li>Assuming the Wi-Fi password is the Hub admin password.</li>
        <li>Closing the browser when the HTTPS warning appears without checking that it is the local Hub page.</li>
        <li>Trying <code>192.168.1.1</code> when the BT Hub uses <code>192.168.1.254</code>.</li>
        <li>Leaving a VPN or proxy enabled.</li>
        <li>Factory resetting before trying the simpler access fixes.</li>
      </ul>
"""

TENDA_WIFI_PASSWORD_BODY = """
<p style="font-size: 1.075rem; color: var(--text-secondary); line-height: 1.75;">You can change your Tenda Wi-Fi password without the old Wi-Fi password if you can sign in to the router as an administrator. If you only need to connect another device, check a phone that already saved the network first. You may not need to change anything.</p>
<h2 id="quick-answer">Quick Answer</h2>
<div class="table-responsive"><table class="data-table"><thead><tr><th>Your situation</th><th>What to try first</th></tr></thead><tbody>
<tr><td>Need to connect another device</td><td>Look up the saved Wi-Fi password on a device you own.</td></tr>
<tr><td>Can sign in to the router</td><td>Open Wi-Fi settings and set a new password.</td></tr>
<tr><td>Forgot the router admin password</td><td>Check the recovery instructions for your exact model before resetting.</td></tr>
</tbody></table></div>
<h2 id="before-you-start">Which Password Do You Need?</h2>
<p>The <strong>Wi-Fi password</strong> joins devices to the network. The <strong>router administrator password</strong> opens the router settings. Your Tenda WiFi app account password signs you in to the app; it may be different from both.</p>
<h2 id="option-1-use-the-tenda-wifi-app">Find a Saved Wi-Fi Password</h2>
<p>On your own iPhone running iOS 16 or later, open <strong>Settings &rarr; Wi-Fi</strong>. Tap the <strong>info button</strong> next to your network, tap <strong>Password</strong>, then use Face ID, Touch ID or your passcode. A saved password may be out of date if someone changed it. See <a href="https://support.apple.com/en-us/104961" target="_blank" rel="nofollow noopener">Apple's steps for saved Wi-Fi passwords</a>.</p>
<h2 id="option-3-change-the-wi-fi-password-while-connected">Change the Wi-Fi Password if You Can Sign In</h2>
<ol><li>Connect to your router's main network. If you can't join Wi-Fi, connect a computer to a LAN port by Ethernet.</li><li>Open the management address documented for your model. Some Tenda routers use <code>tendawifi.com</code> or <a href="/ip/192-168-0-1/">192.168.0.1</a>; if the address has changed, <a href="/find-router-ip/">check your device's gateway address</a>.</li><li>Sign in as administrator and open the wireless settings. Look for <strong>WiFi Settings</strong> or <strong>WiFi Name &amp; Password</strong>, depending on the model.</li><li>Save a new, unique Wi-Fi password. Reconnect your phones, TVs and other devices using it. A device that keeps trying the old password may need you to forget the network and join again.</li></ol>
<h2 id="option-2-use-forgot-password-in-the-web-login">If You Forgot the Router Administrator Password</h2>
<p>Find the model and hardware revision on the label, then look it up in the <a href="https://globalsite.tendacn.com/website/service/download" target="_blank" rel="nofollow noopener">Tenda Download Center</a>. Use app or browser recovery only if the manual documents that option for your model. For example, on the BE12 Pro, the app's <strong>Management Password</strong> screen asks for the existing management password. Being connected to Wi-Fi does not give you administrator access.</p>
<h2 id="if-you-cannot-access-the-router-at-all">If the Router Page Won't Open</h2>
<p>Check that you're on the main network or connected by Ethernet, then confirm the address and protocol in your model's documentation. If an unexpected login or certificate warning appears, stop and verify the address before entering any password. A page that won't open doesn't mean the router needs a reset.</p>
<h2 id="option-4-factory-reset-the-tenda-router">Factory Reset Only as a Last Resort</h2>
<p>A reset erases custom settings and can take the household offline until setup is complete. If your provider supplied the router, contact it first. Before resetting your own router, make sure you have any internet setup details you’ll need and follow the exact model manual for the reset button, timing and indicator lights.</p>
<h2 id="set-a-new-wi-fi-password-after-reset">Reconnect After a Reset</h2>
<p>Use the initial setup procedure for your model to restore internet access and set separate administrator and Wi-Fi passwords. Confirm one device can connect and get online before reconnecting everything else.</p>
<h2 id="create-a-strong-new-password">Choose a Unique Password</h2>
<p>Use a long password you don't use for any other account. Store the router administrator and Wi-Fi passwords separately so you know which one to use next time.</p>
<h2 id="common-mistakes">Before You Reach for Reset</h2>
<p>If another device still has a working saved Wi-Fi password, try that first. If you can already open router settings, change the Wi-Fi password there; there is no need to reset the whole router.</p>
"""

INSTALL_WIFI_EXTENDER_BODY = '<p><strong>Quick Summary:</strong> Set up the extender near your router and confirm that a device can browse through it. Then move it toward the weak room and check the router-link indicator at the new outlet. If the extender supports Access Point mode and you can run Ethernet back to the router, you can skip the wireless relay.</p>\n<figure class="guide-figure">\n        <img src="/images/howto/wifi-extender-initial-setup-near-router.webp" width="1264" height="848" fetchpriority="high" alt="Dual-band Wi-Fi extender plugged into a wall outlet near a main wireless router for initial setup">\n        <figcaption>Start setup near the router. After pairing, move the extender to an outlet where it still gets a usable signal.</figcaption>\n      </figure>\n\n<h2 id="dont-plug-it-into-the-dead-zone-first">Don’t Plug It Into the Dead Zone First</h2>\n<p>A phone can show full Wi-Fi bars next to an extender even when the extender’s link back to the router is weak. Those bars describe the phone’s connection to the extender. They don’t tell you whether the extender can reach the router reliably.</p>\n<p>Set it up near the router first. Before moving it, join the extended network on one device and open a page that isn’t already cached. If that fails in the same room, fix the pairing or internet connection first. Moving the extender adds another variable.</p>\n<h2 id="step-1-pick-your-setup-method-wps-app-or-browser">Step 1: Pick Your Setup Method (WPS, App, or Browser)</h2>\n<p>Use the setup method your extender supports. If your router has WPS turned off, use the model’s app or browser wizard instead.</p>\n<div class="table-responsive"><table class="data-table">\n<thead>\n<tr class="header">\n<th>Setup Method</th>\n<th>Best When</th>\n<th>Check first</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td><strong>WPS Button</strong></td>\n<td>Both devices support push-button WPS</td>\n<td>Which device goes first in your manual</td>\n</tr>\n<tr class="even">\n<td><strong>Vendor Mobile App</strong></td>\n<td>You bought a TP-Link (<strong>Tether</strong>), Netgear (<strong>Nighthawk</strong>), or ASUS extender</td>\n<td>Which app supports your exact model</td>\n</tr>\n<tr class="odd">\n<td><strong>Web Browser</strong></td>\n<td>WPS is unavailable, or your model documents web setup</td>\n<td>The correct setup Wi-Fi, local address and model revision</td>\n</tr>\n</tbody>\n</table></div>\n<h3 id="method-a-pair-with-wps">Method A: Pair With WPS</h3>\n<p>Plug the extender in near the router and wait for the model’s ready light. Follow the exact manual for button order, press length and pairing window, especially if WPS and Reset share a button.</p>\n<ul>\n<li><strong>TP-Link RE200 V5 / RE220 V3</strong>: Press WPS on the router first, then the extender within the manual’s window.</li>\n<li><a href="https://www.downloads.netgear.com/files/GDC/EXS25/EXS25_QSG_EN.pdf#page=2" rel="nofollow noopener" target="_blank">NETGEAR EXS25</a>: Press WPS on the extender first, then WPS or Sync on the router within two minutes.</li>\n</ul>\n<p>Check the documented pairing indicator before moving the extender. If WPS fails, use the app or browser setup supported by your model instead.</p>\n<h3 id="method-b-use-the-extenders-app">Method B: Use the Extender’s App</h3>\n<ol type="1">\n<li>Open the app documented for your model, such as TP-Link Tether or NETGEAR Nighthawk on compatible models.</li>\n<li>Join the extender’s setup Wi-Fi only if the app asks. Make sure you\'re connected to the device you own.</li>\n<li>Select your home Wi-Fi, enter its current password and follow the prompts until setup finishes. Join the extended network and confirm that a site loads before moving the extender.</li>\n</ol>\n<figure class="guide-figure">\n        <img src="/images/howto/wifi-extender-setup-wizard-ssid-selection.webp" width="1200" height="675" loading="lazy" alt="Diagram showing the extender connecting to the main router’s existing Wi-Fi during setup.">\n        <figcaption>During app or browser setup, select the main router’s Wi-Fi when prompted. Supported bands and extended network names depend on the extender and setup mode.</figcaption>\n      </figure>\n\n<h3 id="method-c-use-the-models-browser-setup">Method C: Use the Model’s Browser Setup</h3>\n<ol type="1">\n<li>Join the extender’s documented setup Wi-Fi, or use Ethernet if the manual supports setup over its port.</li>\n<li>Type the documented setup address in the browser address bar. See the <a href="/extenders/tplinkrepeater-net/">TP-Link setup address guide</a> or the <a href="/extenders/mywifiext-net/">NETGEAR setup address guide</a> if your model lists one of those names.</li>\n<li>Use the setup wizard to select your home Wi-Fi and join it. The extender’s management password, if requested, is separate from the password for joining your home Wi-Fi.</li>\n</ol>\n<p>After pairing, the setup hostname may still work on the correct network. If it doesn’t, look for the extender’s current IP address in your router’s connected-device list. If you see an unexpected sign-in page or security warning, verify the address before entering a password.</p>\n<h2 id="step-2-match-your-wi-fi-name-or-add-ext">Step 2: Match Your Wi-Fi Name or Add <code>_EXT</code>?</h2>\n<p>A separate name such as <code>HomeWiFi_EXT</code> makes the first test easier: you can see which network your phone joined without reading a device list. If the speed drops after you leave the room, switch back to the main network and compare from the same spot.</p>\n<p>Keeping one network name is more convenient after setup. Check whether your exact router, extender and firmware support the same mesh system if you want coordinated roaming. Matching the name and password alone doesn’t make two devices a mesh, and a phone may stay connected to the access point it was already using.</p>\n<p>If you keep the names identical, check the extender’s connected-device list, if available, to see whether your test phone actually joined it. Otherwise a successful test may still be measuring the main router.</p>\n<h2 id="step-3-place-the-extender-using-the-halfway-rule">Step 3: Place the Extender Using the Halfway Rule</h2>\n<p>Start with an outlet about halfway toward the weak room. If the extender’s signal from the router is already poor there, move it closer to the router. Check the <strong>Signal</strong> or <strong>Router Link</strong> light in your model’s LED chart; the Power and WPS lights answer different questions. For example, solid amber on the EXS25’s Router Link light means a good link. It doesn’t mean every extender with an amber light needs moving.</p>\n<p>Give the extender time to reconnect after moving it. Check the router-link light first. Then join the extended network and test from the problem room using the same device and the same task, such as a video call or a page that refreshes. Compare with and without the extender if it’s unclear whether the room improved.</p>\n<div class="table-responsive"><table class="data-table">\n<thead>\n<tr class="header">\n<th>What you see</th>\n<th>What to try</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>Extender has power, but its router-link light shows a weak connection</td>\n<td>Move it one outlet closer to the router and recheck the light before testing the room.</td>\n</tr>\n<tr class="even">\n<td>Router link looks good, but the phone loses Wi-Fi in the room</td>\n<td>Try another outlet with fewer walls between the extender and the room. Check the router link again after moving it.</td>\n</tr>\n<tr class="odd">\n<td>Both links seem good, but the same problem happens on the main Wi-Fi</td>\n<td>Fix the router or internet outage before changing the extender setup.</td>\n</tr>\n</tbody>\n</table></div>\n<p>A wired <a href="/howto/two-routers-access-point-mode/">access point</a> is an option if no outlet gives you a good link to both places.</p>\n<h2 id="step-4-repeater-mode-vs-access-point-ap-mode">Step 4: Repeater Mode vs. Access Point (AP) Mode</h2>\n<p>In repeater mode the extender reaches the router over Wi-Fi. In Access Point mode on compatible models, an Ethernet cable carries that connection. A cable from your console to the extender can give the console a wired connection to the extender while the extender still uses a wireless connection back to the router.</p>\n<div class="table-responsive"><table class="data-table">\n<thead>\n<tr class="header">\n<th>The cable runs between…</th>\n<th>What to check</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>Router LAN port (or its switch) and the extender</td>\n<td>Use the extender’s documented AP mode when it supports a wired uplink. Check the manual for when to connect the cable and how to switch modes.</td>\n</tr>\n<tr class="even">\n<td>Extender and a laptop or console</td>\n<td>In repeater mode, this is a wired client connection on models that support it. The link back to the router is still wireless.</td>\n</tr>\n<tr class="odd">\n<td>Router and extender, but the model has no AP mode</td>\n<td>Don’t assume an Ethernet socket makes it a wired access point. Check the manual before adding the cable.</td>\n</tr>\n</tbody>\n</table></div>\n<p>After switching to AP mode, join the Wi-Fi from a separate device and confirm it gets online. Use a security mode supported by the extender and your devices; don’t switch to an open network to complete setup.</p>\n<figure class="guide-figure">\n        <img src="/images/howto/wifi-extender-ethernet-access-point-mode.webp" width="1264" height="848" loading="lazy" alt="Ethernet cable plugged into a Wi-Fi extender for Access Point mode">\n        <figcaption>Use an Ethernet connection back to your router only if your extender supports Access Point mode.</figcaption>\n      </figure>\n\n<p>Before choosing wired AP mode, check the port speed for your hardware revision. The <a href="https://www.tp-link.com/us/home-networking/range-extender/re315/" rel="nofollow noopener" target="_blank">U.S. TP-Link RE315 specifications</a> list a 10/100 Mbps Ethernet port. In AP mode, traffic crossing that wired link cannot exceed its link rate, and usable throughput is lower. A bigger number on the Wi-Fi box doesn’t change that port.</p>\n<h2 id="quick-fixes-when-setup-fails-and-how-to-keep-it-fast">Quick Fixes When Setup Fails (and How to Keep It Fast)</h2>\n<ul>\n<li><strong>WPS times out:</strong> Recheck the order in your manual and confirm both devices support push-button WPS. If WPS is unavailable or disabled, use the supported app or browser method.</li>\n<li><strong>The extender connects but there’s no internet:</strong> Test a device on the main router first. If that works, recheck that the extender selected the right network and is in range. Re-run its setup wizard before considering a factory reset. If a reset is needed, use the exact model’s instructions.</li>\n<li><strong>Speeds are poor in the far room:</strong> Move the extender toward the router and test again. Compare from the same spot on the same device. If the improvement still isn’t clear, use a separate extender name temporarily so you know which connection you’re measuring.</li>\n</ul>'

LPB_PISO_WIFI_BODY = """
      <p style="font-size: 1.075rem; color: var(--text-secondary); line-height: 1.75;">
        <strong>Quick Summary:</strong> LPB Piso Wifi isn&rsquo;t a typical home router. It&rsquo;s coin-operated captive-portal software running on an Orange Pi or Raspberry Pi board at <a href="/ip/10-0-0-1/"><code>10.0.0.1</code></a>. Customers open <code>http://10.0.0.1</code> to tap <strong>Insert Coin</strong> or <strong>Pause Time</strong>, while vendo owners sign in at <code>http://10.0.0.1/admin</code> using the default username <code>admin</code> and password <code>123456789</code>.
      </p>

      <figure class="guide-figure">
        <img src="/images/howto/lpb-piso-wifi-10-0-0-1-insert-coin-pause-time.webp" width="1264" height="848" fetchpriority="high" alt="LPB Piso Wifi 10.0.0.1 customer captive portal showing Insert Coin and Pause Time buttons">
        <figcaption>The LPB Piso Wifi customer portal at <code>http://10.0.0.1</code> showing Insert Coin, voucher entry, and Pause Time controls.</figcaption>
      </figure>

      <h2>Customer Portal vs. Vendo Admin: Know Which URL You Need</h2>
      <p style="color: var(--text-secondary); line-height: 1.75;">
        Don&rsquo;t type <code>/admin</code> if you just dropped a five-peso coin into a machine at a sari-sari store. LPB splits user billing and machine management onto two separate paths on the same local IP:
      </p>

      <div class="table-responsive">
        <table class="data-table">
          <thead>
            <tr>
              <th>Who You Are</th>
              <th>Exact URL to Open</th>
              <th>Default Login</th>
              <th>What It Lets You Do</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Wi-Fi User / Customer</strong></td>
              <td><code>http://10.0.0.1</code></td>
              <td>None required</td>
              <td>Tap <strong>Insert Coin</strong>, enter voucher codes, view remaining minutes, or click <strong>Pause Time</strong>.</td>
            </tr>
            <tr>
              <td><strong>Machine Owner / Admin</strong></td>
              <td><code>http://10.0.0.1/admin</code></td>
              <td><code>admin</code> / <code>123456789</code></td>
              <td>Set peso-to-minute rates, enable/disable <strong>Pause Time</strong>, manage bandwidth limits, and check sales logs.</td>
            </tr>
          </tbody>
        </table>
      </div>

      <p style="color: var(--text-secondary); line-height: 1.75;">
        If the page shows a big <strong>Insert Coin</strong> button instead of a password box, you&rsquo;re on the customer portal. Add <code>/admin</code> to the end of the address (<code>http://10.0.0.1/admin</code>) to reach the operator dashboard.
      </p>

      <h2>How to Use <code>10.0.0.1</code> for Pause Time &amp; Insert Coin (Customers)</h2>
      <p style="color: var(--text-secondary); line-height: 1.75;">
        Connect to the Piso Wifi hotspot first, ignoring any &ldquo;Sign in to network&rdquo; or &ldquo;No Internet&rdquo; popup until you&rsquo;re ready to open a browser. If the captive portal doesn&rsquo;t pop up automatically after joining the SSID:
      </p>
      <ol>
        <li>Turn off <strong>Mobile / Cellular Data</strong> completely. Phones routinely try loading <code>10.0.0.1</code> over 4G/5G instead of the local Wi-Fi, which fails immediately.</li>
        <li>If the captive-portal prompt does not appear, open the operator’s documented address from the connected Wi-Fi network. A numeric address entered directly does not require a DNS lookup; leave Private DNS enabled.</li>
        <li>Open Chrome or Safari, click the top <strong>address bar</strong>, and type <code>http://10.0.0.1</code> explicitly. Don&rsquo;t use <code>https://10.0.0.1</code> or Google search.</li>
        <li>Still stuck on a blank page? Visit a plain unencrypted site like <code>http://neverssl.com</code> or <code>http://captive.apple.com</code> to force the LPB redirect engine to throw <code>10.0.0.1</code> onto your screen.</li>
        <li>Tap <strong>Pause Time</strong> when you want to freeze your remaining minutes before walking away, or tap <strong>Resume Time</strong> when you return.</li>
      </ol>

      <p style="color: var(--text-secondary); line-height: 1.75;">
        <strong>Don&rsquo;t see a Pause Time button?</strong> Either the vendo owner disabled session pausing in the admin dashboard, or your phone changed its MAC address. Modern iPhones and Android phones turn on <strong>Randomized MAC Address</strong> by default; if that rotates while you&rsquo;re away, LPB treats your phone as a brand-new stranger and hides your saved time. Open your Wi-Fi settings for that Piso Wifi SSID and switch <strong>Privacy / MAC Address Type</strong> from <strong>Randomized</strong> to <strong>Phone MAC / Device MAC</strong>.
      </p>

      <figure class="guide-figure">
        <img src="/images/howto/lpb-piso-wifi-disable-randomized-mac-address.webp" width="1264" height="848" loading="lazy" alt="Phone Wi-Fi privacy settings showing how to switch from Randomized MAC Address to Phone or Device MAC for LPB Piso Wifi">
        <figcaption>Switching Wi-Fi privacy from Randomized MAC to Phone/Device MAC keeps LPB Piso Wifi from losing your Pause Time session.</figcaption>
      </figure>

      <h2>How to Log In at <code>10.0.0.1/admin</code> (Machine Owners)</h2>
      <p style="color: var(--text-secondary); line-height: 1.75;">
        Operator access lives on the <code>/admin</code> subpath, never on the root <code>10.0.0.1</code> screen. Join your own Piso Wifi SSID (or plug a laptop straight into the Ethernet switch wired to your Orange Pi or Raspberry Pi) before opening the browser.
      </p>
      <ol>
        <li>Open Chrome or Edge and type <code>http://10.0.0.1/admin</code> straight into the URL bar.</li>
        <li>Enter the factory username <code>admin</code> and default password <code>123456789</code>.</li>
        <li>Verify you land on the LPB Operator Dashboard showing active users and income logs, then change <code>123456789</code> immediately under <strong>Account / Admin Settings</strong> so customers can&rsquo;t log into your machine.</li>
      </ol>

      <h3>Enabling or Disabling Pause Time in LPB Admin</h3>
      <ol>
        <li>Sign in at <code>http://10.0.0.1/admin</code>.</li>
        <li>Open the sidebar menu and click <strong>Portal Settings</strong>.</li>
        <li>Scroll to <strong>Insert Coin Mode</strong> (or <strong>Voucher Code Mode</strong>) and toggle <strong>Pause Time</strong> on or off, plus set any cooldown or minimum-minute rules.</li>
        <li>Save your changes and test on a phone to confirm the <strong>Pause Time</strong> button updates on <code>10.0.0.1</code>.</li>
      </ol>

      <figure class="guide-figure">
        <img src="/images/howto/lpb-piso-wifi-10-0-0-1-admin-portal-settings.webp" width="1264" height="848" loading="lazy" alt="LPB Piso Wifi 10.0.0.1/admin Portal Settings screen showing the Pause Time toggle and Insert Coin options">
        <figcaption>Enabling or disabling Pause Time inside the LPB Operator Dashboard under Portal Settings at <code>10.0.0.1/admin</code>.</figcaption>
      </figure>

      <h2>Why <code>10.0.0.1</code> Won&rsquo;t Load on LPB Piso Wifi (Client vs. Hardware Fixes)</h2>
      <p style="color: var(--text-secondary); line-height: 1.75;">
        Most &ldquo;site can&rsquo;t be reached&rdquo; errors trace back to phone settings, though coin-operated Orange Pi and Raspberry Pi builds suffer hardware hiccups too. Check your phone&rsquo;s Wi-Fi details first: your phone should show an assigned IP like <code>10.0.0.x</code> and <strong>Router / Gateway</strong> <code>10.0.0.1</code>. If it shows <code>169.254.x.x</code> or <code>192.168.1.x</code>, your vendo machine&rsquo;s DHCP server stopped talking to the access point.
      </p>
      <ul>
        <li><strong>Phone stuck on &ldquo;Obtaining IP address&rdquo;:</strong> Your external AP (like a Comfast or TP-Link EAP outdoor access point) lost its LAN link to the Orange Pi, or the LPB <code>hostapd</code> / network service froze. Power-cycle the vendo box for 30 seconds.</li>
        <li><strong>Vendo machine boots, yet <code>10.0.0.1</code> stays dead:</strong> Sudden neighborhood brownouts frequently corrupt the <strong>MicroSD card</strong> inside Raspberry Pi and Orange Pi units. If the board&rsquo;s power LED stays solid while the activity LED never blinks, reflash your LPB OS image onto a fresh, high-endurance MicroSD card.</li>
        <li><strong>Random Wi-Fi drops under heavy user load:</strong> Cheap 5V phone chargers cause under-voltage throttling on Raspberry Pi and Orange Pi boards, silently dropping USB Wi-Fi adapters or Ethernet links. Swap to a regulated 5V 3A+ power supply.</li>
        <li><strong>Typo check:</strong> Watch out for <code>https://10.0.0.1</code> (forcing HTTPS breaks local captive redirects), <code>10.0.0.l</code> (lowercase <code>L</code>), or <code>10.0.01</code> (missing dot).</li>
      </ul>

      <h2>Wait Before Resetting: LPB Has No &ldquo;Router Reset Button&rdquo;</h2>
      <p style="color: var(--text-secondary); line-height: 1.75;">
        Forget generic guides telling you to poke a tiny black reset button on the back for ten seconds. Because LPB Piso Wifi runs as custom software on an <strong>Orange Pi</strong>, <strong>Raspberry Pi</strong>, or x86 mini-PC wired to an external access point, holding a pinhole button on your <em>access point</em> only wipes your AP&rsquo;s bridge settings and breaks the whole vendo hotspot without resetting your LPB admin password.
      </p>
      <p style="color: var(--text-secondary); line-height: 1.75;">
        If you changed <code>123456789</code> and lost your <code>/admin</code> login:
      </p>
      <ul>
        <li>Check whether you saved SSH access or an LPB cloud backup license linked to your machine ID first.</li>
        <li>If SSH (<code>22</code>) is reachable over Ethernet, inspect your LPB service status (<code>sudo systemctl status lpb</code>) or check your local gateway interface (<code>ip addr show</code>) before wiping anything.</li>
        <li>Otherwise, pull the <strong>MicroSD card</strong> from the Orange Pi or Raspberry Pi and reflash a clean LPB OS image, remembering to re-enter your LPB license key and coin-slot GPIO pins afterward.</li>
      </ul>
"""

GUIDE_POSTS = [
    {'slug': '192-168-1-1-admin-password-incorrect',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'NETGEAR and TP-Link support documentation',
 'body_only': True,
 'faqs': [('My phone still opens the dashboard. Can I use it?',
           'Keep that session open. Check the model, account name and available backup options. If you can '
           'access the administration menu, see whether it lets you update the password. Some models require '
           'the current password even when you’re already signed in. If you can set a new admin password, '
           'save it securely, test it on a second browser or device, and only then close your existing '
           'session.')],
 'url': '/howto/192-168-1-1-admin-password-incorrect/',
 'anchor_id': '192-168-1-1-admin-password-incorrect',
 'featured': False,
 'badge': 'Password Recovery',
 'category': 'Login & Access',
 'category_key': 'login',
 'meta_title': '192.168.1.1 Admin Password Incorrect? What to Try',
 'meta_desc': 'If 192.168.1.1 rejects your admin password, check saved logins, identify the prompt and try '
              'the recovery options for your router before a factory reset.',
 'headline': '192.168.1.1 Admin Password Incorrect? What to Try',
 'short_title': '192.168.1.1 Admin Password Incorrect? What to Try',
 'excerpt': 'If 192.168.1.1 rejects your admin password, check saved logins, identify the prompt and try the '
            'recovery options for your router before a factory reset.',
 'date_published': '2026-12-29',
 'date_modified': '2026-12-29',
 'publish_timestamp': '2026-12-29T00:30:00+00:00',
 'read_time': '6 min read',
 'tags': ['192.168.1.1', 'Admin Password', 'Password Recovery', 'Router Login'],
 'image': '/images/howto/192-168-1-1-incorrect-admin-password.webp',
 'image_alt': 'Router login at 192.168.1.1 showing incorrect password with masked input',
 'inline_hero': True,
 'image_width': 1200,
 'image_height': 675,
 'body_html': '<p>If <a href="/ip/192-168-1-1/">192.168.1.1</a> loads but rejects your admin password, check '
              'the router model on the page and the exact wording above the password field. A saved login '
              'may belong to an older router that used the same address. Try a verified current admin '
              'password once, then use your model’s recovery route before resetting working equipment.</p>\n'
              '<figure class="guide-figure">\n'
              '<img src="/images/howto/192-168-1-1-incorrect-admin-password.webp" width="1200" height="675" '
              'fetchpriority="high" decoding="async" alt="Router login at 192.168.1.1 showing incorrect '
              'password with masked input">\n'
              '<figcaption>A login rejection after the page opens is a different symptom from a connection '
              'timeout.</figcaption>\n'
              '</figure>\n'
              '\n'
              '<h2 id="did-you-recently-replace-your-router">Did you recently replace your router?</h2>\n'
              '<p>A new router can take over the same address as the old one. Your browser may keep filling '
              'in the previous admin password. A saved entry labeled only with the IP gives you very little '
              'information about which device it belongs to.</p>\n'
              '<ol type="1">\n'
              '<li>Check that you’re on your own main network. Compare the brand and model on screen with '
              'the equipment you want to manage. Stop if the page is unfamiliar or the browser shows an '
              'unexpected privacy warning.</li>\n'
              '<li>Look at the username if the form has one. Clear any autofilled values from the form. '
              'Leave the saved password record intact for now.</li>\n'
              '<li>Check your password manager for the router model or the local name you used during setup. '
              'If you have a verified current password, type it manually once. Check Caps Lock, the keyboard '
              'language and accidental spaces. If the password manager keeps substituting an old entry, try '
              'a browser window where it does not autofill.</li>\n'
              '<li>If the page reports a lockout, wait for the interval it displays. Avoid repeated '
              'guesses.</li>\n'
              '</ol>\n'
              '<p>If the browser times out before you see a form, start with the <a '
              'href="/howto/why-is-192-168-1-1-not-working/">192.168.1.1 connection checks</a>. Password '
              'recovery can wait until the correct page opens.</p>\n'
              '\n'
              '<figure class="guide-figure">\n'
              '<img src="/images/howto/admin-password-current-router-model.webp" width="1200" height="675" '
              'loading="lazy" decoding="async" alt="Older and newer routers side by side while a person '
              'checks the model">\n'
              '<figcaption>A replacement router may use the same address as the old unit. Check the '
              'installed model.</figcaption>\n'
              '</figure>\n'
              '<h2 id="read-the-prompt-before-choosing-a-password">Read the prompt before choosing a '
              'password</h2>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Prompt</th>\n'
              '<th>What it usually means</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Enter admin password or local password</td>\n'
              '<td>Use the admin password you set for this router.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Create password and confirm password</td>\n'
              '<td>The device may be in setup. Confirm why setup is appearing, especially on a router you '
              'already use.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Sign in with TP-Link ID</td>\n'
              '<td>This form uses a linked account. Check which account owns the router.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Enter network security key</td>\n'
              '<td>Your computer is asking to join Wi-Fi. Finish that connection first.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>The number 192.168.1.1 has no default password of its own. Some labels list only a Wi-Fi '
              'password. The <a href="/howto/no-default-router-admin-password/">guide to routers without a '
              'default admin password</a> explains what to look for.</p>\n'
              '<h2 id="try-the-recovery-method-your-router-supports">Try the recovery method your router '
              'supports</h2>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Equipment</th>\n'
              '<th>Recovery route</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Supported NETGEAR Nighthawk or Orbi</td>\n'
              '<td>Use the documented Router Password Reset screen; keep the router’s serial number and your '
              'security answers available privately.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>TP-Link with local password recovery configured</td>\n'
              '<td>Use <strong>Forgot Password</strong> and follow the verification prompt. The option '
              'depends on prior setup.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Router supplied by an internet provider</td>\n'
              '<td>Check the <a href="/isp/">provider’s management app or instructions</a> for your exact '
              'model.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>For supported NETGEAR models, <a '
              'href="https://kb.netgear.com/24220/How-do-I-recover-my-NETGEAR-admin-password-using-the-password-recovery-feature" '
              'rel="nofollow noopener" target="_blank">the manufacturer’s recovery steps</a> use the '
              'documented local web address (such as routerlogin.net for Nighthawk) and may require three '
              'failed sign-ins to open Router Password Reset. Follow that procedure only for your exact '
              'model; don’t keep guessing if a lockout appears. Enter the serial number on the local '
              'recovery page and answer the questions set during setup before choosing a replacement '
              'password.</p>\n'
              '<p>A reset of a manufacturer’s online account may leave the local admin password unchanged. '
              'For TP-Link, <a href="https://www.tp-link.com/us/support/faq/426/" rel="nofollow noopener" '
              'target="_blank">the documented local recovery</a> may use email verification or security '
              'questions if Password Recovery was enabled. If the screen instead accepts your linked TP-Link '
              'ID, use that account’s recovery route; the online password may not replace the separate local '
              'password.</p>\n'
              '<h3 id="my-phone-still-opens-the-dashboard-can-i-use-it">My phone still opens the dashboard. '
              'Can I use it?</h3>\n'
              '<p>Keep that session open. Check the model, account name and available backup options. If you '
              'can access the administration menu, see whether it lets you update the password. Some models '
              'require the current password even when you’re already signed in. If you can set a new admin '
              'password, save it securely, test it on a second browser or device, and only then close your '
              'existing session.</p>\n'
              '\n'
              '<figure class="guide-figure">\n'
              '<img src="/images/howto/admin-password-before-reset-checklist.webp" width="1200" height="675" '
              'loading="lazy" decoding="async" alt="Router, pen and checklist for Internet settings, Wi-Fi '
              'name and configuration backup">\n'
              '<figcaption>Record the settings you need before considering a factory reset.</figcaption>\n'
              '</figure>\n'
              '<h2 id="before-you-press-reset">Before you press Reset</h2>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Check first</th>\n'
              '<th>Why you’ll need it</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Internet setup details</td>\n'
              '<td>Some providers require account credentials or special configuration to reconnect.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Wi-Fi and mesh settings</td>\n'
              '<td>A reset may remove the network name and pairing information.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>A recent configuration backup</td>\n'
              '<td>Restoring it may also restore the forgotten admin password. Check the model’s '
              'instructions.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>For provider-managed equipment, ask your provider about recovery and setup first. If the '
              'manufacturer confirms that recovery is unavailable, follow the <a '
              'href="/howto/30-second-hard-factory-reset/">factory reset guide</a> and your model’s '
              'instructions. Once you regain access, save the admin login with a name that identifies the '
              'device, such as “Office Nighthawk,” so a future router swap is easier to spot. Keep the Wi-Fi '
              'password as a separate record.</p>\n'
              '<p>Recovery steps were checked against NETGEAR and TP-Link documentation; available options '
              'depend on the exact router and its setup.</p>\n'
              '<p>No hands-on hardware test results are claimed.</p>\n'},
    {'slug': 'wireless-settings-192-168-1-1',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'NETGEAR, TP-Link and PLDT support documentation',
 'body_only': True,
 'faqs': [('Why is there only one network name?',
           'A router can use one name for both 2.4 GHz and 5 GHz. On TP-Link models with Smart Connect, one '
           'set of fields can apply to both bands. Check the band labels before you save. You can keep a '
           'shared name if both bands are working.'),
          ('What if the browser disconnects when I save?',
           'Open your phone’s Wi-Fi list. If you changed the name, join the new one. If you kept the name '
           'and changed the password, update the saved connection. Confirm your phone is on Wi-Fi rather '
           'than mobile data. When one device reconnects successfully, reopen the wireless menu and confirm '
           'the saved name before updating the rest.')],
 'url': '/howto/wireless-settings-192-168-1-1/',
 'anchor_id': 'wireless-settings-192-168-1-1',
 'featured': False,
 'badge': 'Router Settings',
 'category': 'Login & Access',
 'category_key': 'login',
 'meta_title': 'How to Access Wireless Settings at 192.168.1.1',
 'meta_desc': 'Open wireless settings at 192.168.1.1. Find the Wi-Fi menu on NETGEAR, TP-Link or PLDT, match '
              'the network name and see what to do if options are missing.',
 'headline': 'How to Access Wireless Settings at 192.168.1.1',
 'short_title': 'How to Access Wireless Settings at 192.168.1.1',
 'excerpt': 'Open wireless settings at 192.168.1.1. Find the Wi-Fi menu on NETGEAR, TP-Link or PLDT, match '
            'the network name and see what to do if options are missing.',
 'date_published': '2026-12-29',
 'date_modified': '2026-12-29',
 'publish_timestamp': '2026-12-29T00:30:00+00:00',
 'read_time': '5 min read',
 'tags': ['192.168.1.1', 'Wireless Settings', 'SSID', 'Wi-Fi Password'],
 'image': '/images/howto/wireless-settings-192-168-1-1-browser.webp',
 'image_alt': 'Browser displaying local Wireless Settings at 192.168.1.1, with network name and masked '
              'password',
 'inline_hero': True,
 'image_width': 1200,
 'image_height': 675,
 'body_html': '<p>Join your own main Wi-Fi and open <a href="/ip/192-168-1-1/">192.168.1.1</a> in a browser '
              'if that’s your router’s address. Sign in with the router’s admin credentials, then look for '
              '<strong>Wireless</strong>, <strong>Wi-Fi</strong> or <strong>WLAN</strong>. Before changing '
              'anything, match the network name on that screen to the one your devices use.</p>\n'
              '<figure class="guide-figure">\n'
              '<img src="/images/howto/wireless-settings-192-168-1-1-browser.webp" width="1200" height="675" '
              'fetchpriority="high" decoding="async" alt="Browser displaying local Wireless Settings at '
              '192.168.1.1, with network name and masked password">\n'
              '<figcaption>Look for the network name in the wireless menu before editing it.</figcaption>\n'
              '</figure>\n'
              '\n'
              '<h2 id="open-the-wi-fi-menu">Open the Wi-Fi menu</h2>\n'
              '<ol type="1">\n'
              '<li>Connect to your main network. If you plan to change the password, an Ethernet connection '
              'to a LAN port can keep the settings page accessible while Wi-Fi reconnects, although the '
              'router may restart when saving.</li>\n'
              '<li><a href="/find-router-ip/">Check your current gateway</a>. On an iPhone, open '
              '<strong>Settings → Wi-Fi</strong> and tap the information icon beside the connected network. '
              'Read <strong>Router</strong>. On Windows, run <code>ipconfig</code> and read <strong>Default '
              'Gateway</strong> under the active adapter.</li>\n'
              '<li>Type the address into a new browser tab. If your gateway shows <a '
              'href="/ip/192-168-0-1/">192.168.0.1</a>, use that number instead. Use the HTTP or HTTPS '
              'address documented for your exact model. Check the router identity before entering the admin '
              'password, and stop if an unexpected security warning or unfamiliar page opens.</li>\n'
              '<li>Find the wireless menu. On a phone, you may need to expand the menu at the top of the '
              'page first.</li>\n'
              '</ol>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Interface</th>\n'
              '<th>Where to look</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>NETGEAR Nighthawk with the BASIC home screen</td>\n'
              '<td>Select <strong>Wireless</strong>.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>TP-Link with an Advanced tab</td>\n'
              '<td>Open <strong>Advanced → Wireless → Wireless Settings</strong>. On newer Wi-Fi 8 models, '
              'use <strong>Wi-Fi → Main Network</strong> instead.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>PLDT Home dashboard with a Basic tab</td>\n'
              '<td>Choose <strong>Basic → Wireless LAN (WLAN) Settings</strong> on the documented fiber '
              'dashboard.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>Menus vary by model. See the <a href="https://kb.netgear.com/24095/" rel="nofollow '
              'noopener" target="_blank">NETGEAR wireless menu guide</a> or <a '
              'href="https://www.tp-link.com/us/support/faq/3085/" rel="nofollow noopener" '
              'target="_blank">TP-Link wireless settings guide</a> for those documented interfaces. If your '
              'page shows a Wi-Fi summary, look for an edit control beside the network name. A table of '
              'connected devices usually takes you to individual devices, so go back to the main menu to '
              'change the network itself. If your model only supports app management, use its official app; '
              'a gateway address is not a guarantee of web access.</p>\n'
              '\n'
              '<figure class="guide-figure">\n'
              '<img src="/images/howto/wireless-settings-router-lan-connection.webp" width="1200" '
              'height="675" loading="lazy" decoding="async" alt="Blue Ethernet cable connected to the router '
              'LAN 1 port">\n'
              '<figcaption>Use a LAN connection if you need to stay connected while changing '
              'Wi-Fi.</figcaption>\n'
              '</figure>\n'
              '<h2 id="which-field-should-you-edit">Which field should you edit?</h2>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What you want to do</th>\n'
              '<th>Field to look for</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Change the name that appears on phones</td>\n'
              '<td>SSID or Network Name</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Change the password people use to join</td>\n'
              '<td>Wi-Fi Password, Network Key or Pre-Shared Key</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Check whether a band is broadcasting</td>\n'
              '<td>Enable Wireless Radio and the band name</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Make a separate network for visitors</td>\n'
              '<td>Guest Network</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>If you only need a new password, leave the radio, channel and security mode alone. Follow '
              'the <a href="/howto/change-wifi-password/">Wi-Fi password change guide</a> for help updating '
              'devices afterward.</p>\n'
              '<h3 id="why-is-there-only-one-network-name">Why is there only one network name?</h3>\n'
              '<p>A router can use one name for both 2.4 GHz and 5 GHz. On TP-Link models with Smart '
              'Connect, one set of fields can apply to both bands. Check the band labels before you save. '
              'You can keep a shared name if both bands are working.</p>\n'
              '<h2 id="im-signed-in-but-the-network-i-use-is-missing">I’m signed in, but the network I use '
              'is missing</h2>\n'
              '<p>Suppose your phone is connected to <strong>MapleHouse</strong>, while the gateway lists '
              '<strong>MapleHouse-Old</strong>. If you recently added a mesh system, you may be looking at '
              'the Wi-Fi built into your provider’s gateway. Changing its password could leave every device '
              'on MapleHouse untouched.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What you see</th>\n'
              '<th>Next check</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>The network name belongs to another box</td>\n'
              '<td>Look in the mesh or access point’s own controls.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>A status page with no editing options</td>\n'
              '<td>Check the <a href="/isp/">provider’s gateway instructions</a> for app-based '
              'management.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>A guest network with a similar name</td>\n'
              '<td>Return to the primary Wi-Fi section before saving.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '\n'
              '<figure class="guide-figure">\n'
              '<img src="/images/howto/wireless-settings-ssid-mismatch.webp" width="1200" height="675" '
              'loading="lazy" decoding="async" alt="Phone joined to MapleHouse while router browser shows '
              'MapleHouse-Old">\n'
              '<figcaption>Compare the connected Wi-Fi name with the network shown in the router’s '
              'settings.</figcaption>\n'
              '</figure>\n'
              '<h3 id="what-if-the-browser-disconnects-when-i-save">What if the browser disconnects when I '
              'save?</h3>\n'
              '<p>Open your phone’s Wi-Fi list. If you changed the name, join the new one. If you kept the '
              'name and changed the password, update the saved connection. Confirm your phone is on Wi-Fi '
              'rather than mobile data. When one device reconnects successfully, reopen the wireless menu '
              'and confirm the saved name before updating the rest.</p>\n'
              '<p>Menu paths were checked against NETGEAR, TP-Link and PLDT documentation; the MapleHouse '
              'network names are examples.</p>\n'
              '<p>No hands-on hardware test results are claimed.</p>\n'},
    {'slug': 'access-tp-link-deco-without-app',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'TP-Link support and model-specific firmware documentation',
 'body_only': True,
 'faqs': [('Can I use a manager account if the owner is away?',
           'TP-Link restricts browser access to the network owner. If a manager can still use the app, check whether '
           'the task is available there. An owner can also export a log from a computer on the Deco network without '
           'handing over the account password.'),
          ('Can I set up a new Deco from a PC?',
           "TP-Link's documented setup uses the Deco app for Android or iOS. The browser instructions apply to an "
           "existing, configured network that supports web management. If you're replacing a lost phone, install the "
           'app on a compatible replacement device and sign in with the existing owner account before considering a '
           'reset.'),
          ('Can I reach a supported Deco when the internet is down?',
           'Yes, if the Deco is already configured, its local web interface is available and your device is still '
           'connected to its network. If the owner login is unavailable or the system has lost power, a web browser '
           'alone cannot fix that.')],
 'url': '/howto/access-tp-link-deco-without-app/',
 'anchor_id': 'access-tp-link-deco-without-app',
 'featured': False,
 'badge': 'Router App Troubleshooting',
 'category': 'Wi-Fi & Mesh',
 'category_key': 'wifi',
 'meta_title': 'How to Access TP-Link Deco Without the App',
 'meta_desc': 'Open a supported TP-Link Deco without the app. Check the owner login, find the local web page and '
              'export a system log when your phone is unavailable.',
 'headline': 'How to Access TP-Link Deco Without the App',
 'short_title': 'How to Access TP-Link Deco Without the App',
 'excerpt': 'Open a supported TP-Link Deco without the app. Check the owner login, find the local web page and export '
            'a system log when your phone is unavailable.',
 'date_published': '2026-12-28',
 'date_modified': '2026-12-28',
 'publish_timestamp': '2026-12-28T14:30:00+00:00',
 'read_time': '6 min read',
 'tags': ['TP-Link Deco', '192.168.68.1', 'Web Management', 'System Log'],
 'image': '/images/howto/deco-browser-access-ethernet-laptop.webp',
 'image_alt': 'Ethernet cable connected to a white Deco-style mesh unit beside a laptop',
 'inline_hero': True,
 'image_width': 1400,
 'image_height': 788,
 'body_html': '<p>If your Deco network is already set up and supports web management,\n'
              'connect to its Wi-Fi or Ethernet and open <code>tplinkdeco.net</code> or\n'
              '<a href="/ip/192-168-68-1/">192.168.68.1</a> in a\n'
              "browser. Use the <strong>owner's TP-Link ID password</strong>. Initial\n"
              'setup requires the Deco app, and available browser controls vary by\n'
              'model.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/deco-browser-access-ethernet-laptop.webp" '
              'alt="Ethernet cable connected to a white Deco-style mesh unit beside a laptop" width="1400" '
              'height="788" decoding="async" fetchpriority="high"></figure>\n'
              '<h2 id="can-the-browser-do-what-you-need">Can the browser do what you\n'
              'need?</h2>\n'
              "<p>If you're borrowing a laptop because your phone is unavailable, start\n"
              'with the task you need to finish.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Task</th>\n'
              '<th>Where to start</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              "<td>Open an existing network's web dashboard</td>\n"
              '<td>Use a browser connected to the Deco network if the model and\n'
              'firmware support it.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Collect a system log for TP-Link support</td>\n'
              '<td>Look under Advanced on a web interface that includes the log\n'
              'option.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Change the Wi-Fi name or password</td>\n'
              '<td>TP-Link documents this under More → Wi-Fi Settings in the Deco\n'
              'app.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Set up a new or factory-reset Deco</td>\n'
              '<td>Follow the Deco app setup process for your model.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>Web support is not universal. For example, TP-Link’s <a '
              'href="https://www.tp-link.com/uk/support/faq/1599/?app=deco" rel="nofollow noopener" '
              'target="_blank">firmware\n'
              'update guide</a> documents web firmware updates on the Deco M9 Plus V2\n'
              'with firmware 1.4.0 or later; its <a href="https://www.tp-link.com/uk/support/download/deco-x55/v1/" '
              'rel="nofollow noopener" target="_blank">Deco X55\n'
              'V1 release documentation</a> confirms web controls on the EU V1 1.11.1\n'
              "build. TP-Link's older troubleshooting FAQ lists the M3W as an example\n"
              'without web management at the time. That is not a guarantee about every\n'
              'later firmware release. Check the support page for your actual model,\n'
              'hardware revision and region.</p>\n'
              '<p>A factory reset is particularly unhelpful if your phone is\n'
              'unavailable. You could lose the working network you need to open the\n'
              'browser page.</p>\n'
              '<h2 id="log-in-from-a-laptop-or-phone">Log in from a laptop or\n'
              'phone</h2>\n'
              '<ol type="1">\n'
              "<li>Join the Deco's main Wi-Fi. If you have an Ethernet cable and a\n"
              'spare LAN port, you can instead connect the laptop directly to the main\n'
              'Deco unit. Leave its existing internet or upstream router cable in\n'
              'place.</li>\n'
              "<li>Type <code>tplinkdeco.net</code> directly in the browser's address\n"
              'bar. If the name fails, try the current Deco LAN address. The default on\n'
              'many systems is <code>192.168.68.1</code>.</li>\n'
              '<li>Check the page against <a href="https://www.tp-link.com/us/support/faq/2641/" rel="nofollow '
              'noopener" target="_blank">TP-Link\'s local web\n'
              'login instructions</a>. TP-Link documents a self-signed certificate on\n'
              'its local interface, which can produce a browser warning. A warning\n'
              "alone cannot establish the page's identity. If you see an unexpected\n"
              'domain, a different brand or a privacy warning you cannot verify, stop\n'
              'before entering the account password.</li>\n'
              '<li>On the owner login screen, enter the TP-Link ID password of the\n'
              'account that owns this network. Confirm that the dashboard shows your\n'
              'Deco system.</li>\n'
              '</ol>\n'
              '<p>The web page can be reachable during an internet outage if you are\n'
              'still connected to the Deco. If a unit has a red light, check <a '
              'href="/howto/tp-link-deco-red-light/">which Deco\n'
              'unit lost its connection</a> before changing the network.</p>\n'
              '<h2 id="what-if-192168681-opens-nothing">What if 192.168.68.1 opens\n'
              'nothing?</h2>\n'
              '<p>The right address depends on which box handles routing. You can\n'
              'narrow it down without the app.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Network setup</th>\n'
              '<th>How to find the address</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Deco runs in router mode</td>\n'
              '<td><a href="/find-router-ip/">Read the\n'
              'gateway</a> on a device connected to the main Deco network. Try that\n'
              'address if it differs from the default.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Deco runs in access point mode</td>\n'
              '<td><a href="/howto/access-my-router-settings-page/">Open\n'
              "the main router's device list</a> and identify the main Deco's assigned\n"
              'address.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              "<td>Your laptop is connected to the provider's separate router\n"
              'Wi-Fi</td>\n'
              '<td>Switch to the Deco network and try the local name again.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<figure class="guide-figure"><img src="/images/howto/deco-access-point-parent-router-cabling.webp" '
              'alt="A separate mesh unit connected by Ethernet to an upstream router that manages network addresses" '
              'width="1400" height="788" decoding="async" loading="lazy"></figure>\n'
              '<p>If you regain app access, <strong>More → Advanced → LAN IP</strong>\n'
              'shows the configured address on supported router-mode networks. In\n'
              'access point mode, the upstream router supplies DHCP addresses to\n'
              "devices. The phone's gateway may be that upstream router, not Deco's\n"
              'management address.</p>\n'
              '<p>If the local page remains unavailable, try another browser on the\n'
              "same Deco connection. Check the model and its firmware against TP-Link's\n"
              'documentation. A missing web interface does not automatically mean the\n'
              'Deco is faulty.</p>\n'
              '<h2 id="why-does-my-password-work-in-the-app-but-fail-here">Why does my\n'
              'password work in the app but fail here?</h2>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              "<th>What you're using</th>\n"
              '<th>What it allows</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Wi-Fi password</td>\n'
              '<td>Lets a laptop or phone join the network</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Manager TP-Link ID</td>\n'
              '<td>Can have app permissions, but cannot use the web login</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Owner TP-Link ID</td>\n'
              '<td>The account required for the supported web login</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>If you belong to multiple Deco networks, check which account owns the\n'
              "one you're connected to. An account can own one network and manage\n"
              'another.</p>\n'
              '<h2 id="export-a-deco-system-log-without-the-app">Export a Deco system\n'
              'log without the app</h2>\n'
              '<p>If TP-Link support needs a log after a dropout, note the time and\n'
              'which room lost Wi-Fi. On a supported interface with the log option,\n'
              'TP-Link\'s <a href="https://www.tp-link.com/us/support/faq/4825/" rel="nofollow noopener" '
              'target="_blank">system\n'
              'log procedure</a> directs you to open <strong>Advanced → System → System\n'
              'Log</strong>. Set <strong>Log Type</strong> to <strong>ALL</strong>,\n'
              'then choose <strong>SAVE TO LOCAL</strong>.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/deco-web-export-system-log.webp" alt="Browser view '
              'of the system log controls with Log Type ALL and SAVE TO LOCAL" width="1400" height="788" '
              'decoding="async" loading="lazy"></figure>\n'
              "<p>Confirm that the file has reached your browser's downloads. Send it\n"
              'privately through your support case, adding the time and time zone of\n'
              'the incident. Logs may contain device identifiers or network details;\n'
              "don't post them publicly. If the menu is missing, tell support your\n"
              'model and firmware.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="can-i-use-a-manager-account-if-the-owner-is-away">Can I use a\n'
              'manager account if the owner is away?</h3>\n'
              '<p>TP-Link restricts browser access to the network owner. If a manager\n'
              'can still use the app, check whether the task is available there. An\n'
              'owner can also export a log from a computer on the Deco network without\n'
              'handing over the account password.</p>\n'
              '<h3 id="can-i-set-up-a-new-deco-from-a-pc">Can I set up a new Deco from\n'
              'a PC?</h3>\n'
              "<p>TP-Link's documented setup uses the Deco app for Android or iOS. The\n"
              'browser instructions apply to an existing, configured network that\n'
              "supports web management. If you're replacing a lost phone, install the\n"
              'app on a compatible replacement device and sign in with the existing\n'
              'owner account before considering a reset.</p>\n'
              '<h3 id="can-i-reach-a-supported-deco-when-the-internet-is-down">Can I\n'
              'reach a supported Deco when the internet is down?</h3>\n'
              '<p>Yes, if the Deco is already configured, its local web interface is\n'
              'available and your device is still connected to its network. If the\n'
              'owner login is unavailable or the system has lost power, a web browser\n'
              'alone cannot fix that.</p>\n'
              '<p>RouterIPHub independent reference. Checked against TP-Link support\n'
              'and exact-model firmware documentation on December 27, 2026. No hands-on\n'
              'device tests are claimed.</p>\n'
              '<p><em>Checked against official support documentation. Photos are generated visual guides for the '
              'documented steps; no hands-on device tests or measured results are claimed.</em></p>'},
    {'slug': 'router-ip-address-keeps-changing',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'Microsoft, IETF, NETGEAR and Google support documentation',
 'body_only': True,
 'faqs': [('Does restarting always give me a new IP?',
           'No. A dynamic address can be issued again. A restart can interrupt your connection without changing the '
           "public address at all. If the connection works, there's little reason to restart the router just to test "
           'the number.'),
          ('Why does the WAN IP differ from a public IP checker?',
           'Another router or your provider may translate addresses before traffic reaches the internet. A VPN can '
           "also change what a website sees. If you're troubleshooting a work service or remote access, tell support "
           'which address changed, where you read it and whether you used the same connection.'),
          ('If my phone’s IP changes, do I have to reconnect my other devices?',
           'Usually no. If the phone has a different local address but the same working gateway, other devices can '
           'continue using the network. Only revisit their settings if they rely on a fixed address or if their own '
           'connectivity fails.')],
 'url': '/howto/router-ip-address-keeps-changing/',
 'anchor_id': 'router-ip-address-keeps-changing',
 'featured': False,
 'badge': 'Router Login',
 'category': 'Network Access',
 'category_key': 'login',
 'meta_title': 'Why Does My Router’s IP Address Keep Changing?',
 'meta_desc': 'Find out why your router IP keeps changing. Compare local, WAN and public IPv4 addresses and learn when '
              'a DHCP reservation or a call to your ISP can help.',
 'headline': 'Why Does My Router’s IP Address Keep Changing?',
 'short_title': 'Why Does My Router’s IP Address Keep Changing?',
 'excerpt': 'Find out why your router IP keeps changing. Compare local, WAN and public IPv4 addresses and learn when a '
            'DHCP reservation or a call to your ISP can help.',
 'date_published': '2026-12-28',
 'date_modified': '2026-12-28',
 'publish_timestamp': '2026-12-28T14:30:00+00:00',
 'read_time': '6 min read',
 'tags': ['Gateway IP', 'WAN IP', 'Public IP', 'DHCP'],
 'image': '/images/howto/router-ip-changing-phone-network-details.webp',
 'image_alt': 'Phone Wi-Fi details showing a device IP and router address on a home network',
 'inline_hero': True,
 'image_width': 1400,
 'image_height': 788,
 'body_html': '<p>Check where you saw the address change. Your provider can assign a\n'
              "different internet address while your router's local login stays the\n"
              'same. If the <strong>Default Gateway</strong> itself changes, check\n'
              'which network you joined and whether another router or access point is\n'
              'involved.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/router-ip-changing-phone-network-details.webp" '
              'alt="Phone Wi-Fi details showing a device IP and router address on a home network" width="1400" '
              'height="788" decoding="async" fetchpriority="high"></figure>\n'
              '<h2 id="which-address-changed">Which address changed?</h2>\n'
              '<p>A public IP checker, a Wi-Fi settings screen and a router dashboard\n'
              'can show different addresses at the same moment. Compare the same field\n'
              'on the same connection each time.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Where you saw it</th>\n'
              '<th>What the number belongs to</th>\n'
              '<th>Why it can change</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Public IP checker</td>\n'
              '<td>The internet connection visible to that website</td>\n'
              '<td>A new provider assignment, cellular connection or VPN server</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>WAN or Internet IP</td>\n'
              '<td>The internet-facing side of your router</td>\n'
              '<td>A lease from the ISP or another gateway</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Router or Default Gateway</td>\n'
              '<td>The next router your device uses to reach other networks</td>\n'
              '<td>A different network, new equipment or a LAN configuration\n'
              'change</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              "<td>IP Address in your phone's Wi-Fi details</td>\n"
              '<td>The phone</td>\n'
              '<td>A new local address assigned by DHCP</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              "<p>For example, suppose your laptop's IPv4 address changes from\n"
              '<code>192.168.1.24</code> to <code>192.168.1.58</code>. If the gateway\n'
              'still reads <a href="/ip/192-168-1-1/">192.168.1.1</a>, the\n'
              "router's login address stayed the same. Your laptop received a different\n"
              'address on the same network.</p>\n'
              '<h2 id="run-a-before-and-after-check">Run a before-and-after check</h2>\n'
              '<ol type="1">\n'
              '<li>While the connection works, record your Wi-Fi name or Ethernet\n'
              'connection. <a href="/find-router-ip/">Find the\n'
              'current gateway</a> and write it down. On Windows, for example, open\n'
              'Command Prompt and type <code>ipconfig</code>; read <strong>Default\n'
              'Gateway</strong> for the connected adapter.</li>\n'
              '<li>If your router has a management dashboard, record its LAN IP and its\n'
              'WAN IPv4 address, if both are visible.</li>\n'
              '<li>If the change appeared on a website, check your <a href="/tools/ip-address-checker/">public IP\n'
              'address</a> using the same device. Note whether a VPN or cellular data\n'
              'is active.</li>\n'
              '<li>When the problem happens again, repeat those checks before\n'
              'rebooting. Compare IPv4 with IPv4, using the same adapter and\n'
              'connection. Keep full addresses and screenshots private.</li>\n'
              '</ol>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What changed between checks</th>\n'
              '<th>What to investigate</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Only the address seen by websites</td>\n'
              '<td>Check your VPN, connection type and whether the provider shares\n'
              'public addresses.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>The WAN address changed but the gateway stayed the same</td>\n'
              '<td>Ask whether your provider assigns dynamic addresses. If you have two\n'
              'routers, the upstream one may issue the WAN lease.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>The gateway changed as well</td>\n'
              '<td>Check the Wi-Fi name, Ethernet dock, mesh operating mode and any\n'
              'recent router replacement.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<figure class="guide-figure"><img src="/images/howto/router-ip-before-after-notes.webp" alt="Example '
              'before-and-after notes showing the same gateway and two different device addresses" width="1400" '
              'height="788" decoding="async" loading="lazy"></figure>\n'
              '<p>The two readings need not match. Unless the router is directly\n'
              'connected to the internet with a public IPv4 address, a WAN address can\n'
              'be private or shared by the provider. For example, <a '
              'href="https://datatracker.ietf.org/doc/html/rfc6598" rel="nofollow noopener" target="_blank">RFC '
              '6598</a>\n'
              'reserves the range <code>100.64.0.0/10</code> for provider shared\n'
              'address space. If the WAN reading is in that range and the public IPv4\n'
              'differs, ask the ISP whether it uses carrier-grade NAT (CGNAT).</p>\n'
              '<h2 id="the-login-address-changes-when-i-move-rooms">The login address\n'
              'changes when I move rooms</h2>\n'
              '<p>Check the gateway near the main router, then again in the room where\n'
              'the bookmark fails. A phone can switch between two routers that\n'
              'broadcast the same Wi-Fi name. If one gives you <code>192.168.1.1</code>\n'
              'and the other gives you <a href="/ip/192-168-0-1/">192.168.0.1</a>, check\n'
              'whether both are running as separate routers on different networks.</p>\n'
              '<p>In a home set up as one network, moving between access points usually\n'
              "leaves the main gateway unchanged. If the second unit's own settings\n"
              'page moves, look for its current lease on the main router. The <a '
              'href="/howto/two-routers-access-point-mode/">two-router\n'
              'setup guide</a> explains the difference.</p>\n'
              '<p>If the gateway alternates on one wired connection with no changes to\n'
              'the network, check for a second DHCP server. Record which gateway\n'
              'appears each time and confirm the network layout before turning off DHCP\n'
              'anywhere. In particular, do not disable the server your working devices\n'
              'rely on just to test this theory.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/router-ip-changing-between-rooms.webp" alt="Two '
              'separate routers in nearby rooms where a device may join different networks" width="1400" height="788" '
              'decoding="async" loading="lazy"></figure>\n'
              '<h2 id="how-to-keep-the-right-address-stable">How to keep the right\n'
              'address stable</h2>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What needs a consistent address</th>\n'
              '<th>Option to consider</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>A printer, extender or access point</td>\n'
              "<td>Reserve the device's IP on the router that assigns its lease.</td>\n"
              '</tr>\n'
              '<tr class="even">\n'
              '<td>A public IPv4 address required by a work allowlist</td>\n'
              '<td>Ask the ISP whether it provides a static public IPv4 address.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>A bookmark for the main router</td>\n'
              "<td>Confirm the router's current LAN address and save it once you have\n"
              'identified the correct device.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>A DHCP reservation is for a device on your local network. On\n'
              'supported NETGEAR routers, for instance, the <a '
              'href="https://kb.netgear.com/25722/What-is-address-reservation-and-how-do-I-set-it-up-on-my-NETGEAR-router" '
              'rel="nofollow noopener" target="_blank">address\n'
              'reservation settings</a> are under <strong>ADVANCED → Setup → LAN\n'
              'Setup</strong>; the exact label can vary by model. After saving a\n'
              "reservation, check the device's address the next time it requests a\n"
              'lease. Reserving an address there will not give you a fixed public\n'
              'IP.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="does-restarting-always-give-me-a-new-ip">Does restarting always\n'
              'give me a new IP?</h3>\n'
              '<p>No. A dynamic address can be issued again. A restart can interrupt\n'
              'your connection without changing the public address at all. If the\n'
              "connection works, there's little reason to restart the router just to\n"
              'test the number.</p>\n'
              '<h3 id="why-does-the-wan-ip-differ-from-a-public-ip-checker">Why does\n'
              'the WAN IP differ from a public IP checker?</h3>\n'
              '<p>Another router or your provider may translate addresses before\n'
              'traffic reaches the internet. A VPN can also change what a website sees.\n'
              "If you're troubleshooting a work service or remote access, tell support\n"
              'which address changed, where you read it and whether you used the same\n'
              'connection.</p>\n'
              '<h3 id="if-my-phones-ip-changes-do-i-have-to-reconnect-my-other-devices">If\n'
              'my phone’s IP changes, do I have to reconnect my other devices?</h3>\n'
              '<p>Usually no. If the phone has a different local address but the same\n'
              'working gateway, other devices can continue using the network. Only\n'
              'revisit their settings if they rely on a fixed address or if their own\n'
              'connectivity fails.</p>\n'
              '<p>RouterIPHub independent reference. Checked against Microsoft, IETF,\n'
              'NETGEAR and Google support documentation on December 27, 2026. Address\n'
              'readings are worked examples; no hands-on device tests are claimed.</p>\n'
              '<p><em>Photos are generated visual guides for the documented steps.</em></p>'},
    {'slug': 'access-router-settings-without-internet',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'TP-Link and Microsoft support documentation',
 'body_only': True,
 'faqs': [('What if no router login page opens?',
           "If the phone stayed on Wi-Fi but the local page doesn't open, try another device and compare its gateway. "
           'A Windows computer showing a self-assigned 169.254.x.x address and no gateway may not have received a DHCP '
           'lease; check the local link and the router’s status first. Microsoft’s Windows troubleshooting guide also '
           "describes checking the gateway and testing reachability. Don't infer the router is broken from a missing "
           'ping reply alone; a device or firewall may be configured not to respond. If the model uses only an app, a '
           'browser timeout may be expected. Use the exact model’s access instructions.'),
          ('Can I use mobile data to open my home router’s private IP?',
           'Cellular data alone doesn’t put your phone on your home network. A manufacturer’s remote app may work if '
           'it was already set up and the router still has internet access. You don’t need to enable remote '
           'administration for a local outage check.'),
          ('Should I reset the router if I can’t log in?',
           'First confirm the address and whether the router supports browser access. Check your provider’s gateway '
           'instructions for any app requirements. A factory reset can remove settings you need to reconnect and make '
           'online setup harder during an outage.')],
 'url': '/howto/access-router-settings-without-internet/',
 'anchor_id': 'access-router-settings-without-internet',
 'featured': False,
 'badge': 'Internet Troubleshooting',
 'category': 'Wi-Fi & Mesh',
 'category_key': 'wifi',
 'meta_title': 'Can You Access Router Settings Without Internet?',
 'meta_desc': 'Access router settings during an internet outage over Wi-Fi or Ethernet. Check what still works locally '
              'and which settings may need an online account.',
 'headline': 'Can You Access Router Settings Without Internet?',
 'short_title': 'Can You Access Router Settings Without Internet?',
 'excerpt': 'Access router settings during an internet outage over Wi-Fi or Ethernet. Check what still works locally '
            'and which settings may need an online account.',
 'date_published': '2026-12-28',
 'date_modified': '2026-12-28',
 'publish_timestamp': '2026-12-28T00:30:00+00:00',
 'read_time': '6 min read',
 'tags': ['Router Settings', 'Local Network', 'Internet Outage', 'WAN'],
 'image': '/images/howto/router-settings-without-internet.webp',
 'image_alt': 'Phone connected to home Wi-Fi but reporting no internet access',
 'inline_hero': True,
 'image_width': 1400,
 'image_height': 788,
 'body_html': '<p>Yes. If your router is powered on and supports a local settings page,\n'
              'you can open it over home Wi-Fi or Ethernet during an internet outage.\n'
              'Stay connected even if your phone says <strong>No Internet</strong>.\n'
              'Settings that require an online account may have to wait until service\n'
              'returns.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/router-settings-without-internet.webp" alt="Phone '
              'connected to home Wi-Fi but reporting no internet access" width="1400" height="788" decoding="async" '
              'fetchpriority="high"></figure>\n'
              '<h2 id="try-the-local-page-while-the-internet-is-down">Try the local\n'
              'page while the internet is down</h2>\n'
              '<p>Keep the cables in place. The connection between your device and\n'
              'router can work while the connection from the router to your provider is\n'
              'down.</p>\n'
              '<ol type="1">\n'
              '<li>Join the main home Wi-Fi. If the phone asks whether to stay\n'
              'connected without internet, choose to stay. Temporarily turn off mobile\n'
              'data so the test uses Wi-Fi.</li>\n'
              '<li>Look for <strong>Router</strong> in the iPhone’s Wi-Fi details or\n'
              '<strong>Gateway</strong> on Android. On a computer, <a href="/find-router-ip/">find the gateway for '
              'your\n'
              'active connection</a>.</li>\n'
              '<li>Open a fresh browser tab. If your device lists <a href="/ip/192-168-1-1/">192.168.1.1</a>, type\n'
              'that address in the address bar. Use the actual gateway for the router\n'
              'you manage and follow the model’s documented HTTP or HTTPS method. If\n'
              'you’re trying to reach a separate access point, its management address\n'
              'may be different.</li>\n'
              '<li>Check that the sign-in screen belongs to the router you manage. Sign\n'
              'in with the local admin credentials if your model supports them. Stop if\n'
              'you see an unfamiliar screen or an unexpected browser security warning;\n'
              'verify the address and documented connection method first.</li>\n'
              '<li>Turn mobile data back on when you finish the Wi-Fi test.</li>\n'
              '</ol>\n'
              '<p>If the Wi-Fi name has disappeared, connect a laptop to a\n'
              '<strong>LAN</strong> port on the router and switch off the laptop’s\n'
              'Wi-Fi for the test. Leave the cable from the modem to the router’s\n'
              'Internet port alone. Turn Wi-Fi back on when you finish. <a '
              'href="https://www.tp-link.com/us/support/faq/87/" rel="nofollow noopener" target="_blank">TP-Link’s '
              'local router\n'
              'login guide</a> confirms that its supported browser interfaces need a\n'
              'local connection rather than an active internet service.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/router-settings-offline-lan-connection.webp" '
              'alt="Ethernet cable joining a laptop to a router LAN port while the WAN cable stays connected" '
              'width="1400" height="788" decoding="async" loading="lazy"></figure>\n'
              '<h2 id="what-the-result-tells-you">What the result tells you</h2>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What happens</th>\n'
              '<th>What you’ve learned</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Router dashboard opens and shows Internet disconnected</td>\n'
              '<td>The local network is working far enough to reach the router. Check\n'
              'its Internet or WAN status.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>The router app will not sign in, but the browser works</td>\n'
              '<td>The app may need an online account service. Use the local controls\n'
              'available on this model.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>The laptop opens the page over Ethernet only</td>\n'
              '<td>Check the Wi-Fi network you joined and whether it permits access to\n'
              'the router.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>No device gets a gateway address</td>\n'
              '<td>Check router power, startup status and local connections before\n'
              'troubleshooting an external website.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<figure class="guide-figure"><img src="/images/howto/router-local-wan-status.webp" alt="Router’s local '
              'status dashboard reporting that internet access is disconnected" width="1400" height="788" '
              'decoding="async" loading="lazy"></figure>\n'
              '<p>A local login page can also open on some mesh systems. TP-Link’s <a '
              'href="https://www.tp-link.com/us/support/faq/2641/" rel="nofollow noopener" target="_blank">Deco '
              'browser access\n'
              "requirements</a> specify that an active internet connection isn't needed\n"
              'on supported systems, although the Deco network must already be set up.\n'
              'The controls available in the browser vary by model and firmware; the\n'
              'owner’s TP-Link ID password is required for supported web access.</p>\n'
              '<h2 id="what-can-you-do-while-offline">What can you do while\n'
              'offline?</h2>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Task</th>\n'
              '<th>What to expect</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Read router uptime, logs or attached devices</td>\n'
              '<td>Often available on a local dashboard</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Change Wi-Fi settings</td>\n'
              '<td>Possible if the local interface provides those controls. Saving may\n'
              'disconnect you.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Download firmware or complete an online account recovery</td>\n'
              '<td>Requires a route to the relevant online service</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Check whether your neighborhood has an outage</td>\n'
              '<td>Use cellular data or another working connection to check with the\n'
              'provider.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>If the outage began while you were working, save a record before\n'
              'changing anything. A restart can clear useful information, especially if\n'
              'you’re trying to find out <a href="/howto/router-keeps-restarting/">whether\n'
              'the router restarted on its own</a>.</p>\n'
              "<p>Don't restart immediately simply because the WAN status says\n"
              'disconnected. Look for the time, link state and any message your router\n'
              'supplies. A router page that opens tells you the local connection\n'
              'worked, but it does not prove that the provider is responsible for the\n'
              'outage. The WAN cable, modem, optical network terminal, router or\n'
              'service could be involved. Check the relevant device status without\n'
              'removing equipment connections.</p>\n'
              '<h2 id="three-details-worth-saving-for-support">Three details worth\n'
              'saving for support</h2>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Detail</th>\n'
              '<th>Where to find it</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Time the problem started</td>\n'
              '<td>Your phone’s clock</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Router running time</td>\n'
              '<td>System Uptime or a similar field on the router</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Internet connection message</td>\n'
              '<td>Internet, WAN or a provider status screen</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="what-if-no-router-login-page-opens">What if no router login page\n'
              'opens?</h3>\n'
              "<p>If the phone stayed on Wi-Fi but the local page doesn't open, try\n"
              'another device and compare its gateway. A Windows computer showing a\n'
              'self-assigned <code>169.254.x.x</code> address and no gateway may not\n'
              'have received a DHCP lease; check the local link and the router’s status\n'
              'first. <a '
              'href="https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows" '
              'rel="nofollow noopener" target="_blank">Microsoft’s\n'
              'Windows troubleshooting guide</a> also describes checking the gateway\n'
              "and testing reachability. Don't infer the router is broken from a\n"
              'missing ping reply alone; a device or firewall may be configured not to\n'
              'respond. If the model uses only an app, a browser timeout may be\n'
              'expected. Use the exact model’s access instructions.</p>\n'
              '<h3 id="can-i-use-mobile-data-to-open-my-home-routers-private-ip">Can I\n'
              'use mobile data to open my home router’s private IP?</h3>\n'
              '<p>Cellular data alone doesn’t put your phone on your home network. A\n'
              'manufacturer’s remote app may work if it was already set up and the\n'
              'router still has internet access. You don’t need to enable remote\n'
              'administration for a local outage check.</p>\n'
              '<h3 id="should-i-reset-the-router-if-i-cant-log-in">Should I reset the\n'
              'router if I can’t log in?</h3>\n'
              '<p>First confirm the address and whether the router supports browser\n'
              'access. Check your <a href="/isp/">provider’s\n'
              'gateway instructions</a> for any app requirements. A factory reset can\n'
              'remove settings you need to reconnect and make online setup harder\n'
              'during an outage.</p>\n'
              '<p>RouterIPHub independent reference. Checked against TP-Link and\n'
              'Microsoft support documentation on December 27, 2026. The addresses are\n'
              'worked examples; no hands-on device tests are claimed.</p>\n'
              '<p><em>Photos are generated visual guides for the documented steps.</em></p>'},
    {'slug': 'find-extender-ip-after-setup',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'NETGEAR, TP-Link and Linksys support documentation',
 'body_only': True,
 'faqs': [('What if I can see the extender’s Wi-Fi but there’s no entry?',
           'Check the extender’s link back to the router. A phone may still join the extender while that link is down. '
           'If you recently changed the main Wi-Fi name or password, reconnect the extender using the pairing '
           'instructions for your setup.'),
          ('How do I keep the bookmark working?',
           'If the router assigns the extender an address automatically, reserve its confirmed entry in the router’s '
           'DHCP settings. Check it again the next time the extender reconnects. If the device is managed only as a '
           'mesh node, keep its location saved in the mesh app instead.'),
          ('Why does a MAC address differ from the label on my extender?',
           'Some extenders have separate identifiers for different interfaces, and some also translate MAC addresses '
           "of attached client devices. A matching prefix or one disappearing row isn't enough. Compare the model, "
           'active connection, hardware address and manufacturer’s device information before choosing a management '
           'address.')],
 'url': '/howto/find-extender-ip-after-setup/',
 'anchor_id': 'find-extender-ip-after-setup',
 'featured': False,
 'badge': 'Wi-Fi Extenders',
 'category': 'Wi-Fi & Mesh',
 'category_key': 'wifi',
 'meta_title': 'How to Find Your Extender’s IP After Setup',
 'meta_desc': 'Find an extender’s IP address after setup using your router’s device list. Identify NETGEAR, TP-Link '
              'and Linksys units even when the Wi-Fi names match.',
 'headline': 'How to Find Your Extender’s IP After Setup',
 'short_title': 'How to Find Your Extender’s IP After Setup',
 'excerpt': 'Find an extender’s IP address after setup using your router’s device list. Identify NETGEAR, TP-Link and '
            'Linksys units even when the Wi-Fi names match.',
 'date_published': '2026-12-28',
 'date_modified': '2026-12-28',
 'publish_timestamp': '2026-12-28T00:30:00+00:00',
 'read_time': '6 min read',
 'tags': ['Wi-Fi Extender', 'Assigned IP', 'NETGEAR', 'TP-Link', 'Linksys'],
 'image': '/images/howto/find-extender-ip-after-setup.webp',
 'image_alt': 'Two differently shaped Wi-Fi extenders installed in a home',
 'inline_hero': True,
 'image_width': 1400,
 'image_height': 788,
 'body_html': '<p>Find your extender’s address in the connected-device list on the\n'
              'router it joined. Match the model, saved device name or hardware address\n'
              'before copying the IP. After pairing, the extender may receive a\n'
              'different address from the number printed in its setup guide.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/find-extender-ip-after-setup.webp" alt="Two '
              'differently shaped Wi-Fi extenders installed in a home" width="1400" height="788" decoding="async" '
              'fetchpriority="high"></figure>\n'
              '<h2 id="why-checking-your-phones-gateway-can-send-you-in-circles">Why\n'
              'checking your phone’s gateway can send you in circles</h2>\n'
              '<p>Even when your phone is connected to an upstairs extender, the\n'
              '<strong>Router</strong> or <strong>Gateway</strong> field usually points\n'
              'to the main router. That’s a useful first stop. Its device list can tell\n'
              'you which address belongs to the extender.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Where you look</th>\n'
              '<th>Example value</th>\n'
              '<th>What it identifies</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Phone’s IP Address field</td>\n'
              '<td><code>192.168.1.31</code></td>\n'
              '<td>The phone</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Phone’s Router field</td>\n'
              '<td><code>192.168.1.1</code></td>\n'
              '<td>The main router</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Extender’s row in the router’s client list</td>\n'
              '<td><code>192.168.1.56</code></td>\n'
              '<td>The extender’s current address in this example</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>If you have an ISP gateway and a separate mesh router, start with the\n'
              'system the extender actually joined. The ISP gateway may see only the\n'
              'mesh router and have no individual entry for the extender.</p>\n'
              '<h2 id="find-the-right-entry">Find the right entry</h2>\n'
              '<ol type="1">\n'
              '<li>Read the model number on the extender and note any custom name you\n'
              'gave it.</li>\n'
              '<li><a href="/howto/access-my-router-settings-page/">Open\n'
              'your main router’s settings</a> or its app. Look for <strong>Connected\n'
              'Devices</strong>, <strong>Clients</strong> or <strong>DHCP Client\n'
              'List</strong>.</li>\n'
              '<li>Show online devices and include Ethernet if the extender is wired.\n'
              'Open a likely match to see its address and connection details.</li>\n'
              '<li>Compare the model and the full MAC address where possible. A Wi-Fi\n'
              'radio and an Ethernet port can have different hardware addresses. A row\n'
              'with a similar name or MAC is a clue, not proof that it belongs to the\n'
              'extender.</li>\n'
              '<li>Join the extender’s network if required by its manual. Open its\n'
              'current IP using the manufacturer’s documented connection method.\n'
              'Confirm the unit’s identity before signing in, and stop if an unfamiliar\n'
              'page or unexpected browser security warning appears.</li>\n'
              '</ol>\n'
              '<figure class="guide-figure"><img src="/images/howto/extender-identify-connected-device.webp" '
              'alt="Model label of a Wi-Fi extender being compared with a connected-device entry" width="1400" '
              'height="788" decoding="async" loading="lazy"></figure>\n'
              '<h2 id="which-setup-address-still-works">Which setup address still\n'
              'works?</h2>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Extender</th>\n'
              '<th>What to check after pairing</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>NETGEAR</td>\n'
              '<td><a href="/ip/192-168-1-250/">192.168.1.250</a>\n'
              'appears as a setup or example address in some documentation. Use the\n'
              'router’s current extender entry if the address differs. NETGEAR’s\n'
              'model-specific login guide distinguishes ordinary extenders from mesh\n'
              'extenders.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>TP-Link</td>\n'
              '<td>Supported models use <code>tplinkrepeater.net</code> from the\n'
              'extender’s network. TP-Link documents <code>192.168.0.254</code> for\n'
              'unconfigured extenders in its login recovery guide, but the main router\n'
              'may assign another IP after pairing. See <a href="/howto/tp-link-extender-not-working/">TP-Link\n'
              'extender login steps</a>.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Linksys Wireless-AC or Wireless-AX</td>\n'
              '<td>Supported models can fall back to <a href="/ip/192-168-1-1/">192.168.1.1</a> without a\n'
              'DHCP server. On a paired network, find the assigned address. Linksys\n'
              'also documents <code>https://extender.linksys.com</code> and, for\n'
              'supported units, a hostname made from the model and final three MAC\n'
              "characters; the hostname's suffix varies by device OS.</td>\n"
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>If the page shows your main router, leave its settings alone. Check\n'
              'the <a href="/extenders/">extender login\n'
              'directory</a> for your brand’s local name and supported connection\n'
              'method. The manufacturer instructions for <a '
              'href="https://kb.netgear.com/000060588/How-do-I-log-in-to-my-NETGEAR-WiFi-Range-Extender" rel="nofollow '
              'noopener" target="_blank">NETGEAR</a>,\n'
              '<a href="https://www.tp-link.com/us/support/faq/673/" rel="nofollow noopener" '
              'target="_blank">TP-Link</a> and <a href="https://support.linksys.com/kb/article/881-en/" rel="nofollow '
              'noopener" target="_blank">Linksys</a>\n'
              'distinguish setup addresses from the address assigned on your\n'
              'network.</p>\n'
              '<h2 id="the-list-shows-two-identical-extenders">The list shows two\n'
              'identical extenders</h2>\n'
              '<p>If other people can spare a brief Wi-Fi interruption, leave your\n'
              'computer connected to the main router and unplug just one extender. Skip\n'
              'this test during a firmware update. Refresh the online list, reconnect\n'
              'the unit and watch which entries return.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What changes</th>\n'
              '<th>How to interpret it</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>One matching model goes offline and returns</td>\n'
              '<td>Compare its details with the label and the extender dashboard.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Several devices drop together</td>\n'
              '<td>Those devices may have depended on that extender. Check their names\n'
              'before picking a row.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>No row disappears</td>\n'
              '<td>The router may retain old leases. Refresh the live connection view\n'
              'or check last-seen times.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>The comparison is especially useful in a mixed-brand network. For\n'
              'example, imagine the router lists “RE315” at <code>192.168.1.56</code>\n'
              'and a Linksys “RE7350” at <code>192.168.1.89</code>. The numbers are\n'
              "only example addresses. Check each device's identity; for a renamed\n"
              'unit, the label alone may not match the displayed name.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/extender-mixed-brand-client-list.webp" '
              'alt="Connected-device list showing separate example addresses for two extender models" width="1400" '
              'height="788" decoding="async" loading="lazy"></figure>\n'
              '<p>Some extenders also translate the hardware addresses of phones or\n'
              'other clients attached to them. <a '
              'href="https://kb.netgear.com/23568/NETGEAR-WiFi-Range-Extender-Frequently-Asked-Questions/" '
              'rel="nofollow noopener" target="_blank">NETGEAR\n'
              'documents virtual MAC addresses</a> and <a href="https://www.tp-link.com/us/support/faq/2019/" '
              'rel="nofollow noopener" target="_blank">TP-Link documents\n'
              'similar behavior</a> on supported extenders. Several rows may belong to\n'
              "devices using the extender rather than the extender itself. Don't assume\n"
              'a MAC prefix or one disappearing row is enough to identify it; compare\n'
              'the actual model, connection details or device-specific management\n'
              'page.</p>\n'
              '<p>Once you confirm the right unit, label the entry by room if your\n'
              'router permits it. A name like “Hallway RE315” makes the next lookup\n'
              'easier.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="what-if-i-can-see-the-extenders-wi-fi-but-theres-no-entry">What\n'
              'if I can see the extender’s Wi-Fi but there’s no entry?</h3>\n'
              '<p>Check the extender’s link back to the router. A phone may still join\n'
              'the extender while that link is down. If you recently changed the main\n'
              'Wi-Fi name or password, reconnect the extender using the <a '
              'href="/howto/install-wifi-extender/">pairing\n'
              'instructions</a> for your setup.</p>\n'
              '<h3 id="how-do-i-keep-the-bookmark-working">How do I keep the bookmark\n'
              'working?</h3>\n'
              '<p>If the router assigns the extender an address automatically, reserve\n'
              'its confirmed entry in the router’s DHCP settings. Check it again the\n'
              'next time the extender reconnects. If the device is managed only as a\n'
              'mesh node, keep its location saved in the mesh app instead.</p>\n'
              '<h3 id="why-does-a-mac-address-differ-from-the-label-on-my-extender">Why\n'
              'does a MAC address differ from the label on my extender?</h3>\n'
              '<p>Some extenders have separate identifiers for different interfaces,\n'
              'and some also translate MAC addresses of attached client devices. A\n'
              "matching prefix or one disappearing row isn't enough. Compare the model,\n"
              'active connection, hardware address and manufacturer’s device\n'
              'information before choosing a management address.</p>\n'
              '<p>RouterIPHub independent reference. Checked against NETGEAR, TP-Link\n'
              'and Linksys support documentation on December 27, 2026. The addresses\n'
              'are worked examples; no hands-on device tests are claimed.</p>\n'
              '<p><em>Photos are generated visual guides for the documented steps.</em></p>'},
    {'slug': 'access-router-in-access-point-mode',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'ASUS and TP-Link support documentation',
 'body_only': True,
 'faqs': [('Why are the internet and DHCP menus missing?',
           'Those tasks normally belong to the main router in this arrangement. If you’re trying to reserve a printer '
           'address or change the internet connection, open the main router. Leave the access point in its current '
           "mode to preserve the working Wi-Fi setup. For an ASUS AP that still won't open, ASUS documents its "
           'AP-specific web access options.'),
          ('Is the access point address the same as my default gateway?',
           'Usually not in a network with a separate main router. The default gateway identifies the device routing '
           'traffic, while a browser-managed access point can have its own separate management address. Find the AP in '
           'the main router’s device list or use the fixed management address you previously assigned.'),
          ('Can I keep the same AP management address?',
           'If the AP uses DHCP, make a reservation for its verified entry on the main router when supported. If the '
           'AP has a manually configured address, keep it on the correct subnet without conflicting with automatic '
           'assignments. Check the management page after reconnecting, then update your bookmark.')],
 'url': '/howto/access-router-in-access-point-mode/',
 'anchor_id': 'access-router-in-access-point-mode',
 'featured': False,
 'badge': 'Network Topology',
 'category': 'Wi-Fi & Mesh',
 'category_key': 'wifi',
 'meta_title': 'How to Access a Router in Access Point Mode',
 'meta_desc': 'Find a router’s management address after switching to access point mode. Check the main router’s client '
              'list and recover a previously assigned fixed IP.',
 'headline': 'How to Access a Router in Access Point Mode',
 'short_title': 'How to Access a Router in Access Point Mode',
 'excerpt': 'Find a router’s management address after switching to access point mode. Check the main router’s client '
            'list and recover a previously assigned fixed IP.',
 'date_published': '2026-12-28',
 'date_modified': '2026-12-28',
 'publish_timestamp': '2026-12-28T00:30:00+00:00',
 'read_time': '6 min read',
 'tags': ['Access Point', 'LAN IP', 'DHCP', 'Router Login'],
 'image': '/images/howto/access-router-in-ap-mode.webp',
 'image_alt': 'Main home router and a separate access point on different shelves',
 'inline_hero': True,
 'image_width': 1400,
 'image_height': 788,
 'body_html': '<p>Sign in to the main router and find the access point in its\n'
              'connected-device list. Open the IP beside its name, or use its known\n'
              'fixed address if you set one manually. The gateway shown on your phone\n'
              'is usually the main router’s address, not the access point’s.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/access-router-in-ap-mode.webp" alt="Main home '
              'router and a separate access point on different shelves" width="1400" height="788" decoding="async" '
              'fetchpriority="high"></figure>\n'
              '<h2 id="why-the-original-address-opens-a-different-box">Why the original\n'
              'address opens a different box</h2>\n'
              '<p>Suppose your upstairs router used to open at <a href="/ip/192-168-1-1/">192.168.1.1</a>. You\n'
              'switched it to access point mode so the downstairs router could handle\n'
              'the whole network. Upstairs Wi-Fi still works, but typing the old number\n'
              'brings up the downstairs router. This is a common reason a <a '
              'href="/howto/192-168-0-1-opens-wrong-router/">login\n'
              'address opens the wrong router</a>.</p>\n'
              '<p>A working access point can provide Wi-Fi and have its own management\n'
              'address while normally connected clients use the downstairs router as\n'
              'their gateway.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Device in this example</th>\n'
              '<th>Current address</th>\n'
              '<th>What you can do there</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Main router</td>\n'
              '<td><code>192.168.1.1</code></td>\n'
              '<td>See which devices have received addresses</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Upstairs access point</td>\n'
              '<td><code>192.168.1.27</code></td>\n'
              '<td>Open the upstairs unit’s controls if it supports local\n'
              'management</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Laptop upstairs</td>\n'
              '<td><code>192.168.1.83</code></td>\n'
              '<td>Use the browser to reach either device</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<figure class="guide-figure"><img src="/images/howto/access-point-phone-gateway.webp" alt="Phone’s '
              'network details showing the main router address while using an access point" width="1400" height="788" '
              'decoding="async" loading="lazy"></figure>\n'
              '<h2 id="look-up-the-access-point-from-the-main-router">Look up the\n'
              'access point from the main router</h2>\n'
              '<ol type="1">\n'
              '<li>Note the access point’s model and location. If the label lists\n'
              'several MAC addresses, look for the one associated with the active\n'
              'connection.</li>\n'
              '<li>Join the main network, not a guest network, and <a '
              'href="/howto/access-my-router-settings-page/">open\n'
              'the main router’s settings</a>. Check the provider’s app if that’s where\n'
              'you manage connected devices.</li>\n'
              '<li>Open <strong>Clients</strong>, <strong>Network Map</strong> or\n'
              '<strong>Attached Devices</strong>. Include wired connections. An access\n'
              'point linked by Ethernet can appear here even when all its users are on\n'
              'Wi-Fi.</li>\n'
              '<li>Open the matching entry and copy its IPv4 address. Type it into a\n'
              'fresh browser tab using the connection method in the access point’s\n'
              'manual.</li>\n'
              '<li>Confirm the page identifies the expected device before entering its\n'
              'admin credentials. If the dashboard shows an operating mode, check for\n'
              '<strong>Access Point</strong> or <strong>AP</strong>. Stop at an\n'
              'unfamiliar page or unexpected browser security warning; verify the\n'
              'model’s documented connection method.</li>\n'
              '</ol>\n'
              '<p>If the number changes later, reserve the verified entry on the main\n'
              'router when it supports DHCP reservations. A reservation is useful for\n'
              'an access point that requests an address automatically.</p>\n'
              '<h2 id="the-access-point-is-missing-from-dhcp-clients">The access point\n'
              'is missing from DHCP Clients</h2>\n'
              '<p>A DHCP list shows devices that requested leases. Some older routers\n'
              'converted to access points keep the address you entered manually during\n'
              '<a href="/howto/two-routers-access-point-mode/">two-router\n'
              'setup</a>.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>How you set it up</th>\n'
              '<th>Where to look</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Selected AP mode and accepted automatic addressing</td>\n'
              '<td>Main router’s current leases and full client list</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Manually changed the second router’s LAN IP</td>\n'
              '<td>Installation notes, saved bookmarks or your configuration\n'
              'record</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Added a satellite to a managed mesh system</td>\n'
              '<td>The main system’s app or controller, under nodes or devices</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<h3 id="what-if-i-changed-my-main-router">What if I changed my main\n'
              'router?</h3>\n'
              '<p>An access point fixed at <code>192.168.1.2</code> can keep forwarding\n'
              'Wi-Fi traffic after the new router starts using <a href="/ip/192-168-0-1/">192.168.0.1</a>. With a\n'
              'typical <code>255.255.255.0</code> mask, a laptop on the new network may\n'
              'be unable to open that old management address.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/access-point-direct-lan-recovery.webp" alt="Laptop '
              'connected directly to an isolated access point during a documented local recovery procedure" '
              'width="1400" height="788" decoding="async" loading="lazy"></figure>\n'
              '<p>Check the old setup notes. If you know the access point’s previous\n'
              'fixed address, <a href="https://www.tp-link.com/us/support/faq/3622/" rel="nofollow noopener" '
              'target="_blank">TP-Link’s AP login\n'
              'recovery instructions</a> describe why a computer on a different subnet\n'
              'may need a temporary address on the access point’s subnet. This does not\n'
              'apply to every automatic-address or mesh setup.</p>\n'
              '<p>For a manually configured AP that your model allows you to reach\n'
              'directly, use its documented recovery method. When direct Ethernet and a\n'
              'temporary IPv4 address are supported, first record the laptop’s current\n'
              'automatic or manual IP settings. Work on the isolated AP during a\n'
              'maintenance window: disconnect its uplink to the main router, connect\n'
              'your laptop to the AP’s supported LAN port and temporarily turn off\n'
              'laptop Wi-Fi. For the known old AP address of\n'
              '<code>192.168.1.2/24</code>, a different address such as\n'
              '<code>192.168.1.10</code> with mask <code>255.255.255.0</code> on the\n'
              'laptop can put both on the old subnet without changing the main router.\n'
              "You don't need a default gateway for this isolated local test.</p>\n"
              '<p>Check the model and confirmed management address before changing\n'
              'anything. If you want to move the AP to the new subnet, use an unused\n'
              'address outside the new router’s DHCP range, following the AP manual, or\n'
              'adopt automatic addressing and use a reservation on the main router if\n'
              'both devices support that method. Restore the laptop’s original IP\n'
              'settings and Wi-Fi, reconnect the uplink, and verify the AP opens at its\n'
              "new or assigned address. If you don't know the old address, don't guess\n"
              "a static IP or reset a working AP; use the model's discovery method or\n"
              'ask its manufacturer.</p>\n'
              '<h2 id="when-the-manufacturer-has-a-different-way-in">When the\n'
              'manufacturer has a different way in</h2>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Equipment</th>\n'
              '<th>Useful alternative</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Supported ASUS access points</td>\n'
              '<td><a href="https://www.asus.com/us/support/faq/1037094/" rel="nofollow noopener" target="_blank">ASUS '
              'Device\n'
              'Discovery</a> can identify the unit and its current IP. ASUS also\n'
              'documents an AP-specific hostname instead of the ordinary router\n'
              'hostname for applicable models.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>TP-Link access point with automatic addressing</td>\n'
              '<td>Look for its current lease in the main router’s app or web\n'
              'interface.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>TP-Link Deco in AP mode</td>\n'
              '<td>Check the Deco app for the unit and the main router for address\n'
              'assignment. <a href="https://www.tp-link.com/us/support/faq/1842/?app=deco" rel="nofollow noopener" '
              'target="_blank">Deco AP\n'
              'mode</a> leaves IP assignment to the root router.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="why-are-the-internet-and-dhcp-menus-missing">Why are the\n'
              'internet and DHCP menus missing?</h3>\n'
              '<p>Those tasks normally belong to the main router in this arrangement.\n'
              'If you’re trying to reserve a printer address or change the internet\n'
              'connection, open the main router. Leave the access point in its current\n'
              'mode to preserve the working Wi-Fi setup. For an ASUS AP that still\n'
              'won\'t open, <a href="https://www.asus.com/us/support/faq/1051175/" rel="nofollow noopener" '
              'target="_blank">ASUS\n'
              'documents its AP-specific web access options</a>.</p>\n'
              '<h3 id="is-the-access-point-address-the-same-as-my-default-gateway">Is\n'
              'the access point address the same as my default gateway?</h3>\n'
              '<p>Usually not in a network with a separate main router. The default\n'
              'gateway identifies the device routing traffic, while a browser-managed\n'
              'access point can have its own separate management address. Find the AP\n'
              'in the main router’s device list or use the fixed management address you\n'
              'previously assigned.</p>\n'
              '<h3 id="can-i-keep-the-same-ap-management-address">Can I keep the same\n'
              'AP management address?</h3>\n'
              '<p>If the AP uses DHCP, make a reservation for its verified entry on the\n'
              'main router when supported. If the AP has a manually configured address,\n'
              'keep it on the correct subnet without conflicting with automatic\n'
              'assignments. Check the management page after reconnecting, then update\n'
              'your bookmark.</p>\n'
              '<p>RouterIPHub independent reference. Checked against ASUS and TP-Link\n'
              'support documentation on December 27, 2026. The addresses are worked\n'
              'examples; no hands-on device tests are claimed.</p>\n'
              '<p><em>Photos are generated visual guides for the documented steps.</em></p>'},
    {'slug': '192-168-0-1-vs-192-168-1-1',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'TP-Link and Microsoft support documentation',
 'body_only': True,
 'faqs': [('Why does the sticker say something different?',
           'The sticker usually describes how to reach a new device. An installer can change that address, or a main '
           'router can assign the unit a different one after a mode change. For the current main router, start with '
           'the gateway your device reports.'),
          ('Neither address opens. Should I try more numbers?',
           'Check the actual gateway and the manufacturer’s instructions. A router can use a different local address, '
           'a specific HTTPS port or an app. If the address is correct but the browser fails, follow the router '
           'settings access checks before considering a reset.'),
          ('Are 192.168.0.1 and 192.168.1.1 on the same network?',
           'With a 255.255.255.0 (/24) mask, they belong to different subnets. Other masks may group them differently. '
           'Read the actual subnet mask and gateway from your connected device instead of assuming that changing one '
           'digit will reach your router.')],
 'url': '/howto/192-168-0-1-vs-192-168-1-1/',
 'anchor_id': '192-168-0-1-vs-192-168-1-1',
 'featured': False,
 'badge': 'Router Login',
 'category': 'Network Access',
 'category_key': 'login',
 'meta_title': '192.168.0.1 vs 192.168.1.1: Which Should You Use?',
 'meta_desc': 'Choose between 192.168.0.1 and 192.168.1.1 using the gateway on your device. Find out why both '
              'addresses can work or why your router uses another number.',
 'headline': '192.168.0.1 vs 192.168.1.1: Which Should You Use?',
 'short_title': '192.168.0.1 vs 192.168.1.1: Which Should You Use?',
 'excerpt': 'Choose between 192.168.0.1 and 192.168.1.1 using the gateway on your device. Find out why both addresses '
            'can work or why your router uses another number.',
 'date_published': '2026-12-27',
 'date_modified': '2026-12-27',
 'publish_timestamp': '2026-12-27T14:30:00+00:00',
 'read_time': '5 min read',
 'tags': ['192.168.0.1', '192.168.1.1', 'Default Gateway'],
 'image': '/images/howto/compare-router-ip-addresses.webp',
 'image_alt': 'Two separate home network devices that may use different private gateway addresses',
 'inline_hero': True,
 'image_width': 1400,
 'image_height': 788,
 'body_html': '<p>Use the number shown as <strong>Router</strong> or <strong>Default\n'
              'Gateway</strong> on the device connected to your main home network. If\n'
              'it says <a href="/ip/192-168-0-1/">192.168.0.1</a>, open\n'
              'that address. If it says <a href="/ip/192-168-1-1/">192.168.1.1</a>, use that\n'
              'one. Your router may use a different address altogether.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/compare-router-ip-addresses.webp" alt="Two '
              'separate home network devices that may use different private gateway addresses" width="1400" '
              'height="788" decoding="async" fetchpriority="high"></figure>\n'
              '<h2 id="the-third-number-can-change-which-device-answers">The third\n'
              'number can change which device answers</h2>\n'
              '<p>Both addresses are private IPv4 addresses in the same reserved range.\n'
              'A manufacturer can choose either as a default, and a network owner can\n'
              'change it during installation. Picking one over the other won’t make\n'
              'Wi-Fi faster or improve coverage. <a href="https://www.tp-link.com/us/support/faq/2392/" rel="nofollow '
              'noopener" target="_blank">TP-Link documents\n'
              'both as defaults</a> on its standard routers.</p>\n'
              '<p>With the common subnet mask <code>255.255.255.0</code> (/24), the\n'
              'first three groups identify the local subnet. Other subnet masks can\n'
              'change how those addresses are grouped. These examples all assume a /24\n'
              'mask:</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Phone’s IP address</th>\n'
              '<th>Router field</th>\n'
              '<th>Address to open</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td><code>192.168.0.83</code></td>\n'
              '<td><code>192.168.0.1</code></td>\n'
              '<td><code>192.168.0.1</code></td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td><code>192.168.1.83</code></td>\n'
              '<td><code>192.168.1.1</code></td>\n'
              '<td><code>192.168.1.1</code></td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td><code>192.168.1.83</code></td>\n'
              '<td><code>192.168.1.254</code></td>\n'
              '<td><code>192.168.1.254</code></td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>Look at the last two rows. The phone’s IP is identical in both\n'
              'examples, yet the router addresses differ. Replacing the last number of\n'
              'your phone’s address with 1 would fail in the last case; the actual\n'
              'gateway is <a href="/ip/192-168-1-254/">192.168.1.254</a>.</p>\n'
              '<h2 id="find-the-right-address-without-guessing">Find the right address\n'
              'without guessing</h2>\n'
              '<ol type="1">\n'
              '<li>Join the Wi-Fi you normally use at home. Avoid a guest network if\n'
              'you’re trying to manage the router.</li>\n'
              '<li>Find the field for your device below. Read the complete number,\n'
              'including the final group.</li>\n'
              '<li>Type it into the browser’s address bar. Confirm the expected router\n'
              'or provider name before entering credentials. Stop at unexpected privacy\n'
              "or certificate warnings; verify the model's documented connection\n"
              'method.</li>\n'
              '</ol>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Device</th>\n'
              '<th>Where to look</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>iPhone or iPad</td>\n'
              '<td>Settings → Wi-Fi → circled i → Router</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Android</td>\n'
              '<td>Connected Wi-Fi network details → Gateway, if displayed</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Windows</td>\n'
              '<td>Command Prompt → <a '
              'href="https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig" '
              'rel="nofollow noopener" target="_blank"><code>ipconfig</code></a>\n'
              '→ Default Gateway on the active connection</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Mac</td>\n'
              '<td>System Settings → Network → active connection → Details → TCP/IP →\n'
              'Router</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<figure class="guide-figure"><img src="/images/howto/compare-router-ip-gateway-field.webp" alt="Worked '
              'example of a phone IP address and a different Router field" width="1400" height="788" decoding="async" '
              'loading="lazy"></figure>\n'
              '<p><em>Read the Router field; the phone’s own address is not the\n'
              'gateway. The numbers shown are examples.</em></p>\n'
              '<p>If more than one adapter is active, read the gateway for the\n'
              'connection you\'re using. If the field is missing, <a href="/find-router-ip/">check another device on\n'
              'the same network</a>. A public IP lookup shows the address a website\n'
              'sees and can’t tell you which of these two local pages to open.</p>\n'
              '<h2 id="what-if-both-addresses-work">What if both addresses work?</h2>\n'
              '<p>You may own two devices with separate settings pages. For example, an\n'
              'internet provider’s gateway could use <code>192.168.0.1</code> while a\n'
              'Wi-Fi router connected behind it uses <code>192.168.1.1</code>. Decide\n'
              'which setting you need before you sign in.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What you want to do</th>\n'
              '<th>Which device to identify</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Change the bedroom Wi-Fi password</td>\n'
              '<td>The router or mesh system broadcasting that network</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Check the provider’s connection status</td>\n'
              '<td>The provider’s gateway or its app</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Manage a second router in access point mode</td>\n'
              '<td>The second unit’s current management address</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>Check the final address in each browser tab. If both take you to the\n'
              'same URL, you may be looking at a redirect. If two different model names\n'
              'appear, match each one to its physical label. The <a '
              'href="/howto/two-routers-access-point-mode/">two-router\n'
              'guide</a> explains how the main router and an access point share a\n'
              'network. A configured access point may receive its own management IP\n'
              'from the main router; <a href="https://www.tp-link.com/us/support/faq/3622/" rel="nofollow noopener" '
              'target="_blank">TP-Link\'s AP\n'
              "recovery guidance</a> shows why the main router's client list can help\n"
              'locate it.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/compare-router-ip-two-routers.webp" alt="Ethernet '
              'cable linking a provider gateway and a second Wi-Fi router" width="1400" height="788" decoding="async" '
              'loading="lazy"></figure>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="why-does-the-sticker-say-something-different">Why does the\n'
              'sticker say something different?</h3>\n'
              '<p>The sticker usually describes how to reach a new device. An installer\n'
              'can change that address, or a main router can assign the unit a\n'
              'different one after a mode change. For the current main router, start\n'
              'with the gateway your device reports.</p>\n'
              '<h3 id="neither-address-opens-should-i-try-more-numbers">Neither address\n'
              'opens. Should I try more numbers?</h3>\n'
              '<p>Check the actual gateway and the manufacturer’s instructions. A\n'
              'router can use a different local address, a specific HTTPS port or an\n'
              'app. If the address is correct but the browser fails, follow the <a '
              'href="/howto/access-my-router-settings-page/">router\n'
              'settings access checks</a> before considering a reset.</p>\n'
              '<h3 id="are-19216801-and-19216811-on-the-same-network">Are 192.168.0.1\n'
              'and 192.168.1.1 on the same network?</h3>\n'
              '<p>With a 255.255.255.0 (/24) mask, they belong to different subnets.\n'
              'Other masks may group them differently. Read the actual subnet mask and\n'
              'gateway from your connected device instead of assuming that changing one\n'
              'digit will reach your router.</p>\n'
              '<p>RouterIPHub independent reference. Checked against TP-Link and\n'
              'Microsoft documentation on December 27, 2026. The network addresses\n'
              'shown are worked examples; no hands-on device tests are claimed.</p>\n'
              '<p><em>Photos are generated visual guides for the documented steps.</em></p>'},
    {'slug': 'router-login-works-on-phone-not-computer',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'Microsoft, Apple and TP-Link support documentation',
 'body_only': True,
 'faqs': [('The login page loads, but the password only works on my phone',
           'Check whether the phone is already signed in. An open session can keep working even when the password '
           'saved on the computer is old. Keep that session available while you verify the account name and the saved '
           'login for the current address. If the message says another administrator is signed in, check your model’s '
           'session rules before signing out of the working device.'),
          ('Do I need to reset Windows networking?',
           'If another browser on the computer works, start by testing a private browsing window. Clearing saved site '
           'data can sign you out; avoid removing saved passwords. Check extensions only on your personal device. A '
           'full network reset can remove adapter settings and require VPN software to be configured again. Save it '
           'for broader connection failures.'),
          ('Can a router allow app access but block computer login?',
           'Yes. Some devices use their manufacturer’s app for management, and browser support varies by model. Test '
           'the phone’s browser before comparing computer settings. If only the app works, check your model’s '
           'documented access method instead of assuming a local web page exists.')],
 'url': '/howto/router-login-works-on-phone-not-computer/',
 'anchor_id': 'router-login-works-on-phone-not-computer',
 'featured': False,
 'badge': 'Router Login',
 'category': 'Network Access',
 'category_key': 'login',
 'meta_title': 'Router Login Works on Phone but Not Computer',
 'meta_desc': 'Router login works on your phone but fails on your computer? Compare gateway addresses, test a second '
              'browser and check Windows or Mac network settings.',
 'headline': 'Router Login Works on Phone but Not Computer',
 'short_title': 'Router Login Works on Phone but Not Computer',
 'excerpt': 'Router login works on your phone but fails on your computer? Compare gateway addresses, test a second '
            'browser and check Windows or Mac network settings.',
 'date_published': '2026-12-27',
 'date_modified': '2026-12-27',
 'publish_timestamp': '2026-12-27T14:30:00+00:00',
 'read_time': '5 min read',
 'tags': ['Router Login', 'Phone', 'Windows', 'macOS'],
 'image': '/images/howto/router-login-phone-not-computer.webp',
 'image_alt': 'Person testing access on a phone and laptop connected to a home network',
 'inline_hero': True,
 'image_width': 1400,
 'image_height': 788,
 'body_html': '<p>Open the router’s address in a fresh browser tab on your phone. If\n'
              'that works, compare the phone’s gateway with the computer’s active\n'
              'connection and type the same address on the computer. A working router\n'
              'app alone doesn’t tell you whether the local login page is\n'
              'reachable.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/router-login-phone-not-computer.webp" alt="Person '
              'testing access on a phone and laptop connected to a home network" width="1400" height="788" '
              'decoding="async" fetchpriority="high"></figure>\n'
              '<h2 id="make-sure-youre-testing-the-same-thing">Make sure you’re testing\n'
              'the same thing</h2>\n'
              "<p>A router app may use the manufacturer's cloud service over mobile\n"
              'data while the laptop is trying to reach a local-only address. Test the\n'
              "phone's browser first, with both devices connected to your own\n"
              'network.</p>\n'
              '<ol type="1">\n'
              '<li>On the phone, join the main home Wi-Fi. Temporarily switch off\n'
              'cellular data.</li>\n'
              '<li>Open a new browser tab and type the address that worked. Check that\n'
              'the expected sign-in screen actually loads. An old open tab may still\n'
              'show yesterday’s dashboard.</li>\n'
              '<li>On the computer, enter the same address, including the documented\n'
              '<code>http://</code> or <code>https://</code> and any port number. Avoid\n'
              'copying a full signed-in link that contains a session token.</li>\n'
              '<li>Restore cellular data on the phone.</li>\n'
              '</ol>\n'
              '<p>If the phone browser also fails, <a href="/find-router-ip/">find the current router\n'
              'address</a> before changing computer settings. If both browsers show the\n'
              'login form, skip to the password check below.</p>\n'
              '<h2 id="compare-the-active-connections">Compare the active\n'
              'connections</h2>\n'
              '<p>On Windows, open Command Prompt and run <a '
              'href="https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig" '
              'rel="nofollow noopener" target="_blank"><code>ipconfig</code></a>.\n'
              'Look under the adapter you’re actually using. Ignore entries marked\n'
              '<strong>Media disconnected</strong>. On a Mac, open <strong>System\n'
              'Settings → Network</strong>, select the active service and choose <a '
              'href="https://support.apple.com/en-in/guide/mac-help/mh141292/mac" rel="nofollow noopener" '
              'target="_blank"><strong>Details\n'
              '→ TCP/IP</strong></a>. Compare the IPv4 Router field. On iPhone, open\n'
              'Settings → Wi-Fi and tap the info button beside the connected network;\n'
              'look under Router. Android often shows Gateway in the connected Wi-Fi\n'
              'details.</p>\n'
              '<p>These are example addresses, not readings from a particular\n'
              'network.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Device</th>\n'
              '<th>Example local address</th>\n'
              '<th>Gateway or Router</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Phone on home Wi-Fi</td>\n'
              '<td><code>192.168.1.46</code></td>\n'
              '<td><code>192.168.1.1</code></td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Laptop on dock Ethernet</td>\n'
              '<td><code>192.168.0.27</code></td>\n'
              '<td><code>192.168.0.1</code></td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Laptop after joining home Wi-Fi</td>\n'
              '<td><code>192.168.1.19</code></td>\n'
              '<td><code>192.168.1.1</code></td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>The first two rows suggest the laptop is using another router. If\n'
              'it’s safe to disconnect the dock’s Ethernet cable, do so briefly and\n'
              'join the same Wi-Fi as the phone. Repeat the check, then reconnect the\n'
              'dock when finished. The phone and laptop should have <strong>different\n'
              'device addresses</strong> even when they share a gateway.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What you find</th>\n'
              '<th>Where to start</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>The Windows IPv4 address begins with <code>169.254</code> and the\n'
              'gateway is blank</td>\n'
              '<td>On an automatic connection, Windows may have failed to obtain a DHCP\n'
              'address. Rejoin Wi-Fi or check the cable first.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Both gateways match</td>\n'
              '<td>Test the browser next. Two separate networks can still use the same\n'
              'gateway number.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>The phone is on guest Wi-Fi or the PC is on a work network</td>\n'
              '<td>Move the test to your own main network with an authorized\n'
              'device.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<figure class="guide-figure"><img src="/images/howto/router-login-check-dock-ethernet.webp" '
              'alt="Ethernet cable and USB-C dock attached to a laptop on a home desk" width="1400" height="788" '
              'decoding="async" loading="lazy"></figure>\n'
              '<h2 id="let-the-error-message-guide-the-next-test">Let the error message\n'
              'guide the next test</h2>\n'
              '<p>Try a different browser on the same computer. If it works, keep the\n'
              'router settings unchanged while you check the original browser.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Computer result</th>\n'
              '<th>Next test</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Search results open</td>\n'
              '<td>Type the numeric address into a new tab. Check for letters in place\n'
              'of digits.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>A saved name fails but the IP works</td>\n'
              '<td>Update the bookmark. The router is reachable by address.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Every browser times out</td>\n'
              '<td>Check whether a personal VPN or proxy interferes with local\n'
              'access.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>A certificate warning appears</td>\n'
              '<td>Stop. Verify the address, model and access method in the\n'
              'manufacturer’s instructions. Do not bypass an unexpected warning or\n'
              'enter credentials.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<figure class="guide-figure"><img src="/images/howto/router-login-second-browser.webp" alt="Two browser '
              'windows showing different local router-access outcomes" width="1400" height="788" decoding="async" '
              'loading="lazy"></figure>\n'
              '<p><em>Example of two different browser outcomes. Confirm the actual\n'
              'error message on your device.</em></p>\n'
              '<p>On Windows, you can review <a '
              'href="https://support.microsoft.com/en-us/windows/experience/connectivity-networking/use-a-proxy-server-in-windows" '
              'rel="nofollow noopener" target="_blank"><strong>Settings\n'
              '→ Network &amp; internet → Proxy</strong></a>. For a personal device on\n'
              'your trusted home network, test briefly without a personal VPN or proxy,\n'
              'then restore it. Leave managed settings in place. If only a company\n'
              'laptop fails, use your own device or ask the administrator about local\n'
              'network access.</p>\n'
              '<p>For a timeout at <a href="/ip/192-168-1-1/">192.168.1.1</a>, the <a '
              'href="/howto/why-is-192-168-1-1-not-working/">browser\n'
              'troubleshooting guide</a> covers what to check when the address is\n'
              'correct.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="the-login-page-loads-but-the-password-only-works-on-my-phone">The\n'
              'login page loads, but the password only works on my phone</h3>\n'
              '<p>Check whether the phone is already signed in. An open session can\n'
              'keep working even when the password saved on the computer is old. Keep\n'
              'that session available while you verify the account name and the saved\n'
              'login for the current address. If the message says another administrator\n'
              'is signed in, check your model’s session rules before signing out of the\n'
              'working device.</p>\n'
              '<h3 id="do-i-need-to-reset-windows-networking">Do I need to reset\n'
              'Windows networking?</h3>\n'
              '<p>If another browser on the computer works, start by testing a private\n'
              'browsing window. Clearing saved site data can sign you out; avoid\n'
              'removing saved passwords. Check extensions only on your personal device.\n'
              'A full network reset can remove adapter settings and require VPN\n'
              'software to be configured again. Save it for broader connection\n'
              'failures.</p>\n'
              '<h3 id="can-a-router-allow-app-access-but-block-computer-login">Can a\n'
              'router allow app access but block computer login?</h3>\n'
              '<p>Yes. Some devices use their manufacturer’s app for management, and\n'
              'browser support varies by model. Test the phone’s browser before\n'
              'comparing computer settings. If only the app works, check your model’s\n'
              'documented access method instead of assuming a local web page\n'
              'exists.</p>\n'
              '<p>RouterIPHub independent reference. Checked against Microsoft, Apple\n'
              'and TP-Link documentation on December 27, 2026. The addresses are worked\n'
              'examples; no hands-on device tests are claimed.</p>\n'
              '<p><em>Photos are generated visual guides for the documented steps.</em></p>'},
    {'slug': 'check-modem-signal-levels',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'ARRIS and NETGEAR support documentation',
 'body_only': True,
 'faqs': [('Is modem signal the same as Wi-Fi strength?',
           'Your modem measures the cable connection from the provider. Wi-Fi bars show the wireless connection '
           'between your device and a nearby access point. If the kitchen TV buffers while a wired computer streams '
           'normally, test Wi-Fi near the TV before changing coaxial connections.'),
          ('Do good readings rule out a cable fault?',
           'A reading taken after service recovers can miss a brief fault. Give your provider the outage time and ask '
           'whether its records show a loss of signal or a modem reconnection. If only one distant room has trouble, '
           'compare Wi-Fi near the router before assuming the cable line is at fault.'),
          ('Should I reset the modem when the readings are outside the range?',
           'Record the signal table first. Check the model’s support instructions and look for a service outage. A '
           'restart may restore the connection, but a factory reset is a different step and may interrupt service or '
           'erase settings. Contact the cable provider if the readings remain outside the documented range.')],
 'url': '/howto/check-modem-signal-levels/',
 'anchor_id': 'check-modem-signal-levels',
 'featured': False,
 'badge': 'Internet Troubleshooting',
 'category': 'Wi-Fi & Mesh',
 'category_key': 'wifi',
 'meta_title': 'How to Check Modem Signal Levels at 192.168.100.1',
 'meta_desc': 'Check signal levels at 192.168.100.1. Read downstream power, SNR and upstream power using ARRIS SB8200 '
              'examples and save useful evidence during an outage.',
 'headline': 'How to Check Modem Signal Levels at 192.168.100.1',
 'short_title': 'How to Check Modem Signal Levels at 192.168.100.1',
 'excerpt': 'Check signal levels at 192.168.100.1. Read downstream power, SNR and upstream power using ARRIS SB8200 '
            'examples and save useful evidence during an outage.',
 'date_published': '2026-12-27',
 'date_modified': '2026-12-27',
 'publish_timestamp': '2026-12-27T00:30:00+00:00',
 'read_time': '6 min read',
 'tags': ['192.168.100.1', 'Cable Modem', 'DOCSIS'],
 'image': '/images/howto/modem-signal-levels-192-168-100-1.webp',
 'image_alt': 'Cable modem on a utility shelf beside a phone displaying its connection status',
 'inline_hero': True,
 'image_width': 1400,
 'image_height': 788,
 'body_html': '<figure class="guide-figure"><img src="/images/howto/modem-signal-levels-192-168-100-1.webp" alt="Cable '
              'modem on a utility shelf beside a phone displaying its connection status" width="1400" height="788" '
              'decoding="async" fetchpriority="high"></figure>\n'
              '<p>Open <a href="/ip/192-168-100-1/">192.168.100.1</a> from\n'
              'your home network if your cable modem uses that address. Look for\n'
              '<strong>Connection</strong> or <strong>Cable Connection</strong>. Save\n'
              'the downstream power, signal-to-noise ratio and upstream power before\n'
              'you restart anything. Compare each reading with the limits for your\n'
              'exact modem.</p>\n'
              '<h2 id="find-the-signal-table">Find the signal table</h2>\n'
              '<figure class="guide-figure"><img src="/images/howto/modem-coax-ethernet-identification.webp" alt="The '
              'coaxial cable and Ethernet connection identify the standalone cable modem" width="1400" height="788" '
              'decoding="async" loading="lazy"></figure>\n'
              '<ol type="1">\n'
              '<li>Check the model on the box connected to the coaxial cable. Start on\n'
              'the main home network if your modem supports access through a\n'
              'router.</li>\n'
              '<li>Type the address from the modem’s manual into the browser. On a\n'
              'NETGEAR CM1000 or ARRIS SB8200, start with\n'
              '<code>http://192.168.100.1</code>.</li>\n'
              '<li>Verify the model before entering credentials. If you see an\n'
              'unexpected page or certificate warning, confirm the connection method\n'
              'with the manufacturer first.</li>\n'
              '<li>On the CM1000, select <a href="https://kb.netgear.com/30007/" rel="nofollow noopener" '
              'target="_blank">Cable\n'
              'Connection</a> from the BASIC home screen. On the SB8200, look for\n'
              '<strong>Connection</strong>. ARRIS documents that the login screen is\n'
              'unavailable on firmware older than 1.01.009.47; the Connection page\n'
              'opens instead.</li>\n'
              '</ol>\n'
              '<p>A table with channel IDs and frequencies is the screen you want. If\n'
              'you see only Wi-Fi names or a list of phones, you may have opened the <a '
              'href="/howto/access-my-router-settings-page/">router\n'
              'settings</a> instead.</p>\n'
              '<p>ARRIS recommends a direct Ethernet connection to the SB8200 when\n'
              'checking signal levels. If the modem is behind a separate router and the\n'
              'page won’t open, follow the <a href="/howto/access-cable-modem-behind-router/">cable\n'
              'modem access steps</a> before disturbing the household’s connection.</p>\n'
              '<h2 id="what-the-readings-tell-you">What the readings tell you</h2>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Field</th>\n'
              '<th>Unit</th>\n'
              '<th>What to record</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Downstream power</td>\n'
              '<td>dBmV</td>\n'
              '<td>The level arriving at the modem for each channel, including any\n'
              'minus sign</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>SNR, or signal-to-noise ratio</td>\n'
              '<td>dB</td>\n'
              '<td>The signal quality on that same channel</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Upstream power</td>\n'
              '<td>dBmV</td>\n'
              '<td>The level the modem transmits toward the provider</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Lock status</td>\n'
              '<td>Locked or unlocked</td>\n'
              '<td>Which channels are in use and which change during an outage</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>Keep the modulation and frequency columns in your screenshot. An SNR\n'
              'reading on its own may be impossible to judge. If the modem lists DOCSIS\n'
              '3.1 OFDM or OFDMA separately, retain those rows but don’t apply the\n'
              'conventional QAM limits below to them.</p>\n'
              '<h2 id="how-to-read-an-arris-sb8200-example">How to read an ARRIS SB8200\n'
              'example</h2>\n'
              '<figure class="guide-figure"><img src="/images/howto/modem-downstream-power-snr-example.webp" alt="Two '
              'example downstream channel readings with equal SNR and different power" width="1400" height="788" '
              'decoding="async" loading="lazy"></figure>\n'
              '<p>The <a '
              'href="https://arris.my.salesforce-sites.com/consumers/articles/knowledge/SB8200-Cable-Signal-Levels" '
              'rel="nofollow noopener" target="_blank">ARRIS\n'
              'SB8200 signal chart</a> lists downstream power from <strong>−15 to +15\n'
              'dBmV</strong>. For a 256-QAM downstream channel, check the power and SNR\n'
              'together: the listed minimum SNR is 30 dB above −6 dBmV and 33 dB below\n'
              '−6 dBmV, within that power range. At exactly −6 dBmV the manufacturer’s\n'
              'ranges overlap; ask the provider about a borderline reading. For 64-QAM\n'
              'the chart gives a minimum SNR of 23.5 dB.</p>\n'
              '<p>These figures are for the SB8200’s conventional QAM channels; the\n'
              'support chart does not specify separate hardware revisions. Verify the\n'
              'guidance for your own model and channel type. The values in the next\n'
              'table are worked examples, not measurements from a device.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Example 256-QAM channel</th>\n'
              '<th>ARRIS minimum SNR</th>\n'
              '<th>How it compares</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Power +2 dBmV, SNR 31 dB</td>\n'
              '<td>30 dB</td>\n'
              '<td>Within the listed range</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Power −10 dBmV, SNR 31 dB</td>\n'
              '<td>33 dB</td>\n'
              '<td>Below the listed minimum</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>Both rows show 31 dB. If you only copied the SNR column, you’d miss\n'
              'why the second channel deserves attention. Read each channel across\n'
              'before looking for a pattern down the page.</p>\n'
              '<h3 id="what-about-upstream-power">What about upstream power?</h3>\n'
              '<p>Count the active SC-QAM upstream channels first. ARRIS gives these\n'
              'ranges for the SB8200 in the same chart.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Active SC-QAM upstream channels</th>\n'
              '<th>Listed transmit power per channel</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>One</td>\n'
              '<td>45–61 dBmV</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Two</td>\n'
              '<td>45–54 dBmV</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Three or more</td>\n'
              '<td>45–51 dBmV</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>For example, 53 dBmV falls within the two-channel range and exceeds\n'
              'the range for three or more. Ask your provider how to interpret a mixed\n'
              'SC-QAM and OFDMA connection. The table alone can’t tell you which\n'
              'channels your service should have.</p>\n'
              '<h2 id="capture-the-next-dropout">Capture the next dropout</h2>\n'
              '<p>Save one screenshot while the connection works. Refresh the modem\n'
              'page at least twice to see whether the readings vary. If service drops,\n'
              'note the time and capture the same rows again. Match the frequency as\n'
              'well as the channel ID in case the modem has reconnected on different\n'
              'channels.</p>\n'
              '<p>If the page shows error counters, record how much they increase over\n'
              'the same length of time. A total collected over weeks is hard to compare\n'
              'with one collected just after a restart.</p>\n'
              '<p>Check whether a wired device lost service too. If the whole house\n'
              'went offline, <a href="/howto/router-keeps-restarting/">check\n'
              'router uptime</a> and save any modem log entries near the outage. Hide\n'
              'serial numbers, MAC addresses and public IPs before sharing screenshots\n'
              'publicly.</p>\n'
              '<p>If several readings are outside your model’s documented limits or\n'
              'channels disappear repeatedly, send the affected rows and outage\n'
              'timestamps to your cable provider. A screenshot cannot establish where\n'
              'the line fault is. Avoid a factory reset just to read the signal table;\n'
              'it may interrupt service and clear settings or useful diagnostic\n'
              'history.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="is-modem-signal-the-same-as-wi-fi-strength">Is modem signal the\n'
              'same as Wi-Fi strength?</h3>\n'
              '<p>Your modem measures the cable connection from the provider. Wi-Fi\n'
              'bars show the wireless connection between your device and a nearby\n'
              'access point. If the kitchen TV buffers while a wired computer streams\n'
              'normally, test Wi-Fi near the TV before changing coaxial\n'
              'connections.</p>\n'
              '<h3 id="do-good-readings-rule-out-a-cable-fault">Do good readings rule\n'
              'out a cable fault?</h3>\n'
              '<p>A reading taken after service recovers can miss a brief fault. Give\n'
              'your provider the outage time and ask whether its records show a loss of\n'
              'signal or a modem reconnection. If only one distant room has trouble,\n'
              'compare Wi-Fi near the router before assuming the cable line is at\n'
              'fault.</p>\n'
              '<h3 id="should-i-reset-the-modem-when-the-readings-are-outside-the-range">Should\n'
              'I reset the modem when the readings are outside the range?</h3>\n'
              '<p>Record the signal table first. Check the model’s support instructions\n'
              'and look for a service outage. A restart may restore the connection, but\n'
              'a factory reset is a different step and may interrupt service or erase\n'
              'settings. Contact the cable provider if the readings remain outside the\n'
              'documented range.</p>\n'
              '<p><em>RouterIPHub independent reference. Based on ARRIS SB8200 and\n'
              'NETGEAR cable-modem support documentation checked December 27, 2026. The\n'
              'worked examples are hypothetical; no hands-on test or measured results\n'
              'are claimed.</em></p>\n'
              '<p><em>Photos are generated visual guides for the documented steps.</em></p>'},
    {'slug': 'asus-router-ip-address-changed',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'ASUS support documentation',
 'body_only': True,
 'faqs': [('Can I keep the new address?',
           'For an access point that gets its address automatically, look for an address reservation on the main '
           'router. Reserve the verified ASUS entry if the router supports reservations, using an available address. '
           'Reopen the management page after renewing the connection and save the address that works. Changing the '
           'main router’s own LAN address can disconnect other devices and is unnecessary for this task.'),
          ('Should I put the ASUS back on its old address?',
           'Check why the address changed first. ASUS documents a conflict warning when the router detects overlapping '
           'addresses in its Internet Status screen. If the ASUS reported a conflict after you installed a new '
           'provider gateway, restoring the old range could bring the conflict back. If the current address reaches '
           'the correct settings and your connection works, update the bookmark.'),
          ('Does a new public IP mean my ASUS login address changed?',
           'Not necessarily. Your internet provider can assign a new public IP without changing your home network. '
           'Check the IPv4 gateway or the ASUS access point’s current address on your local network before changing '
           'the bookmark.')],
 'url': '/howto/asus-router-ip-address-changed/',
 'anchor_id': 'asus-router-ip-address-changed',
 'featured': False,
 'badge': 'Router Login',
 'category': 'Network Access',
 'category_key': 'login',
 'meta_title': 'ASUS Router IP Address Changed? How to Find It',
 'meta_desc': 'Find your ASUS router’s current IP address after a network change. Check the gateway, locate an access '
              'point and confirm the correct ASUS login page.',
 'headline': 'ASUS Router IP Address Changed? How to Find It',
 'short_title': 'ASUS Router IP Address Changed? How to Find It',
 'excerpt': 'Find your ASUS router’s current IP address after a network change. Check the gateway, locate an access '
            'point and confirm the correct ASUS login page.',
 'date_published': '2026-12-27',
 'date_modified': '2026-12-27',
 'publish_timestamp': '2026-12-27T00:30:00+00:00',
 'read_time': '6 min read',
 'tags': ['ASUS', '192.168.50.1', 'Access Point'],
 'image': '/images/howto/asus-router-ip-address-changed.webp',
 'image_alt': 'ASUS Wi-Fi router beside a phone checking its local router address',
 'inline_hero': True,
 'image_width': 1400,
 'image_height': 788,
 'body_html': '<figure class="guide-figure"><img src="/images/howto/asus-router-ip-address-changed.webp" alt="ASUS '
              'Wi-Fi router beside a phone checking its local router address" width="1400" height="788" '
              'decoding="async" fetchpriority="high"></figure>\n'
              '<p>If <a href="/ip/192-168-50-1/">192.168.50.1</a> stopped\n'
              'opening, check which device runs your home network. When the ASUS is\n'
              'your main router, use the gateway address shown on a connected device.\n'
              'If you switched the ASUS to access point mode, look for its new address\n'
              'in the main router’s client list.</p>\n'
              '<h2 id="check-which-asus-address-changed">Check which ASUS address\n'
              'changed</h2>\n'
              '<p>Did you notice the change on a public IP checker, in the ASUS app or\n'
              'when a bookmark failed? Each gives you a different piece of\n'
              'information.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Where you saw the number</th>\n'
              '<th>What it describes</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Router or Default Gateway on a connected device</td>\n'
              '<td>The next router your device uses to reach other networks</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Internet Status or WAN IP in the ASUS interface</td>\n'
              '<td>The address assigned on the internet side of the ASUS router</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>LAN → LAN IP in ASUS router mode</td>\n'
              '<td>The local address you can use to open the settings</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>A new WAN address after an internet outage can leave your local ASUS\n'
              'login exactly where it was. Your public IP can also differ from the WAN\n'
              'address if another router or your provider uses NAT. If a public IP\n'
              'checker is the only place you noticed a change, try your usual local\n'
              'bookmark from home before editing anything.</p>\n'
              '<h2 id="find-the-address-while-connected-to-asus-wi-fi">Find the address\n'
              'while connected to ASUS Wi-Fi</h2>\n'
              '<p>Join the main network or plug a computer into a LAN port on the ASUS.\n'
              'If your laptop is in a dock, check whether it also has an Ethernet cable\n'
              'connected to another network. Avoid guest Wi-Fi, which may prevent local\n'
              'management access.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Device</th>\n'
              '<th>Where to look</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>iPhone</td>\n'
              '<td>Settings → Wi-Fi → the circled i beside the connected network →\n'
              'Router</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Android</td>\n'
              '<td>Connected Wi-Fi network details → Gateway, where shown</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Windows</td>\n'
              '<td>Run <code>ipconfig</code> in Command Prompt and read Default Gateway\n'
              'under the active adapter</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Mac</td>\n'
              '<td>System Settings → Network → active connection → Details → TCP/IP →\n'
              'Router</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              "<p>If Android doesn't show the gateway, check another device on the same\n"
              'Wi-Fi instead of changing the phone to a static address.</p>\n'
              '<ol type="1">\n'
              '<li>Type the full IPv4 gateway address into the browser address bar.\n'
              'ASUS documents both <code>192.168.50.1</code> and <a href="/ip/192-168-1-1/">192.168.1.1</a> as\n'
              'defaults on different routers.</li>\n'
              '<li>Check that the page is your ASUS router. In router mode, <a '
              'href="https://www.asus.com/us/support/faq/1005263/" rel="nofollow noopener" target="_blank">ASUS '
              'documents</a>\n'
              '<code>http://www.asusrouter.com</code> as a local way in while connected\n'
              'to your ASUS network. If you encounter an unexpected site or certificate\n'
              "warning you can't verify, stop.</li>\n"
              '<li>Once you recognize your router, sign in using the administrator\n'
              'login you set up, not necessarily your Wi-Fi password. Open <a '
              'href="https://www.asus.com/us/support/faq/1011245/" rel="nofollow noopener" target="_blank">LAN → LAN '
              'IP</a> and\n'
              'compare the IP address there with the one you just used. Leave the\n'
              'settings unchanged.</li>\n'
              '</ol>\n'
              '<figure class="guide-figure"><img src="/images/howto/asus-router-lan-ip-settings.webp" alt="Local LAN '
              'IP settings showing the current ASUS management address" width="1400" height="788" decoding="async" '
              'loading="lazy"></figure>\n'
              '<p>If the browser works but the app still shows the router as offline,\n'
              'use the <a href="/howto/asus-router-app-not-working/">ASUS\n'
              'Router app connection checks</a>.</p>\n'
              '<h2 id="my-providers-router-opens-instead">My provider’s router opens\n'
              'instead</h2>\n'
              '<p>This often happens after you <a href="/howto/two-routers-access-point-mode/">set\n'
              'up a second router as an access point</a>. Your phone can receive Wi-Fi\n'
              'from the ASUS while the provider’s gateway handles routing and assigns\n'
              'local addresses.</p>\n'
              '<p>Open the main router’s connected-device list and include wired\n'
              'devices. Find the ASUS model, check its hardware address if available,\n'
              'then open the IP beside that entry. For example, if your phone uses\n'
              '<code>192.168.1.1</code> as its gateway and the list shows the ASUS\n'
              'access point at <code>192.168.1.72</code>, try the second address for\n'
              'ASUS settings. Your actual address will depend on your network.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/asus-router-connected-device-list.webp" alt="Main '
              'router’s connected-device list showing a separate IP address for the ASUS access point" width="1400" '
              'height="788" decoding="async" loading="lazy"></figure>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What you find</th>\n'
              '<th>What to do</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>The ASUS appears under a new IP</td>\n'
              '<td>Open it and confirm the unit’s model before saving a new\n'
              'bookmark.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Two ASUS units share a model name</td>\n'
              '<td>Compare their locations and the matching interface’s full MAC\n'
              'address if known. For a managed mesh, check the list of nodes on the\n'
              'main router.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>The ASUS is missing from the DHCP list</td>\n'
              '<td>Check for a manually configured address in your setup notes. A fixed\n'
              'address may have no active lease. Also confirm the uplink to the main\n'
              'router is connected.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>ASUS\'s <a href="https://www.asus.com/us/support/faq/1051175/" rel="nofollow noopener" '
              'target="_blank">access\n'
              'point login instructions</a> explain why the usual router hostname does\n'
              'not work in AP mode. On supported products, <a href="https://www.asus.com/us/support/faq/1050844/" '
              'rel="nofollow noopener" target="_blank">ASUS Device\n'
              'Discovery</a> can locate an access point on the same local network. ASUS\n'
              'also documents a model-specific <code>.local</code> hostname for AP\n'
              'mode; check its instructions for the exact spelling and MAC address\n'
              'suffix.</p>\n'
              '<h2 id="still-cant-open-the-asus-settings">Still can\'t open the ASUS\n'
              'settings?</h2>\n'
              '<p>Reconnect to the main Wi-Fi and check the IPv4 gateway again. If you\n'
              'normally use a personal VPN, pause it briefly on your trusted home\n'
              'network and retry, then turn it back on. Try the same address from\n'
              'another device. If the ASUS is in access point mode, check that its\n'
              'Ethernet uplink to the main router is present before restarting\n'
              'anything.</p>\n'
              '<p>If the connection works but the administrator password fails, the\n'
              'address may already be correct. Check the <a href="/brands/asus/">ASUS model reference</a> and\n'
              'the hardware instructions for the login procedure. A changed local\n'
              'address alone is no reason to factory-reset a working network.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="can-i-keep-the-new-address">Can I keep the new address?</h3>\n'
              '<p>For an access point that gets its address automatically, look for an\n'
              'address reservation on the main router. Reserve the verified ASUS entry\n'
              'if the router supports reservations, using an available address. Reopen\n'
              'the management page after renewing the connection and save the address\n'
              'that works.</p>\n'
              '<p>Changing the main router’s own LAN address can disconnect other\n'
              'devices and is unnecessary for this task.</p>\n'
              '<h3 id="should-i-put-the-asus-back-on-its-old-address">Should I put the\n'
              'ASUS back on its old address?</h3>\n'
              '<p>Check why the address changed first. ASUS documents a conflict\n'
              'warning when the router detects overlapping addresses in its <a '
              'href="https://www.asus.com/us/support/faq/1042636/" rel="nofollow noopener" target="_blank">Internet '
              'Status\n'
              'screen</a>. If the ASUS reported a conflict after you installed a new\n'
              'provider gateway, restoring the old range could bring the conflict\n'
              'back.</p>\n'
              '<p>If the current address reaches the correct settings and your\n'
              'connection works, update the bookmark.</p>\n'
              '<h3 id="does-a-new-public-ip-mean-my-asus-login-address-changed">Does a\n'
              'new public IP mean my ASUS login address changed?</h3>\n'
              '<p>Not necessarily. Your internet provider can assign a new public IP\n'
              'without changing your home network. Check the IPv4 gateway or the ASUS\n'
              'access point’s current address on your local network before changing the\n'
              'bookmark.</p>\n'
              '<p><em>Checked against official support documentation. Photos are generated visual guides for the '
              'documented steps; no hands-on device tests or measured results are claimed.</em></p>'},
    {'slug': 'access-cable-modem-behind-router',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'ARRIS and NETGEAR support documentation',
 'body_only': True,
 'faqs': [('Can I check the modem while the internet is down?',
           'Often, yes. The modem can display local diagnostics while it’s trying to reconnect to the provider. If '
           'you’re using a phone, keep it on the main Wi-Fi. If the modem is rebooting, wait for its lights to settle '
           'before trying again.'),
          ('Can I use a spare Ethernet port on my modem?',
           'Check the model instructions. ARRIS documents a second-port diagnostic procedure for the SB8200 and '
           'certain other models. A spare Ethernet socket alone doesn’t guarantee a second internet connection. Your '
           'provider controls how many devices can receive internet addresses.'),
          ('What should I tell my provider if the page still won’t open?',
           'Give support the modem model, the address you tried and whether it worked over direct Ethernet. Mention '
           'whether the router page opened at the same time. Ask whether your firmware allows local status access and '
           'whether support can check the signal history around your outage. RouterIPHub independent reference. This '
           'guide uses manufacturer support documentation and an example two-device network, not a hands-on hardware '
           'test.')],
 'url': '/howto/access-cable-modem-behind-router/',
 'anchor_id': 'access-cable-modem-behind-router',
 'featured': False,
 'badge': 'Router Login',
 'category': 'Network Access',
 'category_key': 'login',
 'meta_title': 'Access Your Cable Modem Behind a Router (192.168.100.1)',
 'meta_desc': 'Open 192.168.100.1 through your Wi-Fi router, check that you’ve reached the cable modem and decide when '
              'a direct Ethernet connection is worth trying.',
 'headline': 'Access Your Cable Modem Behind a Router (192.168.100.1)',
 'short_title': 'Access Your Cable Modem Behind a Router (192.168.100.1)',
 'excerpt': 'Open 192.168.100.1 through your Wi-Fi router, check that you’ve reached the cable modem and decide when a '
            'direct Ethernet connection is worth trying.',
 'date_published': '2026-12-26',
 'date_modified': '2026-12-27',
 'publish_timestamp': '2026-12-26T13:30:00+00:00',
 'read_time': '6 min read',
 'tags': ['192.168.100.1', 'Cable Modem', 'DOCSIS'],
 'image': '/images/howto/cable-modem-behind-router-coax-wan.webp',
 'image_alt': 'Separate cable modem connected to a Wi-Fi router by Ethernet with the coaxial line entering the modem',
 'inline_hero': True,
 'image_width': 1600,
 'image_height': 900,
 'body_html': '<figure class="guide-figure"><img src="/images/howto/cable-modem-behind-router-coax-wan.webp" '
              'alt="Separate cable modem connected to a Wi-Fi router by Ethernet with the coaxial line entering the '
              'modem" width="1600" height="900" decoding="async" fetchpriority="high"></figure>\n'
              '<p>Leave the cable modem connected to your router. If your modem’s\n'
              'manual lists <a href="/ip/192-168-100-1/">192.168.100.1</a> as\n'
              'its status address, join your main Wi-Fi and open that address in a\n'
              'browser. Your router can use a different gateway address and still let\n'
              'you reach the modem.</p>\n'
              '<h2 id="try-this-before-unplugging-the-router">Try this before\n'
              'unplugging the router</h2>\n'
              '<p>Follow the round coaxial cable from the wall. In a two-box setup, it\n'
              'goes into the cable modem. An Ethernet cable then runs from the modem to\n'
              'the <strong>Internet</strong> or <strong>WAN</strong> port on the Wi-Fi\n'
              'router. Read the model number on the box with the coaxial cable.</p>\n'
              '<p>If that same box also provides your Wi-Fi, you may have a combined\n'
              'gateway. Check the <a href="/isp/">login\n'
              'instructions for your internet provider</a> first. Its address can\n'
              'depend on whether it’s operating as a router or in bridge mode.</p>\n'
              '<p>For a separate cable modem, try opening two tabs on the same device.\n'
              'The first tab is a quick check that you can reach the router. You can\n'
              'skip it if you already know the router works.</p>\n'
              '<ol type="1">\n'
              '<li>Connect to the router’s main Wi-Fi or plug a computer into a LAN\n'
              'port on the router.</li>\n'
              '<li>In the first tab, <a href="/howto/access-my-router-settings-page/">open\n'
              'your router’s settings page</a>. Leave it open so you can compare the\n'
              'two screens.</li>\n'
              '<li>In the second tab, type the modem’s documented address. For a\n'
              'supported NETGEAR CM1000, <a '
              'href="https://kb.netgear.com/000059644/How-do-I-log-in-to-my-NETGEAR-cable-modem/" rel="nofollow '
              'noopener" target="_blank">NETGEAR\n'
              'documents access through a router</a>: enter\n'
              '<code>http://192.168.100.1</code> in the address bar.</li>\n'
              '<li>Check the product name and model. If you’ve confirmed it’s your\n'
              'modem and it asks you to sign in, use the modem’s admin\n'
              'credentials.</li>\n'
              '</ol>\n'
              '<p>For example, a laptop at <code>192.168.1.26</code> might reach its\n'
              'router at <a href="/ip/192-168-1-1/">192.168.1.1</a> and its\n'
              'cable modem at <code>192.168.100.1</code>. You don’t need to change the\n'
              'laptop’s address simply because the third number differs.</p>\n'
              '<h2 id="what-does-each-tab-show">What does each tab show?</h2>\n'
              '<figure class="guide-figure"><img src="/images/howto/cable-modem-router-two-tab-check.webp" alt="Laptop '
              'showing separate router and modem browser tabs and modem channel headings" width="1600" height="900" '
              'decoding="async" loading="lazy"></figure>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Result</th>\n'
              '<th>Next check</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Router settings in one tab and cable information in the other</td>\n'
              '<td>You’ve reached both devices. Leave the cables in place.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Router opens, modem times out</td>\n'
              '<td>Confirm the exact modem model and see whether its manual supports\n'
              'access through a router.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Both tabs show the router</td>\n'
              '<td>Compare the final addresses in the browser. Check whether the router\n'
              'itself uses <code>192.168.100.1</code>.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Neither page opens</td>\n'
              '<td>Confirm you’re on the home network. If the router is app-managed,\n'
              'check its status in the app.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>If your router already uses <code>192.168.100.1</code>, a request to\n'
              'that address from your home network can end at the router. A subtler\n'
              'problem occurs if your router uses <code>192.168.100.254</code> with a\n'
              'subnet mask of <code>255.255.255.0</code>. A computer on that network\n'
              'normally expects to find the modem address on the home side of the\n'
              'router. Give support both numbers so they can check for an overlap.</p>\n'
              '<p>Stop at an unexpected certificate warning or an unfamiliar login.\n'
              'Confirm the model’s documented connection method before entering\n'
              'credentials.</p>\n'
              '<h2 id="where-to-find-the-modem-readings">Where to find the modem\n'
              'readings</h2>\n'
              '<p>A modem can show a login form or take you straight to its status\n'
              'screen. The same model may behave differently after a firmware\n'
              'update.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Cable modem</th>\n'
              '<th>Where to look</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>NETGEAR CM1000</td>\n'
              '<td>From <strong>BASIC Home</strong>, choose <strong>Cable\n'
              'Connection</strong> to view the cable link.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>ARRIS SURFboard SB8200</td>\n'
              '<td>Look for <strong>Connection</strong>. Some earlier firmware opens it\n'
              'directly, while other versions ask you to sign in.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>If you’re troubleshooting a dropout, take a screenshot before\n'
              'restarting anything. For help interpreting the fields, see our <a '
              'href="/ip/192-168-100-1/#signal-levels">192.168.100.1\n'
              'modem signal guide</a>. Record the time on your phone as well. The\n'
              'modem’s log clock may differ from your local time.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Information to save</th>\n'
              '<th>What to compare</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Downstream channel lock, power and signal-to-noise ratio</td>\n'
              '<td>The same channels during normal service and during a dropout</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Upstream channel status and transmit power</td>\n'
              '<td>Which channels remain in use when the connection drops</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Event log, if available</td>\n'
              '<td>Messages that repeat near the outage time</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>If you need to share a screenshot publicly, hide serial numbers, MAC\n'
              'addresses and public IP addresses. For a whole-home outage, also <a '
              'href="/howto/router-keeps-restarting/">check your\n'
              'router’s system uptime</a> before you unplug it. That reading helps\n'
              'distinguish a router reboot from a loss of cable service.</p>\n'
              '<h2 id="will-plugging-into-the-router-help">Will plugging into the router help?</h2>\n'
              '<figure class="guide-figure"><img src="/images/howto/cable-modem-router-lan-test.webp" alt="A second Ethernet cable in a router LAN port while the modem stays connected to the WAN port." width="1400" height="788" decoding="async" loading="lazy"></figure>\n'
              '<p>Before disconnecting the modem, check access over a wired connection to\n'
              'the router. Leave the Ethernet cable between the modem and router plugged\n'
              'in. Connect a laptop to a LAN port on the router, not its Internet or WAN\n'
              'port. Turn the laptop’s Wi-Fi off temporarily and retry the modem’s\n'
              'documented address.</p>\n'
              '<p>If the modem page opens, collect the readings there. Check whether the\n'
              'wireless device was connected to a <a href="/howto/guest-wifi-network-setup/">guest\n'
              'Wi-Fi network</a> or another network that restricts access to local devices.\n'
              'There is no need to weaken guest isolation just to open the status page.</p>\n'
              '<p>If the page still times out, check the model’s instructions before\n'
              'moving to the direct-modem test below. Restore the laptop’s Wi-Fi after\n'
              'the check.</p>\n'
              '<h2 id="when-is-a-direct-ethernet-test-worth-it">When is a direct\n'
              'Ethernet test worth it?</h2>\n'
              '<p>Use a direct connection when the modem’s documentation recommends it\n'
              'and you still can’t open the page through the router. Disconnecting the\n'
              'router can take the whole household offline. If someone is on a call,\n'
              'save the test for later.</p>\n'
              '<ol type="1">\n'
              '<li>Save the modem instructions for offline use. Photograph the cable\n'
              'connections and note any custom Ethernet settings on the computer.</li>\n'
              '<li>Follow the instructions for your model’s Ethernet port. Keep the\n'
              'computer’s firewall on and switch off its Wi-Fi so you know which\n'
              'connection you’re testing. Do not disable the firewall or enable file\n'
              'sharing for this test; a directly connected computer may have a public\n'
              'internet address.</li>\n'
              '<li>Open the documented status address. If the manufacturer calls for a\n'
              'temporary manual IP, follow its procedure for that model and record the\n'
              'result.</li>\n'
              '<li>Restore the computer’s original network settings, reconnect the\n'
              'router’s WAN cable and turn Wi-Fi back on. Check that a device on the\n'
              'home Wi-Fi can load a new website.</li>\n'
              '</ol>\n'
              '<p><a '
              'href="https://arris.my.salesforce-sites.com/consumers/articles/Knowledge/Workaround-Accessing-the-Cable-Modem-Status-Page/" '
              'rel="nofollow noopener" target="_blank">ARRIS\n'
              'documents a specific status-page workaround</a> for several SURFboard\n'
              'modems. It includes restoring automatic addressing afterward on\n'
              'computers that normally use DHCP. Avoid changing a working router’s\n'
              'internet settings just to read a signal table.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="can-i-check-the-modem-while-the-internet-is-down">Can I check\n'
              'the modem while the internet is down?</h3>\n'
              '<p>Often, yes. The modem can display local diagnostics while it’s trying\n'
              'to reconnect to the provider. If you’re using a phone, keep it on the\n'
              'main Wi-Fi. If the modem is rebooting, wait for its lights to settle\n'
              'before trying again.</p>\n'
              '<h3 id="can-i-use-a-spare-ethernet-port-on-my-modem">Can I use a spare\n'
              'Ethernet port on my modem?</h3>\n'
              '<p>Check the model instructions. ARRIS documents a second-port\n'
              'diagnostic procedure for the SB8200 and certain other models. A spare\n'
              'Ethernet socket alone doesn’t guarantee a second internet connection.\n'
              'Your provider controls how many devices can receive internet\n'
              'addresses.</p>\n'
              '<h3 id="what-should-i-tell-my-provider-if-the-page-still-wont-open">What\n'
              'should I tell my provider if the page still won’t open?</h3>\n'
              '<p>Give support the modem model, the address you tried and whether it\n'
              'worked over direct Ethernet. Mention whether the router page opened at\n'
              'the same time. Ask whether your firmware allows local status access and\n'
              'whether support can check the signal history around your outage.</p>\n'
              '<p><em>RouterIPHub independent reference. This guide uses manufacturer\n'
              'support documentation and an example two-device network, not a hands-on\n'
              'hardware test.</em></p>\n'
              '<p><em>Checked against official support documentation. Photos are generated visual guides for the '
              'documented steps; no hands-on device tests or measured results are claimed.</em></p>'},
    {'slug': '192-168-0-1-opens-wrong-router',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'TP-Link and ASUS support documentation',
 'body_only': True,
 'faqs': [('Can two routers both use 192.168.0.1?',
           'Yes, on separate networks. Your home router and a relative’s router can use the same private address. Two '
           'devices sharing one local network need distinct addresses. If one router connects through another in '
           'router mode, check for overlapping address ranges on its WAN (internet) and LAN (home) sides.'),
          ('Why did this start after I changed internet providers?',
           'The new gateway may now use the address you bookmarked for your old router. An access point may also have '
           'received a different address from the new gateway. Find the device in the new gateway’s client list and '
           'update the bookmark once you’ve identified it.'),
          ('Should I reset the router that opens?',
           'Leave it running. If the page belongs to your provider’s gateway, a reset could erase working settings '
           'while leaving the upstairs access point unchanged. If you can’t identify the page, close it and check the '
           'model with the person who installed the equipment.')],
 'url': '/howto/192-168-0-1-opens-wrong-router/',
 'anchor_id': '192-168-0-1-opens-wrong-router',
 'featured': False,
 'badge': 'Router Login',
 'category': 'Network Access',
 'category_key': 'login',
 'meta_title': 'Why Does 192.168.0.1 Open the Wrong Router?',
 'meta_desc': 'See why 192.168.0.1 opens your ISP gateway or another router. Find the right login page when two '
              'routers, an access point or a mesh system share your home.',
 'headline': 'Why Does 192.168.0.1 Open the Wrong Router?',
 'short_title': 'Why Does 192.168.0.1 Open the Wrong Router?',
 'excerpt': 'See why 192.168.0.1 opens your ISP gateway or another router. Find the right login page when two routers, '
            'an access point or a mesh system share your home.',
 'date_published': '2026-12-26',
 'date_modified': '2026-12-26',
 'publish_timestamp': '2026-12-26T05:33:54+00:00',
 'read_time': '6 min read',
 'tags': ['192.168.0.1', 'Access Point', 'ISP Gateway'],
 'image': '/images/howto/isp-router-access-point-ip-addresses.webp',
 'image_alt': 'Home network with an ISP gateway downstairs and wired access point upstairs, labeled with separate '
              'management addresses',
 'inline_hero': True,
 'image_width': 1600,
 'image_height': 900,
 'body_html': '<figure class="guide-figure"><img src="/images/howto/isp-router-access-point-ip-addresses.webp" '
              'alt="Home network with an ISP gateway downstairs and wired access point upstairs, labeled with separate '
              'management addresses" width="1600" height="900" decoding="async" fetchpriority="high"></figure>\n'
              '<p><a href="/ip/192-168-0-1/">192.168.0.1</a> can\n'
              'open your internet provider’s gateway even when you’re connected to\n'
              'Wi-Fi from a different box. If the second router runs in access point\n'
              'mode, the gateway can still be 192.168.0.1 while the upstairs device has\n'
              'its own settings address. Check the current gateway and look up the\n'
              'access point before entering a password.</p>\n'
              '<p>First, check the Wi-Fi name on the device you’re using. If it\n'
              'rejoined an old network after a restart, switch back to the one you\n'
              'meant to manage and open the address in a fresh tab. Do not change\n'
              'network settings solely because the login page is different.</p>\n'
              '<h2 id="why-does-the-downstairs-router-open-on-the-upstairs-wi-fi">Why\n'
              'does the downstairs router open on the upstairs Wi-Fi?</h2>\n'
              '<p>Suppose your internet provider installed a gateway downstairs. You\n'
              'connected a second router upstairs by Ethernet and set it to\n'
              '<strong>Access Point</strong> mode. You join the upstairs Wi-Fi, type\n'
              'the address on the second router’s label and get the provider’s login\n'
              'screen.</p>\n'
              '<p>The upstairs unit provides Wi-Fi while the downstairs gateway sends\n'
              'traffic to the internet. Your phone uses both boxes for the same\n'
              'connection.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Device in this example</th>\n'
              '<th>Current address</th>\n'
              '<th>What opens there</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Downstairs ISP gateway</td>\n'
              '<td><code>192.168.0.1</code></td>\n'
              '<td>The provider’s router settings</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Upstairs access point</td>\n'
              '<td><code>192.168.0.24</code></td>\n'
              '<td>The upstairs unit’s settings, if it supports a browser</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Your phone</td>\n'
              '<td><code>192.168.0.38</code></td>\n'
              '<td>The phone’s own address</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>In this example, moving closer to the upstairs unit won’t change the\n'
              'gateway. To manage the upstairs Wi-Fi, you need the address assigned to\n'
              'that unit. Use the numbers from your own network.</p>\n'
              '<h2 id="find-the-box-you-meant-to-open">Find the box you meant to\n'
              'open</h2>\n'
              '<figure class="guide-figure"><img src="/images/howto/router-connected-device-list-access-point.webp" '
              'alt="Laptop showing a connected-device list next to an access point" width="1600" height="900" '
              'decoding="async" loading="lazy"></figure>\n'
              '<ol type="1">\n'
              '<li><strong>Check the model label.</strong> Write down the model of the\n'
              'device you want to manage. Two boxes from the same manufacturer can have\n'
              'nearly identical login screens.</li>\n'
              '<li><strong>Check the current gateway.</strong> Look for\n'
              '<strong>Router</strong> on an iPhone, <strong>Gateway</strong> on\n'
              'Android or <strong>Default Gateway</strong> in Windows. You can <a href="/find-router-ip/">find the '
              'gateway on your\n'
              'device</a> without changing any settings.</li>\n'
              '<li><strong>Identify the page that opens.</strong> If it belongs to your\n'
              'own provider’s gateway, use the <a href="/isp/">provider’s management\n'
              'instructions</a> to open its device list. Only sign in once you\n'
              'recognize the device.</li>\n'
              '<li><strong>Look for the second unit.</strong> Check <strong>Connected\n'
              'Devices</strong>, <strong>Attached Devices</strong> or <strong>DHCP\n'
              'Clients</strong>. For an already-configured TP-Link access point, <a '
              'href="https://www.tp-link.com/us/support/faq/3622/" rel="nofollow noopener" target="_blank">TP-Link '
              'documents\n'
              'this way of finding its new address</a>. A wired access point may appear\n'
              'under Ethernet even though you use Wi-Fi to connect to it.</li>\n'
              '<li><strong>Open the current management address.</strong> Use the\n'
              'browser scheme or app specified for the model. Stop if an unexpected\n'
              'browser warning appears. Compare the model on the page or in the app\n'
              'with the label. If the names don’t match, leave the settings\n'
              'untouched.</li>\n'
              '</ol>\n'
              '<p>If both boxes have the same model number, compare the full hardware\n'
              'address, also called the MAC address, for the connected interface. An\n'
              'Ethernet port and a Wi-Fi radio can have different addresses. A partial\n'
              'match alone won’t identify the box.</p>\n'
              '<h2 id="what-changes-when-both-boxes-act-as-routers">What changes when\n'
              'both boxes act as routers?</h2>\n'
              '<p>A second router in <strong>Router</strong> mode can create its own\n'
              'network. Suppose the provider’s gateway uses <code>192.168.0.1</code>\n'
              'and your second router uses <a href="/ip/192-168-1-1/">192.168.1.1</a>. A phone\n'
              'on the second router’s Wi-Fi may still reach the provider’s page at the\n'
              'first address.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What you check</th>\n'
              '<th>What you find</th>\n'
              '<th>What to try</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Gateway on the second router’s Wi-Fi</td>\n'
              '<td>It differs from the ISP gateway</td>\n'
              '<td>Open the gateway shown on that Wi-Fi to reach the second\n'
              'router.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Gateway on both Wi-Fi networks</td>\n'
              '<td>It’s the same address</td>\n'
              '<td>Check whether the second unit is set up as an access point or mesh\n'
              'node.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Second unit’s operating mode</td>\n'
              '<td>It’s a mesh satellite</td>\n'
              '<td>Look for that node in the mesh app. It may have no separate sign-in\n'
              'page.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>A matching gateway alone doesn’t prove which mode the equipment uses.\n'
              'Check the mode in the manufacturer’s app or settings. If you want a\n'
              'single home network, review <a href="/howto/two-routers-access-point-mode/">how\n'
              'two routers work in access point mode</a> before changing anything.</p>\n'
              '<h2 id="the-second-router-is-missing-from-the-list">The second router is\n'
              'missing from the list</h2>\n'
              '<p>A DHCP list shows addresses the router has leased. An access point\n'
              'with a manually assigned address may be absent, even while it’s\n'
              'working.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Clue</th>\n'
              '<th>Where to look next</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>You set a fixed address during installation</td>\n'
              '<td>Check your setup notes or saved admin bookmark. Verify the device\n'
              'before signing in.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>The list shows only active wireless clients</td>\n'
              '<td>Switch to all devices and include wired connections.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>The second box is an ASUS access point</td>\n'
              '<td>Check the parent router’s client list or the <a href="https://www.asus.com/us/support/faq/1050844/" '
              'rel="nofollow noopener" target="_blank">ASUS Device\n'
              'Discovery method</a> for that model.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>If the same address alternates between two different login pages,\n'
              'confirm you’re still on the same network. Then check for a duplicate\n'
              'address. Two devices configured to use the same local address can\n'
              'conflict. Confirm the addresses in the devices’ settings or with your\n'
              'installer before changing either one.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="can-two-routers-both-use-19216801">Can two routers both use\n'
              '192.168.0.1?</h3>\n'
              '<p>Yes, on separate networks. Your home router and a relative’s router\n'
              'can use the same private address. Two devices sharing one local network\n'
              'need distinct addresses. If one router connects through another in\n'
              'router mode, check for overlapping address ranges on its WAN (internet)\n'
              'and LAN (home) sides.</p>\n'
              '<h3 id="why-did-this-start-after-i-changed-internet-providers">Why did\n'
              'this start after I changed internet providers?</h3>\n'
              '<p>The new gateway may now use the address you bookmarked for your old\n'
              'router. An access point may also have received a different address from\n'
              'the new gateway. Find the device in the new gateway’s client list and\n'
              'update the bookmark once you’ve identified it.</p>\n'
              '<h3 id="should-i-reset-the-router-that-opens">Should I reset the router\n'
              'that opens?</h3>\n'
              '<p>Leave it running. If the page belongs to your provider’s gateway, a\n'
              'reset could erase working settings while leaving the upstairs access\n'
              'point unchanged. If you can’t identify the page, close it and check the\n'
              'model with the person who installed the equipment.</p>\n'
              '<p><em>Checked against official support documentation. Photos are generated visual guides for the '
              'documented steps; no hands-on device tests or measured results are claimed.</em></p>'},
    {'slug': 'open-192-168-1-1-on-phone',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'Apple and TP-Link support documentation',
 'body_only': True,
 'faqs': [('Can I open 192.168.1.1 if the internet is down?',
           'Yes, if the router is running and has a local web interface. Keep your phone connected to the router’s '
           'Wi-Fi even if it says “No Internet.” An app that signs in through the manufacturer’s servers may still '
           'need internet access.'),
          ('Why won’t the password that connected my phone work?',
           'The Wi-Fi password lets your phone join the network. The admin password controls the router’s settings. If '
           'the screen asks you to create a password, check why some routers have no default admin password before you '
           'try the code printed on the label.'),
          ('Will I lose access if I change the Wi-Fi password from my phone?',
           'The router may disconnect the phone as soon as you save. Before you change the Wi-Fi name or password, '
           'keep the new details handy. Rejoin the network, confirm the checkmark or connected status, then reopen the '
           'router page if you need it.')],
 'url': '/howto/open-192-168-1-1-on-phone/',
 'anchor_id': 'open-192-168-1-1-on-phone',
 'featured': False,
 'badge': 'Router Login',
 'category': 'Network Access',
 'category_key': 'login',
 'meta_title': 'How to Open 192.168.1.1 on Your Phone',
 'meta_desc': 'Open 192.168.1.1 on an iPhone or Android phone. Find your gateway in Wi-Fi settings, open the router '
              'login and fix a browser that shows search results.',
 'headline': 'How to Open 192.168.1.1 on Your Phone',
 'short_title': 'How to Open 192.168.1.1 on Your Phone',
 'excerpt': 'Open 192.168.1.1 on an iPhone or Android phone. Find your gateway in Wi-Fi settings, open the router '
            'login and fix a browser that shows search results.',
 'date_published': '2026-12-26',
 'date_modified': '2026-12-26',
 'publish_timestamp': '2026-12-26T05:33:53+00:00',
 'read_time': '5 min read',
 'tags': ['192.168.1.1', 'iPhone', 'Android'],
 'image': '/images/howto/iphone-router-ip-192-168-1-1.webp',
 'image_alt': 'iPhone Wi-Fi network details with Router set to 192.168.1.1',
 'inline_hero': True,
 'image_width': 1600,
 'image_height': 900,
 'body_html': '<figure class="guide-figure"><img src="/images/howto/iphone-router-ip-192-168-1-1.webp" alt="iPhone '
              'Wi-Fi network details with Router set to 192.168.1.1" width="1600" height="900" decoding="async" '
              'fetchpriority="high"></figure>\n'
              '<p>Connect your phone to your router’s main Wi-Fi and check the\n'
              '<strong>Router</strong> field on iPhone or <strong>Gateway</strong> on\n'
              'Android. If it reads <a href="/ip/192-168-1-1/">192.168.1.1</a>, type\n'
              'that address into Safari or Chrome and tap <strong>Go</strong>. Check\n'
              'that the page belongs to your router before signing in. If it is an\n'
              'app-managed router, use its documented app instead.</p>\n'
              '<h2 id="which-number-should-you-type">Which number should you type?</h2>\n'
              '<p>Your phone’s Wi-Fi details can show several numbers that look almost\n'
              'identical. Compare these fields on a typical home network.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Field</th>\n'
              '<th>Example</th>\n'
              '<th>What it tells you</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>IP Address</td>\n'
              '<td><code>192.168.1.37</code></td>\n'
              '<td>This address belongs to the phone.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Router or Gateway</td>\n'
              '<td><code>192.168.1.1</code></td>\n'
              '<td>Start here to reach the main router.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Subnet Mask</td>\n'
              '<td><code>255.255.255.0</code></td>\n'
              '<td>This describes the local network’s address range.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>If your phone shows <a href="/ip/192-168-0-1/">192.168.0.1</a> as the\n'
              'gateway, enter that address instead. You can leave the phone’s IP\n'
              'settings exactly as they are.</p>\n'
              '<h2 id="open-the-router-page-on-an-iphone">Open the router page on an\n'
              'iPhone</h2>\n'
              '<ol type="1">\n'
              '<li>Open <strong>Settings → Wi-Fi</strong>. Look for a checkmark beside\n'
              'your home network.</li>\n'
              '<li>Tap the circled <strong>i</strong> next to that network and scroll\n'
              'to <strong>IPv4 Address</strong>.</li>\n'
              '<li>Read the number beside <strong>Router</strong>. If it’s\n'
              '<code>192.168.1.1</code>, open a new tab in Safari.</li>\n'
              '<li>Tap the address bar, type <code>192.168.1.1</code> and tap\n'
              '<strong>Go</strong> on the keyboard.</li>\n'
              '</ol>\n'
              '<p>If the router uses a different address, enter the number beside\n'
              '<strong>Router</strong>. You can ignore Safari’s search suggestions\n'
              'while you type.</p>\n'
              '<h2 id="open-the-router-page-on-android">Open the router page on\n'
              'Android</h2>\n'
              '<figure class="guide-figure"><img src="/images/howto/android-wifi-gateway-192-168-1-1.webp" '
              'alt="Android network details showing the gateway address" width="1600" height="900" decoding="async" '
              'loading="lazy"></figure>\n'
              '<p>On a Google Pixel, go to <strong>Settings → Network &amp; internet →\n'
              'Internet</strong>. On other Android phones, start in <strong>Settings →\n'
              'Wi-Fi</strong> or search Settings for “Wi-Fi.”</p>\n'
              '<ol type="1">\n'
              '<li>Tap the gear or details icon beside the connected network.</li>\n'
              '<li>Expand the network details if needed. Look for\n'
              '<strong>Gateway</strong> or <strong>Router</strong>.</li>\n'
              '<li>Open Chrome and enter the gateway address in the address bar. Tap\n'
              'the arrow or <strong>Go</strong>.</li>\n'
              '</ol>\n'
              '<p>These labels vary by phone; see <a href="https://www.tp-link.com/us/support/faq/2392/" rel="nofollow '
              'noopener" target="_blank">TP-Link’s Wi-Fi\n'
              'settings guide</a> for the Router and Gateway fields. Some phones leave\n'
              'the gateway out of this screen. If you only see the phone’s IP address,\n'
              'leave <strong>IP settings</strong> on its current setting. You can <a href="/find-router-ip/">check the '
              'gateway on\n'
              'another device</a> connected to the same Wi-Fi. Changing the last digit\n'
              'of your phone’s address to 1 is a guess.</p>\n'
              '<h2 id="what-appeared-on-your-screen">What appeared on your screen?</h2>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What you see</th>\n'
              '<th>What to do next</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Search results for the IP</td>\n'
              '<td>Retype the address. In <code>192.168.l.1</code>, the lowercase L\n'
              'after the second period should be the number 1.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>A login page for your router</td>\n'
              '<td>Use the router’s admin sign-in. If you’ve never set one, read the\n'
              'prompt before entering a password.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>A different brand or an unexpected security warning</td>\n'
              '<td>Stop. Check your Wi-Fi connection and the web address in the manual\n'
              'for your exact model.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>A timeout or “Site can’t be reached”</td>\n'
              '<td>Stay on the main Wi-Fi and try the same address from a second\n'
              'device.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>If the manual gives a full address such as\n'
              '<code>http://192.168.1.1</code>, enter it exactly as shown. Use HTTPS\n'
              'when the manufacturer specifies it. A search result that asks for your\n'
              'router password isn’t a way into your home network.</p>\n'
              '<h2 id="it-works-on-a-laptop-but-fails-on-my-phone">It works on a laptop\n'
              'but fails on my phone</h2>\n'
              '<p>Start with both screens open. Compare the actual Wi-Fi connections,\n'
              'then compare the gateway addresses. A laptop connected by Ethernet may\n'
              'be on the home network while your phone has joined guest Wi-Fi. If the\n'
              'phone keeps switching to cellular service, turn mobile data off briefly\n'
              'and try again. Apple now calls its Wi-Fi fallback feature <a '
              'href="https://support.apple.com/en-us/127686/" rel="nofollow noopener" target="_blank">Connectivity '
              'Assist</a>\n'
              'on supported software; older versions call it Wi-Fi Assist.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What changes during the test</th>\n'
              '<th>Where to look</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>The gateways differ</td>\n'
              '<td>Rejoin the same home network and read both addresses again.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>The page opens with cellular data off</td>\n'
              '<td>Choose to stay on your home Wi-Fi if prompted. Turn cellular data\n'
              'back on after the test.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Only one browser fails</td>\n'
              '<td>Check the saved address and try a fresh tab in the working\n'
              'browser.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Neither device can open the address</td>\n'
              '<td>Follow the <a href="/howto/why-is-192-168-1-1-not-working/">192.168.1.1\n'
              'browser troubleshooting guide</a>.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>If a personal VPN blocks local devices, check whether it allows local\n'
              'network access. On a work-managed phone, try a personal device you’re\n'
              'authorized to use.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="can-i-open-19216811-if-the-internet-is-down">Can I open\n'
              '192.168.1.1 if the internet is down?</h3>\n'
              '<p>Yes, if the router is running and has a local web interface. Keep\n'
              'your phone connected to the router’s Wi-Fi even if it says “No\n'
              'Internet.” An app that signs in through the manufacturer’s servers may\n'
              'still need internet access.</p>\n'
              '<h3 id="why-wont-the-password-that-connected-my-phone-work">Why won’t\n'
              'the password that connected my phone work?</h3>\n'
              '<p>The Wi-Fi password lets your phone join the network. The admin\n'
              'password controls the router’s settings. If the screen asks you to\n'
              'create a password, check <a href="/howto/no-default-router-admin-password/">why\n'
              'some routers have no default admin password</a> before you try the code\n'
              'printed on the label.</p>\n'
              '<h3 id="will-i-lose-access-if-i-change-the-wi-fi-password-from-my-phone">Will\n'
              'I lose access if I change the Wi-Fi password from my phone?</h3>\n'
              '<p>The router may disconnect the phone as soon as you save. Before you\n'
              '<a href="/howto/change-wifi-password/">change the\n'
              'Wi-Fi name or password</a>, keep the new details handy. Rejoin the\n'
              'network, confirm the checkmark or connected status, then reopen the\n'
              'router page if you need it.</p>\n'
              '<p><em>Checked against official support documentation. Photos are generated visual guides for the '
              'documented steps; no hands-on device tests or measured results are claimed.</em></p>'},
    {'slug': 'roku-wont-connect-hotel-wifi',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'Roku support documentation',
 'body_only': True,
 'faqs': [('Can I set up hotel Wi-Fi without my Roku remote?',
           'Bring the remote that controls your specific Roku player. The mobile remote app normally needs network '
           'connectivity to discover the player, and hotel networks may isolate devices from one another. If you have '
           'already lost access to the hotel network, a compatible physical remote is the safer way to reconnect.'),
          ('Can I use my phone hotspot instead?',
           'Yes, if your Roku supports the hotspot’s Wi-Fi settings and your mobile plan permits tethering. This '
           'avoids the hotel portal but uses your mobile allowance. Check your plan before streaming for hours.'),
          ('Should I factory reset the Roku at the hotel?',
           'Check the network name, hotel sign-in and model compatibility first. Restarting the Roku does not erase '
           'its settings, while a factory reset removes setup and may require activation again. It will not repair '
           'hotel network restrictions or poor broadband.')],
 'url': '/howto/roku-wont-connect-hotel-wifi/',
 'anchor_id': 'roku-wont-connect-hotel-wifi',
 'featured': False,
 'badge': 'Streaming Devices',
 'category': 'Wi-Fi & Devices',
 'category_key': 'wifi',
 'meta_title': 'Roku Won’t Connect to Hotel Wi-Fi? How to Sign In',
 'meta_desc': 'Roku won’t connect to hotel Wi-Fi? Use Hotel & Dorm Connect, complete the hotel sign-in on your phone, '
              'and check the streaming connection before a reset.',
 'headline': 'Roku Won’t Connect to Hotel Wi-Fi? How to Sign In',
 'short_title': 'Roku Won’t Connect to Hotel Wi-Fi? How to Sign In',
 'excerpt': 'Roku won’t connect to hotel Wi-Fi? Use Hotel & Dorm Connect, complete the hotel sign-in on your phone, '
            'and check the streaming connection before a reset.',
 'date_published': '2026-12-25',
 'date_modified': '2026-12-25',
 'publish_timestamp': '2026-12-25T18:44:07+00:00',
 'read_time': '6 min read',
 'tags': ['Roku', 'Hotel Wi-Fi', 'Streaming'],
 'image': '/images/howto/roku-hotel-dorm-connect-tv.webp',
 'image_alt': 'A Roku television in a hotel room displaying the Hotel and Dorm Connect setup option',
 'inline_hero': True,
 'image_width': 1600,
 'image_height': 900,
 'body_html': '<figure class="guide-figure"><img src="/images/howto/roku-hotel-dorm-connect-tv.webp" alt="A Roku '
              'television in a hotel room displaying the Hotel and Dorm Connect setup option" width="1600" '
              'height="900" decoding="async" fetchpriority="high"></figure>\n'
              '<p>If your Roku joins hotel Wi-Fi but cannot reach the internet, the\n'
              'network may require a browser sign-in. On supported devices, Roku’s\n'
              'Hotel &amp; Dorm Connect lets you authenticate using a phone or\n'
              'computer. Start on the Roku and follow the TV’s instructions, then check\n'
              'both network and internet access.</p>\n'
              '<h2 id="does-the-hotel-require-a-separate-sign-in">Does the hotel\n'
              'require a separate sign-in?</h2>\n'
              '<p>Connect your phone to the Wi-Fi name confirmed by the hotel. Switch\n'
              'off mobile data briefly and open a new webpage. If a welcome page\n'
              'appears, verify that it belongs to the hotel before entering your room\n'
              'information or accepting the terms. Restore mobile data after the\n'
              'test.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/roku-hotel-wifi-phone-sign-in.webp" alt="Phone '
              'displaying a hotel Wi-Fi sign-in portal beside a Roku television" width="1600" height="900" '
              'decoding="async" loading="lazy"></figure>\n'
              '<p>A welcome page of this kind is called a captive portal. Joining the\n'
              'Wi-Fi network alone may not give you internet access until you complete\n'
              'the portal’s sign-in.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What you see</th>\n'
              '<th>Where to start</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Phone cannot find the hotel network</td>\n'
              '<td>Check the Wi-Fi name and signal</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Phone joins but opens a welcome page</td>\n'
              '<td>Complete hotel authentication</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Phone can browse, Roku cannot</td>\n'
              '<td>Check Hotel &amp; Dorm Connect and Roku setup</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Roku connects but streaming stalls</td>\n'
              '<td>Check the connection result and available speed</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>If the hotel network fails on your phone too, ask the hotel about the\n'
              'connection. Resetting the Roku will not fix a hotel-wide outage.</p>\n'
              '<h2 id="connect-roku-using-hotel--dorm-connect">Connect Roku using Hotel\n'
              '&amp; Dorm Connect</h2>\n'
              '<p>Check that your Roku model supports the feature in the compatibility\n'
              'information linked from Roku’s <a '
              'href="https://support.roku.com/en-us/article/how-do-i-use-hotel-dorm-connect-to-connect-to-the-internet" '
              'rel="nofollow noopener" target="_blank">Hotel\n'
              '&amp; Dorm Connect instructions</a>. Roku recommends travelling with an\n'
              'activated device, its power adapter and a compatible remote. Check for\n'
              'software updates at home before leaving.</p>\n'
              '<ol type="1">\n'
              '<li>Press Home on your Roku remote and open <strong>Settings →\n'
              'Network</strong>.</li>\n'
              '<li>Choose the wireless setup option (the wording may vary by Roku\n'
              'model).</li>\n'
              '<li>Select the hotel’s Wi-Fi name. Rescan if it is missing.</li>\n'
              '<li>When Roku displays the hotel or college dorm option, select it.</li>\n'
              '<li>Complete the remaining sign-in instructions on the television using\n'
              'your phone or computer. If the TV directs you to a temporary wireless\n'
              'network for setup, use the network and sign-in details shown by your own\n'
              'Roku.</li>\n'
              '<li>After Roku returns to the Network menu, confirm the hotel network\n'
              'name is displayed and its status is Connected.</li>\n'
              '</ol>\n'
              '<p>You have only a few minutes to authenticate. If setup expires, select\n'
              'Try again with your room or sign-in information ready. A successful\n'
              'sign-in on your phone before starting Roku does not prove the Roku\n'
              'itself has been authorized.</p>\n'
              '<h2 id="what-if-the-hotel-or-dorm-option-doesnt-appear">What if the\n'
              "hotel or dorm option doesn't appear?</h2>\n"
              '<p>The Roku needs to detect and join the hotel network before you see\n'
              'the hotel sign-in option. A missing option can also happen if your model\n'
              'lacks support or the network does not require a browser portal.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Situation</th>\n'
              '<th>Next action</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Hotel Wi-Fi name missing</td>\n'
              '<td>Rescan; check the network name with staff</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Roku joins but sign-in times out</td>\n'
              '<td>Retry authentication with phone and room details ready</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Hotel rejects Roku sign-in</td>\n'
              '<td>Ask reception about portal support and device registration\n'
              'limits</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              "<td>Roku reports Connected but apps won't load</td>\n"
              '<td>Run Check connection and ask about service restrictions</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              "<p>Do not change the hotel's network settings or attempt to work around\n"
              'its access controls. If staff need to register the device, use their\n'
              'approved process. If you brought an unactivated Roku, you may need an\n'
              'alternate internet connection to complete its initial setup.</p>\n'
              '<p>If you have a personal travel router, use it only where the hotel\n'
              'permits it. Our <a href="/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/">Beryl\n'
              'AX hotel Wi-Fi troubleshooting guide</a> covers a separate travel-router\n'
              'login issue.</p>\n'
              '<h2 id="roku-says-connected-can-you-actually-stream">Roku says\n'
              'Connected. Can you actually stream?</h2>\n'
              '<p>Run <strong>Settings → Network → Check connection</strong>. Roku\n'
              'tests the wireless and internet connections separately. You can find the\n'
              'most recent results in Network → About, including signal quality and\n'
              'download speed when reported.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Test result</th>\n'
              '<th>What to do</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Wireless connection fails</td>\n'
              '<td>Reconnect to the hotel Wi-Fi</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Wireless works, internet fails</td>\n'
              '<td>Retry hotel authentication or contact staff</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Both pass, one app fails</td>\n'
              '<td>Check the streaming service and its regional availability</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Both pass, several apps buffer</td>\n'
              '<td>Try a second device on the same network or a less demanding\n'
              'stream</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>Roku’s <a href="https://support.roku.com/article/check-your-network-connection" rel="nofollow '
              'noopener" target="_blank">connection\n'
              'test guide</a> gives typical download speeds of 3 Mbps for SD, 5 Mbps\n'
              'for HD and at least 25 Mbps for 4K. These are general figures, not a\n'
              'guarantee for a specific app or a shared hotel connection. If all apps\n'
              'pause, compare with another device as described in our <a '
              'href="/howto/iptv-keeps-buffering/">streaming\n'
              'buffering guide</a>.</p>\n'
              '<p>If the connection expires again later, check whether the hotel\n'
              'session has ended and repeat the official sign-in process. If your\n'
              'device becomes stuck during authentication, try Settings → System →\n'
              'Power → System restart (skip Power if that submenu is absent). This\n'
              'restarts the Roku without erasing its setup. Avoid a factory reset\n'
              'unless normal troubleshooting has failed and you are prepared to\n'
              'activate the Roku again.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="can-i-set-up-hotel-wi-fi-without-my-roku-remote">Can I set up\n'
              'hotel Wi-Fi without my Roku remote?</h3>\n'
              '<p>Bring the remote that controls your specific Roku player. The mobile\n'
              'remote app normally needs network connectivity to discover the player,\n'
              'and hotel networks may isolate devices from one another. If you have\n'
              'already lost access to the hotel network, a compatible physical remote\n'
              'is the safer way to reconnect.</p>\n'
              '<h3 id="can-i-use-my-phone-hotspot-instead">Can I use my phone hotspot\n'
              'instead?</h3>\n'
              '<p>Yes, if your Roku supports the hotspot’s Wi-Fi settings and your\n'
              'mobile plan permits tethering. This avoids the hotel portal but uses\n'
              'your mobile allowance. Check your plan before streaming for hours.</p>\n'
              '<h3 id="should-i-factory-reset-the-roku-at-the-hotel">Should I factory\n'
              'reset the Roku at the hotel?</h3>\n'
              '<p>Check the network name, hotel sign-in and model compatibility first.\n'
              'Restarting the Roku does not erase its settings, while a factory reset\n'
              'removes setup and may require activation again. It will not repair hotel\n'
              'network restrictions or poor broadband.</p>\n'
              '<p><em>Checked against official support documentation. Photos are generated visual guides for the '
              'documented steps; no hands-on device tests or measured results are claimed.</em></p>'},
    {'slug': 'travel-esim-connected-no-internet',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'Apple, Google, Samsung and eSIM provider documentation',
 'body_only': True,
 'faqs': [('Should I delete and reinstall my eSIM?',
           'No, not as an ordinary troubleshooting step. Apple advises against erasing an eSIM unless directed by the '
           'carrier. Keep the plan installed until the provider confirms how to reconnect or obtain a replacement. '
           'Erasing it can leave you without access to your paid plan.'),
          ('Why does my eSIM work on my phone but not on a laptop hotspot?',
           'Tethering can be subject to specific plan restrictions. First establish that the phone can browse using '
           'the travel eSIM. Then check whether tethering is included in your plan and follow your phone '
           "manufacturer's hotspot instructions."),
          ('Can I keep my regular number while using a travel eSIM?',
           'Supported dual-SIM devices can keep your home SIM enabled alongside the travel plan. Set the travel plan '
           "as the data line and check your home carrier's charges for calls, texts and roaming. If your home number "
           'is not needed abroad, you can turn its line off temporarily instead of removing it.')],
 'url': '/howto/travel-esim-connected-no-internet/',
 'anchor_id': 'travel-esim-connected-no-internet',
 'featured': False,
 'badge': 'Mobile Connectivity',
 'category': 'Wi-Fi & Devices',
 'category_key': 'wifi',
 'meta_title': 'Travel eSIM Connected but No Internet? Check Data Settings',
 'meta_desc': 'Travel eSIM shows signal but pages won’t load? Check the active data SIM, roaming and plan settings on '
              'iPhone or Android without deleting your eSIM.',
 'headline': 'Travel eSIM Connected but No Internet? Check Data Settings',
 'short_title': 'Travel eSIM Connected but No Internet? Check Data Settings',
 'excerpt': 'Travel eSIM shows signal but pages won’t load? Check the active data SIM, roaming and plan settings on '
            'iPhone or Android without deleting your eSIM.',
 'date_published': '2026-12-25',
 'date_modified': '2026-12-25',
 'publish_timestamp': '2026-12-25T18:23:51+00:00',
 'read_time': '6 min read',
 'tags': ['Travel eSIM', 'iPhone', 'Android'],
 'image': '/images/howto/travel-esim-mobile-data-check.webp',
 'image_alt': "Traveler checking a phone's mobile data line at an airport",
 'inline_hero': True,
 'image_width': 1600,
 'image_height': 900,
 'body_html': '<p>If your travel eSIM shows a carrier name or signal bars but websites\n'
              'won’t load, confirm the travel line is active and selected for mobile\n'
              'data. Check its plan status, roaming requirements and network settings\n'
              'using the provider’s instructions. Keep the eSIM installed while you\n'
              'troubleshoot.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/travel-esim-mobile-data-check.webp" alt="Traveler '
              'checking a phone\'s mobile data line at an airport" width="1600" height="900" decoding="async" '
              'fetchpriority="high"></figure>\n'
              '<h2 id="first-confirm-that-your-travel-plan-is-ready">First, confirm\n'
              'that your travel plan is ready</h2>\n'
              '<p>Find trusted Wi-Fi so you can open your eSIM provider’s app or\n'
              'instructions. Check that your current country is covered, the plan is\n'
              'active and its data allowance has not expired or been used up. Some\n'
              'plans activate when they first connect to a supported network; others\n'
              'have different start conditions.</p>\n'
              '<p>Signal bars can indicate that a SIM has registered on a network. On a\n'
              'dual-SIM phone, they may even belong to your home SIM. They do not tell\n'
              'you which plan is supplying internet access.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What you see</th>\n'
              '<th>What to check</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Travel eSIM is enabled but data uses home SIM</td>\n'
              '<td>The selected cellular data line and automatic SIM switching</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Travel line shows No Service</td>\n'
              '<td>Coverage, activation and compatible partner network</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Travel line shows LTE or 5G but websites fail</td>\n'
              '<td>Plan balance, roaming and provider settings</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Websites work but calls to home number fail</td>\n'
              '<td>Voice support and home line settings</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>A data-only eSIM may not provide a local telephone number, ordinary\n'
              'calls or SMS. If the travel eSIM never appeared in settings, check\n'
              'installation and device compatibility with the provider first. On an\n'
              'iPhone, Settings → General → About should show No SIM Restrictions next\n'
              'to Carrier Lock if it is unlocked.</p>\n'
              '<h2 id="select-your-travel-esim-for-mobile-data">Select your travel eSIM\n'
              'for mobile data</h2>\n'
              '<p>On an iPhone, open Settings → Cellular or Mobile Data, depending on\n'
              'the region. Select the travel line, then check that <strong>Turn On This\n'
              'Line</strong> is enabled. Go back to the cellular settings, open\n'
              "Cellular Data or Mobile Data and choose your travel eSIM. Apple's <a "
              'href="https://support.apple.com/en-in/118227" rel="nofollow noopener" target="_blank">travel eSIM '
              'guide</a>\n'
              'explains the line choices, including newer travel setup prompts.</p>\n'
              '<p>Turn off Allow Cellular Data Switching if you do not want the phone\n'
              'to automatically use the other line for data. Keeping the home SIM\n'
              'active may still incur charges for calls, voicemail or texts, depending\n'
              'on your carrier. Check its roaming rates.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Android device</th>\n'
              '<th>Where to check the data line</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Google Pixel</td>\n'
              '<td>Settings → Network &amp; internet → SIMs → Mobile data</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Samsung Galaxy</td>\n'
              '<td>Settings → Connections → SIM manager → Mobile data (or preferred SIM\n'
              'settings)</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>On Android, confirm the eSIM is enabled, mobile data is on, and the\n'
              'travel line is selected for data. Turn off automatic data switching,\n'
              'where available. On some Pixel models data can follow the line used for\n'
              'a call, so make the connection test while you are not on a call. Menu\n'
              'names and available controls depend on the device and carrier. <a '
              'href="https://support.google.com/pixelphone/answer/9449293" rel="nofollow noopener" '
              'target="_blank">Google’s\n'
              'Pixel dual-SIM instructions</a> cover these options.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/travel-esim-select-mobile-data-line.webp" alt="Two '
              'phones showing simplified home and travel mobile data line choices" width="1600" height="900" '
              'decoding="async" loading="lazy"></figure>\n'
              '<h2 id="check-roaming-and-apn-for-the-travel-line">Check roaming and APN\n'
              'for the travel line</h2>\n'
              '<p>Many international eSIM plans connect through a destination network\n'
              'partner. Follow the instructions for your specific package about whether\n'
              'Data Roaming should be enabled. Do not assume every travel eSIM needs\n'
              'the same setting.</p>\n'
              '<p>Keep data roaming off for the home line if you want to avoid using\n'
              'its roaming data. Some Android devices have a single roaming control\n'
              'rather than one per SIM. If yours does, consider temporarily disabling\n'
              'the home SIM before enabling travel-plan roaming, provided you can\n'
              'manage without incoming calls or verification texts on that number. Do\n'
              'not delete either plan.</p>\n'
              '<p>If your provider instructs you to set an APN (Access Point Name), use\n'
              'its exact documented values for the travel eSIM. On supported iPhones,\n'
              'the APN screen may be called Cellular Data Network or Mobile Data\n'
              'Network; on Android, look for Access Point Names in the selected mobile\n'
              "network's settings. If the fields are missing or locked, ask the\n"
              'provider. Never copy APN values from an unrelated carrier.</p>\n'
              '<h2 id="run-a-short-cellular-only-test">Run a short cellular-only\n'
              'test</h2>\n'
              '<ol type="1">\n'
              '<li>Check that the travel plan is selected for mobile data and that your\n'
              'home line is not being used for data.</li>\n'
              '<li>Turn off Wi-Fi temporarily.</li>\n'
              '<li>Open a new webpage in the phone’s browser. If one website fails,\n'
              'check another.</li>\n'
              '<li>Note whether the page loads and whether the travel line indicates\n'
              'LTE, 4G or 5G.</li>\n'
              '<li>Turn trusted Wi-Fi back on when you finish.</li>\n'
              '</ol>\n'
              '<p>If two unrelated websites load, the phone can reach the internet over\n'
              "cellular. If only one app fails, investigate that app's connection\n"
              'settings rather than resetting the eSIM.</p>\n'
              '<h3 id="if-the-travel-line-still-has-no-service-or-data">If the travel\n'
              'line still has no service or data</h3>\n'
              '<p>Move to a spot where the provider says it has coverage. Try briefly\n'
              'turning Airplane Mode on, then turning it off, or restarting the phone,\n'
              'then repeat the cellular test. If automatic network selection fails,\n'
              'choose a partner network manually only if your provider lists it, and\n'
              'restore the recommended selection afterward.</p>\n'
              '<p>On a dual-SIM phone, do not enable data roaming for the home line as\n'
              'a way to solve the fault on the travel line. If you are relying on hotel\n'
              'internet while you wait for help, our <a '
              'href="/howto/wifi-connected-no-internet-android-iphone/">Wi-Fi\n'
              'connected but no internet guide</a> covers faults with the Wi-Fi\n'
              'connection itself.</p>\n'
              '<p>If the package is active but the problem persists, record the phone\n'
              'model, approximate location, travel plan, carrier name, signal indicator\n'
              'and error message. Contact the eSIM provider over Wi-Fi and share the\n'
              'details privately through its official support channel. Keep activation\n'
              'QR codes, phone identifiers and account information out of public\n'
              'posts.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="should-i-delete-and-reinstall-my-esim">Should I delete and\n'
              'reinstall my eSIM?</h3>\n'
              '<p>No, not as an ordinary troubleshooting step. Apple advises against\n'
              'erasing an eSIM unless directed by the carrier. Keep the plan installed\n'
              'until the provider confirms how to reconnect or obtain a replacement.\n'
              'Erasing it can leave you without access to your paid plan.</p>\n'
              '<h3 id="why-does-my-esim-work-on-my-phone-but-not-on-a-laptop-hotspot">Why\n'
              'does my eSIM work on my phone but not on a laptop hotspot?</h3>\n'
              '<p>Tethering can be subject to specific plan restrictions. First\n'
              'establish that the phone can browse using the travel eSIM. Then check\n'
              'whether tethering is included in your plan and follow your phone\n'
              "manufacturer's hotspot instructions.</p>\n"
              '<h3 id="can-i-keep-my-regular-number-while-using-a-travel-esim">Can I\n'
              'keep my regular number while using a travel eSIM?</h3>\n'
              '<p>Supported dual-SIM devices can keep your home SIM enabled alongside\n'
              'the travel plan. Set the travel plan as the data line and check your\n'
              "home carrier's charges for calls, texts and roaming. If your home number\n"
              'is not needed abroad, you can turn its line off temporarily instead of\n'
              'removing it.</p>\n'
              '<p><em>Checked against official support documentation. Photos are generated visual guides for the '
              'documented steps; no hands-on device tests or measured results are claimed.</em></p>'},
    {'slug': 'android-hotspot-connected-no-internet',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'Google, Samsung and Microsoft support documentation',
 'body_only': True,
 'faqs': [('Why does the hotspot work on 4G but not 5G?',
           "The hotspot can only share a working upstream connection. Compare the phone's browsing at the same "
           'location in each connection mode if your device and carrier permit a choice. If only tethering fails on '
           'one mode, ask the carrier about plan support. Restore the previous network preference after the test.'),
          ('Do I need to change the hotspot password?',
           'Only if the connecting device has the wrong saved password or you need to secure the hotspot. A successful '
           'Wi-Fi connection followed by no internet usually needs another check. Keep password protection enabled.'),
          ('Will changing the hotspot frequency fix no internet?',
           'A different Wi-Fi band may help if the laptop cannot discover or reliably connect to the hotspot. If the '
           "phone itself cannot open webpages over cellular data, changing the hotspot band won't restore cellular "
           'service.'),
          ("Is a Wi-Fi connection always shared through a phone's hotspot?",
           'Some Android models, including supported Pixels and Galaxy devices, can share another Wi-Fi connection. '
           'Menu availability varies. To check whether cellular tethering works on your phone, switch off its Wi-Fi '
           "first as above. If you're trying to share an existing Wi-Fi connection instead, use the phone maker's "
           'instructions for that specific mode.')],
 'url': '/howto/android-hotspot-connected-no-internet/',
 'anchor_id': 'android-hotspot-connected-no-internet',
 'featured': False,
 'badge': 'Wi-Fi Troubleshooting',
 'category': 'Wi-Fi & Devices',
 'category_key': 'wifi',
 'meta_title': 'Android Hotspot Connected but No Internet? Check Mobile Data',
 'meta_desc': 'Your laptop joins an Android hotspot but websites fail? Check mobile data on the phone, tethering '
              'restrictions and the hotspot connection before a reset.',
 'headline': 'Android Hotspot Connected but No Internet? Check Mobile Data',
 'short_title': 'Android Hotspot Connected but No Internet? Check Mobile Data',
 'excerpt': 'Your laptop joins an Android hotspot but websites fail? Check mobile data on the phone, tethering '
            'restrictions and the hotspot connection before a reset.',
 'date_published': '2026-12-25',
 'date_modified': '2026-12-25',
 'publish_timestamp': '2026-12-25T18:23:49+00:00',
 'read_time': '5 min read',
 'tags': ['Android', 'Hotspot', 'Mobile Data'],
 'image': '/images/howto/android-hotspot-connected-no-internet.webp',
 'image_alt': 'Android phone beside a Windows 11 laptop with the wireless network list open',
 'inline_hero': True,
 'image_width': 1600,
 'image_height': 900,
 'body_html': '<p>If your laptop connects to an Android hotspot but cannot load\n'
              'websites, turn off Wi-Fi on the Android phone and open a new webpage\n'
              'using mobile data. If the phone cannot get online either, fix its\n'
              'cellular connection first. If it can, investigate tethering.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/android-hotspot-connected-no-internet.webp" '
              'alt="Android phone beside a Windows 11 laptop with the wireless network list open" width="1600" '
              'height="900" decoding="async" fetchpriority="high"></figure>\n'
              '<h2 id="check-the-phone-before-changing-the-laptop">Check the phone\n'
              'before changing the laptop</h2>\n'
              "<p>Keep mobile data on and turn off the phone's Wi-Fi. We're testing\n"
              'cellular sharing, not the Wi-Fi sharing option available on some Android\n'
              'models. If your phone is roaming, check that your plan permits data use\n'
              'before continuing.</p>\n'
              "<p>Open two unrelated websites you haven't recently visited. On a\n"
              'dual-SIM phone, confirm which line is selected for mobile data. Check\n'
              "your carrier's app for any remaining allowance or service issue. If the\n"
              'phone struggles on other Wi-Fi networks too, compare its behavior using\n'
              'our <a href="/howto/wifi-connected-no-internet-android-iphone/">mobile\n'
              'connection checks</a>.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Test result</th>\n'
              '<th>What to check next</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Phone and laptop both fail</td>\n'
              '<td>Cellular service, selected SIM or mobile data</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Phone works, all hotspot clients fail</td>\n'
              '<td>Hotspot settings and tethering plan</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Phone and another client work, laptop fails</td>\n'
              '<td>Laptop connection settings</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Laptop cannot see the hotspot at all</td>\n'
              '<td>Hotspot visibility and supported Wi-Fi band</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>Avoid changing DNS or resetting Windows when the phone itself cannot\n'
              "browse. Re-enable the phone's Wi-Fi when you finish testing cellular\n"
              'service.</p>\n'
              '<h2 id="check-whether-tethering-is-permitted">Check whether tethering is\n'
              'permitted</h2>\n'
              '<p>The hotspot controls vary by manufacturer. For two common Android\n'
              'families, start here:</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Phone</th>\n'
              '<th>Hotspot settings</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Google Pixel</td>\n'
              '<td>Settings → Network &amp; internet → Hotspot &amp; tethering → Wi-Fi\n'
              'hotspot</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Samsung Galaxy</td>\n'
              '<td>Settings → Connections → Mobile Hotspot and Tethering → Mobile\n'
              'Hotspot</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>Google\'s <a href="https://support.google.com/pixelphone/answer/2812516?hl=en" rel="nofollow '
              'noopener" target="_blank">Pixel\n'
              'tethering instructions</a> require Data Saver to be off when using a\n'
              "Wi-Fi hotspot. If you're testing on a Pixel with Data Saver enabled,\n"
              "turn it off temporarily and restore it when you've finished\n"
              'tethering.</p>\n'
              '<p>Confirm that the hotspot is on after switching off Wi-Fi, with the\n'
              'expected network name and a password. On the laptop, disconnect,\n'
              'reconnect to that hotspot and try loading a new page. If your hotspot\n'
              'turns itself off when idle, check its automatic shutoff setting where\n'
              'available.</p>\n'
              '<p>Mobile data and tethering allowances can differ. In fact, <a '
              'href="https://www.samsung.com/us/support/troubleshoot/TSG10013009/" rel="nofollow noopener" '
              'target="_blank">Samsung\'s\n'
              'hotspot troubleshooting guide</a> notes that devices can still join the\n'
              'hotspot after a tethering allowance is exhausted without gaining\n'
              'internet access. Check the plan details with your carrier if every\n'
              'connected device still fails, even when the phone can browse. Avoid\n'
              'modifying APN settings or purchasing more data until you know what your\n'
              'current plan covers.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/android-pixel-wifi-hotspot-settings.webp" '
              'alt="Pixel phone displaying its Wi-Fi hotspot controls" width="1600" height="900" decoding="async" '
              'loading="lazy"></figure>\n'
              '<h2 id="compare-another-connection-to-the-same-phone">Compare another\n'
              'connection to the same phone</h2>\n'
              '<p>Try a second laptop or tablet if you have one. Disable mobile data on\n'
              "that second device (if equipped) while testing so it can't fall back to\n"
              'its own service. Restore the setting afterward.</p>\n'
              '<p>If your phone and computer support USB tethering, test that\n'
              'connection with a data-capable USB cable. On Pixel, connect the phone\n'
              'and enable <strong>USB tethering</strong> under Hotspot &amp; tethering.\n'
              "Google says Android USB tethering isn't supported on Mac computers.</p>\n"
              '<p>On a compatible laptop, briefly disconnect other networks if needed\n'
              "to make sure the USB connection is the one you're testing.</p>\n"
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Comparison</th>\n'
              '<th>What it suggests</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>USB tethering works, Wi-Fi hotspot does not</td>\n'
              '<td>Investigate Wi-Fi hotspot and client settings</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Neither tethering method works, phone browsing works</td>\n'
              '<td>Check carrier policy and phone configuration</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Another laptop works over Wi-Fi</td>\n'
              '<td>Focus on the original client</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<figure class="guide-figure"><img src="/images/howto/android-usb-tethering-laptop.webp" alt="Android '
              'phone connected with a USB cable to a Windows laptop" width="1600" height="900" decoding="async" '
              'loading="lazy"></figure>\n'
              '<h2 id="when-only-the-windows-laptop-fails">When only the Windows laptop\n'
              'fails</h2>\n'
              '<p>In Windows 11, open <strong>Settings → Network &amp; internet → Wi-Fi\n'
              '→ Manage known networks</strong>. Choose <strong>Forget</strong> for the\n'
              'saved hotspot if you know its current password. Reconnect and test two\n'
              'unrelated websites.</p>\n'
              "<p>If Windows shows No internet but those websites are working, don't\n"
              'treat the status icon alone as proof of an outage. If neither site\n'
              'opens, use our <a href="/howto/wifi-connected-no-internet-windows/">Windows\n'
              'Wi-Fi troubleshooting guide</a> to see whether the computer obtained a\n'
              'usable network address. A workplace VPN or managed network policy may\n'
              'also affect access. Consult your IT administrator before changing those\n'
              'settings.</p>\n'
              "<p>If all clients fail and the phone's mobile data works, note the\n"
              'carrier, selected SIM, phone model, test times and whether USB tethering\n'
              'worked before asking your carrier for help. This gives support more to\n'
              'investigate than a hotspot icon.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="why-does-the-hotspot-work-on-4g-but-not-5g">Why does the hotspot\n'
              'work on 4G but not 5G?</h3>\n'
              '<p>The hotspot can only share a working upstream connection. Compare the\n'
              "phone's browsing at the same location in each connection mode if your\n"
              'device and carrier permit a choice. If only tethering fails on one mode,\n'
              'ask the carrier about plan support. Restore the previous network\n'
              'preference after the test.</p>\n'
              '<h3 id="do-i-need-to-change-the-hotspot-password">Do I need to change\n'
              'the hotspot password?</h3>\n'
              '<p>Only if the connecting device has the wrong saved password or you\n'
              'need to secure the hotspot. A successful Wi-Fi connection followed by no\n'
              'internet usually needs another check. Keep password protection\n'
              'enabled.</p>\n'
              '<h3 id="will-changing-the-hotspot-frequency-fix-no-internet">Will\n'
              'changing the hotspot frequency fix no internet?</h3>\n'
              '<p>A different Wi-Fi band may help if the laptop cannot discover or\n'
              'reliably connect to the hotspot. If the phone itself cannot open\n'
              "webpages over cellular data, changing the hotspot band won't restore\n"
              'cellular service.</p>\n'
              '<h3 id="is-a-wi-fi-connection-always-shared-through-a-phones-hotspot">Is\n'
              "a Wi-Fi connection always shared through a phone's hotspot?</h3>\n"
              '<p>Some Android models, including supported Pixels and Galaxy devices,\n'
              'can share another Wi-Fi connection. Menu availability varies. To check\n'
              'whether cellular tethering works on your phone, switch off its Wi-Fi\n'
              "first as above. If you're trying to share an existing Wi-Fi connection\n"
              "instead, use the phone maker's instructions for that specific mode.</p>\n"
              '<p><em>Checked against official support documentation. Photos are generated visual guides for the '
              'documented steps; no hands-on device tests or measured results are claimed.</em></p>'},
    {'slug': 'kindle-wont-connect-to-wifi',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'Amazon Kindle support documentation',
 'body_only': True,
 'faqs': [('Do I need to switch my whole router to 2.4 GHz?',
           'Usually no. Keep newer devices on their current network and, if your router supports it, add a secured, '
           'compatible connection for the reader. A separate network also gives you a way to test the Kindle without '
           'disturbing other devices.'),
          ('Can I connect my Kindle to a mesh system?',
           'Yes, provided the reader and mesh network support compatible wireless settings. Test near the main router '
           'or a mesh node first. If it only works close to a node, check Wi-Fi coverage where you normally read.'),
          ('Should I factory reset my Kindle?',
           'Do not factory reset or deregister a model released in 2012 or earlier. For supported models, try a '
           'restart, another compatible connection and a software check first. A factory reset removes downloads, '
           'personal data and unsynced content, and requires registering the reader again. Contact Amazon if the fault '
           'persists.')],
 'url': '/howto/kindle-wont-connect-to-wifi/',
 'anchor_id': 'kindle-wont-connect-to-wifi',
 'featured': False,
 'badge': 'Wi-Fi Troubleshooting',
 'category': 'Wi-Fi & Devices',
 'category_key': 'wifi',
 'meta_title': 'Kindle Won’t Connect to Wi-Fi? Check These Settings',
 'meta_desc': 'Kindle won’t join Wi-Fi or find your network? Check Wi-Fi bands, passwords, security settings and '
              'Kindle support before considering a factory reset.',
 'headline': 'Kindle Won’t Connect to Wi-Fi? Check These Settings',
 'short_title': 'Kindle Won’t Connect to Wi-Fi? Check These Settings',
 'excerpt': 'Kindle won’t join Wi-Fi or find your network? Check Wi-Fi bands, passwords, security settings and Kindle '
            'support before considering a factory reset.',
 'date_published': '2026-12-25',
 'date_modified': '2026-12-25',
 'publish_timestamp': '2026-12-25T18:23:48+00:00',
 'read_time': '6 min read',
 'tags': ['Kindle', 'Wi-Fi', 'E-reader'],
 'image': '/images/howto/kindle-wifi-network-troubleshooting.webp',
 'image_alt': 'Kindle-style e-reader showing a Wi-Fi network list near a home router',
 'inline_hero': True,
 'image_width': 1600,
 'image_height': 900,
 'body_html': '<p>If your Kindle cannot see your Wi-Fi network, check its model and try\n'
              'a secured 2.4 GHz connection. Amazon says older readers released before\n'
              '2021 do not support 5 GHz or WPA3. If the Kindle joins Wi-Fi but books\n'
              'still won’t download, check internet access and device support\n'
              'separately.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/kindle-wifi-network-troubleshooting.webp" '
              'alt="Kindle-style e-reader showing a Wi-Fi network list near a home router" width="1600" height="900" '
              'decoding="async" fetchpriority="high"></figure>\n'
              '<h2 id="does-your-home-network-appear-on-the-kindle">Does your home\n'
              'network appear on the Kindle?</h2>\n'
              '<p>Start close to the router. From the home screen, swipe down to Quick\n'
              'Actions or open Menu, depending on the model. Go to Settings or All\n'
              'Settings → Wi-Fi &amp; Bluetooth or Wireless → Wi-Fi Networks. Make sure\n'
              'Airplane Mode is off.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What you see</th>\n'
              '<th>First check</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Home network missing</td>\n'
              '<td>Supported Wi-Fi band and whether the network name is hidden</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              "<td>Network appears but won't connect</td>\n"
              '<td>Correct Wi-Fi password and supported security mode</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              "<td>Connected to Wi-Fi, books won't download</td>\n"
              '<td>Internet access, Kindle model and Amazon account</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Hotel Wi-Fi requests another sign-in</td>\n'
              "<td>The hotel's welcome page</td>\n"
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>Compare the Kindle’s list with Wi-Fi names visible on your phone\n'
              'while standing in the same spot. If the router deliberately hides its\n'
              'Wi-Fi name, select Other in the Kindle’s network list, if available.\n'
              'Enter the exact network name and Wi-Fi key.</p>\n'
              '<p>If the network is visible but the password keeps failing, check that\n'
              "you are entering the wireless network password rather than your router's\n"
              'administrator password. If the Kindle has a saved network with an old\n'
              'password, forget that network and reconnect.</p>\n'
              '<h2 id="check-your-kindle-model-before-changing-the-router">Check your\n'
              'Kindle model before changing the router</h2>\n'
              '<p>Amazon’s <a href="https://digprjsurvey.amazon.com/csad/help/node/G5HYWUVWRXFSCH7E" rel="nofollow '
              'noopener" target="_blank">Kindle\n'
              'Wi-Fi troubleshooting guide</a> describes these compatibility limits for\n'
              'Kindle e-readers. Check your own model before changing your other\n'
              "devices' settings.</p>\n"
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Wi-Fi setting</th>\n'
              '<th>What to consider</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>2.4 GHz</td>\n'
              '<td>A useful starting point for older Wi-Fi-capable Kindles</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>5 GHz</td>\n'
              '<td>Amazon excludes models released before 2021; check your newer\n'
              "model's support</td>\n"
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>6 GHz</td>\n'
              '<td>Amazon says Kindle e-readers do not support this band</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>WPA3-only</td>\n'
              '<td>Amazon excludes WPA3 on models released before 2021</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>If your router supports an extra compatible network, use it for the\n'
              "Kindle and leave your main network's security unchanged. For a model\n"
              'that supports it, WPA2-AES with a strong password is a reasonable\n'
              'compatibility choice. Avoid WEP, open networks and disabling\n'
              'encryption.</p>\n'
              '<p>Use our <a href="/howto/access-my-router-settings-page/">router\n'
              'settings guide</a> to find the wireless configuration. One network name\n'
              'can cover more than one frequency band, so do not assume you are using\n'
              '2.4 GHz just because it is the only name shown. If your router allows a\n'
              'separate 2.4 GHz network, try it without replacing the main network.</p>\n'
              '<h2 id="try-another-network-to-narrow-down-the-fault">Try another\n'
              'network to narrow down the fault</h2>\n'
              '<p>If your phone can provide a secured 2.4 GHz hotspot, turn it on\n'
              'briefly with a strong password. Kindle downloads will consume mobile\n'
              'data if the hotspot uses your cellular plan.</p>\n'
              '<ol type="1">\n'
              "<li>Find the hotspot's Wi-Fi name in the Kindle's network list.</li>\n"
              '<li>Enter its password.</li>\n'
              '<li>Verify that the reader says it is connected. On a model that still\n'
              'supports Amazon services, try a sync.</li>\n'
              '<li>Turn the hotspot off when finished.</li>\n'
              '</ol>\n'
              '<p>If the Kindle works there but fails on your home network, investigate\n'
              'your home Wi-Fi settings. If it fails on two known-working compatible\n'
              'networks, restart the reader and check its software.</p>\n'
              '<p>You can compare the installed version with Amazon’s <a '
              'href="https://digprjsurvey.amazon.com/csad/help/node/GKMQC26VQQMM8XSW" rel="nofollow noopener" '
              'target="_blank">Kindle\n'
              'software update list</a>. The page also links to manual update\n'
              'instructions for the exact device if it cannot connect wirelessly. Do\n'
              'not install firmware for a different generation.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/kindle-phone-hotspot-test.webp" alt="An e-reader '
              'next to a smartphone\'s personal hotspot settings" width="1600" height="900" decoding="async" '
              'loading="lazy"></figure>\n'
              '<h2 id="what-if-the-kindle-joins-wi-fi-but-no-books-download">What if\n'
              'the Kindle joins Wi-Fi, but no books download?</h2>\n'
              '<p>Check a second device on the same network. Turn mobile data off\n'
              'temporarily on your phone and try a new webpage. If that also fails,\n'
              'follow our <a href="/howto/wifi-connected-no-internet-android-iphone/">Wi-Fi\n'
              'connected but no internet guide</a>.</p>\n'
              '<p>For very old Kindles, Amazon service support is a separate issue.\n'
              'Amazon <a href="https://digprjsurvey.amazon.com/csad/help/node/TRXsYxKJr4WTdsVs2P" rel="nofollow '
              'noopener" target="_blank">ended\n'
              'support for Kindle e-readers released in 2012 or earlier</a> on May 20,\n'
              '2026. Affected devices can no longer register with Amazon or download\n'
              'new books even if they can join Wi-Fi. Keep an already registered reader\n'
              'signed in: deregistering or resetting an affected device prevents\n'
              're-registration.</p>\n'
              '<p>If your model still supports Amazon services and the internet works,\n'
              'check the registered account, sync the reader and remove any library\n'
              'filters that could hide the missing book. A book that does not show up\n'
              'after syncing could be a library or order issue rather than a Wi-Fi\n'
              'fault.</p>\n'
              '<h2 id="using-kindle-on-hotel-wi-fi">Using Kindle on hotel Wi-Fi</h2>\n'
              '<p>Hotels, airports and cafés sometimes require a welcome-page sign-in\n'
              'after you join the network. If the page does not pop up, Amazon\n'
              'recommends opening a simple website in the Kindle browser on devices\n'
              'that have one.</p>\n'
              '<p>Verify that any sign-in page belongs to the venue. Ask staff for a\n'
              'supported connection method if your reader cannot finish the login, and\n'
              'avoid entering your Amazon password into a hotel Wi-Fi page.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="do-i-need-to-switch-my-whole-router-to-24-ghz">Do I need to\n'
              'switch my whole router to 2.4 GHz?</h3>\n'
              '<p>Usually no. Keep newer devices on their current network and, if your\n'
              'router supports it, add a secured, compatible connection for the reader.\n'
              'A separate network also gives you a way to test the Kindle without\n'
              'disturbing other devices.</p>\n'
              '<h3 id="can-i-connect-my-kindle-to-a-mesh-system">Can I connect my\n'
              'Kindle to a mesh system?</h3>\n'
              '<p>Yes, provided the reader and mesh network support compatible wireless\n'
              'settings. Test near the main router or a mesh node first. If it only\n'
              'works close to a node, check <a href="/howto/wifi-slow-in-one-room/">Wi-Fi\n'
              'coverage</a> where you normally read.</p>\n'
              '<h3 id="should-i-factory-reset-my-kindle">Should I factory reset my\n'
              'Kindle?</h3>\n'
              '<p>Do not factory reset or deregister a model released in 2012 or\n'
              'earlier. For supported models, try a restart, another compatible\n'
              'connection and a software check first. A factory reset removes\n'
              'downloads, personal data and unsynced content, and requires registering\n'
              'the reader again. Contact Amazon if the fault persists.</p>\n'
              '<p><em>Checked against official support documentation. Photos are generated visual guides for the '
              'documented steps; no hands-on device tests or measured results are claimed.</em></p>'},
    {'slug': 'synology-quickconnect-not-working',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'Synology knowledge center documentation',
 'body_only': True,
 'faqs': [('Does QuickConnect require port forwarding?',
           'QuickConnect is designed to work without manual port-forwarding rules. It can establish different '
           'connection paths, including a relay when enabled. A failed QuickConnect connection alone does not justify '
           'opening DSM management ports.'),
          ('Can I use my private NAS IP away from home?',
           'A private address used inside your home network normally cannot be reached directly from another network. '
           'Use your approved remote-access method, such as QuickConnect or a properly configured VPN.'),
          ('Why does Synology Drive fail when DSM works remotely?',
           'Check the QuickConnect permission for Synology Drive in DSM. Make sure the correct QuickConnect ID is '
           'entered and that your DSM account has the necessary access to the service. Check the Drive package as well '
           'before changing router settings.'),
          ('What should I tell Synology support?',
           'Include the DSM and app versions, exact error, whether local DSM works, and your results from mobile data '
           "and another trusted network. Don't include passwords or recovery codes. If you recently replaced a router "
           'or changed the NAS’s network settings, mention that too.')],
 'url': '/howto/synology-quickconnect-not-working/',
 'anchor_id': 'synology-quickconnect-not-working',
 'featured': False,
 'badge': 'Network Storage',
 'category': 'Network Access',
 'category_key': 'login',
 'meta_title': 'Synology QuickConnect Not Working Outside Your Home Network',
 'meta_desc': "Can't reach your Synology NAS through QuickConnect? Compare local and remote access, check DSM settings "
              'and find out whether the service is available.',
 'headline': 'Synology QuickConnect Not Working Outside Your Home Network',
 'short_title': 'Synology QuickConnect Not Working Outside Your Home Network',
 'excerpt': "Can't reach your Synology NAS through QuickConnect? Compare local and remote access, check DSM settings "
            'and find out whether the service is available.',
 'date_published': '2026-12-25',
 'date_modified': '2026-12-25',
 'publish_timestamp': '2026-12-25T18:23:47+00:00',
 'read_time': '6 min read',
 'tags': ['Synology', 'QuickConnect', 'NAS'],
 'image': '/images/howto/synology-quickconnect-nas-router-cover.webp',
 'image_alt': 'Two-bay network storage device beside a home router, laptop and phone.',
 'inline_hero': True,
 'image_width': 1600,
 'image_height': 900,
 'body_html': '<p>If your Synology NAS opens using its local IP address but\n'
              'QuickConnect fails away from home, check Synology’s service status. Then\n'
              'verify that QuickConnect and the application you want to use are enabled\n'
              'in DSM. You can run these checks without opening extra ports on your\n'
              'router.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/synology-quickconnect-nas-router-cover.webp" '
              'alt="Two-bay network storage device beside a home router, laptop and phone." width="1600" height="900" '
              'decoding="async" fetchpriority="high"></figure>\n'
              '<h2 id="test-from-inside-and-outside-your-home">Test from inside and\n'
              'outside your home</h2>\n'
              '<p>Start on your usual home Wi-Fi. Open DSM using the NAS address you\n'
              'already know. If necessary, <a href="/howto/access-my-router-settings-page/">find\n'
              'your router settings page</a> and look for the NAS in its connected\n'
              'devices.</p>\n'
              '<p>Next, use your phone to open the QuickConnect address you normally\n'
              'use. Turn Wi-Fi off on the phone and repeat the test using mobile data.\n'
              'Check that the phone can load another website first, and remember to\n'
              'restore Wi-Fi after testing.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What happened</th>\n'
              '<th>Where to investigate</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>DSM fails on the local IP too</td>\n'
              '<td>NAS power, cable or local network</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Local DSM works but QuickConnect fails on both connections</td>\n'
              '<td>QuickConnect status, account or NAS internet access</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>QuickConnect works at home but fails on mobile data</td>\n'
              '<td>Remote access path or viewing device</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>DSM opens remotely but Synology Drive fails</td>\n'
              '<td>Settings for the specific service</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>Use the same QuickConnect ID in both attempts. A local IP bookmark\n'
              'cannot establish whether QuickConnect is working, and a connection\n'
              'through QuickConnect at home may use a local path.</p>\n'
              '<h2 id="check-the-service-and-dsm-settings">Check the service and DSM\n'
              'settings</h2>\n'
              '<p>Visit <a href="https://status.synology.com/" rel="nofollow noopener" target="_blank">Synology '
              'Service\n'
              'Status</a> before changing anything. If QuickConnect reports a service\n'
              'issue, keep your working local connection and retry when it\n'
              'recovers.</p>\n'
              '<p>Check your Synology Account for the QuickConnect registration status\n'
              'as well. The Synology Account is distinct from the user account you use\n'
              'to sign in to DSM.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>DSM version</th>\n'
              '<th>QuickConnect settings</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>DSM 7</td>\n'
              '<td>Control Panel → External Access → QuickConnect</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>DSM 6.2</td>\n'
              '<td>Control Panel → QuickConnect</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>Sign in locally with your usual DSM account and open the relevant\n'
              'QuickConnect panel. Verify that QuickConnect is enabled and that the ID\n'
              'matches the one in your mobile app or browser address.</p>\n'
              '<p>For DSM 7, open <strong>Advanced Settings</strong> from that panel.\n'
              'DSM 6.2 uses the <strong>Advanced</strong> tab. Look in the\n'
              'applications/services list for the specific service you need. If a\n'
              'browser can reach DSM but Synology Drive cannot connect, confirm that\n'
              "Synology Drive is allowed; don't enable every service just to see what\n"
              'happens.</p>\n'
              '<p>Synology’s <a '
              'href="https://kb.synology.com/en-global/DSM/help/DSM/AdminCenter/connection_quickconnect?version=7" '
              'rel="nofollow noopener" target="_blank">QuickConnect\n'
              'settings documentation</a> describes these options. Apply only your\n'
              'intended changes and repeat the mobile-data test.</p>\n'
              '<h3 id="check-internet-access-on-the-nas">Check internet access on the\n'
              'NAS</h3>\n'
              '<p>A NAS can respond to devices in your house even if it cannot contact\n'
              'an online service. This can happen after changing routers, when a\n'
              'manually configured NAS address is still locally reachable but its\n'
              'gateway or DNS settings no longer work.</p>\n'
              '<p>Open <strong>Control Panel → Network</strong> in DSM:</p>\n'
              '<ul>\n'
              '<li>In <strong>Network Interface</strong>, check that the interface\n'
              'connected to your router is active.</li>\n'
              '<li>In <strong>General</strong>, check the default gateway and DNS\n'
              'settings against the current network. Our <a href="/find-router-ip/">gateway lookup guide</a>\n'
              'shows where to read the active gateway on a computer.</li>\n'
              '<li>Check whether a different device can reach the internet from the\n'
              'same network connection, where practical. That helps distinguish a cable\n'
              'or router port issue from the NAS’s own settings.</li>\n'
              '</ul>\n'
              '<p>If the NAS has a static IP, record its configuration before changing\n'
              "it and check for an IP address conflict. Don't change its address while\n"
              'connected remotely; you may lose the session. If your router provides a\n'
              'DHCP reservation or you use managed network settings, check those before\n'
              'switching to automatic addressing.</p>\n'
              '<p>If the network details look correct but QuickConnect still fails,\n'
              "check that the NAS's date and time are correct and that time\n"
              "synchronization is working. Don't disable the NAS firewall as a general\n"
              'troubleshooting step. Ask the network administrator whether an existing\n'
              'outbound rule or DNS policy is preventing the service from\n'
              'connecting.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/synology-nas-ethernet-cable.webp" alt="Ethernet '
              'cable seated in a network storage device with a home router nearby." width="1600" height="900" '
              'decoding="async" loading="lazy"></figure>\n'
              '<h2 id="when-a-remote-connection-needs-a-relay">When a remote connection\n'
              'needs a relay</h2>\n'
              '<p>QuickConnect can use a Synology relay when a direct connection is\n'
              'unavailable. If local access works but a remote connection fails, check\n'
              'whether <strong>Enable QuickConnect relay service</strong> is available\n'
              'and enabled in Advanced Settings. Enable it only if it meets your\n'
              'remote-access requirements.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Result</th>\n'
              '<th>Next check</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Remote page never loads</td>\n'
              '<td>Registration, service status, permitted application and NAS internet\n'
              'access</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Remote page loads but large transfers are slow</td>\n'
              '<td>Home upload speed and whether the connection is relayed</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Another phone works remotely</td>\n'
              '<td>App settings or network on the original phone</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>A relayed connection can be slower. That does not by itself mean your\n'
              'NAS or router is faulty. If transfers slow down when someone uploads a\n'
              'large file at home, try the <a href="/howto/internet-lags-when-uploading/">upload\n'
              'lag test</a>.</p>\n'
              '<p>Avoid exposing DSM directly to the internet as a quick fix, and\n'
              'review automatic port-forwarding options before enabling them. Keep DSM\n'
              'and its packages updated, use strong authentication and retain your\n'
              'firewall rules.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="does-quickconnect-require-port-forwarding">Does QuickConnect\n'
              'require port forwarding?</h3>\n'
              '<p>QuickConnect is designed to work without manual port-forwarding\n'
              'rules. It can establish different connection paths, including a relay\n'
              'when enabled. A failed QuickConnect connection alone does not justify\n'
              'opening DSM management ports.</p>\n'
              '<h3 id="can-i-use-my-private-nas-ip-away-from-home">Can I use my private\n'
              'NAS IP away from home?</h3>\n'
              '<p>A private address used inside your home network normally cannot be\n'
              'reached directly from another network. Use your approved remote-access\n'
              'method, such as QuickConnect or a properly configured VPN.</p>\n'
              '<h3 id="why-does-synology-drive-fail-when-dsm-works-remotely">Why does\n'
              'Synology Drive fail when DSM works remotely?</h3>\n'
              '<p>Check the QuickConnect permission for Synology Drive in DSM. Make\n'
              'sure the correct QuickConnect ID is entered and that your DSM account\n'
              'has the necessary access to the service. Check the Drive package as well\n'
              'before changing router settings.</p>\n'
              '<h3 id="what-should-i-tell-synology-support">What should I tell Synology\n'
              'support?</h3>\n'
              '<p>Include the DSM and app versions, exact error, whether local DSM\n'
              'works, and your results from mobile data and another trusted network.\n'
              "Don't include passwords or recovery codes. If you recently replaced a\n"
              'router or changed the NAS’s network settings, mention that too.</p>\n'
              '<p><em>Checked against official support documentation. Photos are generated visual guides for the '
              'documented steps; no hands-on device tests or measured results are claimed.</em></p>'},
    {'slug': 'fire-tv-stick-wont-connect-to-wifi',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'Amazon Fire TV support documentation',
 'body_only': True,
 'faqs': [('Does my Fire TV Stick support 6 GHz Wi-Fi?',
           'Check your exact model. Fire TV models with Wi-Fi 6E can connect to the 6 GHz band. Other Sticks need a '
           'compatible network such as 2.4 GHz or 5 GHz. See our 6 GHz Wi-Fi setup guide before changing router '
           'settings.'),
          ('Can I reset just the Wi-Fi connection?',
           'Yes. Use the Forget option under Network and join again with your current password. It is useful after a '
           'password change and avoids removing apps or account settings. Confirm Network Status works afterward.'),
          ('Should I factory reset the Fire TV Stick if all apps buffer?',
           'Only consider a factory reset after checking Network Status, comparing playback on another device and '
           'checking wireless coverage. A reset removes the device’s setup and account information. It does not '
           'improve a weak Wi-Fi signal or fix a broadband outage.')],
 'url': '/howto/fire-tv-stick-wont-connect-to-wifi/',
 'anchor_id': 'fire-tv-stick-wont-connect-to-wifi',
 'featured': False,
 'badge': 'Streaming Devices',
 'category': 'Wi-Fi & Devices',
 'category_key': 'wifi',
 'meta_title': 'Fire TV Stick Won’t Connect to Wi-Fi? Use Network Status',
 'meta_desc': 'Fire TV Stick won’t connect to Wi-Fi or keeps buffering? Check Network Status, separate Wi-Fi from '
              'internet problems, and reconnect without a full reset.',
 'headline': 'Fire TV Stick Won’t Connect to Wi-Fi? Use Network Status',
 'short_title': 'Fire TV Stick Won’t Connect to Wi-Fi? Use Network Status',
 'excerpt': 'Fire TV Stick won’t connect to Wi-Fi or keeps buffering? Check Network Status, separate Wi-Fi from '
            'internet problems, and reconnect without a full reset.',
 'date_published': '2026-12-25',
 'date_modified': '2026-12-25',
 'publish_timestamp': '2026-12-25T18:23:46+00:00',
 'read_time': '5 min read',
 'tags': ['Fire TV Stick', 'Wi-Fi', 'Streaming'],
 'image': '/images/howto/fire-tv-stick-wifi-connection-error.webp',
 'image_alt': 'Living room television displaying a Fire TV network connection warning',
 'inline_hero': True,
 'image_width': 1600,
 'image_height': 900,
 'body_html': '<p>If your Fire TV Stick won’t join Wi-Fi, open its Network Status tool\n'
              'before restarting the router. Check whether the Stick can reach the\n'
              'router and whether the internet connection works. That tells you which\n'
              'part of the connection to investigate, even when the TV simply says\n'
              '“Unable to Connect.”</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/fire-tv-stick-wifi-connection-error.webp" '
              'alt="Living room television displaying a Fire TV network connection warning" width="1600" height="900" '
              'decoding="async" fetchpriority="high"></figure>\n'
              '<h2 id="read-the-fire-tv-network-test-first">Read the Fire TV network\n'
              'test first</h2>\n'
              '<p>If you see the Unable to Connect message, choose <strong>Network\n'
              'Diagnostics</strong>. If you can reach the home screen, open\n'
              '<strong>Settings → Network</strong> and press the Play/Pause button on\n'
              'your Fire TV remote. Amazon’s <a href="https://digprjsurvey.amazon.com/csad/help/node/GYMDPRQTTLXQD7PL" '
              'rel="nofollow noopener" target="_blank">Fire\n'
              'TV connectivity guide</a> documents this shortcut.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Network result</th>\n'
              '<th>Where to look next</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Fire TV cannot reach the router</td>\n'
              '<td>Saved password, network name, Wi-Fi coverage</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Router connection works but internet fails</td>\n'
              '<td>Broadband connection or device access rules</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Both connections work, one app fails</td>\n'
              '<td>App or streaming service</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Both connections work, several apps buffer</td>\n'
              '<td>Signal quality, available bandwidth or congestion</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>Note the results before changing anything. Run the same check after\n'
              'you try a fix. The names and extra diagnostic options vary with the Fire\n'
              'TV model.</p>\n'
              '<h2 id="the-fire-tv-cannot-reach-the-router">The Fire TV cannot reach\n'
              'the router</h2>\n'
              '<p>If you have just replaced your router or changed the Wi-Fi password,\n'
              'the old network record may be the problem. Check the name shown under\n'
              'Settings → Network. Join the network you currently use at home.</p>\n'
              '<ol type="1">\n'
              '<li>If the Stick is already set up, disconnect its power cable, wait ten\n'
              'seconds and reconnect it. Wait for the home screen.</li>\n'
              '<li>In the Network menu, switch Wi-Fi off and on again.</li>\n'
              '<li>If it still cannot join, select the saved network, press Menu on the\n'
              'remote and confirm the Forget action with Select/OK. Reconnect with the\n'
              'current Wi-Fi password.</li>\n'
              '<li>Return to Network Status. Check that both the router and internet\n'
              'connections now work.</li>\n'
              '</ol>\n'
              '<p>If you are stuck during initial setup and cannot get to the home\n'
              'screen, press Back on the Wi-Fi selection screen to refresh the network\n'
              'list. Amazon’s setup instructions recommend disconnecting the Fire TV’s\n'
              'power adapter for a minute before retrying the connection.</p>\n'
              '<p>If the network is visible on your phone but not on the Fire TV, check\n'
              'the model’s supported Wi-Fi bands. When a newer router broadcasts 6 GHz,\n'
              'an older Stick may still need the router’s 2.4 GHz or 5 GHz network.</p>\n'
              '<h3 id="is-the-stick-receiving-a-useful-wi-fi-signal-behind-the-tv">Is\n'
              'the Stick receiving a useful Wi-Fi signal behind the TV?</h3>\n'
              '<p>Try your phone on the same Wi-Fi beside the TV. Briefly turn off\n'
              'mobile data, open a new website, then turn mobile data back on. If the\n'
              'phone struggles there too, compare reception with our <a href="/howto/wifi-slow-in-one-room/">two-spot\n'
              'Wi-Fi test</a>.</p>\n'
              '<p>If your Stick came with a short HDMI extension cable, use it to\n'
              'compare a less obstructed position where the cable and ports are not\n'
              'under strain. Check that its power connection follows the setup\n'
              'instructions for your exact model. Some newer Sticks support power from\n'
              'a compatible TV USB port, while older models may need their included\n'
              'wall adapter.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/fire-tv-hdmi-extender-position.webp" alt="Fire TV '
              'Stick connected to a television through a short HDMI extension cable" width="1600" height="900" '
              'decoding="async" loading="lazy"></figure>\n'
              '<h2 id="the-router-connection-works-but-internet-fails">The router\n'
              'connection works but internet fails</h2>\n'
              '<p>Open a website on another device using the same home Wi-Fi. If that\n'
              'fails too, investigate the broadband connection rather than changing\n'
              'Fire TV settings. Our <a href="/howto/wifi-connected-no-internet-android-iphone/">Wi-Fi\n'
              'connected but no internet guide</a> walks through that comparison.</p>\n'
              '<p>If the phone works, check whether your Fire TV has joined the\n'
              'intended network and whether its internet access is paused. Your <a '
              'href="/howto/access-my-router-settings-page/">router\n'
              'settings page</a> may show device access rules. Leave intentional\n'
              'restrictions in place and ask whoever manages them if necessary.</p>\n'
              '<p>Restarting the router briefly interrupts every device. If multiple\n'
              'devices are having trouble and no update is running, restart your own\n'
              'modem and router according to your provider’s instructions, then repeat\n'
              'the Fire TV test.</p>\n'
              '<h2 id="both-connections-work-but-movies-still-buffer">Both connections\n'
              'work, but movies still buffer</h2>\n'
              '<p>Compatible <a href="https://digprjsurvey.amazon.com/csad/help/node/GD3Q5CKJFYZLQEPF" rel="nofollow '
              'noopener" target="_blank">Fire\n'
              'TV Network Status tools</a> include a download speed test. Run it where\n'
              'you normally watch, then try playback again. A normal connection check\n'
              'cannot guarantee that a particular stream will play smoothly.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Comparison</th>\n'
              '<th>What the result suggests</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Reception or playback improves closer to the router</td>\n'
              '<td>A weak Wi-Fi path in the TV area</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Only one app struggles</td>\n'
              '<td>Check that app or streaming provider</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Multiple apps stall while someone uploads</td>\n'
              '<td>Test for <a href="/howto/internet-lags-when-uploading/">upload-related\n'
              'lag</a></td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Playback is stable over supported Ethernet</td>\n'
              '<td>Wi-Fi deserves closer investigation</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>Some Fire TV models need a compatible Ethernet adapter. If your model\n'
              'does not support one, do not buy an adapter just for this test. Use a\n'
              'second device on the same network instead.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="does-my-fire-tv-stick-support-6-ghz-wi-fi">Does my Fire TV Stick\n'
              'support 6 GHz Wi-Fi?</h3>\n'
              '<p>Check your exact model. Fire TV models with Wi-Fi 6E can connect to\n'
              'the 6 GHz band. Other Sticks need a compatible network such as 2.4 GHz\n'
              'or 5 GHz. See our <a href="/howto/wifi-7-6ghz-setup-guide/">6 GHz\n'
              'Wi-Fi setup guide</a> before changing router settings.</p>\n'
              '<h3 id="can-i-reset-just-the-wi-fi-connection">Can I reset just the\n'
              'Wi-Fi connection?</h3>\n'
              '<p>Yes. Use the Forget option under Network and join again with your\n'
              'current password. It is useful after a password change and avoids\n'
              'removing apps or account settings. Confirm Network Status works\n'
              'afterward.</p>\n'
              '<h3 id="should-i-factory-reset-the-fire-tv-stick-if-all-apps-buffer">Should\n'
              'I factory reset the Fire TV Stick if all apps buffer?</h3>\n'
              '<p>Only consider a factory reset after checking Network Status,\n'
              'comparing playback on another device and checking wireless coverage. A\n'
              'reset removes the device’s setup and account information. It does not\n'
              'improve a weak Wi-Fi signal or fix a broadband outage.</p>\n'
              '<p><em>Checked against official support documentation. Photos are generated visual guides for the '
              'documented steps; no hands-on device tests or measured results are claimed.</em></p>'},
    {'slug': 'ps5-remote-play-works-home-not-away',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'PlayStation support documentation',
 'body_only': True,
 'faqs': [('Can Remote Play work over 5G?',
           'Yes, on supported mobile devices and networks with mobile data enabled for the app. Carrier restrictions, '
           'connection quality and NAT can affect the result. Try another trusted internet connection to narrow down '
           'the failure.'),
          ('Why can I connect only when my PS5 is turned on?',
           'Check the PS5’s rest-mode network and remote wake settings. Start with the powered-on console until normal '
           'remote access works, then test waking from rest mode. A fully shut-down console is not available for '
           'Remote Play.'),
          ("What if the app can't sign in to PlayStation?",
           'Check PlayStation’s current service status, make sure the phone has internet access, and restart the app. '
           'Use the same account you use on the console. An account or service outage may look like a network problem, '
           "so don't start forwarding router ports to fix a sign-in error."),
          ('Should I forward ports first?',
           'No. Compare networks and check the NAT Type on both devices. If the results point to a network '
           'restriction, consult the provider or manufacturer. Keep firewall protection in place.')],
 'url': '/howto/ps5-remote-play-works-home-not-away/',
 'anchor_id': 'ps5-remote-play-works-home-not-away',
 'featured': False,
 'badge': 'Gaming',
 'category': 'Gaming & Network',
 'category_key': 'security',
 'meta_title': 'PS5 Remote Play Works at Home but Not Away? Check NAT Type',
 'meta_desc': 'PS5 Remote Play works on home Wi-Fi but fails away? Compare networks, check mobile data permission, '
              'rest mode settings and NAT Type before changing ports.',
 'headline': 'PS5 Remote Play Works at Home but Not Away? Check NAT Type',
 'short_title': 'PS5 Remote Play Works at Home but Not Away? Check NAT Type',
 'excerpt': 'PS5 Remote Play works on home Wi-Fi but fails away? Compare networks, check mobile data permission, rest '
            'mode settings and NAT Type before changing ports.',
 'date_published': '2026-12-25',
 'date_modified': '2026-12-25',
 'publish_timestamp': '2026-12-25T18:23:44+00:00',
 'read_time': '6 min read',
 'tags': ['PS5', 'Remote Play', 'NAT Type'],
 'image': '/images/howto/ps5-remote-play-phone-console-cover.webp',
 'image_alt': 'PS5 and controller with a phone used for Remote Play.',
 'inline_hero': True,
 'image_width': 1600,
 'image_height': 900,
 'body_html': '<p>If PS Remote Play connects to your PS5 on home Wi-Fi but fails away\n'
              'from home, try a second internet connection with the console still on.\n'
              'Check the Remote Play app’s mobile data setting and NAT Type. Test\n'
              'remote wake-up separately before making any router changes.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/ps5-remote-play-phone-console-cover.webp" alt="PS5 '
              'and controller with a phone used for Remote Play." width="1600" height="900" decoding="async" '
              'fetchpriority="high"></figure>\n'
              '<h2 id="make-three-connection-tests">Make three connection tests</h2>\n'
              '<p>Use the same paired phone or tablet, account and console for each\n'
              'test. Start with the PS5 powered on and connected to the internet so\n'
              'that a failed wake-up does not interfere.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Connection</th>\n'
              '<th>What to record</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Phone on the PS5’s home Wi-Fi</td>\n'
              '<td>Whether Remote Play launches normally</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Phone on mobile data, with Wi-Fi off</td>\n'
              '<td>Whether the app connects or displays an error</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Phone on another trusted Wi-Fi</td>\n'
              '<td>Whether the problem follows the mobile network</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>Check that the phone can load a fresh webpage before each test. In\n'
              'the Remote Play app, tap the settings icon and enable <strong>Mobile\n'
              'Data → Use Mobile Data</strong> if you plan to use cellular service.\n'
              'Turn Wi-Fi off for that test; Sony notes that the app keeps using Wi-Fi\n'
              'when connected to it. Watch your data allowance, and restore Wi-Fi\n'
              'afterwards.</p>\n'
              '<p>If only mobile data fails, but another remote Wi-Fi connection works,\n'
              'investigate the phone’s mobile data permissions and carrier before\n'
              'changing anything on your home router. If both remote tests fail, you\n'
              'still need to check the home console and connection.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/ps5-remote-play-mobile-data-wifi-off.webp" '
              'alt="Phone with Wi-Fi switched off for a mobile-data Remote Play test." width="1600" height="900" '
              'decoding="async" loading="lazy"></figure>\n'
              '<h2 id="can-the-ps5-wake-up-when-you-are-away">Can the PS5 wake up when\n'
              'you are away?</h2>\n'
              "<p>Test this while you're still at home.</p>\n"
              '<ol type="1">\n'
              '<li>On PS5, open <strong>Settings → System → Remote Play</strong> and\n'
              'check that <strong>Enable Remote Play</strong> is on for your user.</li>\n'
              '<li>Go to <strong>Settings → System → Power Saving → Features Available\n'
              'in Rest Mode</strong>.</li>\n'
              '<li>Turn on <strong>Stay Connected to the Internet</strong> and\n'
              '<strong>Enable Turning on PS5 from Network</strong> if you want remote\n'
              'wake-up.</li>\n'
              '<li>Put the console in rest mode, then connect from your phone.</li>\n'
              '</ol>\n'
              '<p>Sony’s <a '
              'href="https://www.playstation.com/en-us/support/games/playstation-remote-play-on-mobile-devices/" '
              'rel="nofollow noopener" target="_blank">mobile\n'
              'Remote Play setup guide</a> confirms that you need the same PlayStation\n'
              'account on the console and app. The guide also recommends checking the\n'
              'connection near your console before leaving home, particularly if you\n'
              "haven't signed in for a while.</p>\n"
              '<p>A console that is fully switched off cannot wake through Remote Play.\n'
              "If your mobile connection works with the PS5 on but fails when it's in\n"
              'rest mode, fix the network wake-up settings first. If possible, repeat\n'
              'the rest-mode test on mobile data before leaving home.</p>\n'
              '<h2 id="read-the-nat-type-in-the-remote-play-app">Read the NAT Type in\n'
              'the Remote Play app</h2>\n'
              '<p>In the phone app, go to <strong>Settings → NAT Type</strong>. Check\n'
              'while connected to the home network, then while connected to each\n'
              'network that has been causing problems.</p>\n'
              '<p>NAT (Network Address Translation) allows devices on a network to\n'
              'share a connection address, but network restrictions can interfere with\n'
              'connections made from outside. Sony warns that NAT Type 3, or an\n'
              'unavailable NAT reading, may prevent a Remote Play connection.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>NAT reading</th>\n'
              '<th>How to use it</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Type 2 and local connection works</td>\n'
              '<td>Check external connections and console reachability; Type 2 alone\n'
              'does not guarantee Remote Play</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Type 3 on mobile data only</td>\n'
              '<td>Ask the mobile carrier about restrictions affecting Remote Play</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Type 3 on multiple remote networks</td>\n'
              "<td>Check the restricted networks and the PS5's home connection</td>\n"
              '</tr>\n'
              '<tr class="even">\n'
              '<td>No reading or test fails</td>\n'
              '<td>Confirm internet access on the phone, restart the app and retry</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>A NAT reading belongs to the network or device where you measure it.\n'
              'It does not identify every router involved or prove that a particular\n'
              'port is blocked. There is no need to force the console to use NAT Type\n'
              '1.</p>\n'
              '<h3 id="check-the-ps5s-own-connection">Check the PS5’s own\n'
              'connection</h3>\n'
              '<p>On the PS5, open <strong>Settings → Network → Connection Status →\n'
              'Test Internet Connection</strong>. Save the result, including the NAT\n'
              'Type and estimated upload and download speeds. If the console has no\n'
              'internet connection, resolve that before troubleshooting remote\n'
              'access.</p>\n'
              '<p>If you have an ISP gateway and a second personal router, check which\n'
              'device routes traffic. Use our <a href="/find-router-ip/">router IP lookup</a> to\n'
              'find the current gateway. Our <a href="/howto/two-routers-access-point-mode/">access\n'
              'point mode guide</a> explains one way to extend Wi-Fi using a single\n'
              'primary router. Keep existing settings until you know which device\n'
              'handles your network.</p>\n'
              '<p>Sony’s <a '
              'href="https://www.playstation.com/en-in/support/games/ps4-remote-play-connection-troubleshooting/" '
              'rel="nofollow noopener" target="_blank">Remote\n'
              'Play troubleshooting guide</a> identifies UDP port 8572 as the\n'
              'connection port. If the tests point to a network restriction, ask your\n'
              'ISP, carrier or router manufacturer about the supported options. This is\n'
              'not a reason to enable DMZ or forward unrelated ports. If your provider\n'
              'uses shared address translation, local port changes may not resolve the\n'
              'restriction.</p>\n'
              '<h2 id="when-it-connects-but-the-picture-stutters">When it connects but\n'
              'the picture stutters</h2>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Connection check</th>\n'
              '<th>Sony’s guidance</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Upload and download</td>\n'
              '<td>At least 5 Mbps in both directions</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Recommended performance</td>\n'
              '<td>At least 15 Mbps in both directions</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>These figures are for Remote Play, not a guarantee that streaming\n'
              'will be smooth on every connection. Latency and congestion can still\n'
              'cause stuttering.</p>\n'
              '<p>The PS5 sends video through your home internet connection, so upload\n'
              'bandwidth at home is important. Try a wired connection between the\n'
              'console and router. Pause large home uploads; if gameplay improves, run\n'
              'our <a href="/howto/internet-lags-when-uploading/">upload\n'
              'lag test</a> to investigate further.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="can-remote-play-work-over-5g">Can Remote Play work over 5G?</h3>\n'
              '<p>Yes, on supported mobile devices and networks with mobile data\n'
              'enabled for the app. Carrier restrictions, connection quality and NAT\n'
              'can affect the result. Try another trusted internet connection to narrow\n'
              'down the failure.</p>\n'
              '<h3 id="why-can-i-connect-only-when-my-ps5-is-turned-on">Why can I\n'
              'connect only when my PS5 is turned on?</h3>\n'
              '<p>Check the PS5’s rest-mode network and remote wake settings. Start\n'
              'with the powered-on console until normal remote access works, then test\n'
              'waking from rest mode. A fully shut-down console is not available for\n'
              'Remote Play.</p>\n'
              '<h3 id="what-if-the-app-cant-sign-in-to-playstation">What if the app\n'
              "can't sign in to PlayStation?</h3>\n"
              '<p>Check PlayStation’s current service status, make sure the phone has\n'
              'internet access, and restart the app. Use the same account you use on\n'
              'the console. An account or service outage may look like a network\n'
              "problem, so don't start forwarding router ports to fix a sign-in\n"
              'error.</p>\n'
              '<h3 id="should-i-forward-ports-first">Should I forward ports first?</h3>\n'
              '<p>No. Compare networks and check the NAT Type on both devices. If the\n'
              'results point to a network restriction, consult the provider or\n'
              'manufacturer. Keep firewall protection in place.</p>\n'
              '<p><em>Checked against official support documentation. Photos are generated visual guides for the '
              'documented steps; no hands-on device tests or measured results are claimed.</em></p>'},
    {'slug': 'iphone-hotspot-not-showing-windows-11',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'Apple and Microsoft support documentation',
 'body_only': True,
 'faqs': [('Does Personal Hotspot need a Wi-Fi router?',
           'No. The iPhone shares its mobile data connection over its own Wi-Fi network. Your laptop connects directly '
           'to the phone, and the mobile carrier supplies internet access.'),
          ('Why is my hotspot visible on a Mac but not Windows?',
           'Apple devices can use Instant Hotspot for compatible account arrangements. For a Windows connection, '
           "configure Allow Others to Join and look for the iPhone's Wi-Fi name. Compare the result with another "
           'non-Apple device if possible.'),
          ('Should I reset network settings on the iPhone?',
           'Try the visibility and compatibility checks first. Restart both devices and check for available software '
           "updates when you have a working connection. Apple's Reset Network Settings option may erase saved Wi-Fi "
           'details and reset cellular, VPN and APN settings. Consult your administrator if the phone is managed. '
           "Don't reset merely because your laptop can't see the hotspot.")],
 'url': '/howto/iphone-hotspot-not-showing-windows-11/',
 'anchor_id': 'iphone-hotspot-not-showing-windows-11',
 'featured': False,
 'badge': 'Wi-Fi Troubleshooting',
 'category': 'Wi-Fi & Devices',
 'category_key': 'wifi',
 'meta_title': 'iPhone Hotspot Not Showing on Windows 11? Try These Checks',
 'meta_desc': 'iPhone hotspot not showing in Windows 11? Keep Personal Hotspot open, check compatibility and reconnect '
              'your laptop without resetting all network settings.',
 'headline': 'iPhone Hotspot Not Showing on Windows 11? Try These Checks',
 'short_title': 'iPhone Hotspot Not Showing on Windows 11? Try These Checks',
 'excerpt': 'iPhone hotspot not showing in Windows 11? Keep Personal Hotspot open, check compatibility and reconnect '
            'your laptop without resetting all network settings.',
 'date_published': '2026-12-25',
 'date_modified': '2026-12-25',
 'publish_timestamp': '2026-12-25T18:23:43+00:00',
 'read_time': '5 min read',
 'tags': ['iPhone', 'Windows 11', 'Personal Hotspot'],
 'image': '/images/howto/iphone-hotspot-not-showing-windows-11.webp',
 'image_alt': 'iPhone beside a Windows 11 laptop with the Wi-Fi network picker open',
 'inline_hero': True,
 'image_width': 1600,
 'image_height': 900,
 'body_html': '<p>If your iPhone hotspot is missing from the Windows 11 Wi-Fi list,\n'
              'open Personal Hotspot on the iPhone, enable Allow Others to Join and\n'
              "keep that screen open while Windows scans. If the network still doesn't\n"
              'appear, check whether your iPhone has the Maximize Compatibility\n'
              'option.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/iphone-hotspot-not-showing-windows-11.webp" '
              'alt="iPhone beside a Windows 11 laptop with the Wi-Fi network picker open" width="1600" height="900" '
              'decoding="async" fetchpriority="high"></figure>\n'
              '<h2 id="make-the-iphone-hotspot-visible">Make the iPhone hotspot\n'
              'visible</h2>\n'
              '<p>First, confirm mobile data works on your iPhone. Briefly turn Wi-Fi\n'
              'off and load a webpage over cellular data, if your plan permits. Turn\n'
              'Wi-Fi back on before setting up the hotspot.</p>\n'
              '<p>Keep the devices close together and make sure Airplane Mode is off.\n'
              'Turn on Wi-Fi and Bluetooth on both devices.</p>\n'
              '<ol type="1">\n'
              '<li>On the iPhone, go to <strong>Settings → Personal Hotspot</strong>\n'
              '(or <strong>Cellular → Personal Hotspot</strong>) and enable\n'
              '<strong>Allow Others to Join</strong>.</li>\n'
              '<li>Stay on that screen and note the device name and Wi-Fi password. The\n'
              "network's name is normally the iPhone's name; you can confirm it in\n"
              '<strong>Settings → General → About → Name</strong>.</li>\n'
              '<li>On Windows 11, select the network, sound or battery icons in the\n'
              'taskbar to open Quick Settings. Open the available Wi-Fi networks.</li>\n'
              "<li>Select the iPhone's name and enter the hotspot password displayed on\n"
              'the phone.</li>\n'
              '</ol>\n'
              '<p>Once the name appears, the discovery problem is solved. Windows\n'
              'should show <strong>Connected</strong> after you join; open a fresh\n'
              'webpage to verify internet access separately.</p>\n'
              '<h2 id="what-if-the-iphones-name-is-still-missing">What if the iPhone\'s\n'
              'name is still missing?</h2>\n'
              "<p>Look for other networks in the Windows list. If your laptop can't see\n"
              'any Wi-Fi networks, focus on its Wi-Fi adapter first.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What the Wi-Fi list shows</th>\n'
              '<th>Next check</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Other networks appear, iPhone does not</td>\n'
              '<td>Hotspot settings and compatibility</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>No networks appear</td>\n'
              '<td>Windows Wi-Fi adapter and airplane mode</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>iPhone appears but connection is rejected</td>\n'
              '<td>Correct hotspot password and saved profile</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Windows connects but websites fail</td>\n'
              '<td>iPhone mobile data and carrier tethering allowance</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>Apple\'s <a href="https://support.apple.com/en-us/119837" rel="nofollow noopener" '
              'target="_blank">Personal\n'
              'Hotspot troubleshooting guide</a> recommends enabling <strong>Maximize\n'
              'Compatibility</strong> if available. On iPhone 12 and later, that mode\n'
              'switches the hotspot to 2.4 GHz and WPA2-Personal security, which can\n'
              'help a client that cannot use the normal hotspot settings.</p>\n'
              '<p>Try it temporarily and scan again in Windows. If your laptop now sees\n'
              'the phone, keep the compatibility setting only as long as needed; it can\n'
              'affect speed and security. That result suggests a compatibility problem,\n'
              "but doesn't tell you whether the frequency or security mode caused it.\n"
              "Check the laptop maker's Wi-Fi driver updates before trying the normal\n"
              'mode again.</p>\n'
              '<figure class="guide-figure"><img '
              'src="/images/howto/iphone-personal-hotspot-maximize-compatibility.webp" alt="iPhone Personal Hotspot '
              'settings with Allow Others to Join and Maximize Compatibility enabled" width="1600" height="900" '
              'decoding="async" loading="lazy"></figure>\n'
              '<h2 id="try-the-hotspot-on-another-device">Try the hotspot on another\n'
              'device</h2>\n'
              '<p>If you have another phone or tablet, see whether it can discover and\n'
              "join the iPhone's hotspot. Temporarily turn off mobile data on that\n"
              "second device while testing websites so it can't use its own internet\n"
              'connection. Restore it afterward.</p>\n'
              '<div class="table-container" style="overflow-x:auto"><table class="table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Result</th>\n'
              '<th>What it suggests</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Neither device sees the hotspot</td>\n'
              '<td>iPhone settings or hotspot availability</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              "<td>Tablet sees it, Windows doesn't</td>\n"
              '<td>Laptop discovery or compatibility</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Both devices join but cannot browse</td>\n'
              '<td>Cellular connection or tethering</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table>\n'
              '</div>\n'
              '<p>If Personal Hotspot is unavailable or missing from Settings, confirm\n'
              'Cellular Data is enabled and ask whether your carrier permits tethering.\n'
              'Some school or business phones may have management restrictions.</p>\n'
              '<p>If only Windows fails to detect networks, try the Network and\n'
              'Internet troubleshooter in the Windows <strong>Get Help</strong> app.\n'
              'See also <a href="/howto/windows-11-wifi-disconnects-after-sleep/">what\n'
              'to do if your Windows 11 Wi-Fi disconnects after sleep</a> if the\n'
              'adapter disappears when the laptop wakes up.</p>\n'
              '<h2 id="windows-sees-your-iphone-but-wont-join">Windows sees your iPhone\n'
              "but won't join</h2>\n"
              '<p>If the network is listed but Windows says the password is incorrect,\n'
              'check the current iPhone hotspot password. If you choose to change it,\n'
              'Apple requires at least eight ASCII characters; use a strong password\n'
              'with ordinary English letters, numbers and supported punctuation. Any\n'
              'connected clients will need the new password.</p>\n'
              '<p>Open <strong>Settings → Network &amp; internet → Wi-Fi → Manage known\n'
              "networks</strong> in Windows. If you're sure you know the current\n"
              "password, choose <strong>Forget</strong> for the iPhone's saved network,\n"
              'then reconnect to that hotspot. This removes the old connection profile\n'
              'for just that network.</p>\n'
              '<p>If the connection succeeds but websites still will not load, check\n'
              "the phone's cellular connection again, then use our <a "
              'href="/howto/wifi-connected-no-internet-windows/">Windows\n'
              '11 connected-but-no-internet guide</a>.</p>\n'
              '<h3 id="try-usb-when-you-need-to-get-online">Try USB when you need to\n'
              'get online</h3>\n'
              '<p>Apple\'s <a href="https://support.apple.com/en-us/111785" rel="nofollow noopener" '
              'target="_blank">USB\n'
              'tethering instructions</a> require current Apple Devices or iTunes for\n'
              "Windows. You'll also need a data-capable USB cable.</p>\n"
              '<p>Turn on Allow Others to Join and connect the iPhone to your Windows\n'
              'PC. If a Trust This Computer prompt appears, accept it only on a\n'
              'computer you trust. Check whether Windows gains internet access; if USB\n'
              "works but Wi-Fi still doesn't, continue troubleshooting wireless\n"
              'discovery.</p>\n'
              "<p>Unplug the cable or turn off the hotspot when you're finished to\n"
              'prevent unintended cellular data use.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/iphone-usb-tethering-windows.webp" alt="USB data '
              'cable connecting an iPhone to a Windows laptop" width="1600" height="900" decoding="async" '
              'loading="lazy"></figure>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="does-personal-hotspot-need-a-wi-fi-router">Does Personal Hotspot\n'
              'need a Wi-Fi router?</h3>\n'
              '<p>No. The iPhone shares its mobile data connection over its own Wi-Fi\n'
              'network. Your laptop connects directly to the phone, and the mobile\n'
              'carrier supplies internet access.</p>\n'
              '<h3 id="why-is-my-hotspot-visible-on-a-mac-but-not-windows">Why is my\n'
              'hotspot visible on a Mac but not Windows?</h3>\n'
              '<p>Apple devices can use Instant Hotspot for compatible account\n'
              'arrangements. For a Windows connection, configure Allow Others to Join\n'
              "and look for the iPhone's Wi-Fi name. Compare the result with another\n"
              'non-Apple device if possible.</p>\n'
              '<h3 id="should-i-reset-network-settings-on-the-iphone">Should I reset\n'
              'network settings on the iPhone?</h3>\n'
              '<p>Try the visibility and compatibility checks first. Restart both\n'
              'devices and check for available software updates when you have a working\n'
              "connection. Apple's Reset Network Settings option may erase saved Wi-Fi\n"
              'details and reset cellular, VPN and APN settings. Consult your\n'
              "administrator if the phone is managed. Don't reset merely because your\n"
              "laptop can't see the hotspot.</p>\n"
              '<p><em>Checked against official support documentation. Photos are generated visual guides for the '
              'documented steps; no hands-on device tests or measured results are claimed.</em></p>'},
    {'slug': 'tp-link-router-security-update',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'TP-Link security advisories and firmware release notes',
 'body_only': True,
 'faqs': [('Does every TP-Link router need the same security update?',
           'No. Security updates depend on the exact model, hardware revision, firmware branch and sometimes '
           'the region where the router was purchased. Always check the affected-products table in the '
           'relevant advisory.'),
          ('Can I install US firmware on an Indian TP-Link router?',
           "Don't assume the files are interchangeable. TP-Link advises customers to use firmware intended "
           "for their device's purchase region and hardware version. Contact support if the regional "
           'designation is unclear.'),
          ('Will updating TP-Link firmware delete my settings?',
           'It depends on the firmware release. Some updates preserve the existing configuration, while '
           'others require settings to be recreated. Read the release notes and save a compatible '
           'configuration backup before installing.'),
          ('Do I need to reset my router after a security update?',
           'Not normally. First verify the installed firmware and test your connection. Only perform a '
           'factory reset when the manufacturer recommends it or when a specific recovery procedure requires '
           'it.'),
          ('Are TP-Link Deco security updates installed through Tether?',
           'Deco mesh systems generally use the Deco app for firmware management. Follow the instructions '
           'for your exact Deco model rather than applying Archer or Tether update procedures.')],
 'url': '/howto/tp-link-router-security-update/',
 'anchor_id': 'tp-link-router-security-update',
 'featured': False,
 'badge': 'Firmware Updates',
 'category': 'Router Security',
 'category_key': 'security',
 'meta_title': 'TP-Link Router Security Update: Check Your Firmware',
 'meta_desc': 'Check your TP-Link router model, hardware version and region, find the right security patch, '
              'and verify your installed firmware safely after the update.',
 'headline': 'TP-Link Router Security Update: Check Your Firmware',
 'short_title': 'TP-Link Router Security Update: Check Your Firmware',
 'excerpt': 'Check your TP-Link router’s model, hardware revision, region and firmware build before '
            'installing a security update.',
 'date_published': '2026-12-25',
 'date_modified': '2026-12-25',
 'publish_timestamp': '2026-12-25T07:14:51+00:00',
 'read_time': '7 min read',
 'tags': ['TP-Link', 'Firmware Updates', 'Router Security'],
 'image': '/images/howto/tp-link-router-security-update.webp',
 'image_alt': 'TP-Link Archer-style router beside a laptop displaying the firmware upgrade panel',
 'inline_hero': True,
 'image_width': 1600,
 'image_height': 900,
 'body_html': '<p>Before updating your TP-Link router, check its model number, hardware version and '
              'installed firmware. Compare these details with TP-Link’s official security advisories. An app '
              "saying your router is up to date doesn't necessarily mean it's still receiving security "
              'patches or that every known vulnerability has been fixed.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/tp-link-router-security-update.webp" '
              'alt="TP-Link Archer-style router beside a laptop displaying the firmware upgrade panel" '
              'width="1600" height="900" fetchpriority="high" decoding="async" /><figcaption>Firmware '
              'settings are found in the router’s local management interface. The layout varies by '
              'model.</figcaption></figure>\n'
              '<h2 id="1-find-your-routers-hardware-and-firmware-version">1. Find your router’s hardware and '
              'firmware version</h2>\n'
              '<p>Turn your router over and look for the label near its serial number. You should find a '
              'model name and a hardware revision marked as <strong>Ver</strong>.</p>\n'
              '<figure class="guide-figure"><img '
              'src="/images/howto/tp-link-router-hardware-version-label.webp" alt="Close-up of a router '
              'underside label with model and Ver 1.0 fields" width="1600" height="900" loading="lazy" '
              'decoding="async" /><figcaption>Look for the model name and the Ver field on your own router '
              'label.</figcaption></figure>\n'
              '<p>Connect to your own router’s main Wi-Fi or a LAN port. Open its settings through <a '
              'href="/ip/192-168-0-1/">192.168.0.1</a> only if that is your router’s current gateway, or use '
              '<code>tplinkwifi.net</code> if your model supports it. Confirm the page belongs to your '
              'router before entering the administrator password. If you see an unexpected security warning, '
              'stop and verify the address and connection method.</p>\n'
              '<p>On many Archer routers, the installed firmware and hardware details appear under '
              '<strong>Advanced → System → Firmware Upgrade</strong>.</p>\n'
              '<p>Write down these four details:</p>\n'
              '<div class="table-responsive" role="region" aria-label="Reference table" tabindex="0"><table '
              'class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Information</th>\n'
              '<th>Example</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Router model</td>\n'
              '<td>Archer AX55</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Hardware version</td>\n'
              '<td>V1</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Regional firmware</td>\n'
              '<td>US</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Installed firmware</td>\n'
              '<td>Full version and build number</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>Your router’s label and installed firmware will differ. Record the full hardware revision, '
              'including any decimal digits.</p>\n'
              "<p>If your router's label says V2, don't download a V1 firmware file simply because it has a "
              'more recent release date.</p>\n'
              '<h2 id="2-check-whether-tp-link-has-released-a-security-patch">2. Check whether TP-Link has '
              'released a security patch</h2>\n'
              '<p>Visit the <a href="https://www.tp-link.com/us/product-security/" rel="nofollow noopener '
              'noreferrer" target="_blank">TP-Link Product Security Center</a> and look for advisories '
              'mentioning your router model.</p>\n'
              '<p>Read the affected-products table carefully. Security advisories usually identify '
              'particular hardware revisions and the firmware versions that address the reported '
              'vulnerability.</p>\n'
              '<p>For example, TP-Link’s advisory covering CVE-2026-9254 and related vulnerabilities lists '
              'the following fixed versions:</p>\n'
              '<div class="table-responsive" role="region" aria-label="Reference table" tabindex="0"><table '
              'class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Router</th>\n'
              '<th>Hardware</th>\n'
              '<th>Advisory-listed fixed firmware</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Archer BE800</td>\n'
              '<td>V1</td>\n'
              '<td>1.4.2 Build 260708</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Archer BE3600</td>\n'
              '<td>V1</td>\n'
              '<td>1.2.6 Build 20260617</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Archer AX75</td>\n'
              '<td>V1</td>\n'
              '<td>1.1.6 Build 260716</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Archer AX55</td>\n'
              '<td>V1</td>\n'
              '<td>1.5.14 Build 20261020</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p><a href="https://www.tp-link.com/us/support/faq/5264/" rel="nofollow noopener noreferrer" '
              'target="_blank">TP-Link’s security advisory</a> was checked on December 25, 2026. It provides '
              'links to the regional firmware downloads for the affected models.</p>\n'
              '<p><strong>Archer AX55 (US) V1:</strong> The release notes for <a '
              'href="https://www.tp-link.com/us/support/download/archer-ax55/v1/#Firmware" rel="nofollow '
              'noopener" target="_blank">1.5.14 Build 20261020</a> require 1.1.7 Build 20230213 or later '
              'before installation. TP-Link says this update cannot be downgraded. A configuration backup is '
              'not a firmware rollback.</p>\n'
              "<p>These versions address the vulnerabilities identified in that advisory. They aren't "
              'necessarily the latest available firmware or compatible with every regional variant.</p>\n'
              '<p>Archer AX12 owners should follow our separate <a '
              'href="/howto/tp-link-archer-ax12-security-update/">Archer AX12 security update guide</a>, '
              'which explains the hardware and regional firmware requirements for that model.</p>\n'
              '<h2 id="3-update-your-tp-link-router-safely">3. Update your TP-Link router safely</h2>\n'
              '<p>Choose a time when nobody needs the internet. Your router may restart during the '
              'installation, temporarily disconnecting phones, computers and smart-home devices.</p>\n'
              '<h3 id="update-using-the-tp-link-tether-app">Update using the TP-Link Tether app</h3>\n'
              '<p>If your router supports cloud-based firmware updates:</p>\n'
              '<ol type="1">\n'
              '<li>Connect your phone to your main router Wi-Fi. Open the Tether app and select your '
              'router.</li>\n'
              '<li>Go to <strong>More → System → Firmware Update</strong>.</li>\n'
              '<li>Check whether a newer version is available. Read the release notes (including any '
              'configuration-reset or prerequisite instructions) before starting.</li>\n'
              '<li>Start the update and wait for the router to restart.</li>\n'
              '<li>Reconnect and confirm the installed firmware version.</li>\n'
              '</ol>\n'
              '<figure class="guide-figure"><img '
              'src="/images/howto/tp-link-tether-firmware-update-menu.webp" alt="Phone displaying a Firmware '
              'Update menu beside a home router" width="1600" height="900" loading="lazy" decoding="async" '
              '/><figcaption>Look for Firmware Update. Use the path documented above for supported models; '
              'the interface varies by router and app version.</figcaption></figure>\n'
              '<p>Menu names can differ between router models and app versions. For the exact screen layout, '
              'refer to TP-Link’s firmware update instructions linked below.</p>\n'
              '<h3 id="update-through-the-routers-settings-page">Update through the router’s settings '
              'page</h3>\n'
              '<p>Connect a computer to a LAN port using an Ethernet cable where possible.</p>\n'
              "<p>Open <code>tplinkwifi.net</code> and sign in using your router's administrator password. "
              'Navigate to <strong>Advanced → System → Firmware Upgrade</strong> or the corresponding '
              'firmware update section.</p>\n'
              '<p>If an online update option is available, check for updates and follow the on-screen '
              'instructions.</p>\n'
              "<p>Can't open the management page? Use our <a "
              'href="/howto/access-my-router-settings-page/">router settings access guide</a> to find the '
              'current address before resetting anything.</p>\n'
              '<h3 id="install-firmware-manually">Install firmware manually</h3>\n'
              '<p>Routers without TP-Link Cloud support need a manual firmware update. Follow the <a '
              'href="https://www.tp-link.com/us/support/faq/2796/" rel="nofollow noopener noreferrer" '
              'target="_blank">manufacturer’s firmware instructions</a> for your exact model.</p>\n'
              "<p>Download it from the official TP-Link support website for the router's purchase region. "
              'Select the correct hardware revision and read the release notes.</p>\n'
              '<p>Back up your configuration if the router supports it and keep the file private. Check any '
              'prerequisite firmware in the release notes. Extract the downloaded archive and select the '
              "firmware file specified in the manufacturer's instructions, not your configuration "
              'backup.</p>\n'
              '<p>Upload the file through the firmware upgrade page. Do not disconnect power or Ethernet '
              'while the installation is running.</p>\n'
              '<p>Wait for the router to restart completely before trying to access its settings again.</p>\n'
              '<h2 id="4-tether-says-your-router-is-up-to-date-is-it-secure">4. Tether says your router is '
              'up to date. Is it secure?</h2>\n'
              '<p>There are several reasons why an update might not appear in the app.</p>\n'
              '<div class="table-responsive" role="region" aria-label="Reference table" tabindex="0"><table '
              'class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What you see</th>\n'
              '<th>What to check next</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Tether reports the latest version is installed</td>\n'
              '<td>Compare the full build number with the relevant security advisory.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>A newer version appears on TP-Link’s website</td>\n'
              '<td>Confirm the hardware revision, purchase region and release notes.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Your router rejects the firmware file</td>\n'
              "<td>Stop and verify compatibility. Don't force the installation.</td>\n"
              '</tr>\n'
              '<tr class="even">\n'
              '<td>No firmware updates have appeared for years</td>\n'
              '<td>Check whether the model has reached end of support.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Your ISP supplied the TP-Link router</td>\n'
              '<td>Ask the provider whether it manages firmware updates.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>A security patch may require manual installation on some older devices. Check the '
              "manufacturer's instructions rather than assuming every update will arrive through "
              'Tether.</p>\n'
              '<h2 id="5-should-you-replace-an-old-tp-link-router">5. Should you replace an old TP-Link '
              'router?</h2>\n'
              '<p>Some older routers continue providing internet access long after regular security '
              'maintenance ends.</p>\n'
              '<p>In its <a href="https://www.tp-link.com/us/support/faq/5058/" rel="nofollow noopener '
              'noreferrer" target="_blank">advisory for CVE-2023-50224</a>, TP-Link identified several '
              'legacy products outside their normal maintenance lifecycle. Some received additional patches, '
              'while others remained unpatched.</p>\n'
              "<p>Installing an exceptional security patch doesn't mean the router has returned to regular "
              'security support.</p>\n'
              '<p>If your model is no longer maintained, consider replacing it with a supported device. '
              'While arranging a replacement, install any applicable official updates, disable unnecessary '
              'remote management and use a strong administrator password.</p>\n'
              '<p>Our guide to <a href="/howto/check-router-security-updates/">checking router security '
              'support</a> explains how to distinguish the newest available firmware from ongoing '
              'manufacturer support.</p>\n'
              '<h2 id="6-check-your-router-after-the-security-update">6. Check your router after the '
              'security update</h2>\n'
              '<p>Once the router has restarted, open its settings again.</p>\n'
              '<p>Confirm that the installed firmware matches the version you intended to install. Then '
              'check that your internet connection works, your usual Wi-Fi networks are available and '
              'connected devices can access the internet.</p>\n'
              '<p>Review administrator access and DNS settings for unexpected changes.</p>\n'
              '<p>If you suspect someone previously gained unauthorized access to your router, installing an '
              'update alone may not be sufficient. Contact TP-Link or your internet provider for recovery '
              'instructions and change potentially exposed passwords from a trusted device.</p>\n'
              '<p>Avoid restoring an old configuration automatically if you suspect it contains unauthorized '
              'settings.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="does-every-tp-link-router-need-the-same-security-update">Does every TP-Link router '
              'need the same security update?</h3>\n'
              '<p>No. Security updates depend on the exact model, hardware revision, firmware branch and '
              'sometimes the region where the router was purchased. Always check the affected-products table '
              'in the relevant advisory.</p>\n'
              '<h3 id="can-i-install-us-firmware-on-an-indian-tp-link-router">Can I install US firmware on '
              'an Indian TP-Link router?</h3>\n'
              "<p>Don't assume the files are interchangeable. TP-Link advises customers to use firmware "
              "intended for their device's purchase region and hardware version. Contact support if the "
              'regional designation is unclear.</p>\n'
              '<h3 id="will-updating-tp-link-firmware-delete-my-settings">Will updating TP-Link firmware '
              'delete my settings?</h3>\n'
              '<p>It depends on the firmware release. Some updates preserve the existing configuration, '
              'while others require settings to be recreated. Read the release notes and save a compatible '
              'configuration backup before installing.</p>\n'
              '<h3 id="do-i-need-to-reset-my-router-after-a-security-update">Do I need to reset my router '
              'after a security update?</h3>\n'
              '<p>Not normally. First verify the installed firmware and test your connection. Only perform a '
              'factory reset when the manufacturer recommends it or when a specific recovery procedure '
              'requires it.</p>\n'
              '<h3 id="are-tp-link-deco-security-updates-installed-through-tether">Are TP-Link Deco security '
              'updates installed through Tether?</h3>\n'
              '<p>Deco mesh systems generally use the Deco app for firmware management. Follow the '
              'instructions for your exact Deco model rather than applying Archer or Tether update '
              'procedures.</p>\n'
              '<p>Manufacturer documentation and security advisories checked. No physical router was '
              'tested.</p>\n'},
    {'slug': 'tapo-camera-wifi-not-mobile-data',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'TP-Link Tapo, Apple and Samsung support documentation',
 'show_hero': True,
 'body_only': True,
 'faqs': [],
 'url': '/howto/tapo-camera-wifi-not-mobile-data/',
 'anchor_id': 'tapo-camera-wifi-not-mobile-data',
 'featured': False,
 'badge': 'Smart Home',
 'category': 'Wi-Fi & Mesh',
 'category_key': 'wifi',
 'meta_title': 'Tapo Camera Works on Wi-Fi but Not on Mobile Data',
 'meta_desc': 'Tapo camera works at home but won’t load on mobile data? Check phone permissions, test remote '
              'live view and find out which connection needs attention.',
 'headline': 'Tapo Camera Works on Wi-Fi but Not on Mobile Data',
 'short_title': 'Tapo Camera Works on Wi-Fi but Not on Mobile Data',
 'excerpt': 'Use the same camera and phone to separate home Wi-Fi, cellular access and remote viewing '
            'problems.',
 'date_published': '2026-12-23',
 'date_modified': '2026-12-23',
 'publish_timestamp': '2026-12-23T10:33:56Z',
 'read_time': '6 min read',
 'tags': ['Smart Home', 'Wi-Fi Troubleshooting'],
 'image': '/images/howto/tapo-camera-wifi-not-mobile-data.webp',
 'image_alt': 'Phone displaying Tapo camera controls beside a powered indoor Wi-Fi camera and router.',
 'image_caption': 'Keep the camera connected to your router. Switch only the phone you use to view it.',
 'body_html': '\n'
              '<p>If your Tapo camera works on home Wi-Fi but won’t load on mobile data, turn off Wi-Fi on '
              '<strong>your phone only</strong>. Leave the camera connected at home. Open a website, then '
              'start a fresh Live View in Tapo. If the website loads, check whether Tapo itself can use '
              'cellular data.</p>\n'
              '\n'
              '<p>You can run this test while standing beside the camera. That makes it easy to tell a live '
              'picture from the last image the app saved.</p>\n'
              '<h2 id="test-the-same-camera-on-two-connections">Test the same camera on two connections</h2>\n'
              '<p>Use the same phone, Tapo account and camera throughout. Keep the video quality unchanged for '
              'this first comparison.</p>\n'
              '<ol type="1">\n'
              '<li>Connect the phone to the camera’s home Wi-Fi. Turn off mobile data briefly so it can’t take '
              'over if Wi-Fi drops.</li>\n'
              '<li>Open the camera in Tapo. Move a hand through its field of view and check that you see the '
              'movement on your phone.</li>\n'
              '<li>Close Live View. Turn mobile data back on and turn off Wi-Fi in the phone’s settings. Check '
              'that the phone shows a cellular connection and can load a new webpage.</li>\n'
              '<li>Open the same camera again. Repeat the movement test. If video fails, note the exact '
              'message or whether you see a spinning circle.</li>\n'
              '</ol>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">What happened</th>\n'
              '<th scope="col">What to check next</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>The website and Tapo both fail on mobile data</td>\n'
              '<td>Start with the phone’s cellular service. Changing camera settings won’t restore the phone’s '
              'internet access.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>The website works, but Tapo only streams on home Wi-Fi</td>\n'
              '<td>Check Tapo’s mobile data permission, then try a third connection.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Neither Wi-Fi nor mobile data shows live video</td>\n'
              '<td>Check camera power, the home network and whether you selected the right camera in the '
              'app.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>The stream opens on both, then pauses on mobile data</td>\n'
              '<td>Look for a <strong>Continue</strong> prompt. A pause after playback starts has a different '
              'cause from a stream that never opens.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<h2 id="check-whether-your-phone-lets-tapo-use-mobile-data">Check whether your phone lets Tapo '
              'use mobile data</h2>\n'
              '<p>A phone can open websites and receive messages while one app is restricted to Wi-Fi. Check '
              'the setting for <strong>Tapo</strong> specifically.</p>\n'
              '<figure class="guide-figure"><img '
              'src="/images/howto/tapo-camera-iphone-cellular-data-settings.webp" alt="Phone showing the '
              'cellular data setting for the Tapo app beside a Wi-Fi camera." width="1200" height="675" '
              'loading="lazy" decoding="async" '
              'style="width:100%;height:auto;border-radius:var(--radius-md)"><figcaption>Find the Tapo app in '
              'your phone’s cellular settings and allow mobile data.</figcaption></figure>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">Phone</th>\n'
              '<th scope="col">Where to look</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>iPhone</td>\n'
              '<td>Open <strong>Settings → Cellular</strong> or <strong>Mobile Data</strong>. Scroll to the '
              'apps, tap <strong>Show All</strong> if needed and turn on Tapo.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Samsung Galaxy</td>\n'
              '<td>Open <strong>Settings → Connections → Data usage → Allowed networks for apps</strong>. '
              'Choose <strong>Tapo → Mobile data or Wi-Fi</strong> if the option is available.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Other Android phones</td>\n'
              '<td>Open Tapo’s app info and look for mobile data or network access settings. Menu names vary. '
              'If you only see a background data switch, leave it alone for this test with Tapo open.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p><a href="https://support.apple.com/en-us/109323" rel="nofollow">Apple</a> and <a '
              'href="https://www.samsung.com/us/support/answer/ANS10002914/" rel="nofollow">Samsung</a> show '
              'how to check these controls. After a change, leave Wi-Fi off, close the camera view and reopen '
              'it. If the live picture now moves, you can stop here.</p>\n'
              '<h2 id="try-wi-fi-away-from-home">Try Wi-Fi away from home</h2>\n'
              '<p>Connect the same phone to a trusted Wi-Fi network away from the camera, such as a friend’s '
              'home network. You can also use a second phone’s hotspot. <strong>Only the viewing phone changes '
              'networks.</strong> The camera stays on its usual connection.</p>\n'
              '<figure class="guide-figure"><img '
              'src="/images/howto/tapo-camera-test-on-another-phone-hotspot.webp" alt="Two smartphones with a '
              'mobile hotspot enabled on one and a security camera view on the other." width="1200" '
              'height="675" loading="lazy" decoding="async" '
              'style="width:100%;height:auto;border-radius:var(--radius-md)"><figcaption>Connect the viewing '
              'phone to a second phone’s hotspot; leave the camera on its usual home '
              'network.</figcaption></figure>\n'
              '<p>This extra check matters because a Tapo camera can show live video over the local network '
              'even if the home internet connection is down. A successful view from a different network '
              'confirms that the camera can send video outside your home at that moment.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">Result on the other Wi-Fi network</th>\n'
              '<th scope="col">Next step</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Live View works there but fails on your phone’s mobile data</td>\n'
              '<td>Recheck the app’s data settings and try cellular service in another location. If another '
              'carrier works, record that detail for support.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Live View fails on both remote connections</td>\n'
              '<td>Check the camera’s access to the internet at home and whether other Tapo cameras also fail '
              'remotely.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Video loads slowly or freezes on both</td>\n'
              '<td>Lower the video quality once. If that helps, compare the camera’s Wi-Fi signal and your '
              'home upload activity.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<h2 id="when-the-camera-works-only-inside-your-home">When the camera works only inside your '
              'home</h2>\n'
              '<p>First check a website from a phone on the camera’s home Wi-Fi with mobile data off. If that '
              'fails too, follow the <a href="/howto/wifi-connected-no-internet-android-iphone/">Wi-Fi '
              'connected but no internet checks</a> before touching the camera.</p>\n'
              '<p>If home Live View works but remote views fail, test one viewing phone at a time. If you use '
              'other viewers or an NVR, stop those streams briefly and retry. If the home connection works, '
              'open your <a href="/howto/access-my-router-settings-page/">router’s settings</a> and find the '
              'camera in its device list. Look for a paused device, a schedule or an access rule that blocks '
              'its internet connection. A phone on the same network may have different permissions.</p>\n'
              '<p>Check the account and <strong>Home</strong> selected in Tapo if the camera disappears from '
              'the device list entirely. If the camera is there, update the Tapo app and check <strong>Me → '
              'Firmware Update</strong> when you’re at home. Keep the camera powered during an update.</p>\n'
              '<p>If you use a personal VPN, compare one remote viewing attempt with it paused, then reconnect '
              'it. Restore the phone’s normal Wi-Fi and VPN settings after testing. Leave managed security '
              'settings alone. You don’t need to open inbound router ports or expose the camera directly to '
              'the internet for these checks.</p>\n'
              '<h3 id="when-a-lower-video-quality-works">When a lower video quality works</h3>\n'
              '<p>Open the camera’s settings and look for <strong>Network Connection</strong> or '
              '<strong>Device Info → Wi-Fi Network</strong>. On supported models, tapping the Wi-Fi icon shows '
              'the signal reading, called RSSI.</p>\n'
              '<p><a href="https://www.tp-link.com/us/support/faq/3261/" rel="nofollow">TP-Link rates readings '
              'below −70 dBm as poor</a>. For example, −76 dBm is weaker than −58 dBm. The phone’s signal bars '
              'tell you little about the signal at a camera mounted outside a brick wall.</p>\n'
              '<p>If the camera’s signal looks good but video breaks up during a cloud backup, pause the '
              'backup and retry at the original quality. Remote viewing uses your home connection’s upload '
              'capacity. The <a href="/howto/internet-lags-when-uploading/">upload lag test</a> can help you '
              'check that pattern.</p>\n'
              '<h2 id="what-to-send-tp-link-if-live-view-still-fails">What to send TP-Link if Live View still '
              'fails</h2>\n'
              '<p>Record the camera model, firmware version, phone model, Tapo app version and the time of the '
              'failed attempt. Include the error message and the results for home Wi-Fi, mobile data and the '
              'other Wi-Fi network.</p>\n'
              '<p>A useful example is “Live View works on my home Wi-Fi and a second home network. It spins on '
              'mobile data, although websites open.” This gives support a specific result to investigate '
              'without sharing camera footage, passwords or a home address.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="do-i-need-tapo-care-to-watch-my-camera-away-from-home">Do I need Tapo Care to watch my '
              'camera away from home?</h3>\n'
              '<p>No. TP-Link includes Live View <a href="https://www.tp-link.com/in/support/faq/2945/" '
              'rel="nofollow">with and without Tapo Care</a>. A cloud recording plan won’t fix a phone that '
              'blocks cellular access for Tapo. Check whether you can open a fresh live stream before '
              'troubleshooting saved clips.</p>\n'
              '<h3 id="why-does-tapo-ask-me-to-continue-watching">Why does Tapo ask me to continue '
              'watching?</h3>\n'
              '<p>TP-Link applies a <a href="https://www.tp-link.com/us/support/faq/2720/" rel="nofollow">time '
              'limit to continuous remote viewing</a>. If you see live video and later get a '
              '<strong>Continue</strong> prompt, tap it to resume. If the stream never opens or shows '
              '<strong>Try Again</strong> immediately, use the connection tests above.</p>\n'
              '<h3 id="should-i-reset-the-camera-if-it-works-on-home-wi-fi">Should I reset the camera if it '
              'works on home Wi-Fi?</h3>\n'
              '<p>Leave it connected while you compare the phone’s networks. Resetting the camera can force '
              'you to set it up again and won’t change a cellular restriction on the phone. If both remote '
              'tests still fail, follow <a href="https://www.tp-link.com/us/support/faq/2746/" '
              'rel="nofollow">TP-Link’s remote viewing checks</a> or contact support.</p>\n'
              '<p><em>Checked against TP-Link, Apple and Samsung documentation on December 23, 2026. The '
              'signal readings and support message are examples. No camera was tested.</em></p>',
 'related_links': [{'title': 'Wi-Fi Connected but No Internet on Android & iPhone',
                    'url': '/howto/wifi-connected-no-internet-android-iphone/'},
                   {'title': 'Why Does My Internet Lag When I Upload?',
                    'url': '/howto/internet-lags-when-uploading/'},
                   {'title': 'How Do I Access My Router Settings Page?',
                    'url': '/howto/access-my-router-settings-page/'}]},
    {'slug': 'android-auto-works-usb-not-wireless',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'Google Android Auto Help and Ford support documentation',
 'show_hero': True,
 'body_only': True,
 'faqs': [],
 'url': '/howto/android-auto-works-usb-not-wireless/',
 'anchor_id': 'android-auto-works-usb-not-wireless',
 'featured': False,
 'badge': 'Connected Devices',
 'category': 'Wi-Fi & Mesh',
 'category_key': 'wifi',
 'meta_title': 'Android Auto Works With USB but Not Wirelessly',
 'meta_desc': 'Android Auto works with USB but won’t connect wirelessly? Check your car’s wireless support, '
              'pair your phone and test the connection without a cable.',
 'headline': 'Android Auto Works With USB but Not Wirelessly',
 'short_title': 'Android Auto Works With USB but Not Wirelessly',
 'excerpt': 'Check wireless projection support, Bluetooth pairing and Wi-Fi before rebuilding the connection.',
 'date_published': '2026-12-23',
 'date_modified': '2026-12-23',
 'publish_timestamp': '2026-12-23T10:33:55Z',
 'read_time': '6 min read',
 'tags': ['Connected Devices', 'Wi-Fi Troubleshooting'],
 'image': '/images/howto/android-auto-wireless-connection.webp',
 'image_alt': 'Parked car dashboard with a phone and unplugged USB cable in the centre console',
 'image_caption': 'Keep the car parked while you compare wired and wireless Android Auto.',
 'body_html': '\n'
              '<p>If Android Auto works with USB but won’t connect wirelessly, first check whether your exact '
              'car stereo supports <strong>wireless Android Auto</strong>. Some systems only work by cable. If '
              'yours worked wirelessly before, unplug the phone, select it on the car’s display and check that '
              'Bluetooth, Wi-Fi and Location are on.</p>\n'
              '\n'
              '<p><strong>Park the car before you start.</strong> Keep it parked while you change settings, '
              'check pairing codes and test the display.</p>\n'
              '<h2 id="has-it-ever-worked-without-the-cable">Has it ever worked without the cable?</h2>\n'
              '<p>Think back to the last time Maps appeared on the dashboard. Was a cable plugged into the '
              'phone? Was there a small wireless adapter in the car’s USB port? Those details tell you which '
              'connection to troubleshoot.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">What worked before</th>\n'
              '<th scope="col">Where to start</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Android Auto has only ever worked over USB</td>\n'
              '<td>Check the exact model year, trim and stereo in the vehicle manual. Look for the word '
              '<strong>wireless</strong> beside Android Auto.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>It worked without a cable until recently</td>\n'
              '<td>Skip to <a href="#if-wireless-android-auto-stopped-working">restoring a previously working '
              'connection</a>.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>It worked through a USB adapter</td>\n'
              '<td>Check that the adapter powers up. Follow its pairing instructions, since the phone may have '
              'been connecting to the adapter.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>It worked with someone else’s phone in this car</td>\n'
              '<td>Check which phone the display has selected and whether your own phone meets the wireless '
              'requirements.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>Google’s <a href="https://support.google.com/androidauto/answer/6348019?hl=en" '
              'rel="nofollow">wireless requirements</a> include a compatible Android phone with an active data '
              'plan and <strong>5 GHz Wi-Fi</strong> support. Google lists Android 11 or later for compatible '
              'phones and excludes Android Go edition.</p>\n'
              '<p>The 5 GHz requirement describes the phone’s Wi-Fi radio. A 5G symbol beside the signal bars '
              'tells you about mobile service. You can have excellent 5G coverage and still own a stereo that '
              'only supports wired Android Auto.</p>\n'
              '<h2 id="compare-usb-bluetooth-and-wireless-android-auto">Compare USB, Bluetooth and wireless '
              'Android Auto</h2>\n'
              '<p>These checks answer three separate questions. Try them with the same phone, with any '
              'wireless adapter unplugged if you’re testing the car’s built-in system.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/android-auto-usb-data-cable.webp" '
              'alt="Android phone linked to a car USB port with a data cable" width="1280" height="720" '
              'loading="lazy" decoding="async" '
              'style="width:100%;height:auto;border-radius:var(--radius-md)"><figcaption>A working USB '
              'connection confirms wired projection, not wireless compatibility.</figcaption></figure>\n'
              '<div class="table-wrap tests"><table>\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">Test</th>\n'
              '<th scope="col">What counts as success</th>\n'
              '<th scope="col">What it confirms</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>USB cable</td>\n'
              '<td>Android Auto opens on the dashboard.</td>\n'
              '<td>Wired projection works.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Bluetooth</td>\n'
              '<td>The car shows your phone connected for calls.</td>\n'
              '<td>The phone is paired for calls.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Wireless launch</td>\n'
              '<td>Android Auto opens with the cable disconnected.</td>\n'
              '<td>Wireless projection works.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>If the first two checks pass, open the vehicle’s device list. Look for an Android Auto icon '
              'or a phone projection setting beside your phone. On some systems, you can pair a phone for '
              'calls without accepting the separate Android Auto prompt.</p>\n'
              '<h2 id="pair-a-phone-for-wireless-android-auto">Pair a phone for wireless Android Auto</h2>\n'
              '<p>Google’s <a href="https://support.google.com/androidauto/answer/6348029?hl=en" '
              'rel="nofollow">wireless setup guide</a> starts with Bluetooth pairing. If your car already '
              'lists your phone for calls, select it and check for an Android Auto prompt before adding it '
              'again.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/android-auto-bluetooth-pairing.webp" '
              'alt="Phone and car display showing the same Bluetooth pairing code" width="1280" height="720" '
              'loading="lazy" decoding="async" '
              'style="width:100%;height:auto;border-radius:var(--radius-md)"><figcaption>Compare the pairing '
              'codes shown on your own phone and dashboard before confirming.</figcaption></figure>\n'
              '<ol type="1">\n'
              '<li>With the car parked and the display on, unplug the USB cable. Keep your phone unlocked '
              'while you set it up.</li>\n'
              '<li>Turn on <strong>Bluetooth</strong>, <strong>Wi-Fi</strong> and <strong>Location</strong> on '
              'the phone. Make sure mobile data is available.</li>\n'
              '<li>Open the car’s phone or device menu and choose the option to add a phone. On the phone, '
              'open <strong>Settings → Bluetooth</strong> and select the car when it appears.</li>\n'
              '<li>If both screens display a pairing code, check that the codes match before confirming. '
              'Follow the prompts on both screens, including the request to start Android Auto.</li>\n'
              '<li>If the dashboard stays on the phone menu, tap <strong>Android Auto</strong> on the car '
              'display. Look for the Android Auto launcher or your navigation app while the cable is still '
              'unplugged.</li>\n'
              '</ol>\n'
              '<p>The menu labels depend on the stereo. For example, <a '
              'href="https://www.me.ford.com/en/kwt/ownersite/discover-your-ford/taurus/connecting-your-smartphone/" '
              'rel="nofollow">Ford’s Taurus SYNC 4 guide</a> uses <strong>Settings → Phone List → Add '
              'Phone</strong>. The prompt to enable Android Auto comes after you start adding the phone.</p>\n'
              '<h2 id="if-wireless-android-auto-stopped-working">If wireless Android Auto stopped '
              'working</h2>\n'
              '<p>Try one parked start with just your phone nearby. If the dashboard normally picks another '
              'driver’s phone, select yours in the car’s device list. If that fixes it, check whether the '
              'stereo lets you choose a preferred phone.</p>\n'
              '<p>Check that Android Auto is enabled in the vehicle settings. Restart the phone and restart '
              'the infotainment system using the vehicle manual. Check for phone or Android Auto updates. If '
              'you use an aftermarket receiver, look up its exact model on the manufacturer’s support site for '
              'firmware updates.</p>\n'
              '<h3 id="rebuild-one-pairing-first">Rebuild one pairing first</h3>\n'
              '<p>If the car still lists the phone but won’t launch Android Auto, remove the pairing for that '
              'phone in the car’s menu. On Android, open the saved Bluetooth devices, select the car and tap '
              '<strong>Forget</strong>. Follow the <a href="#pair-a-phone-for-wireless-android-auto">pairing '
              'steps</a> again.</p>\n'
              '<p>Google also documents a broader option for <a '
              'href="https://support.google.com/androidauto/answer/6348190?hl=en" rel="nofollow">trouble '
              'connecting to a second car</a>. Search the phone’s settings for <strong>Android Auto</strong>, '
              'open <strong>Previously connected cars</strong> and tap the menu in the upper corner.</p>\n'
              '<p><strong>Forget all cars</strong> clears the whole Android Auto list. If you use several '
              'vehicles, expect to set those connections up again. Save this step for when you’re ready to do '
              'that. After clearing the list, Google recommends trying USB again before you repeat the '
              'wireless pairing steps.</p>\n'
              '<h3 id="if-the-dashboard-opens-but-maps-wont-load">If the dashboard opens but Maps won’t '
              'load</h3>\n'
              '<p>Once the Android Auto launcher appears wirelessly, the phone has connected to the display. '
              'While parked, check whether the phone itself can load a new search or stream music. If the '
              'phone also fails, investigate its internet connection before pairing again.</p>\n'
              '<p>Keep Wi-Fi on while Android Auto is running. To test mobile data on its own, end the Android '
              'Auto session first. Turn off Wi-Fi on the phone, open a new webpage, then turn Wi-Fi back on '
              'before reconnecting to the car.</p>\n'
              '<p>If the phone loads the page on mobile data but fails on home Wi-Fi in the driveway, try the '
              'page again indoors. If it works there, <a href="/howto/wifi-slow-in-one-room/">check Wi-Fi '
              'coverage near the driveway</a>. If it fails throughout the house, follow the <a '
              'href="/howto/wifi-connected-no-internet-android-iphone/">Android internet connection '
              'checks</a>.</p>\n'
              '<h2 id="what-to-record-if-it-still-wont-connect">What to record if it still won’t connect</h2>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">Result</th>\n'
              '<th scope="col">What to tell support</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>A second compatible phone works wirelessly</td>\n'
              '<td>Give phone support your model, Android version and the exact message you saw.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Two compatible phones work only over USB</td>\n'
              '<td>Ask the vehicle or stereo manufacturer to confirm wireless support for the installed unit '
              'and its software version.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>It connects only after you select the phone manually</td>\n'
              '<td>Tell the dealer which phone the vehicle selects first and whether another paired phone was '
              'nearby.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>Before you call it fixed, try the next normal parked start without plugging in. Check that '
              'the correct phone connects and an app opens on the dashboard.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="do-i-need-a-wi-fi-hotspot-subscription-in-the-car">Do I need a Wi-Fi hotspot '
              'subscription in the car?</h3>\n'
              '<p>Google lists an active phone data plan and a compatible phone and stereo for wireless '
              'Android Auto. A separate in-car hotspot subscription isn’t a standard requirement. Keep the '
              'phone’s Wi-Fi switched on so it can connect to the vehicle.</p>\n'
              '<h3 id="why-can-i-answer-calls-but-cant-see-google-maps">Why can I answer calls but can’t see '
              'Google Maps?</h3>\n'
              '<p>Bluetooth calling can work independently of Android Auto. Open the vehicle’s phone list, '
              'select the phone you’re using and look for the Android Auto option. If the option only appears '
              'when you plug in, check the wireless capabilities of that stereo.</p>\n'
              '<h3 id="can-i-make-a-wired-only-car-wireless-through-a-phone-setting">Can I make a wired-only '
              'car wireless through a phone setting?</h3>\n'
              '<p>A phone setting can’t add wireless projection to a wired-only stereo. If you previously used '
              'an adapter, check whether it’s still connected to the correct USB port. Otherwise, the working '
              'USB connection is the simplest way to keep using Android Auto.</p>\n'
              '<p><em>Setup steps checked against Google and Ford documentation on December 23, 2026. The Ford '
              'menu is a model-specific example. No vehicle was tested.</em></p>',
 'related_links': [{'title': 'Wi-Fi Connected but No Internet on Android & iPhone',
                    'url': '/howto/wifi-connected-no-internet-android-iphone/'},
                   {'title': 'Wi-Fi Slow in One Room? Try This Two-Spot Test',
                    'url': '/howto/wifi-slow-in-one-room/'}]},
    {'slug': 'hp-printer-offline-after-router-change',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'HP, Microsoft and Apple support documentation',
 'show_hero': True,
 'body_only': True,
 'faqs': [],
 'url': '/howto/hp-printer-offline-after-router-change/',
 'anchor_id': 'hp-printer-offline-after-router-change',
 'featured': False,
 'badge': 'Printer Troubleshooting',
 'category': 'Wi-Fi & Mesh',
 'category_key': 'wifi',
 'meta_title': 'HP Printer Offline After a Router Change? Check This First',
 'meta_desc': 'Is your HP printer offline after changing routers? Read its network report, reconnect to the '
              'right Wi-Fi and clear a stuck print job on Windows or Mac.',
 'headline': 'HP Printer Offline After a Router Change? Check This First',
 'short_title': 'HP Printer Offline After a Router Change? Check This First',
 'excerpt': 'Reconnect the printer to the new router, then distinguish its network address from a stale print '
            'queue.',
 'date_published': '2026-12-23',
 'date_modified': '2026-12-23',
 'publish_timestamp': '2026-12-23T10:33:54Z',
 'read_time': '6 min read',
 'tags': ['Printer Troubleshooting', 'Wi-Fi Troubleshooting'],
 'image': '/images/howto/hp-printer-offline-after-router-change.webp',
 'image_alt': 'HP DeskJet printer beside a wireless router and Windows laptop',
 'image_caption': 'Check the network before reinstalling your printer.',
 'body_html': '\n'
              '<p>If your HP printer shows <strong>Offline</strong> after a router change, print a network '
              'report and compare its Wi-Fi name with the one your computer uses. If the printer still lists '
              'the old network, reconnect it. If both names match, check whether another device can print '
              'before reinstalling anything.</p>\n'
              '\n'
              '<p>A steady blue Wi-Fi light can be misleading. The printer may have joined the guest network, '
              'or your laptop may still be sending jobs to an address the old router assigned.</p>\n'
              '<h2 id="print-the-report-that-shows-where-your-hp-printer-connected">Print the report that '
              'shows where your HP printer connected</h2>\n'
              '<p>Load plain paper and look for <strong>Network Configuration Page</strong> or '
              '<strong>Wireless Network Test Report</strong> in the printer’s Reports or Wireless menu. On an '
              '<a href="https://support.hp.com/in-en/document/ish_8725901-8725948-16" rel="nofollow">HP '
              'DeskJet 2800, 4200 or 4900 series</a>, press the <strong>Wireless</strong> and '
              '<strong>Information</strong> buttons together. Both reports should print.</p>\n'
              '<p>Other models use different buttons. Look up your model’s report instructions before holding '
              'down any keys. Some longer button presses change the printer’s network settings.</p>\n'
              '<h3 id="three-lines-to-read-on-the-report">Three lines to read on the report</h3>\n'
              '<p>Suppose your laptop is on <strong>MapleHome</strong>. Here’s how to read an example report '
              'from the printer. The network names are fictional.</p>\n'
              '<figure class="guide-figure"><img '
              'src="/images/howto/hp-printer-network-configuration-report.webp" alt="Printed network report '
              'with MapleHome-Guest and IPv4 address 192.168.1.2" width="1280" height="720" loading="lazy" '
              'decoding="async" '
              'style="width:100%;height:auto;border-radius:var(--radius-md)"><figcaption>Compare the SSID and '
              'IPv4 address with your computer’s current network. The values shown match the fictional example '
              'above.</figcaption></figure>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">Report field</th>\n'
              '<th scope="col">What the example tells you</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Connection status — Connected</td>\n'
              '<td>The printer joined a Wi-Fi network. You still need to check which one.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Network name (SSID) — MapleHome-Guest</td>\n'
              '<td>The printer joined the guest network. A guest isolation setting could prevent the laptop '
              'from reaching it.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>IPv4 address — <a href="/ip/192-168-1-2/">192.168.1.2</a></td>\n'
              '<td>The printer has a local address. It can change when you move the printer to the main '
              'network.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>Here, the first fix is to move the printer to <strong>MapleHome</strong>. Leave the <a '
              'href="/howto/guest-wifi-network-setup/">guest network’s isolation settings</a> in place. Print '
              'a fresh report afterward so you’re working with the current address.</p>\n'
              '<p>If the report says <strong>Disconnected</strong>, look at the first failed item in the <a '
              'href="https://support.hp.com/us-en/document/ish_1997043-2952612-16" rel="nofollow">wireless '
              'test results</a>. A printer that can’t find the network needs a different check from one that '
              'finds it but rejects the password.</p>\n'
              '<h2 id="reconnect-the-printer-to-the-new-router">Reconnect the printer to the new router</h2>\n'
              '<p>Use the Wi-Fi name and password that work on your phone or laptop today. If you <a '
              'href="/howto/change-wifi-password/">changed the Wi-Fi details</a> during installation, the '
              'password on the new router’s sticker may already be out of date.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/hp-printer-router-lan-ethernet.webp" '
              'alt="Ethernet plug next to numbered router LAN ports with a printer nearby" width="1280" '
              'height="720" loading="lazy" decoding="async" '
              'style="width:100%;height:auto;border-radius:var(--radius-md)"><figcaption>On Ethernet-equipped '
              'printers, connect the cable to a LAN port, not the WAN port.</figcaption></figure>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">Your printer has</th>\n'
              '<th scope="col">How to reconnect</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>A touchscreen with Wireless Setup Wizard</td>\n'
              '<td>If the printer still retains the old network, follow HP’s model-specific steps to restore '
              'network settings first. Then open <strong>Setup</strong>, <strong>Network</strong> or '
              '<strong>Wireless</strong> and choose <strong>Wireless Setup Wizard</strong>, select the main '
              'Wi-Fi name and enter its password.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Buttons and a small display, or no screen</td>\n'
              '<td>Follow HP’s setup-mode instructions for the exact model. Open the HP app and use the option '
              'to add or set up a printer within two hours of restoring Wi-Fi setup mode.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>An Ethernet cable to the old router</td>\n'
              '<td>Move the cable to a LAN port on the new router. Check the wired network section of the '
              'fresh report.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>HP’s <a href="https://support.hp.com/hk-en/document/ish_1736500-1626554-16" '
              'rel="nofollow">router-change instructions</a> cover the different control panels. If the '
              'printer can’t see your new Wi-Fi, check which bands the model supports. A 2.4 GHz printer needs '
              'that band available, even if your laptop is using 5 GHz.</p>\n'
              '<p><strong>A network starting with DIRECT- and containing HP is usually the printer’s Wi-Fi '
              'Direct connection.</strong> You can print that way without using the router. For this test, put '
              'the laptop back on your home Wi-Fi so you can tell whether ordinary network printing '
              'works.</p>\n'
              '<h2 id="the-wi-fi-name-matches-but-the-computer-still-says-offline">The Wi-Fi name matches, but '
              'the computer still says Offline</h2>\n'
              '<p>Try printing one short document from another device on the same home network. If your '
              'printer supports AirPrint, an iPhone on that Wi-Fi can do the test. Check that the document '
              'actually comes out.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">Result</th>\n'
              '<th scope="col">Next check</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>The phone prints, but the laptop can’t</td>\n'
              '<td>Inspect the laptop’s selected printer and print queue. Leave the printer connected.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Neither device finds the printer</td>\n'
              '<td>Check guest or device isolation. Compare the printer’s current address with the device list '
              'in your <a href="/howto/access-my-router-settings-page/">router settings</a>.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>The printer appears twice</td>\n'
              '<td>Send a single page to the newly discovered entry. Keep the older one until you know which '
              'entry works.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<h3 id="on-windows-11">On Windows 11</h3>\n'
              '<figure class="guide-figure"><img '
              'src="/images/howto/windows-11-hp-printer-open-print-queue.webp" alt="Laptop displaying the '
              'Printers &amp; scanners screen and Open print queue control" width="1280" height="720" '
              'loading="lazy" decoding="async" '
              'style="width:100%;height:auto;border-radius:var(--radius-md)"><figcaption>Select your printer, '
              'then choose Open print queue. Menu details vary by Windows version.</figcaption></figure>\n'
              '<ol type="1">\n'
              '<li>Open <strong>Settings → Bluetooth &amp; devices → Printers &amp; scanners</strong>. Select '
              'the HP printer and open its print queue.</li>\n'
              '<li>Look for a stalled document. Cancel only your own stuck job if you no longer need it. Check '
              'for older copies before sending another.</li>\n'
              '<li>If the queue stays offline, run the printer troubleshooter in <strong>Get Help</strong>. '
              'Under <strong>Printers &amp; scanners</strong>, use <strong>Add device</strong> to look for the '
              'printer at its current address.</li>\n'
              '</ol>\n'
              '<p>A printer added manually by IP can keep its old address in Windows after a router swap. If '
              'Windows finds a working entry for the same model, print from it before deciding whether to <a '
              'href="https://support.microsoft.com/en-us/windows/hardware/printer/troubleshooting-offline-printer-problems-in-windows" '
              'rel="nofollow">remove the old printer entry</a>.</p>\n'
              '<h3 id="on-a-mac">On a Mac</h3>\n'
              '<p>Open <strong>Print Center</strong> and select the printer. If the queue is paused, choose '
              '<strong>Resume</strong>. If the printer stays unavailable, open <strong>System Settings → '
              'Printers &amp; Scanners</strong> and look for the current printer under <strong>Add Printer, '
              'Scanner, or Fax</strong>.</p>\n'
              '<h2 id="confirm-the-fix-from-the-computer-that-failed">Confirm the fix from the computer that '
              'failed</h2>\n'
              '<p>Open a one-page document on the original laptop, select the HP printer by name and print one '
              'copy. Once it comes out, check that the job disappears from the queue. The report printed from '
              'the printer’s own buttons never tested this last part of the connection.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="can-i-use-my-old-wi-fi-name-and-password-on-the-new-router">Can I use my old Wi-Fi name '
              'and password on the new router?</h3>\n'
              '<p>Yes, if you control the network and the old password is still secure. Devices may reconnect '
              'when the name, password and security mode are compatible. If the printer is the only device '
              'left offline, reconnecting just the printer is usually less disruptive.</p>\n'
              '<h3 id="does-my-laptop-need-to-use-24-ghz-too">Does my laptop need to use 2.4 GHz too?</h3>\n'
              '<p>Usually no. A laptop on 5 GHz can reach a printer on 2.4 GHz when the router connects both '
              'bands to the same local network. Check guest isolation if the devices can get online but can’t '
              'find each other.</p>\n'
              '<h3 id="should-i-factory-reset-the-hp-printer">Should I factory reset the HP printer?</h3>\n'
              '<p>Start with the printer’s Wi-Fi setup mode if it needs new network details. A full reset can '
              'clear unrelated preferences. If another device can print through your new router, work on the '
              'affected computer’s printer entry and queue first.</p>\n'
              '<p><em>Checked against HP, Microsoft and Apple documentation on December 23, 2026. The network '
              'report is a worked example. No printer was tested.</em></p>',
 'related_links': [{'title': 'How to Change Your Wi-Fi Name (SSID) & Password',
                    'url': '/howto/change-wifi-password/'},
                   {'title': 'How to Set Up a Secure Guest Wi-Fi Network',
                    'url': '/howto/guest-wifi-network-setup/'},
                   {'title': 'How Do I Access My Router Settings Page?',
                    'url': '/howto/access-my-router-settings-page/'}]},
    {'slug': 'iptv-keeps-buffering',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'Google and TP-Link support documentation',
 'show_hero': True,
 'body_only': True,
 'faqs': [],
 'url': '/howto/iptv-keeps-buffering/',
 'anchor_id': 'iptv-keeps-buffering',
 'featured': False,
 'badge': 'Internet Troubleshooting',
 'category': 'Wi-Fi & Mesh',
 'category_key': 'wifi',
 'meta_title': 'IPTV Keeps Buffering? Check Your Router First',
 'meta_desc': 'Find out why IPTV keeps buffering. Compare the same live channel on Wi-Fi and Ethernet, check '
              'your set-top box port and learn when to call your provider.',
 'headline': 'IPTV Keeps Buffering? Check Your Router First',
 'short_title': 'IPTV Keeps Buffering? Check Your Router First',
 'excerpt': 'Compare the same live TV channel over Ethernet and Wi-Fi, then check the provider box port.',
 'date_published': '2026-12-23',
 'date_modified': '2026-12-23',
 'publish_timestamp': '2026-12-23T07:04:24Z',
 'read_time': '6 min read',
 'tags': ['Internet Troubleshooting', 'Wi-Fi & Mesh'],
 'image': '/images/howto/iptv-buffering-live-sports-tv.webp',
 'image_alt': 'Living room television showing a live football match paused on a buffering spinner.',
 'body_html': '\n'
              '<p>If IPTV keeps buffering, try the same live channel on the same TV with an Ethernet cable '
              'running directly to your main router. If the picture clears, check the Wi-Fi connection at the '
              'TV. If your provider supplied a set-top box, first check which router port the box should '
              'use.</p>\n'
              '\n'
              '<p>A speed test on your phone can look fine while the TV freezes. The phone may be using a '
              'different Wi-Fi band or connecting to a different mesh unit. Even the same channel can behave '
              'differently on two devices if one player automatically lowers the picture quality.</p>\n'
              '<h2 id="is-it-a-tv-app-or-a-box-from-your-internet-provider">Is it a TV app or a box from your '
              'internet provider?</h2>\n'
              '<p>The <strong>IPTV/VLAN</strong> setting in your router is for services that require special '
              'network settings. Leave it alone until you know how your TV service reaches the screen.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">How you watch</th>\n'
              '<th scope="col">Where to start</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>An app on a smart TV, Fire TV, Apple TV or another streaming device</td>\n'
              '<td>Test the device’s normal internet connection. An app that works over ordinary broadband '
              'generally needs no special IPTV port.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>A box your internet provider connected to a specific router port</td>\n'
              '<td>Check that cable and the port assignment. Your provider may deliver live TV over a separate '
              'network.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>A provider box that also runs streaming apps</td>\n'
              '<td>Compare a live channel with an on-demand program. Some boxes receive live channels and '
              'on-demand shows in different ways.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>If the trouble started when you replaced the router or moved a provider’s box, <a '
              'href="#check-the-port-on-a-provider-supplied-box">check the assigned port first</a>.</p>\n'
              '<h2 id="test-the-same-live-channel-over-ethernet">Test the same live channel over '
              'Ethernet</h2>\n'
              '<p>Pick a channel that’s already freezing. If the player lets you choose picture quality, keep '
              'it the same during the comparison. Changing from automatic 4K playback to a lower resolution '
              'halfway through makes the result harder to interpret.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/router-lan-ethernet-to-iptv-box.webp" '
              'alt="Blue Ethernet cable connecting a router LAN port directly to a streaming box." '
              'width="1280" height="560" loading="lazy" decoding="async" '
              'style="width:100%;height:auto;border-radius:var(--radius-md)"><figcaption>For the wired test, '
              'connect the streaming device directly to the main router.</figcaption></figure>\n'
              '<ol type="1">\n'
              '<li>While the TV is on Wi-Fi, note the channel, the time and roughly how often the picture '
              'stops. Try another live channel in the same app.</li>\n'
              '<li>Connect the TV or streaming player directly to a LAN port on the main router. In the '
              'device’s network settings, confirm it shows <strong>Wired</strong> or '
              '<strong>Ethernet</strong>.</li>\n'
              '<li>Reopen the first channel. Watch long enough to cover the interval when you usually see a '
              'freeze. If it usually freezes every ten minutes, a minute of smooth video tells you very '
              'little.</li>\n'
              '<li>If the stream improves, switch back to Wi-Fi and see whether the problem returns. That '
              'extra check helps rule out a brief improvement in the channel feed.</li>\n'
              '</ol>\n'
              '<p>A cable plugged into a wireless mesh unit still leaves a Wi-Fi connection between that unit '
              'and the main router. If that’s your setup, <a '
              'href="/howto/mesh-wifi-backhaul-optimization/">check the link between mesh units</a> before '
              'ruling out Wi-Fi.</p>\n'
              '<h3 id="what-the-result-tells-you">What the result tells you</h3>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">What you see</th>\n'
              '<th scope="col">Where to look next</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Wired playback is smooth. The freezes return on Wi-Fi.</td>\n'
              '<td>Test the signal near the TV and the placement of the nearest mesh unit.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>One channel freezes on two devices. Other channels play normally.</td>\n'
              '<td>Report the channel and time to the TV service. A problem with that feed is possible.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Every channel freezes on one TV. Another device plays the same stream smoothly.</td>\n'
              '<td>Restart the player, check for app and system updates, then test again.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Different apps stall on multiple devices, even over Ethernet.</td>\n'
              '<td>Pause large transfers and retest. If the problem continues, check the broadband '
              'connection.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>If your subscription allows only one stream, stop playback on the TV before opening the same '
              'channel on your phone. Keep the phone on home Wi-Fi for this comparison. Using mobile data '
              'changes two things at once.</p>\n'
              '<h2 id="when-the-router-is-in-another-room">When the router is in another room</h2>\n'
              '<p>A streaming stick behind a wall-mounted TV can have a weaker signal than a phone on the '
              'sofa. Try the <a href="/howto/wifi-slow-in-one-room/">two-spot Wi-Fi test</a> with one reading '
              'beside the TV and another near the router. Use the same device for both readings.</p>\n'
              '<figure class="guide-figure"><img '
              'src="/images/howto/streaming-stick-behind-wall-mounted-tv.webp" alt="Streaming stick plugged '
              'into an HDMI port behind a wall-mounted television." width="1280" height="720" loading="lazy" '
              'decoding="async" '
              'style="width:100%;height:auto;border-radius:var(--radius-md)"><figcaption>Check Wi-Fi beside '
              'the streaming device, not just where you sit.</figcaption></figure>\n'
              '<p>If you have separate network names, try 5 GHz when the router is nearby. Across several '
              'walls, compare it with 2.4 GHz. Keep the connection that plays the same channel consistently. '
              'Google’s <a href="https://support.google.com/googletv/answer/10070482?hl=en" '
              'rel="nofollow">Google TV troubleshooting guide</a> also covers wired connections and system '
              'updates.</p>\n'
              '<p>If a cloud backup starts just as the match begins, pause it for one viewing test. A busy '
              'upload can <a href="/howto/internet-lags-when-uploading/">make other traffic wait</a>. If the '
              'same problem returns most evenings even with transfers paused, compare <a '
              'href="/howto/why-is-my-internet-slow-at-night/">daytime and evening results over '
              'Ethernet</a>.</p>\n'
              '<h2 id="check-the-port-on-a-provider-supplied-box">Check the port on a provider-supplied '
              'box</h2>\n'
              '<p>If live channels went blank after a router change but streaming apps still work, check the '
              'cable first. If the installer used a designated TV port, reconnect the box to that port.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">Router setting</th>\n'
              '<th scope="col">When it matters</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>IPTV port or LAN assignment</td>\n'
              '<td>Your provider uses a dedicated port for the box. Confirm the port number before moving the '
              'cable.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>VLAN ID</td>\n'
              '<td>Your provider separates TV from regular internet traffic. Get the correct ID from the '
              'provider.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>IGMP Proxy or IGMP Snooping</td>\n'
              '<td>Your provider uses multicast to deliver live channels. Ask which options and IGMP version '
              'your service requires.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>On supported TP-Link routers, the menu is <strong>Advanced → Network → IPTV/VLAN</strong>. '
              'The port numbers and VLAN values in <a href="https://www.tp-link.com/us/support/faq/1538/" '
              'rel="nofollow">TP-Link’s IPTV setup example</a> illustrate one configuration. Copying those '
              'numbers can interrupt an otherwise working internet connection.</p>\n'
              '<p>If the box runs through a powerline adapter or a separate network switch, temporarily bypass '
              'it. Run a cable from the assigned router port straight to the box. If the picture clears, '
              'reconnect one device at a time to find where the issue returns.</p>\n'
              '<h2 id="why-does-live-tv-buffer-when-replays-work">Why does live TV buffer when replays '
              'work?</h2>\n'
              '<p>A live player has less video available ahead of what you’re watching. Reducing the delay '
              'between the broadcast and your screen leaves even less time to absorb a brief interruption. '
              'This can be noticeable during live sports.</p>\n'
              '<p>On YouTube TV, open the three-dot menu during playback and choose <strong>Broadcast Delay → '
              'Default</strong>. Google <a href="https://support.google.com/youtubetv/answer/7129766?hl=en" '
              'rel="nofollow">recommends Default to minimize interruptions</a>. Other apps may use different '
              'names or offer no control over live delay.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="should-i-buy-a-faster-internet-plan-for-iptv">Should I buy a faster internet plan for '
              'IPTV?</h3>\n'
              '<p>First check what happens on a wired connection with other downloads paused. If the same '
              'channel still stalls while other streams play smoothly, a faster plan may change very little. '
              'If several devices struggle only when everyone streams together, compare your available speed '
              'with your services’ combined requirements.</p>\n'
              '<h3 id="what-if-my-tv-has-no-ethernet-port">What if my TV has no Ethernet port?</h3>\n'
              '<p>If your player supports an Ethernet adapter, use it for the wired test. Otherwise, try the '
              'same program on a second device near the TV and then near the router. A location-dependent '
              'improvement is a useful clue, although it can’t rule out a fault in the TV itself.</p>\n'
              '<h3 id="should-i-call-my-internet-provider-or-the-tv-service">Should I call my internet '
              'provider or the TV service?</h3>\n'
              '<p>Call the TV service first if one channel freezes across devices. If several unrelated '
              'services also stall over Ethernet, contact your broadband provider. Give them the channel, '
              'local time, device, connection type and what happened when you switched channels. Those details '
              'help them check the right part of the connection.</p>\n'
              '<p><em>The menu examples were checked against Google and TP-Link documentation on December 23, '
              '2026. The viewing comparisons are tests you can run at home.</em></p>',
 'related_links': [{'title': 'How to Check for Router Security Updates',
                    'url': '/howto/check-router-security-updates/'},
                   {'title': 'Find Your Router Settings Page',
                    'url': '/howto/access-my-router-settings-page/'}]},
    {'slug': 'tp-link-archer-ax12-security-update',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'TP-Link security advisory and regional firmware listings',
 'show_hero': True,
 'body_only': True,
 'faqs': [],
 'url': '/howto/tp-link-archer-ax12-security-update/',
 'anchor_id': 'tp-link-archer-ax12-security-update',
 'featured': False,
 'badge': 'Firmware Updates',
 'category': 'Router Security',
 'category_key': 'security',
 'meta_title': 'TP-Link Archer AX12 Security Update: Check Your Firmware',
 'meta_desc': 'Check your Archer AX12 hardware and firmware against TP-Link’s security advisory. Find the EU '
              'fix and see what to do if your region lists a different file.',
 'headline': 'TP-Link Archer AX12 Security Update: Check Your Firmware',
 'short_title': 'TP-Link Archer AX12 Security Update: Check Your Firmware',
 'excerpt': 'Check the Archer AX12 hardware and regional firmware line before installing the security fix.',
 'date_published': '2026-12-23',
 'date_modified': '2026-12-23',
 'publish_timestamp': '2026-12-23T07:04:23Z',
 'read_time': '6 min read',
 'tags': ['Firmware Updates', 'Router Security'],
 'image': '/images/howto/tp-link-archer-ax12-firmware-upgrade-cover.webp',
 'image_alt': 'TP-Link Archer router beside a laptop displaying the firmware upgrade panel.',
 'body_html': '\n'
              '<p>If you own a TP-Link Archer AX12, check the hardware version on its label before downloading '
              'firmware. TP-Link lists <strong>1.5.4 Build 20261118</strong> as the fix for <strong>Archer '
              'AX12 (EU) V1</strong>. Use the support page for the country where you bought the router, '
              'especially if the region code differs.</p><p>Using a different TP-Link router? See our <a href="/howto/tp-link-router-security-update/">TP-Link router security update guide</a> to check the correct model, region and firmware.</p>\n'
              '\n'
              '<h2 id="what-did-tp-link-fix-on-the-archer-ax12">What did TP-Link fix on the Archer AX12?</h2>\n'
              '<p>TP-Link’s <a href="https://www.tp-link.com/us/support/faq/5442/" rel="nofollow">December 21, '
              '2026 security advisory</a> covers <strong>CVE-2026-114172</strong>, a flaw in the Archer AX12 '
              'V1 VPN controller. TP-Link rates it High. Someone on the local network who is already signed in '
              'as a router administrator could use the flaw to take full control of the device.</p>\n'
              '<p>Knowing the Wi-Fi password alone doesn’t meet those conditions. If you shared the router’s '
              'admin password with someone who no longer manages your network, change it as well as installing '
              'the update.</p>\n'
              '<h2 id="how-to-check-your-archer-ax12-firmware">How to check your Archer AX12 firmware</h2>\n'
              '<p>Turn the router over and look for <strong>Ver</strong> next to the model number. Copy the '
              'full hardware revision, including the digits after the decimal point. You’ll find the installed '
              'software version on a different screen.</p>\n'
              '<figure class="guide-figure"><img '
              'src="/images/howto/tp-link-archer-ax12-eu-hardware-version-label.webp" alt="Close-up of an '
              'Archer AX12 EU label showing model and Ver 1.0." width="1280" height="720" loading="lazy" '
              'decoding="async" style="width:100%;height:auto;border-radius:var(--radius-md)"><figcaption>Read '
              'the model, region and Ver fields on the router label before choosing '
              'firmware.</figcaption></figure>\n'
              '<ol type="1">\n'
              '<li>Connect to the Archer AX12 by Ethernet or its main Wi-Fi network. Open '
              '<strong>tplinkwifi.net</strong> in the browser address bar.</li>\n'
              '<li>Sign in with the local admin password or the TP-Link ID linked to this router. If the page '
              'won’t open, <a href="/howto/access-my-router-settings-page/">find the router’s current settings '
              'address</a>.</li>\n'
              '<li>Go to <strong>Advanced → System → Firmware Upgrade</strong>. Copy the hardware version and '
              'the entire firmware line, including the number after <strong>Build</strong>.</li>\n'
              '<li>Click <strong>Check for Upgrades</strong>. Compare the installed version with the update '
              'offered for that device.</li>\n'
              '</ol>\n'
              '<p>Here’s how to read the name TP-Link gives the fixed release, <strong><span '
              'class="build">AX12(EU)_V1_1.5.4 Build 20261118</span></strong>.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">Part of the name</th>\n'
              '<th scope="col">What it tells you</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>AX12</td>\n'
              '<td>Match the exact Archer model. AX1500 on the box describes a speed class shared by several '
              'routers.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>(EU)</td>\n'
              '<td>This file belongs to the EU firmware line.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>V1</td>\n'
              '<td>This is the hardware version named in the advisory.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>1.5.4 Build 20261118</td>\n'
              '<td>These two numbers identify the software release and build.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>TP-Link’s <a href="https://www.tp-link.com/en/support/download/archer-ax12/v1/" '
              'rel="nofollow">Archer AX12 V1 download page</a> lists the EU file with a publication date of '
              '<strong>December 19, 2026</strong>. That’s why the November number on your screen can match the '
              'December download.</p>\n'
              '<h2 id="why-does-the-download-page-show-a-different-version">Why does the download page show a '
              'different version?</h2>\n'
              '<p>TP-Link distributes different firmware files by market. An Archer AX12 bought in India is a '
              'good example. On December 23, 2026, <a '
              'href="https://www.tp-link.com/in/support/download/archer-ax12/v1/" rel="nofollow">TP-Link '
              'India’s V1 page</a> listed <strong><span class="build">Archer AX12(US)_V1_1.5.1 Build '
              '20260721</span></strong>. That US label can appear even when you bought the router in '
              'India.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">What you find</th>\n'
              '<th scope="col">What to do next</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>EU V1 running 1.5.3 Build 20261008</td>\n'
              '<td>This is an earlier EU release. Look for 1.5.4 Build 20261118 or the newer update TP-Link '
              'offers for your device.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>EU V1 running 1.5.4 Build 20261118</td>\n'
              '<td>You have the release named in the advisory. Keep checking for subsequent updates.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>A US label, a different region code or an unclear hardware revision</td>\n'
              '<td>Use the local support page for the purchase country. Ask TP-Link which build covers the '
              'advisory for your unit.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p><strong>What if you’re in the United States?</strong> The advisory says TP-Link didn’t sell '
              'AX12 V1 in the US. If you imported one, check where it was originally sold. Your current '
              'location and the country shown in a search result can both point you to the wrong file.</p>\n'
              '<h2 id="install-the-update-and-verify-the-build">Install the update and verify the build</h2>\n'
              '<p>If <strong>Online Upgrade</strong> offers a matching update, use that option first. Before '
              'starting, save a copy of your configuration. The AX12 manual puts <strong>Backup &amp; '
              'Restore</strong> under <strong>Advanced → System Tools</strong>. Keep the backup private.</p>\n'
              '<figure class="guide-figure"><img '
              'src="/images/howto/tp-link-archer-ax12-firmware-version-20261118.webp" alt="Laptop firmware '
              'upgrade panel showing Archer AX12 v1.0 and firmware version 1.5.4 Build 20261118." width="1280" '
              'height="720" loading="lazy" decoding="async" '
              'style="width:100%;height:auto;border-radius:var(--radius-md)"><figcaption>For the named EU fix, '
              'confirm both 1.5.4 and Build 20261118 after the reboot.</figcaption></figure>\n'
              '<ol type="1">\n'
              '<li>Connect your computer to a LAN port with an Ethernet cable if possible. Pause large '
              'transfers and leave the router plugged in.</li>\n'
              '<li>On the <strong>Firmware Upgrade</strong> page, select <strong>Upgrade</strong> under '
              '<strong>Online Upgrade</strong>. Let the router finish installing and restarting.</li>\n'
              '<li>Sign in again and read the installed firmware line. For the named EU fix, confirm both '
              '<strong>1.5.4</strong> and <strong>Build 20261118</strong>. If TP-Link supplied a newer '
              'release, check against that release instead.</li>\n'
              '<li>Open a website. If you use the router’s VPN, reconnect and check that it works.</li>\n'
              '</ol>\n'
              '<p>For a manual update, first <a href="https://www.tp-link.com/en/choose-your-location/" '
              'rel="nofollow">select the country of purchase</a>. Find the Archer AX12 under Support, choose '
              'the matching hardware revision and read the notes for that exact release. For example, the '
              'India listing for 1.5.1 requires 1.4.1 Build 20260410 or later. Check each release '
              'separately.</p>\n'
              '<p>Extract the download if it’s a ZIP file. Under <strong>Local Upgrade</strong>, click '
              '<strong>Browse</strong>, choose the extracted firmware file and confirm '
              '<strong>Upgrade</strong>. Keep the backup file separate. A configuration backup can also have a '
              '.bin extension.</p>\n'
              '<h2 id="what-if-the-router-says-its-up-to-date">What if the router says it’s up to date?</h2>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">What the router shows</th>\n'
              '<th scope="col">Next step</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>No update, but the matching regional page has a newer build</td>\n'
              '<td>Recheck the hardware selector and release notes before using Local Upgrade.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>No matching fix on the local site</td>\n'
              '<td>Ask TP-Link whether CVE-2026-114172 applies to your exact firmware line and which build '
              'resolves it.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>The router rejects the file</td>\n'
              '<td>Stop and compare the model, region, hardware revision and prerequisites. Don’t rename the '
              'file to force it through.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>Send support the model, full hardware revision, country of purchase and installed build. '
              'Leave your passwords and configuration backup out of the message. If several updates seem to be '
              'missing, <a href="/howto/check-router-security-updates/">check whether your router still '
              'receives security updates</a>.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="can-i-install-eu-firmware-on-a-us-labeled-archer-ax12">Can I install EU firmware on a '
              'US-labeled Archer AX12?</h3>\n'
              '<p>Use the release TP-Link approves for your specific unit. A similar model name doesn’t '
              'establish compatibility across regions. If your purchase country’s site lists a US file and '
              'you’re unsure which version applies, get confirmation from TP-Link before uploading '
              'anything.</p>\n'
              '<h3 id="does-disabling-the-vpn-fix-this-vulnerability">Does disabling the VPN fix this '
              'vulnerability?</h3>\n'
              '<p>TP-Link recommends a firmware update for affected routers. Its advisory doesn’t identify '
              'switching off the VPN as a fix. Even if you never use the VPN feature, check the installed '
              'software and follow the update instructions for your hardware and region.</p>\n'
              '<h3 id="will-a-factory-reset-install-the-security-update">Will a factory reset install the '
              'security update?</h3>\n'
              '<p>No. A reset clears the router’s configuration. The installed firmware stays on the device. '
              'To get back to the firmware screen, use the <a href="/brands/tp-link/">TP-Link login guide</a>. '
              'You can check the version without erasing any of your settings.</p>\n'
              '<p><em>Advisory and regional firmware listings checked on December 23, 2026. This guide uses '
              'TP-Link’s documentation. No physical router was tested.</em></p>',
 'related_links': [{'title': 'How to Check for Router Security Updates',
                    'url': '/howto/check-router-security-updates/'},
                   {'title': 'Find Your Router Settings Page',
                    'url': '/howto/access-my-router-settings-page/'}]},
    {'slug': 'update-gl-inet-beryl-ax-firmware',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'GL.iNet Beryl AX firmware listings and support documentation',
 'show_hero': True,
 'body_only': True,
 'faqs': [],
 'url': '/howto/update-gl-inet-beryl-ax-firmware/',
 'anchor_id': 'update-gl-inet-beryl-ax-firmware',
 'featured': False,
 'badge': 'Firmware Updates',
 'category': 'Router Security',
 'category_key': 'security',
 'meta_title': 'How to Update GL.iNet Beryl AX Firmware Safely',
 'meta_desc': 'Update GL.iNet Beryl AX firmware through the admin panel. Choose the right GL-MT3000 file, keep '
              'your settings and check that hotel Wi-Fi works afterward.',
 'headline': 'How to Update GL.iNet Beryl AX Firmware Safely',
 'short_title': 'How to Update GL.iNet Beryl AX Firmware Safely',
 'excerpt': 'Choose the correct GL-MT3000 stable firmware and verify the connection after updating.',
 'date_published': '2026-12-23',
 'date_modified': '2026-12-23',
 'publish_timestamp': '2026-12-23T07:04:22Z',
 'read_time': '6 min read',
 'tags': ['Firmware Updates', 'Router Security'],
 'image': '/images/howto/gl-inet-beryl-ax-travel-router-firmware.webp',
 'image_alt': 'Compact blue travel router connected to power beside a laptop and luggage on a hotel desk.',
 'body_html': '\n'
              '<p>Connect to your Beryl AX, open <a href="/ip/192-168-8-1/">192.168.8.1</a> and go to '
              '<strong>System → Upgrade</strong>. Check that the model is <strong>GL-MT3000</strong>, then '
              'install the latest stable firmware. Keep the router plugged in through the reboot. Once it’s '
              'back, check the installed version and test the connection you’ll use on your trip.</p>\n'
              '\n'
              '<p>Your laptop may switch back to the hotel Wi-Fi when the Beryl AX restarts. A website can '
              'load even while the travel router is still offline. Check the network name before you sign in '
              'again.</p>\n'
              '<h2 id="before-you-start-check-the-label-and-the-power-supply">Before you start, check the '
              'label and the power supply</h2>\n'
              '<p>Look for <strong>GL-MT3000</strong> on the Beryl AX. The similar <strong>GL-MT1300</strong> '
              'code belongs to the original Beryl. If the code on the bottom of your router differs, stop here '
              'and look up the matching model in the <a href="/brands/gl-inet/">GL.iNet router guide</a>.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/beryl-ax-usb-c-power-during-update.webp" '
              'alt="USB-C power cable connected to a compact travel router beside its Ethernet ports." '
              'width="1280" height="720" loading="lazy" decoding="async" '
              'style="width:100%;height:auto;border-radius:var(--radius-md)"><figcaption>Leave the USB-C power '
              'cable connected until the router finishes restarting.</figcaption></figure>\n'
              '<p>Use the supplied power adapter if you have it. GL.iNet specifies <a '
              'href="https://www.gl-inet.com/en-us/products/gl-mt3000/" rel="nofollow">5 V, 3 A over USB-C</a> '
              'for the Beryl AX. If the router is running from a laptop you’re about to pack away, move it to '
              'a reliable power source before you start.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">Your situation</th>\n'
              '<th scope="col">Best way to update</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Websites load when you connect through the Beryl AX.</td>\n'
              '<td>Use Online Upgrade. The router downloads its own file.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>You can open the admin page, but the hotel sign-in keeps expiring.</td>\n'
              '<td>Download the official GL-MT3000 file over a reliable connection. Rejoin the Beryl AX and '
              'use Local Upgrade.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>You can’t open the admin page.</td>\n'
              '<td>Fix local access first. Both methods need a working local connection.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>If you changed the LAN address, use the current gateway shown on your device while connected '
              'to the Beryl AX. If the hotel sign-in page opens instead, follow the <a '
              'href="/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/">Beryl AX hotel Wi-Fi login '
              'checks</a>.</p>\n'
              '<h3 id="when-to-save-your-settings">When to save your settings</h3>\n'
              '<p>If you’ve spent time configuring a VPN or custom network, back it up before a routine '
              'update. GL.iNet’s <a '
              'href="https://docs.gl-inet.com/router/en/4/tutorials/how_to_upgrade_downgrade_router/" '
              'rel="nofollow">backup instructions</a> take you through <strong>System → Advanced Settings → Go '
              'To LuCI</strong>, then <strong>System → Backup / Flash Firmware → Generate archive</strong>. '
              'Keep the archive private and use it only with the firmware version that created it.</p>\n'
              '<p>If you suspect unauthorized access, pause before updating. GL.iNet’s <a '
              'href="https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20" '
              'rel="nofollow">recovery guidance</a> covers preserving evidence and reinstalling with '
              '<strong>Keep Settings</strong> off. Restoring a suspect backup could bring unwanted changes '
              'back.</p>\n'
              '<h2 id="how-to-update-through-the-beryl-ax-admin-panel">How to update through the Beryl AX '
              'admin panel</h2>\n'
              '<ol type="1">\n'
              '<li>Join the Beryl AX’s own Wi-Fi or plug a computer into its <strong>LAN</strong> port. Sign '
              'in with the router admin password.</li>\n'
              '<li>Open <strong>System → Upgrade → Online Upgrade</strong>. Write down the installed firmware '
              'version so you can compare it after the reboot.</li>\n'
              '<li>Review the version offered. Leave <strong>Accept Preview Plan</strong> off for a routine '
              'update. If you see a <strong>Keep Settings</strong> option, leave it on for a normal upgrade '
              'unless the release instructions say otherwise.</li>\n'
              '<li>Start the upgrade. The admin page may stop responding and the Wi-Fi network may disappear. '
              'Leave the power connected while the router installs the firmware and restarts.</li>\n'
              '<li>Rejoin the Beryl AX and return to <strong>Online Upgrade</strong>. The installed version '
              'should match the release you selected.</li>\n'
              '</ol>\n'
              '<h2 id="which-gl-mt3000-file-should-you-download">Which GL-MT3000 file should you '
              'download?</h2>\n'
              '<p>For a manual update, open the <a href="https://dl.gl-inet.com/?model=mt3000" '
              'rel="nofollow">Beryl AX firmware downloads</a> and select <strong>Stable</strong>. A single '
              'release can have two download buttons. The choice depends on how you plan to install it.</p>\n'
              '<figure class="guide-figure"><img '
              'src="/images/howto/beryl-ax-gl-mt3000-common-upgrade-download.webp" alt="Laptop showing '
              'GL-MT3000, Stable, and Download for Common Upgrade beside a travel router." width="1280" '
              'height="720" loading="lazy" decoding="async" '
              'style="width:100%;height:auto;border-radius:var(--radius-md)"><figcaption>Choose the GL-MT3000 '
              'Stable release marked Common Upgrade when using Local Upgrade.</figcaption></figure>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">Download label</th>\n'
              '<th scope="col">When to use it</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Download for Common Upgrade</td>\n'
              '<td>Choose this file for Local Upgrade in the working admin panel.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Download for U-Boot</td>\n'
              '<td>Reserve this file for a separate recovery procedure.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Common Upgrade and U-Boot</td>\n'
              '<td>Some older releases use one file for both methods. Confirm the label includes Common '
              'Upgrade.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>Save the file on your computer. Connect back to the Beryl AX, open <strong>System → Upgrade '
              '→ Local Upgrade</strong> and select it. Check the version shown, review <strong>Keep '
              'Settings</strong> and click <strong>Install</strong>. If the panel rejects the file, check the '
              'model and download type again before retrying.</p>\n'
              '<h2 id="the-update-finished-why-is-the-hotel-wi-fi-still-offline">The update finished. Why is '
              'the hotel Wi-Fi still offline?</h2>\n'
              '<p>Open the router’s <strong>Internet</strong> page and check <strong>Repeater</strong>. Your '
              'laptop may have rejoined the Beryl AX while the router is still waiting for the hotel to assign '
              'it an address. Test each connection separately.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">What you see</th>\n'
              '<th scope="col">What to check</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>You can reach the admin page, but Repeater is disconnected.</td>\n'
              '<td>Select the hotel network again. Complete the hotel sign-in if prompted.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Websites load, but a work resource won’t open.</td>\n'
              '<td>Check the VPN client status and confirm the expected profile is connected before you '
              'work.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>A plug-in you installed is missing.</td>\n'
              '<td>Once the router has internet access, open <strong>Applications → Plug-ins</strong> to '
              'trigger reinstallation of supported packages.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>GL.iNet’s <a href="https://dl.gl-inet.com/release/router/release/mt3000/4.11.5" '
              'rel="nofollow">4.11.5 release notes</a> describe a fix for reconnecting to the same upstream '
              'Wi-Fi network and obtaining an IP address. The hotel can still require a new sign-in.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="why-does-online-upgrade-say-download-failed">Why does Online Upgrade say “Download '
              'Failed”?</h3>\n'
              '<p>First, make sure a device connected through the Beryl AX can open a website. If that works, '
              'open <strong>System → Time Zone</strong>, sync the router clock with your browser and try '
              'again. If the download still fails, use the manual method above.</p>\n'
              '<h3 id="can-i-update-my-beryl-ax-without-internet-access">Can I update my Beryl AX without '
              'internet access?</h3>\n'
              '<p>Yes, if you already have the correct firmware file on your computer. Local Upgrade transfers '
              'it over your connection to the Beryl AX. Keep that connection active during the upload. You’ll '
              'need internet access later to check online services and reinstall extra packages.</p>\n'
              '<h3 id="do-i-need-to-reset-the-beryl-ax-after-an-update">Do I need to reset the Beryl AX after '
              'an update?</h3>\n'
              '<p>A routine upgrade usually ends with an automatic reboot. Once you can sign in, check the '
              'installed version, internet access and any VPN you rely on. If those checks pass, there’s no '
              'reason to erase your configuration just because the firmware changed.</p>\n'
              '<p><em>Checked against GL.iNet’s firmware listings and support documentation on December 23, '
              '2026. No physical router was tested.</em></p>',
 'related_links': [{'title': 'How to Check for Router Security Updates',
                    'url': '/howto/check-router-security-updates/'},
                   {'title': 'Find Your Router Settings Page',
                    'url': '/howto/access-my-router-settings-page/'}]},
    {'slug': 'no-default-router-admin-password',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'GL.iNet, TP-Link and BT support documentation',
 'show_hero': True,
 'body_only': True,
 'faqs': [],
 'url': '/howto/no-default-router-admin-password/',
 'anchor_id': 'no-default-router-admin-password',
 'featured': False,
 'badge': 'Router Password Recovery',
 'category': 'Router Login',
 'category_key': 'login',
 'meta_title': 'Why Your Router Has No Default Admin Password',
 'meta_desc': 'Can’t find a default admin password on your router? Read the login prompt, check the label and '
              'try the right recovery option before you reset your network.',
 'headline': 'Why Your Router Has No Default Admin Password',
 'short_title': 'Why Your Router Has No Default Admin Password',
 'excerpt': 'Read the login prompt and distinguish the Wi-Fi key from the administrator password before '
            'resetting.',
 'date_published': '2026-12-23',
 'date_modified': '2026-12-23',
 'publish_timestamp': '2026-12-23T07:04:21Z',
 'read_time': '6 min read',
 'tags': ['Router Password Recovery', 'Router Login'],
 'image': '/images/howto/router-create-admin-password-setup.webp',
 'image_alt': 'Home router beside a laptop showing empty Create Password and Confirm Password fields.',
 'body_html': '\n'
              '<p>Your router may have no default admin password because it asks you to create one during '
              'setup. If the screen says <strong>Create Password</strong> and <strong>Confirm '
              'Password</strong>, choose a new one. If it says <strong>Log In</strong>, someone may have set '
              'it already. The Wi-Fi password on the sticker usually serves a different purpose.</p>\n'
              '\n'
              '<h2 id="the-clue-is-in-the-second-password-box">The clue is in the second password box</h2>\n'
              '<p>You’ve just joined the Wi-Fi using the code printed under the router. Now the setup page '
              'wants a password twice. On a new router, that second box usually asks you to confirm the admin '
              'password you’ve just chosen.</p>\n'
              '<p>Before you type anything, check that you joined your own router’s network and <a '
              'href="/howto/access-my-router-settings-page/">opened its settings page</a>. Close any '
              'unfamiliar website or hotel sign-in page. A public Wi-Fi portal has no reason to ask for your '
              'home router’s admin password.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">What the screen says</th>\n'
              '<th scope="col">What it expects</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Create Password and Confirm Password</td>\n'
              '<td>Choose a new password to manage the router. Type it the same way in both boxes.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Local Password or Admin Password with a Log In button</td>\n'
              '<td>Enter the existing admin password for this router. Check the label for an explicitly named '
              'admin password.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Current Password, New Password and Confirm</td>\n'
              '<td>You’re changing an existing login. The current password goes in the first field.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Email or account ID</td>\n'
              '<td>You’re looking at an account sign-in. Check whether the app or page offers a local router '
              'login too.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>If you just want to connect a phone or TV, close the admin page. Go to the device’s Wi-Fi '
              'settings, select your network name and enter the current Wi-Fi password.</p>\n'
              '<h2 id="why-a-default-password-list-can-be-wrong-for-your-router">Why a default password list '
              'can be wrong for your router</h2>\n'
              '<p>A shared factory password is easy to look up. If you never change it, anyone who can reach '
              'the login page and find that password could <a '
              'href="https://consumer.ftc.gov/articles/how-secure-your-home-wi-fi-network" '
              'rel="nofollow">change your network settings</a>.</p>\n'
              '<p>Manufacturers handle that risk in different ways. Some ask the owner to set a password on '
              'first use. Others print a different admin password on each device. Older routers may still have '
              'a shared factory login, so check the instructions for the exact model and hardware '
              'revision.</p>\n'
              '<p>On a new GL.iNet Beryl AX, for example, the label helps you join Wi-Fi. When you open <a '
              'href="/ip/192-168-8-1/">192.168.8.1</a>, the setup wizard asks you to choose the password '
              'you’ll use to manage the router.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">Router or screen</th>\n'
              '<th scope="col">Where the admin password comes from</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>GL.iNet Beryl AX</td>\n'
              '<td>You set it during <a href="https://docs.gl-inet.com/router/en/4/faq/first_time_setup/" '
              'rel="nofollow">first-time setup</a>. The Wi-Fi QR code on the label gets you connected.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>TP-Link showing Local Password</td>\n'
              '<td>It expects the password created when the router was set up. Some models also offer sign-in '
              'through a linked TP-Link ID.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>BT Hub with an Admin password label</td>\n'
              '<td>Check the Hub settings card or the label on the back or base. The original password works '
              'until someone changes it.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<h2 id="what-do-the-other-codes-on-the-label-mean">What do the other codes on the label '
              'mean?</h2>\n'
              '<p>A sticker can have several strings of letters and numbers. Read the heading beside each one. '
              'Even a code that looks long enough to be a secure password might just be the device’s serial '
              'number.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/router-label-wifi-vs-admin-password.webp" '
              'alt="Router label with separate SSID, Wi-Fi Password and Admin Password headings." width="1600" '
              'height="900" loading="lazy" decoding="async" '
              'style="width:100%;height:auto;border-radius:var(--radius-md)"><figcaption>On models that print '
              'an admin password, look for a separate label from the Wi-Fi password.</figcaption></figure>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">Label</th>\n'
              '<th scope="col">What it’s for</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>SSID or Wi-Fi Name</td>\n'
              '<td>Identifies the network to join.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Wi-Fi Password, Wireless Key or WLAN Key</td>\n'
              '<td>Connects devices to Wi-Fi while the factory Wi-Fi password is still in use.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Admin Password or Device Access Code</td>\n'
              '<td>Lets you manage settings on models that use that label. Some AT&amp;T gateways call it the '
              'Device Access Code.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>WPS PIN</td>\n'
              '<td>Used for supported Wi-Fi pairing methods.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>S/N or MAC</td>\n'
              '<td>Identifies the hardware or a network interface. Keep these details out of public '
              'screenshots.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>If your phone connects automatically, it may only have the Wi-Fi password saved. Sharing the '
              'network’s QR code won’t recover a separate admin password.</p>\n'
              '<h2 id="how-to-get-back-in-without-resetting-the-router">How to get back in without resetting '
              'the router</h2>\n'
              '<p>Start on the phone or computer you used during setup. Open its password manager and search '
              'for the router’s local address or the login name you used in the browser. Check that the saved '
              'entry belongs to this router, especially if you’ve replaced one that used the same '
              'address.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/find-router-admin-password-manager.webp" '
              'alt="Laptop password manager search for the router’s local address with no password visible." '
              'width="1280" height="720" loading="lazy" decoding="async" '
              'style="width:100%;height:auto;border-radius:var(--radius-md)"><figcaption>Search your password '
              'manager for your router’s actual local address.</figcaption></figure>\n'
              '<p>If someone else installed the router, ask whether they created a local login or linked the '
              'router to an account. For equipment supplied by your internet provider, check the provider’s '
              'app or ask support how owners manage that model.</p>\n'
              '<h3 id="if-tp-link-shows-forgot-password">If TP-Link shows “Forgot Password?”</h3>\n'
              '<p>Use <strong>Forgot Password?</strong> on the local login screen. <a '
              'href="https://www.tp-link.com/us/support/faq/426/" rel="nofollow">TP-Link’s local recovery '
              'option</a> depends on whether you enabled it before losing access. Depending on the model, you '
              'may see email verification or security questions.</p>\n'
              '<p>If you signed in with a TP-Link ID, use the account recovery option for that ID. Changing '
              'the account password won’t automatically change a separate local password.</p>\n'
              '<h3 id="if-you-changed-the-password-printed-on-a-bt-hub">If you changed the password printed on '
              'a BT Hub</h3>\n'
              '<p>Open <a href="/howto/why-cant-i-access-my-bt-hub-manager/">BT Hub Manager</a> and look for '
              'the password hint or recovery option. On some older Hubs, <a '
              'href="https://www.bt.com/help/broadband/fix-a-problem/log-in-issues/i-can-t-log-in-to-bt-hub-manager/how-can-i-set-up-or-change-the-admin-password-on-my-bt-hub-" '
              'rel="nofollow">BT’s password override</a> lets you set a new admin password while keeping your '
              'network settings.</p>\n'
              '<p><strong>BT Smart Hub 2 and newer Hubs</strong> don’t have that override. If you use BT '
              'Digital Voice, check how to save your handset contacts before a factory reset. BT warns that a '
              'reset can erase them.</p>\n'
              '<h2 id="what-to-save-before-a-factory-reset">What to save before a factory reset</h2>\n'
              '<p>If your router has no working recovery option, check how you’ll get online again before you '
              'erase anything. Ask your provider whether setup needs a broadband username and password, a VLAN '
              'ID or special settings for phone or TV service.</p>\n'
              '<p>Write down the current network name and Wi-Fi password if you know them. Follow the <a '
              'href="/howto/30-second-hard-factory-reset/">factory reset instructions for your model</a> only '
              'when you’re ready to set it up again. A router that asked you to create a password the first '
              'time may ask you to create one again.</p>\n'
              '<p>Once you’re back in, save the admin login and Wi-Fi password as separate entries. Give each '
              'a distinct name in your password manager so you can tell them apart the next time you need to '
              'change a setting.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="does-no-default-password-mean-i-should-leave-the-field-blank">Does no default password '
              'mean I should leave the field blank?</h3>\n'
              '<p>No. If the setup screen asks you to create a password, choose a strong, unique one and '
              'confirm it. If the screen asks for an existing login, check the setup records or the '
              'manufacturer’s recovery options for your exact model.</p>\n'
              '<h3 id="will-changing-my-router-admin-password-disconnect-my-wi-fi-devices">Will changing my '
              'router admin password disconnect my Wi-Fi devices?</h3>\n'
              '<p>Changing only the admin password usually leaves Wi-Fi devices connected. You may need to '
              'sign back in to the settings page. If you also <a href="/howto/change-wifi-password/">change '
              'the Wi-Fi name or password</a>, devices using the old details will need the new ones.</p>\n'
              '<h3 id="why-does-a-brand-new-router-already-ask-me-to-log-in">Why does a brand-new router '
              'already ask me to log in?</h3>\n'
              '<p>Some routers ship with a unique admin password on the label. An installer may also have '
              'completed setup before handing the router to you. If the manual says you should see a setup '
              'wizard, confirm the model and network, then ask the seller or provider about the setup '
              'history.</p>\n'
              '<p><em>Setup and recovery options checked against GL.iNet, TP-Link and BT documentation on '
              'December 23, 2026. The wording varies by model.</em></p>',
 'related_links': [{'title': 'How to Check for Router Security Updates',
                    'url': '/howto/check-router-security-updates/'},
                   {'title': 'Find Your Router Settings Page',
                    'url': '/howto/access-my-router-settings-page/'}]},
    {'slug': 'gl-inet-router-security-update-cve-2026-156901',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'GL.iNet firmware documentation, the November 24 security advisory, and the CVE '
                         'record',
 'show_hero': True,
 'body_only': True,
 'faqs': [],
 'url': '/howto/gl-inet-router-security-update-cve-2026-156901/',
 'anchor_id': 'gl-inet-router-security-update-cve-2026-156901',
 'featured': False,
 'badge': 'Router Security',
 'category': 'Router Security',
 'category_key': 'security',
 'meta_title': 'GL.iNet Router Security Update: CVE-2026-156901',
 'meta_desc': 'Check your GL.iNet router’s firmware for CVE-2026-156901, find the update for your model and '
              'see when GoodCloud users should change passwords and VPN keys.',
 'headline': 'GL.iNet Router Security Update: CVE-2026-156901',
 'short_title': 'GL.iNet Router Security Update',
 'excerpt': 'Check the fixed firmware version for your GL.iNet router and learn when GoodCloud recovery calls '
            'for more than an update.',
 'date_published': '2026-12-23',
 'date_modified': '2026-12-23',
 'publish_timestamp': '2026-12-23T06:50:12Z',
 'read_time': '7 min read',
 'tags': ['GL.iNet', 'Firmware Updates', 'Router Security'],
 'image': '/images/howto/gl-inet-router-security-firmware-update.webp',
 'image_alt': 'Blue GL.iNet-style travel router beside a laptop displaying Online Upgrade.',
 'body_html': '\n'
              '<p>If your GL.iNet Beryl AX or Flint 2 still shows <strong>4.11.2</strong>, check for another '
              'update. GL.iNet lists <strong>4.11.4</strong> as the fixed release for both models. For a '
              'routine update, open <strong>System → Upgrade</strong> and install the latest stable firmware '
              'for your exact model.</p>\n'
              '<p><strong>Suspect someone accessed your router?</strong> Read the <a '
              'href="#if-you-suspect-unauthorized-access">recovery steps</a> before restarting or updating. '
              'Either action can erase evidence you may need.</p>\n'
              '<h2 id="what-does-cve-2026-156901-mean-for-your-router">What does CVE-2026-156901 mean for your '
              'router?</h2>\n'
              '<p>The <a href="https://www.cve.org/CVERecord?id=CVE-2026-156901" rel="nofollow">CVE record '
              'published December 22, 2026</a> describes a critical flaw in AstroWarp, a GL.iNet networking '
              'feature. An attacker could trick an affected router into running commands with full '
              'administrator privileges. GL.iNet says the flaw can apply even when you’ve turned AstroWarp '
              'off.</p>\n'
              '<p>You may have already updated in November. GL.iNet’s November 20 GoodCloud notice listed '
              '4.11.2 for the Beryl AX and Flint 2. Its November 24 advisory covered several flaws, including '
              'this one, and listed 4.11.4 for those same routers. That’s why you’ll see two different '
              'numbers.</p>\n'
              '<h2 id="which-firmware-does-your-glinet-router-need">Which firmware does your GL.iNet router '
              'need?</h2>\n'
              '<p>Check the full model number on the label. GL.iNet lists 4.3.31 for the original '
              '<strong>Beryl (GL-MT1300)</strong> and 4.11.4 for the <strong>Beryl AX (GL-MT3000)</strong>. '
              'Searching for “Beryl” alone could lead you to the wrong file.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/gl-inet-online-upgrade-settings.webp" '
              'alt="Person using a laptop with an Online Upgrade page beside a compact travel router." '
              'width="1280" height="720" loading="lazy" decoding="async" '
              'style="width:100%;height:auto;border-radius:var(--radius-md)"><figcaption>Read the installed '
              'firmware under System → Upgrade → Online Upgrade.</figcaption></figure>\n'
              '<p>Connect to your router’s own Wi-Fi or a LAN port. Open <a '
              'href="/ip/192-168-8-1/">192.168.8.1</a> if you still use the default address. Otherwise, use '
              'the router’s current LAN address. Sign in and read the firmware version under <strong>System → '
              'Upgrade → Online Upgrade</strong>. On cellular models, the module version belongs to the modem. '
              'Use the router firmware version for this check.</p>\n'
              '<section id="lookup" aria-labelledby="lookup-title" hidden>\n'
              '<h3 id="lookup-title">Check your firmware version</h3>\n'
              '<p>Use the version shown in Online Upgrade. This compares GL.iNet stable 4.x releases with the '
              'November 24 advisory. It runs locally and doesn’t scan your router.</p>\n'
              '<form id="version-form">\n'
              '<label>Model number<select required id="model"><option value="">Choose a model</option><option '
              'value="GL-A1300">GL-A1300 · Slate Plus</option><option '
              'value="GL-AP1300">GL-AP1300</option><option value="GL-AR300M">GL-AR300M</option><option '
              'value="GL-AR300M16">GL-AR300M16</option><option value="GL-AR750">GL-AR750</option><option '
              'value="GL-AR750S-EXT">GL-AR750S-EXT</option><option value="GL-AX1800">GL-AX1800 · '
              'Flint</option><option value="GL-AXT1800">GL-AXT1800 · Slate AX</option><option '
              'value="GL-B1300">GL-B1300</option><option value="GL-BE10000">GL-BE10000 · Slate 7 '
              'Pro</option><option value="GL-BE14000">GL-BE14000 · Flint 4</option><option '
              'value="GL-BE3600">GL-BE3600 · Slate 7</option><option '
              'value="GL-BE6500">GL-BE6500</option><option value="GL-BE9300">GL-BE9300 · Flint '
              '3</option><option value="GL-E5800">GL-E5800 · Mudi 7</option><option value="GL-E750">GL-E750 · '
              'Mudi</option><option value="GL-E750V2">GL-E750V2</option><option value="GL-MG1300">GL-MG1300 · '
              'Mango 2</option><option value="GL-MT1300">GL-MT1300 · Beryl</option><option '
              'value="GL-MT2500">GL-MT2500 · Brume 2</option><option '
              'value="GL-MT2500A">GL-MT2500A</option><option value="GL-MT3000">GL-MT3000 · Beryl '
              'AX</option><option value="GL-MT300N-V2">GL-MT300N-V2 · Mango</option><option '
              'value="GL-MT3600BE">GL-MT3600BE · Beryl 7</option><option value="GL-MT5000">GL-MT5000 · Brume '
              '3</option><option value="GL-MT6000">GL-MT6000 · Flint 2</option><option '
              'value="GL-SFT1200">GL-SFT1200 · Opal</option><option value="GL-X2000">GL-X2000</option><option '
              'value="GL-X3000">GL-X3000</option><option value="GL-X300B">GL-X300B</option><option '
              'value="GL-X750">GL-X750</option><option value="GL-XE300">GL-XE300</option><option '
              'value="GL-XE3000">GL-XE3000</option></select></label>\n'
              '<label>Installed version<input id="version" type="text" maxlength="18" placeholder="e.g. '
              '4.11.3" autocomplete="off" spellcheck="false" required></label>\n'
              '<button type="submit">Compare</button>\n'
              '</form>\n'
              '<output id="result" role="status" aria-live="polite" for="model version"></output>\n'
              '</section>\n'
              '<script>\n'
              '(function () {\n'
              "  'use strict';\n"
              '  const releases = {"GL-MT3000": ["4.11.0", "4.11.4"], "GL-MT6000": ["4.11.0", "4.11.4"], '
              '"GL-MG1300": ["4.10.1", "4.11.2"], "GL-E5800": ["4.10.2", "4.10.4"], "GL-BE3600": ["4.10.1", '
              '"4.10.3"], "GL-BE9300": ["4.10.1", "4.10.3"], "GL-BE14000": ["4.9.2", "4.9.4"], "GL-BE6500": '
              '["4.9.0", "4.9.2"], "GL-MT3600BE": ["4.9.0", "4.9.2"], "GL-MT5000": ["4.9.0", "4.9.2"], '
              '"GL-BE10000": ["4.8.6", "4.8.8"], "GL-AX1800": ["4.8.3", "4.8.5"], "GL-SFT1200": ["4.8.3", '
              '"4.8.5"], "GL-X3000": ["4.8.3", "4.8.5"], "GL-XE3000": ["4.8.3", "4.8.5"], "GL-AXT1800": '
              '["4.8.3", "4.8.5"], "GL-X2000": ["4.7.13", "4.7.19"], "GL-MT2500": ["4.7.4", "4.7.15"], '
              '"GL-MT2500A": ["4.7.4", "4.7.15"], "GL-A1300": ["4.5.22", "4.5.25"], "GL-X300B": ["4.5.22", '
              '"4.5.25"], "GL-AR750": ["4.3.25", "4.3.32"], "GL-AR300M": ["4.3.30", "4.3.31"], "GL-AR300M16": '
              '["4.3.30", "4.3.31"], "GL-E750": ["4.3.30", "4.3.31"], "GL-E750V2": ["4.3.30", "4.3.31"], '
              '"GL-MT300N-V2": ["4.3.30", "4.3.31"], "GL-XE300": ["4.3.30", "4.3.31"], "GL-AR750S-EXT": '
              '["4.3.25", "4.3.31"], "GL-B1300": ["4.3.25", "4.3.31"], "GL-MT1300": ["4.3.25", "4.3.31"], '
              '"GL-X750": ["4.3.25", "4.3.31"], "GL-AP1300": ["4.3.18", "4.3.31"]};\n'
              '  function compareVersion(id, version) {\n'
              "    if (!Object.hasOwn(releases, id)) return 'Choose the exact model printed on your router.';\n"
              "    const v = version.trim().replace(/^v/i, '');\n"
              "    if (!/^4\\.(0|[1-9]\\d?)\\.(0|[1-9]\\d{0,2})$/.test(v)) return 'Enter a stable GL.iNet "
              "version such as 4.11.3. For other firmware, check with the provider of your build.';\n"
              '    const [last,fixed] = releases[id];\n'
              "    const value = x => x.split('.').reduce((n,s) => n*1000 + Number(s),0);\n"
              "    const label = id + ' · ' + v + ' — ';\n"
              "    if (value(v) <= value(last)) return label + 'GL.iNet lists versions through ' + last + ' as "
              "affected. It lists ' + fixed + ' as fixed. Install the latest stable update for this model.';\n"
              "    if (value(v) < value(fixed)) return label + 'This version falls between ' + last + ' and ' "
              "+ fixed + '. The advisory does not classify this version. Install the latest stable update for "
              "this model.';\n"
              "    if (v === fixed) return label + 'This is the listed release containing the November "
              "advisory fixes. Check for newer stable updates and review the GoodCloud guidance below.';\n"
              "    return label + 'This number is higher than the listed fix, ' + fixed + '. If you’re using "
              'official stable firmware for this model, don’t downgrade. Review the GoodCloud guidance '
              "below.';\n"
              '  }\n'
              '  const get = id => document.getElementById(id);\n'
              "  const f=get('version-form'), msg=get('result');\n"
              "  f.addEventListener('submit', function(e) {\n"
              '    e.preventDefault();\n'
              "    msg.textContent=compareVersion(get('model').value, get('version').value);\n"
              '  });\n'
              "  f.addEventListener('input',function(){ msg.textContent=''; });\n"
              "  get('lookup').hidden=false;\n"
              '})();\n'
              '</script>\n'
              '<p>The tables cover the 33 router models in <a '
              'href="https://www.gl-inet.com/en-us/blogs/security-updates/security-advisories-vulnerabilities-and-cves-nov-24-2026" '
              'rel="nofollow">GL.iNet’s November 24 advisory</a>. <strong>Affected through</strong> includes '
              'the version shown and earlier releases. <strong>Fixed release</strong> is the version GL.iNet '
              'lists for that group of fixes. Newer stable versions may be available.</p>\n'
              '<h3 id="models-with-fixes-in-48-through-411">Models with fixes in 4.8 through 4.11</h3>\n'
              '<div class="table-wrap"><div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">Model number</th>\n'
              '<th scope="col">Affected through</th>\n'
              '<th scope="col">Fixed release</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td><span class="model-id">GL-MT3000</span> (Beryl AX), <span class="model-id">GL-MT6000</span> '
              '(Flint 2)</td>\n'
              '<td>4.11.0</td>\n'
              '<td>4.11.4</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td><span class="model-id">GL-MG1300</span> (Mango 2)</td>\n'
              '<td>4.10.1</td>\n'
              '<td>4.11.2</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td><span class="model-id">GL-E5800</span> (Mudi 7)</td>\n'
              '<td>4.10.2</td>\n'
              '<td>4.10.4</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td><span class="model-id">GL-BE3600</span> (Slate 7), <span class="model-id">GL-BE9300</span> '
              '(Flint 3)</td>\n'
              '<td>4.10.1</td>\n'
              '<td>4.10.3</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td><span class="model-id">GL-BE14000</span> (Flint 4)</td>\n'
              '<td>4.9.2</td>\n'
              '<td>4.9.4</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td><span class="model-id">GL-BE6500</span>, <span class="model-id">GL-MT3600BE</span> (Beryl '
              '7), <span class="model-id">GL-MT5000</span> (Brume 3)</td>\n'
              '<td>4.9.0</td>\n'
              '<td>4.9.2</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td><span class="model-id">GL-BE10000</span> (Slate 7 Pro)</td>\n'
              '<td>4.8.6</td>\n'
              '<td>4.8.8</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td><span class="model-id">GL-AX1800</span> (Flint), <span class="model-id">GL-AXT1800</span> '
              '(Slate AX), <span class="model-id">GL-SFT1200</span> (Opal), <span '
              'class="model-id">GL-X3000</span>, <span class="model-id">GL-XE3000</span></td>\n'
              '<td>4.8.3</td>\n'
              '<td>4.8.5</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div></div>\n'
              '<h3 id="models-with-fixes-in-43-through-47">Models with fixes in 4.3 through 4.7</h3>\n'
              '<div class="table-wrap"><div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">Model number</th>\n'
              '<th scope="col">Affected through</th>\n'
              '<th scope="col">Fixed release</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td><span class="model-id">GL-X2000</span></td>\n'
              '<td>4.7.13</td>\n'
              '<td>4.7.19</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td><span class="model-id">GL-MT2500</span>, <span class="model-id">GL-MT2500A</span></td>\n'
              '<td>4.7.4</td>\n'
              '<td>4.7.15</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td><span class="model-id">GL-A1300</span>, <span class="model-id">GL-X300B</span></td>\n'
              '<td>4.5.22</td>\n'
              '<td>4.5.25</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td><span class="model-id">GL-AR750</span></td>\n'
              '<td>4.3.25</td>\n'
              '<td>4.3.32</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td><span class="model-id">GL-AR300M</span>, <span class="model-id">GL-AR300M16</span>, <span '
              'class="model-id">GL-E750</span>, <span class="model-id">GL-E750V2</span>, <span '
              'class="model-id">GL-MT300N-V2</span>, <span class="model-id">GL-XE300</span></td>\n'
              '<td>4.3.30</td>\n'
              '<td>4.3.31</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td><span class="model-id">GL-AR750S-EXT</span>, <span class="model-id">GL-B1300</span>, <span '
              'class="model-id">GL-MT1300</span> (Beryl), <span class="model-id">GL-X750</span></td>\n'
              '<td>4.3.25</td>\n'
              '<td>4.3.31</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td><span class="model-id">GL-AP1300</span></td>\n'
              '<td>4.3.18</td>\n'
              '<td>4.3.31</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div></div>\n'
              '<p><strong>What if your version falls between the two numbers?</strong> Take a Beryl AX running '
              '4.11.3. The advisory lists affected versions through 4.11.0 and a fixed release of 4.11.4. It '
              'leaves 4.11.3 unclassified. Install the latest stable update. If you already run 4.11.5 on that '
              'router, there’s no reason to downgrade to 4.11.4.</p>\n'
              '<h2 id="should-you-keep-your-settings-or-start-over">Should you keep your settings or start '
              'over?</h2>\n'
              '<p>Your firmware version tells you which update to install. Whether you should replace '
              'passwords and keys depends on the router’s history. GL.iNet gives separate recovery advice for '
              'its <a href="https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20" '
              'rel="nofollow">GoodCloud remote management incident</a>. A connection to GoodCloud alone '
              'doesn’t prove anyone accessed your router.</p>\n'
              '<div class="table-wrap"><div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th scope="col">What happened</th>\n'
              '<th scope="col">What to do</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>You never connected the router to GoodCloud and see no signs of unauthorized access.</td>\n'
              '<td>Install the latest stable firmware. An update prompt alone is no reason to erase your '
              'settings or change passwords.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>The router connected to GoodCloud at some point, and you’ve seen nothing suspicious.</td>\n'
              '<td>Update first. Then change the router admin password and replace any VPN keys, SSH keys and '
              'other credentials the router stored or could access.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>GL.iNet identified your router as affected, or you suspect unauthorized access.</td>\n'
              '<td>Use the recovery procedure below. If you need to preserve evidence, contact GL.iNet Support '
              'before rebooting, updating or resetting.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div></div>\n'
              '<p>A firmware update can’t invalidate a copied key. If your travel router used a VPN key to '
              'connect to your home network, revoke the old key on the home VPN server and issue a new one. If '
              'you reused the router’s password on another account, change it there, too.</p>\n'
              '<h3 id="if-you-suspect-unauthorized-access">If you suspect unauthorized access</h3>\n'
              '<p>If someone may still have access, disconnect the router from the internet if you can do so '
              'safely. Contact GL.iNet Support at <strong><a '
              'href="mailto:support@gl-inet.com">support@gl-inet.com</a></strong> from a trusted device. If '
              'disconnecting would cut off your only way to manage a remote router, contact support '
              'first.</p>\n'
              '<figure class="guide-figure"><img '
              'src="/images/howto/gl-inet-disconnect-wan-ethernet-cable.webp" alt="Hand holding an unplugged '
              'Ethernet cable next to the WAN port of a travel router with power still connected." '
              'width="1280" height="720" loading="lazy" decoding="async" '
              'style="width:100%;height:auto;border-radius:var(--radius-md)"><figcaption>For a wired upstream '
              'connection, disconnect the WAN cable if safe to do so; leave power connected when evidence must '
              'be preserved.</figcaption></figure>\n'
              '<p>Once you’ve preserved any evidence you need, install the official security firmware with '
              '<strong>Keep Settings</strong> turned <strong>off</strong>. Set up the router manually with new '
              'passwords and keys. Restoring an old backup could bring back changes someone else made.</p>\n'
              '<h2 id="how-to-update-your-glinet-router">How to update your GL.iNet router</h2>\n'
              '<p>If you’re using a Beryl AX on hotel Wi-Fi and can’t reach the admin page, <a '
              'href="/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/">check which network your device '
              'joined</a> first.</p>\n'
              '<ol type="1">\n'
              '<li>Sign in to the router and open <strong>System → Upgrade</strong>.</li>\n'
              '<li>Under <strong>Online Upgrade</strong>, check the version offered for your model. Leave '
              '<strong>Accept Preview Plan</strong> off if you see it.</li>\n'
              '<li>Start the stable firmware update. For routine updates, you can leave <strong>Keep '
              'Settings</strong> on if the upgrade screen allows it. Leave the power connected while the '
              'router restarts.</li>\n'
              '<li>Reconnect, sign in again and return to <strong>Online Upgrade</strong>. Check that the '
              'installed version now matches the one you chose.</li>\n'
              '</ol>\n'
              '<p>If you see <strong>Download Failed</strong>, confirm the router has internet access. Open '
              '<strong>System → Time Zone</strong>, sync the clock with your browser and retry the '
              'download.</p>\n'
              '<p>If the panel says you’re up to date but your version is still in the affected range, look up '
              'the full model number in the <a href="https://dl.gl-inet.com/" rel="nofollow">GL.iNet Download '
              'Center</a>. For <strong>Local Upgrade</strong>, choose the stable file marked <strong>Common '
              'Upgrade</strong> for that model. If you can’t find a match, ask GL.iNet Support before '
              'uploading anything.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="does-a-factory-reset-fix-cve-2026-156901">Does a factory reset fix '
              'CVE-2026-156901?</h3>\n'
              '<p>No. A factory reset clears your configuration and leaves the installed firmware in place. If '
              'that version is vulnerable, the router still needs the security update. If you suspect '
              'unauthorized access, use the recovery steps above and set up the router again from '
              'scratch.</p>\n'
              '<h3 id="what-if-i-dont-know-whether-my-router-used-goodcloud">What if I don’t know whether my '
              'router used GoodCloud?</h3>\n'
              '<p>Ask GL.iNet Support to help check the router’s connection history. Seeing GoodCloud turned '
              'off today doesn’t tell you whether the router connected earlier. If someone else set it up, ask '
              'whether they used GoodCloud to manage it remotely.</p>\n'
              '<h3 id="my-model-isnt-in-the-table-do-i-need-an-update">My model isn’t in the table. Do I need '
              'an update?</h3>\n'
              '<p>The table covers the router models named in this advisory. Check your exact model and '
              'hardware revision in the Download Center. If the last release is several years old, <a '
              'href="/howto/check-router-security-updates/">check whether your router still receives security '
              'updates</a> before deciding what to do next.</p>\n'
              '<p><em>Based on manufacturer documentation and the published CVE record. No physical router '
              'testing was conducted.</em></p>',
 'related_links': [{'title': 'How to Check for Router Security Updates',
                    'url': '/howto/check-router-security-updates/'},
                   {'title': '192.168.8.1 Router Login', 'url': '/ip/192-168-8-1/'}]},
    {'slug': 'router-keeps-restarting',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'ASUS Support, the NETGEAR RAX50/RAX50v2 manual, and TP-Link model documentation',
 'show_hero': True,
 'body_only': True,
 'faqs': [],
 'url': '/howto/router-keeps-restarting/',
 'anchor_id': 'router-keeps-restarting',
 'featured': False,
 'badge': 'Internet Troubleshooting',
 'category': 'Wi-Fi & Mesh',
 'category_key': 'wifi',
 'meta_title': 'Why Does My Router Keep Restarting? Check Uptime First',
 'meta_desc': 'Find out whether your router keeps restarting or just loses internet. Check system uptime, spot '
              'scheduled reboots, and know what to try before a reset.',
 'headline': 'Why Does My Router Keep Restarting? Check Uptime First',
 'short_title': 'Why Your Router Keeps Restarting',
 'excerpt': 'Check system uptime after the next dropout to tell a router reboot from a Wi-Fi or internet '
            'interruption. Then check schedules, power, and firmware.',
 'date_published': '2026-12-22',
 'date_modified': '2026-12-22',
 'publish_timestamp': '2026-12-22T21:01:22Z',
 'read_time': '6 min read',
 'tags': ['Router Restart', 'System Uptime', 'Internet Troubleshooting'],
 'image': '/images/howto/router-keeps-restarting-system-uptime.webp',
 'image_alt': 'A home Wi-Fi router beside a laptop displaying five minutes of system uptime.',
 'image_caption': 'A short system uptime tells you when the router started, not why it restarted.',
 'body_html': '<p>The next time the internet comes back, check your router’s system uptime before unplugging '
              'anything. A timer that reset around the outage suggests the router restarted. If it kept '
              'counting, the router may have stayed on while Wi-Fi, the modem, or the internet connection '
              'dropped. The distinction tells you what to check next.</p>\n'
              '<h2 id="catch-the-next-dropout">Catch the next dropout</h2>\n'
              '<p>Note the time on your phone when the connection drops. Check a second device if you can. Has '
              'it lost Wi-Fi, or is it still connected but unable to load a website? A wired computer is an '
              'especially useful comparison if one is already connected. Don’t reboot the router just to get a '
              'reading. Your own restart will reset the timer.</p>\n'
              '<p>When the network comes back, open the router’s settings from your home network. If you don’t '
              'know the address, <a href="/howto/access-my-router-settings-page/">find your router’s settings '
              'page</a>. Look for System Uptime, Uptime, or a similar label under Status, Administration, or '
              'the system log. Use the main router for a whole-home outage. If only one mesh node dropped, '
              'check that node separately if your system shows its status.</p>\n'
              '<h2 id="which-uptime-should-you-read">Which uptime should you read?</h2>\n'
              '<p>Two timers can sit on the same screen. System uptime counts from the router’s last start. '
              'The WAN timer tracks the internet connection or the link to the modem, depending on the model. '
              'It can start over while the router keeps running.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Router</th>\n'
              '<th>Where to look</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td><strong>ASUS with ASUSWRT</strong></td>\n'
              '<td>Open <strong>System Log → General Log</strong> and read <strong>Uptime</strong>. If <a '
              'href="/ip/192-168-50-1/">192.168.50.1</a> is your router’s current address, use it to reach the '
              'web interface.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td><strong>NETGEAR RAX50 and RAX50v2</strong></td>\n'
              '<td>Open <strong>Advanced → Internet Port → Show Statistics</strong>. Read <strong>System Up '
              'Time</strong> above the table. The <strong>Up Time</strong> column belongs to individual '
              'ports.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>Menu names vary by model. On these Nighthawk models, the WAN port timer starts again when '
              'the port regains its link. The <a '
              'href="https://www.downloads.netgear.com/files/GDC/RAX50/RAX50_UM_EN.pdf#page=99" rel="nofollow '
              'noopener" target="_blank">NETGEAR manual</a> shows both timers. On ASUS, <strong>System '
              'Time</strong> is the clock, which can be wrong before it syncs; use <strong>Uptime</strong> and '
              'the time you noted on your phone.</p>\n'
              '<h2 id="did-the-restart-line-up-with-the-outage">Did the restart line up with the outage?</h2>\n'
              '<p>Suppose your connection dropped at 8:14 p.m. and came back at 8:17 p.m. You open the '
              'settings at 8:20 p.m. and see five minutes of system uptime. Count back from the time you '
              'checked the settings. Five minutes before 8:20 is 8:15 p.m., right in the middle of the '
              'outage.</p>\n'
              '<p>Now suppose the same screen shows five days of system uptime and five minutes on the WAN '
              'port. The router stayed up through the outage. The WAN link came back around 8:15 p.m. That '
              'helps narrow the checks, but it doesn’t tell you why the link dropped.</p>\n'
              '<h2 id="what-kept-working-when-the-internet-dropped">What kept working when the internet '
              'dropped?</h2>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What you noticed</th>\n'
              '<th>What to check next</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td><strong>System uptime started over during the outage</strong></td>\n'
              '<td>Check for a reboot schedule or firmware update. If neither fits, check power and '
              'ventilation.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td><strong>Only the WAN timer started over</strong></td>\n'
              '<td>Check that the modem cable is seated at both ends. Look for a disconnect at the same time '
              'in either device’s log.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td><strong>Ethernet kept working while Wi-Fi disappeared</strong></td>\n'
              '<td>Check the Wi-Fi schedule. If it only happens in part of the house, <a '
              'href="/howto/wifi-slow-in-one-room/">compare Wi-Fi in two locations</a>.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td><strong>One phone dropped while another device beside it stayed online</strong></td>\n'
              '<td>Try reconnecting that phone. If it happens again, check whether the same phone drops on a '
              'different network.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td><strong>Only one mesh node went offline</strong></td>\n'
              '<td>Check that unit’s power and connection to the main router. On a Deco system, <a '
              'href="/howto/tp-link-deco-red-light/">check which Deco unit has a red light</a>.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<figure class="guide-figure"><img src="/images/howto/router-wan-port-ethernet-cable.webp" '
              'width="1200" height="675" loading="lazy" alt="Ethernet cable plugged into a router’s WAN port '
              'beside the LAN ports"><figcaption>If the WAN port timer restarted, check the cable between the '
              'router’s WAN port and the modem or fiber box.</figcaption></figure>\n'
              '\n'
              '<p>Both timers can keep counting through an internet outage. If wired and wireless devices lose '
              'internet together, try opening the router’s local page during the outage. Record the internet '
              'status shown there and the lights on the modem or fiber box.</p>\n'
              '<h2 id="why-does-my-router-restart-at-the-same-time-every-night">Why does my router restart at '
              'the same time every night?</h2>\n'
              '<p>Check the router’s clock and time zone, then compare the day and time of the outage with its '
              'reboot schedule. A Wi-Fi schedule can switch off the wireless signal while the router stays up. '
              'Ethernet can keep working through that kind of interruption.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Example model</th>\n'
              '<th>Reboot schedule</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td><strong>ASUS ZenWiFi XT9</strong></td>\n'
              '<td>ASUS Router app → Settings → System settings → Schedule Reboot</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td><strong>TP-Link Archer AX20 V1</strong></td>\n'
              '<td>Web interface → Advanced → System → Reboot → Reboot Schedule</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td><strong>TP-Link Deco M5 (supported firmware)</strong></td>\n'
              '<td>Deco app → More → System → Reboot Schedule</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>If a schedule matches, save a screenshot and turn off that schedule for one cycle. Check '
              'whether uptime runs past the usual interruption. If it does, you can leave the schedule off or '
              'move it to a quieter time.</p>\n'
              '<p>For a single overnight restart, check the firmware history. The router may have restarted to '
              'finish installing an update. Leave automatic security updates enabled.</p>\n'
              '<h2 id="what-to-try-if-the-restarts-are-random">What to try if the restarts are random</h2>\n'
              '<p>Save the uptime reading and any log entries around the outage. Then change one thing at a '
              'time.</p>\n'
              '<ol type="1">\n'
              '<li>Check the power supply. Use the original adapter or a replacement approved for your model. '
              'Stop using a damaged adapter or cable. If both look intact, check the plug and try a different '
              'wall outlet. Note the time you moved it so you can account for that restart.</li>\n'
              '<li>Give the router room to cool. Clear the vents and move it off the modem or out of a closed '
              'cabinet. If it usually restarts during an evening of streaming, see whether it gets through a '
              'similar evening in the new spot.</li>\n'
              '<li>Check the firmware. If power is stable, <a '
              'href="/howto/check-router-security-updates/">look for a firmware update</a> for your exact '
              'model and hardware revision. If the router keeps cycling through its startup lights and won’t '
              'stay on, skip the update and contact support. Losing power during installation can damage the '
              'firmware.</li>\n'
              '</ol>\n'
              '<p>If this started the day you changed a setting, undo that one change if it’s safe to do '
              'so.</p>\n'
              '<h2 id="before-you-press-reset">Before you press Reset</h2>\n'
              '<p>A factory reset erases your settings. If your internet provider manages the gateway, ask '
              'whether its records show a restart or a line drop at the time you recorded. For a router you '
              'manage yourself, save what you’ll need to set it up again before considering a reset.</p>\n'
              '<p>Here’s a sample message you can adapt.</p>\n'
              '<blockquote>\n'
              '<p>Internet dropped on Ethernet and Wi-Fi from 8:14 to 8:17 p.m. At 8:20 p.m., the router '
              'showed five minutes of system uptime. I didn’t unplug it. No reboot was scheduled.</p>\n'
              '</blockquote>\n'
              '<p>Add the date, time zone, router model and firmware version. If system uptime kept counting, '
              'include that reading instead.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="can-i-tell-what-happened-if-i-already-unplugged-the-router">Can I tell what happened if '
              'I already unplugged the router?</h3>\n'
              '<p>Once you’ve unplugged the router, the current timer can’t tell you whether it also restarted '
              'earlier. Check for earlier events in any saved logs or your provider’s outage history. If '
              'there’s no record, capture the timer before unplugging anything the next time it happens.</p>\n'
              '<h3 id="what-if-i-cant-find-system-uptime">What if I can’t find system uptime?</h3>\n'
              '<p>Look for a startup entry in the system log. If you can’t find one, note whether the router’s '
              'lights repeat their normal startup sequence and whether a wired device drops at the same time. '
              'Those details give the support team a way to check your report against its logs.</p>\n'
              '<h3 id="does-a-short-uptime-mean-i-need-a-new-router">Does a short uptime mean I need a new '
              'router?</h3>\n'
              '<p>No. A short uptime tells you the router started recently. It can’t distinguish a brief power '
              'cut from a software crash. If it repeatedly restarts with a reliable power supply, clear vents '
              'and no matching schedule, send the outage notes to the manufacturer or your provider and ask '
              'about repair or replacement.</p>\n'
              '<p><em>Menu paths are based on ASUS, NETGEAR, and TP-Link documentation. The outage times are a '
              'worked example, not test results.</em></p>\n',
 'related_links': [{'title': 'Find Your Router Settings Page', 'url': '/howto/access-my-router-settings-page/'},
                   {'title': 'Why Is Wi-Fi Slow in One Room?', 'url': '/howto/wifi-slow-in-one-room/'},
                   {'title': 'How to Check for Router Security Updates',
                    'url': '/howto/check-router-security-updates/'}]},
    {'slug': 'asus-router-app-not-working',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'ASUS Support, Apple Support and Android Help',
 'show_hero': True,
 'body_only': True,
 'faqs': [],
 'url': '/howto/asus-router-app-not-working/',
 'anchor_id': 'asus-router-app-not-working',
 'featured': False,
 'badge': 'Router App Troubleshooting',
 'category': 'Wi-Fi & Mesh',
 'category_key': 'wifi',
 'meta_title': 'ASUS Router App Not Working? When to Try 192.168.50.1',
 'meta_desc': 'ASUS Router app not working? Check local access at 192.168.50.1, fix iPhone or Android '
              'permissions, and find your ASUS access point without a factory reset.',
 'headline': 'ASUS Router App Not Working? When to Try 192.168.50.1',
 'short_title': 'ASUS Router App Not Working',
 'excerpt': 'If the ASUS Router app can’t find your router, check its current address from the same phone. '
            'Then separate app permissions and sign-in problems from a router you can’t reach.',
 'date_published': '2026-12-22',
 'date_modified': '2026-12-22',
 'publish_timestamp': '2026-12-22T03:57:28Z',
 'read_time': '5 min read',
 'tags': ['ASUS Router App', '192.168.50.1', 'Router Login'],
 'image': '/images/howto/asus-router-app-offline.webp',
 'image_alt': 'Phone showing Router offline beside a home Wi-Fi router.',
 'image_caption': 'If the app shows the router as offline, test the router’s current address from the same '
                  'phone.',
 'body_html': '<p>When the ASUS Router app says your router is offline, check Router or Gateway in your '
              'phone’s Wi-Fi settings. If the ASUS is your main router and that field shows <a '
              'href="/ip/192-168-50-1/">192.168.50.1</a>, open it in the same phone’s browser. Seeing the '
              'expected ASUS sign-in screen confirms the phone can reach the router. If you can also sign in, '
              'check app permissions next.</p>\n'
              '<h2 id="which-address-should-you-type">Which address should you type?</h2>\n'
              '<p>Connect to your main home Wi-Fi. A guest network can let you browse the internet while '
              'blocking access to the router. If you just changed your Wi-Fi name in the app, join the new '
              'network before trying again.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Phone</th>\n'
              '<th>Where to find the router address</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td><strong>iPhone or iPad</strong></td>\n'
              '<td>Open Settings → Wi-Fi. Tap the ⓘ beside the connected network. Under IPv4 Address, read '
              'Router.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td><strong>Android</strong></td>\n'
              '<td>Open Settings → Wi-Fi or Network &amp; internet → Internet. Tap the gear beside the '
              'connected network. Look for Gateway under network details or Advanced.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>If IP Address says 192.168.50.23 and Router says 192.168.50.1, the address ending in 23 '
              'belongs to your phone. Use the one beside Router. Copy the gateway exactly, even if it doesn’t '
              'end in 1.</p>\n'
              '<p>If Android hides the gateway, <a href="/howto/access-my-router-settings-page/">find the '
              'router address on another device</a> connected to the same Wi-Fi. Leave the phone’s IP settings '
              'alone.</p>\n'
              '<h2 id="what-happens-when-you-open-192168501">What happens when you open 192.168.50.1?</h2>\n'
              '<p>On the same phone, type <code>192.168.50.1</code> into the browser’s address bar, '
              'substituting your gateway if it differs. Check that the page belongs to your router before '
              'entering a password. A “Not secure” badge on a plain HTTP page means the connection is '
              'unencrypted. An unexpected full-page privacy or certificate warning is different: stop and '
              'verify that you reached your ASUS router before entering any password.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What opens</th>\n'
              '<th>What to do next</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td><strong>The ASUS dashboard after you sign in</strong></td>\n'
              '<td>Your phone can reach the router. Sign out and check the app permissions below.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td><strong>An ASUS sign-in page that rejects the password</strong></td>\n'
              '<td>Check the router administrator login saved during setup. The Wi-Fi password may be '
              'different.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td><strong>Your internet provider’s settings page</strong></td>\n'
              '<td>Don’t enter your ASUS password there. Check whether the ASUS is an access point.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td><strong>Nothing loads</strong></td>\n'
              '<td>Try another device on the same Wi-Fi, then a laptop connected to a LAN port by Ethernet if '
              'available.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>If another device gets in, check the phone’s Wi-Fi name again. A personal VPN can block '
              'local connections. On trusted home Wi-Fi, pause it briefly, retry the page and turn it back '
              'on.</p>\n'
              '<p>If no device reaches the page, confirm the ASUS is the main router. If it is and no firmware '
              'update is running, restart it once. Wait until Wi-Fi returns, then recheck the gateway. Leave '
              'the Reset button alone.</p>\n'
              '<h2 id="the-browser-works-how-do-i-reconnect-the-asus-router-app">The browser works. How do I '
              'reconnect the ASUS Router app?</h2>\n'
              '<p>Safari can open the router page even when the ASUS Router app lacks permission to find '
              'devices on your network.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Phone</th>\n'
              '<th>Permission to check</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td><strong>iPhone or iPad</strong></td>\n'
              '<td>Go to Settings → Privacy &amp; Security → Local Network. Turn on ASUS Router. If it’s '
              'missing, reopen the app and try to add the router again. Watch for a permission prompt.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td><strong>Android</strong></td>\n'
              '<td>Open Settings → Apps → ASUS Router → Permissions. If Nearby devices appears and is denied, '
              'allow it and retry. If the option is absent, skip this check; permissions vary by Android and '
              'app version.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<ol type="1">\n'
              '<li>Reopen the app. If you’ve managed more than one ASUS router, open the side menu and select '
              'the one you’re connected to.</li>\n'
              '<li>If the router is missing, tap + and choose <a '
              'href="https://www.asus.com/support/faq/1042433/" rel="nofollow noopener" target="_blank">Manage '
              'a connected router</a> if available. Skip new-router setup on an existing network.</li>\n'
              '<li>Enter the router administrator username and password you used in the browser. Confirm the '
              'app shows the expected model and your current Wi-Fi name.</li>\n'
              '</ol>\n'
              '<p>If it still won’t connect, update the app and restart the phone. In the browser, look for '
              'Administration → Firmware Upgrade to check for a router update.</p>\n'
              '<h2 id="why-does-the-gateway-open-my-providers-router">Why does the gateway open my provider’s '
              'router?</h2>\n'
              '<p>In <a href="/howto/two-routers-access-point-mode/">access point mode</a>, the ASUS unit '
              'provides Wi-Fi while your provider’s box routes traffic. That’s why the phone’s gateway can '
              'open the provider’s page even when the Wi-Fi name says ASUS.</p>\n'
              '<p>Open the main router’s connected-device list. Find the ASUS unit by model or device name and '
              'type its assigned address into your browser. If the ASUS sign-in page appears, you’ve found the '
              'access point. Check that list again if its address changes.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="i-forgot-the-four-digit-app-passcode-do-i-need-to-reset-the-router">I forgot the '
              'four-digit app passcode. Do I need to reset the router?</h3>\n'
              '<p>No. The four-digit code unlocks the app on your phone. First confirm you can sign in through '
              'the browser with the router administrator password. For a forgotten app code, ASUS recommends '
              '<a href="https://www.asus.com/support/faq/1046102/" rel="nofollow noopener" '
              'target="_blank">removing and reinstalling the app</a>. You may need to add your router again '
              'afterward.</p>\n'
              '<h3 id="why-does-the-app-work-on-home-wi-fi-but-fail-on-mobile-data">Why does the app work on '
              'home Wi-Fi but fail on mobile data?</h3>\n'
              '<p>The address 192.168.50.1 is local to your network. Typing it over mobile data won’t normally '
              'reach your home router. If you previously used remote access, check the app’s Remote Connection '
              'setting when you’re home and confirm your home internet is working.</p>\n'
              '<h3 id="what-if-the-asus-router-app-closes-as-soon-as-i-open-it">What if the ASUS Router app '
              'closes as soon as I open it?</h3>\n'
              '<p>Close and reopen the app, restart the phone and check the app store for updates. If the '
              'browser still opens your dashboard, use it for any settings you need now. Save the app version '
              'and phone model in case you need to report the crash.</p>\n'
              '<h3 id="why-does-my-wi-fi-password-work-on-the-phone-but-fail-on-the-asus-login-page">Why does '
              'my Wi-Fi password work on the phone but fail on the ASUS login page?</h3>\n'
              '<p>Joining Wi-Fi and signing in to the router are separate steps. Check your password manager '
              'for the router administrator login you saved during setup. If you can’t recover it, <a '
              'href="/howto/reset-router/">check what you’ll need before a factory reset</a>. A reset erases '
              'internet settings your provider may require to reconnect.</p>\n'
              '<p><em>This guide draws on ASUS, Apple and Android support documentation. It includes no '
              'hands-on device test results.</em></p>\n',
 'related_links': [{'title': '192.168.50.1 ASUS Router Login', 'url': '/ip/192-168-50-1/'},
                   {'title': 'ASUS Router Login Directory', 'url': '/brands/asus/'},
                   {'title': 'ASUS Router Speedtest Troubleshooting',
                    'url': '/howto/asus-router-speedtest-not-working/'}]},
    {'slug': 'asus-router-speedtest-not-working',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'ASUS Support, the ASUS end-of-life list and model firmware release notes',
 'show_hero': True,
 'body_only': True,
 'faqs': [],
 'url': '/howto/asus-router-speedtest-not-working/',
 'anchor_id': 'asus-router-speedtest-not-working',
 'featured': False,
 'badge': 'Internet Troubleshooting',
 'category': 'Wi-Fi & Mesh',
 'category_key': 'wifi',
 'meta_title': 'ASUS Router Speedtest Not Working: Causes and Fixes',
 'meta_desc': 'ASUS router Speedtest not working? Check whether your model still supports it, find the right '
              'firmware and compare the result with a wired speed test.',
 'headline': 'ASUS Router Speedtest Not Working: Causes and Fixes',
 'short_title': 'ASUS Router Speedtest',
 'excerpt': 'If your ASUS router’s Speedtest won’t start but websites load normally, check your model’s '
            'support status before resetting the router. Compare the app, web interface and a wired browser '
            'test to see what’s failing.',
 'date_published': '2026-12-22',
 'date_modified': '2026-12-22',
 'publish_timestamp': '2026-12-22T03:41:41Z',
 'read_time': '5 min read',
 'tags': ['ASUS', 'Speedtest', 'Firmware'],
 'image': '/images/howto/asus-router-speedtest-not-working.webp',
 'image_alt': 'A router beside a laptop with an unavailable Internet Speed test on screen.',
 'image_caption': 'When the built-in router test fails, check whether an independent speed test still works.',
 'body_html': '<p>If your ASUS router’s Speedtest won’t start but websites load normally, check your model’s '
              'support status before resetting the router. On October 1, 2026, ASUS discontinued the '
              'built-in test on end-of-life routers and began requiring compatible firmware on supported '
              'models. The change doesn’t affect Wi-Fi or internet access.</p>\n'
              '<h2 id="check-which-test-is-failing">Check which test is failing</h2>\n'
              '<p>Connect your phone to your ASUS router’s Wi-Fi and turn off mobile data for this check. '
              'Open a new website. If several sites won’t load on two devices, check the router’s internet '
              'connection and your provider’s outage notices first.</p>\n'
              '<p>If browsing works, run Ookla’s Speedtest in your phone’s browser. Then try '
              '<strong>Internet Speed</strong> in the ASUS Router app. The first test includes the Wi-Fi '
              'connection to your phone. The second runs on the router itself.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Where you start the test</th>\n'
              '<th>What it measures</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>ASUS Router app<br>Settings → QoS → Internet Speed → Go</td>\n'
              '<td>From the router to the test server</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Router settings in a browser<br>Adaptive QoS → Internet Speed → Go</td>\n'
              '<td>From the router to the test server</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>A speed-test website in your phone’s browser</td>\n'
              '<td>From your phone to the server, including the Wi-Fi link</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>For the web interface, sign in at your router’s current gateway address. On many ASUS '
              'networks it’s <a href="/ip/192-168-50-1/">192.168.50.1</a>. If that page won’t open, <a '
              'href="/howto/access-my-router-settings-page/">find the address your device is using</a>.</p>\n'
              '<p><strong>If only the app fails, leave the router settings alone.</strong> Update the ASUS '
              'Router app, reopen it and make sure you’ve selected the same router. Turn mobile data back on '
              'after the comparison.</p>\n'
              '<h2 id="does-your-asus-model-still-support-speedtest">Does your ASUS model still support '
              'Speedtest?</h2>\n'
              '<p>Copy the full model and hardware revision from the label. Open the <a '
              'href="https://www.asus.com/us/support/faq/1057454/" rel="nofollow noopener" '
              'target="_blank">ASUS Speedtest service notice</a> and follow the <strong>End-of-Life Product '
              'List</strong> link. Match the full name, including <strong>Pro</strong> or '
              '<strong>V2</strong>, and check any regional restrictions.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What you find</th>\n'
              '<th>What to do</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>The end-of-life entry covers your router</td>\n'
              '<td>Run a speed test on a computer connected by Ethernet. Check whether your <a '
              'href="/howto/check-router-security-updates/">router still gets security updates</a>.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Your model is supported and the notes mention Speedtest</td>\n'
              '<td>Compare your installed version with the release notes.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Internet Speed is missing from both menus</td>\n'
              '<td>If it was never there, check the manual for feature support. If it disappeared, check the '
              'firmware notes.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<h3 id="rt-ax86u-and-rt-ax86u-pro-have-different-listings">RT-AX86U and RT-AX86U Pro have '
              'different listings</h3>\n'
              '<p>The <a href="https://www.asus.com/us/supportonly/rtax86u/helpdesk_bios/" rel="nofollow '
              'noopener" target="_blank">US firmware notes for the RT-AX86U and RT-AX86S</a> mention a '
              'Speedtest change in version <code>3.0.0.4.388_24648</code>, dated December 16, 2026. ASUS '
              'makes the Speedtest note conditional: a firmware download appearing on the support page is '
              'not proof the built-in test still works on an end-of-life router.</p>\n'
              '<p>ASUS lists both models as end of life. The <strong>RT-AX86U Pro</strong> has a separate '
              'entry marked <strong>only EU</strong>. If you own a Pro outside the EU, check its regional '
              'support page before assuming the test is gone.</p>\n'
              '<h2 id="how-to-update-the-router-and-check-the-result">How to update the router and check the '
              'result</h2>\n'
              '<ol type="1">\n'
              '<li>In the router’s web interface, open <strong>Administration → Firmware Upgrade</strong>. '
              'Copy the full version number.</li>\n'
              '<li>On the ASUS product page for your exact model, open <strong>Support → Driver &amp; '
              'Utility → BIOS &amp; Firmware</strong>. Search the release notes for '
              '<strong>Speedtest</strong>. Don’t downgrade to an older version just because it mentions the '
              'test.</li>\n'
              '<li>Back up your settings before updating. If the router shows <strong>Update now</strong>, '
              'select it and follow the prompts. In the ASUS Router app, the equivalent check is '
              '<strong>Settings → Firmware Upgrade → Check Firmware Version</strong>. Leave the router '
              'powered on until it finishes restarting.</li>\n'
              '<li>Reconnect and confirm the new version appears. Select <strong>Internet Speed → '
              'Go</strong>. Look for fresh download and upload results.</li>\n'
              '</ol>\n'
              '<p>If the test stalls after it picks a server, select another nearby server if you can. If '
              'the list stays empty in both the app and the web interface, try again later before changing '
              'any settings.</p>\n'
              '<h2 id="what-if-speedtest-finishes-but-the-speed-looks-wrong">What if Speedtest finishes but '
              'the speed looks wrong?</h2>\n'
              '<p>Plug a laptop into a LAN port on the main router. Turn off the laptop’s Wi-Fi and pause '
              'large transfers. Run the laptop’s browser test and the router test one at a time, using the '
              'same server if both tests let you choose it. Turn the laptop’s Wi-Fi back on when you’re '
              'done.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What you see</th>\n'
              '<th>Where to look next</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>The router and wired laptop are fast, but the phone is slow</td>\n'
              '<td><a href="/howto/wifi-slow-in-one-room/">Test Wi-Fi in two locations</a> with the same '
              'phone.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Only the router test is slow</td>\n'
              '<td>Repeat both tests on another nearby server before reporting a line fault.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Only the wired laptop is slow</td>\n'
              '<td>Check the laptop’s adapter, cable and <a '
              'href="/howto/ethernet-stuck-at-100-mbps/">Ethernet link speed</a>.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Both wired and router results are low</td>\n'
              '<td>On models that show it, open <strong>Network Map → Status</strong>. Under '
              '<strong>Ethernet ports</strong>, check the WAN link to your modem or fiber box.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<figure class="guide-figure"><img src="/images/howto/asus-router-wan-vs-lan-ethernet.webp" '
              'width="1200" height="675" loading="lazy" alt="Close-up of a router with Ethernet cables in '
              'the labeled WAN and LAN ports"><figcaption>The WAN cable goes toward the modem or fiber box. '
              'The wired test device connects to a LAN port.</figcaption></figure>\n'
              '\n'
              '<p>Suppose you pay for 500 Mbps and see <strong>100 Mbps</strong> beside a port. A 100 Mbps '
              'link on the laptop’s LAN port can limit the laptop alone. The same reading on the WAN port '
              'can limit both tests. If both ends support gigabit Ethernet, swap the cable on that link and '
              'check the port speed again.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="do-i-need-to-enable-adaptive-qos-for-a-browser-speed-test">Do I need to enable '
              'Adaptive QoS for a browser speed test?</h3>\n'
              '<p>No. You can run a test in your browser without changing any QoS settings. On supported '
              'ASUS firmware, the built-in tool is listed under Adaptive QoS, but that menu location does '
              'not change how your browser test works.</p>\n'
              '<h3 id="why-does-asus-say-my-firmware-is-up-to-date-if-speedtest-still-fails">Why does ASUS '
              'say my firmware is up to date if Speedtest still fails?</h3>\n'
              '<p>The updater checks for a newer firmware version. An older router can have its final '
              'release installed and still lose Speedtest support. Check the end-of-life list separately. If '
              'the support status is unclear, ask ASUS to confirm it for your region and hardware '
              'revision.</p>\n'
              '<h3 id="will-a-factory-reset-bring-speedtest-back">Will a factory reset bring Speedtest '
              'back?</h3>\n'
              '<p>A reset can’t restore a service ASUS has retired. It can also erase working internet and '
              'Wi-Fi settings. If your model is still supported and both router menus fail, save the error '
              'message and check with ASUS before clearing the configuration.</p>\n'
              '<h3 id="who-should-i-contact-if-the-server-list-stays-empty">Who should I contact if the '
              'server list stays empty?</h3>\n'
              '<p>If a wired browser test works and only the router test fails, contact ASUS with the model, '
              'region, firmware version and exact error. If multiple devices also lose internet or '
              'repeatedly get poor wired speeds, give your provider the results and the times you '
              'tested.</p>\n'
              '<p><em>This guide is based on ASUS documentation. It includes no hands-on router test '
              'results.</em></p>\n',
 'related_links': [{'title': 'ASUS Router Login Directory', 'url': '/brands/asus/'},
                   {'title': 'Check Your Ethernet Link Speed', 'url': '/howto/ethernet-stuck-at-100-mbps/'},
                   {'title': 'When Wi-Fi Is Slow in One Room', 'url': '/howto/wifi-slow-in-one-room/'}]},
    {'slug': 'windows-11-wifi-disconnects-after-sleep',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'Microsoft Support and Microsoft Learn',
 'show_hero': True,
 'body_only': True,
 'faqs': [],
 'url': '/howto/windows-11-wifi-disconnects-after-sleep/',
 'anchor_id': 'windows-11-wifi-disconnects-after-sleep',
 'featured': False,
 'badge': 'Internet Troubleshooting',
 'category': 'Wi-Fi & Mesh',
 'category_key': 'wifi',
 'meta_title': 'Windows 11 Wi-Fi Disconnects After Sleep?',
 'meta_desc': 'Windows 11 Wi-Fi disconnects after sleep? Check whether the adapter vanished or the network '
              'won’t reconnect, then try the Windows fix that fits your laptop.',
 'headline': 'Windows 11 Wi-Fi Disconnects After Sleep?',
 'short_title': 'Windows 11 Wi-Fi After Sleep',
 'excerpt': 'When Wi-Fi drops after your Windows 11 laptop wakes, press **Windows + A** before you restart. If '
            'the Wi-Fi controls are there and your network is listed, try reconnecting. If the Wi-Fi toggle '
            'has vanished, check whether Windows can still see the wireless adapter in Device Manager. Those '
            'two symptoms need different fixes.',
 'date_published': '2026-12-21',
 'date_modified': '2026-12-21',
 'publish_timestamp': '2026-12-21T10:44:00Z',
 'read_time': '4 min read',
 'tags': ['Windows 11', 'Wi-Fi Disconnects', 'Sleep'],
 'image': '/images/howto/windows-11-wifi-not-connected-after-sleep.webp',
 'image_alt': 'Windows 11 network settings with Wi-Fi status Not connected highlighted.',
 'image_caption': '',
 'body_html': '<p>When Wi-Fi drops after your Windows 11 laptop wakes, press <strong>Windows + A</strong> '
              'before you restart. If the Wi-Fi controls are there and your network is listed, try '
              'reconnecting. If the Wi-Fi toggle has vanished, check whether Windows can still see the '
              'wireless adapter in Device Manager. Those two symptoms need different fixes.</p>\n'
              '<h2 id="leave-it-broken-long-enough-to-read-one-screen">Leave it broken long enough to read one '
              'screen</h2>\n'
              '<p>Compare your laptop and phone on the same Wi-Fi. If the phone loads a page and the laptop '
              'doesn’t, leave the router alone for now. If both lose internet, check the shared connection '
              'first. And if Windows already says Connected but a site won’t load, use the <a '
              'href="https://routeriphub.com/howto/wifi-connected-no-internet-windows/">Windows 11 '
              'connected-with-no-internet guide</a> instead of treating it as a missing adapter.</p>\n'
              '<h3 id="the-network-name-is-there-but-windows-wont-rejoin">The network name is there, but '
              'Windows won’t rejoin</h3>\n'
              '<p>Press <strong>Windows + A</strong>, open the network list next to the Wi-Fi button and '
              'select your home network. If the network offers <strong>Connect automatically</strong>, select '
              'it before connecting. Make sure a website loads, then put the laptop to sleep again and see '
              'whether it reconnects on its own.</p>\n'
              '<p>If the network is listed but repeatedly fails to connect, have the Wi-Fi password ready. '
              'Open <strong>Settings → Network &amp; internet → Wi-Fi → Manage known networks</strong>, forget '
              'only the affected network, then rejoin it. Don’t forget a managed work or school network '
              'without checking how to set it back up. If it only happens farther from the router, <a '
              'href="https://routeriphub.com/howto/wifi-slow-in-one-room/">test Wi-Fi in two locations</a> '
              'before changing drivers.</p>\n'
              '<h3 id="the-wi-fi-toggle-is-gone">The Wi-Fi toggle is gone</h3>\n'
              '<p>Search Start for <strong>Device Manager</strong> and expand <strong>Network '
              'adapters</strong>. Look for the wireless adapter itself, often identified by Wi-Fi or Wireless '
              'in the name. Don’t change an Ethernet, Bluetooth or VPN entry. If it’s disabled, enable it. If '
              'there’s a warning, open <strong>Properties → General</strong> and note the message under '
              '<strong>Device status</strong>. If it’s missing entirely, restart once and see if it comes '
              'back. A visible entry after reboot doesn’t prove it’ll survive the next wake.</p>\n'
              '<p>Check Windows Update for a relevant driver. If Windows Update doesn’t have one, use the '
              'laptop manufacturer’s support page for your exact model and Windows version. If this started '
              'right after a driver update, <a '
              'href="https://support.microsoft.com/en-us/windows/hardware/drivers/update-drivers-through-device-manager-in-windows" '
              'rel="nofollow noopener" target="_blank">Microsoft’s driver rollback steps</a> are worth trying '
              'if <strong>Roll Back Driver</strong> is available. Record the adapter name and driver version '
              'before changing anything.</p>\n'
              '<h2 id="try-one-power-setting-only-if-your-adapter-exposes-it">Try one power setting only if '
              'your adapter exposes it</h2>\n'
              '<p>In Device Manager, open the wireless adapter’s <strong>Properties</strong>. If there’s a '
              '<strong>Power Management</strong> tab with <strong>Allow the computer to turn off this device '
              'to save power</strong>, Microsoft lists clearing that box as a troubleshooting step. Note the '
              'old setting, change it, then repeat the same sleep-and-wake test. If nothing improves, restore '
              'it. Disabling power saving can affect battery life.</p>\n'
              '<p>No Power Management tab? Skip this step. The setting isn’t exposed on every laptop or '
              'driver. You don’t need to edit the registry or disable Modern Standby to continue diagnosing a '
              'reconnection problem.</p>\n'
              '<h2 id="test-the-wake-that-usually-fails">Test the wake that usually fails</h2>\n'
              '<p>If it happens after closing the lid on battery, test with the lid and on battery again, not '
              'just while plugged in. Repeat once more with the same setup. The fix is useful only if Wi-Fi '
              'comes back on its own and a webpage opens after wake. If both runs fail, save the adapter '
              'model, driver version, Device status message if any, and whether the problem also happens on '
              'another Wi-Fi network. That gives laptop support more to work with than “the internet '
              'drops.”</p>\n'
              '<h3 id="is-it-normal-to-lose-internet-while-a-laptop-is-asleep">Is it normal to lose internet '
              'while a laptop is asleep?</h3>\n'
              '<p>Some laptops let Windows limit network activity during sleep, especially on battery. The '
              'distinction is what happens after wake: if the laptop repeatedly fails to reconnect or the '
              'Wi-Fi controls vanish, troubleshoot that behavior rather than expecting the laptop to stay '
              'online the whole time it sleeps.</p>\n'
              '<h3 id="should-i-reset-the-network">Should I reset the network?</h3>\n'
              '<p>Use <a '
              'href="https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows" '
              'rel="nofollow noopener" target="_blank">Microsoft’s Network reset instructions</a> only after '
              'narrower checks. Network reset removes network adapters and their settings, then reinstalls the '
              'adapters with defaults after a restart. You may need to reconnect to Wi-Fi and set up VPN '
              'software or virtual switches again. It won’t tell you why an adapter disappeared after '
              'waking.</p>\n'},
    {'slug': 'why-is-my-internet-slow-at-night',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'Xfinity speed testing documentation',
 'show_hero': True,
 'body_only': True,
 'faqs': [],
 'url': '/howto/why-is-my-internet-slow-at-night/',
 'anchor_id': 'why-is-my-internet-slow-at-night',
 'featured': False,
 'badge': 'Internet Troubleshooting',
 'category': 'Wi-Fi & Mesh',
 'category_key': 'wifi',
 'meta_title': 'Why Is My Internet Slow at Night?',
 'meta_desc': 'Is your internet slow at night? Compare daytime and evening speed tests on Ethernet to separate '
              'home Wi-Fi problems from slowdowns to report to your ISP.',
 'headline': 'Why Is My Internet Slow at Night?',
 'short_title': 'Internet Slow at Night',
 'excerpt': 'If your internet slows down most evenings, compare a daytime and nighttime speed test on the same '
            'computer, wired to your main router. If Ethernet holds steady while Wi-Fi slows, start inside '
            'your home. If Ethernet also slows on multiple evenings with big transfers paused, keep the '
            'results and ask your internet provider to investigate.',
 'date_published': '2026-12-21',
 'date_modified': '2026-12-21',
 'publish_timestamp': '2026-12-21T10:22:22Z',
 'read_time': '4 min read',
 'tags': ['Evening Slowdowns', 'Internet Speed', 'Ethernet'],
 'image': '/images/howto/internet-slow-at-night-speed-test.webp',
 'image_alt': 'Speedtest-style evening example showing 84 Mbps download, 21 Mbps upload and 43 ms ping.',
 'image_caption': 'Example evening speed test, not measurements from an actual connection.',
 'body_html': '<p>If your internet slows down most evenings, compare a daytime and nighttime speed test on the '
              'same computer, wired to your main router. If Ethernet holds steady while Wi-Fi slows, start '
              'inside your home. If Ethernet also slows on multiple evenings with big transfers paused, keep '
              'the results and ask your internet provider to investigate.</p>\n'
              '<p>A slow evening doesn’t tell you much by itself. The TV may be streaming while a console '
              'installs an update. Nearby Wi-Fi networks may be busier. Your provider’s network may be under '
              'more load. The useful question is what changes at night when your test setup stays the '
              'same.</p>\n'
              '<h2 id="make-one-afternoon-result-worth-keeping">Make one afternoon result worth keeping</h2>\n'
              '<p>Plug a laptop into a LAN port on the main router or ISP gateway. Turn Wi-Fi off on the '
              'laptop so it doesn’t keep using the wireless connection. Pause big downloads, backups and '
              'streams if you can. Pick a speed-test service, note the server if it lets you pick one, and '
              'save the download speed, upload speed and ping with the time.</p>\n'
              '<figure><img src="/images/howto/ethernet-lan-port-wired-speed-test.webp" alt="Ethernet cable in '
              'a home router LAN port for a wired speed test." width="1200" height="675" loading="lazy" '
              'decoding="async" style="width:100%;height:auto;border-radius:var(--radius-md)"></figure>\n'
              '<p>If the wired test already tops out near 95 Mbps in daylight and your plan is much faster, <a '
              'href="https://routeriphub.com/howto/ethernet-stuck-at-100-mbps/">check the Ethernet link '
              'speed</a> before relying on that baseline. A cable, adapter or port negotiating at 100 Mbps can '
              'limit the test regardless of the time of day.</p>\n'
              '<h2 id="when-it-slows-tonight-run-the-same-test-twice">When it slows tonight, run the same test '
              'twice</h2>\n'
              '<p>First test while things feel slow, leaving the household’s activity as it is. Write down '
              'what’s running if you know. Pause the biggest transfers you control and run the test again on '
              'Ethernet, using the same laptop and test server. Let the first speed test finish before you '
              'start the second.</p>\n'
              '<p>Here’s what a useful note looks like. These are example numbers, not measurements or '
              'cutoffs:</p>\n'
              '<blockquote>\n'
              '<p><strong>3:15 p.m.</strong> Ethernet, transfers paused: 310 Mbps down, 22 Mbps up, 18 ms '
              'ping.<br />\n'
              '<strong>8:20 p.m.</strong> Same setup and server, transfers paused: 84 Mbps down, 21 Mbps up, '
              '43 ms ping.</p>\n'
              '</blockquote>\n'
              '<p>If the second run looks odd, repeat it once. Compare daytime and evening again on another '
              'day before treating the slowdown as a pattern. Turn Wi-Fi back on when you’re done with the '
              'wired tests.</p>\n'
              '<p>If you can’t use Ethernet, test on the same device close to the main router. Keep the device '
              'and position the same, use the same Wi-Fi band if you can confirm it, and label these results '
              'as Wi-Fi. They can show a pattern, but a wireless-only test can’t isolate the provider '
              'connection.</p>\n'
              '<h2 id="let-the-results-decide-what-you-try-tomorrow">Let the results decide what you try '
              'tomorrow</h2>\n'
              '<p><strong>It improves as soon as you pause a backup or update.</strong> Reschedule the '
              'transfer or cap it in the app. If downloads still look fast but calls freeze or games lag '
              'during uploads, <a href="https://routeriphub.com/howto/internet-lags-when-uploading/">compare '
              'idle ping with ping under upload load</a>. A faster download result doesn’t rule out delay '
              'caused by a busy upload.</p>\n'
              '<p><strong>Ethernet stays fast, but the room with the TV slows down.</strong> Use the <a '
              'href="https://routeriphub.com/howto/wifi-slow-in-one-room/">same-device two-spot Wi-Fi test</a> '
              'beside the main router and in the problem room during the same evening. If the speed drops only '
              'in that room, start with coverage, which band the device joined, or the mesh node’s connection '
              'back to the router. If Wi-Fi is slow even beside the router while Ethernet is fine, repeat on a '
              'second wireless device before blaming coverage.</p>\n'
              '<p><strong>Wired speed drops on more than one evening, even after pausing transfers.</strong> '
              'Check for a reported outage. If there isn’t one, try one other nearby test server during the '
              'slowdown and record it separately. Keep your main day-versus-night comparison on the original '
              'server. If only one test server or streaming service is slow, the issue may be limited to that '
              'route or service. If both wired tests slow down repeatedly, it’s reasonable to contact your '
              'provider. The timing is a clue, not proof of neighborhood congestion or deliberate '
              'throttling.</p>\n'
              '<h2 id="give-your-provider-something-they-can-check">Give your provider something they can '
              'check</h2>\n'
              '<p>Share two dated daytime and evening results, the time zone, the servers used, your plan '
              'speed and whether the computer was wired directly to the gateway or main router. Note whether '
              'other transfers were paused. Ask the provider to check for service errors or congestion during '
              'those times. If your provider offers a separate gateway-speed test, such as <a '
              'href="https://www.xfinity.com/learn/internet-service/speed-test" rel="nofollow noopener" '
              'target="_blank">Xfinity’s test on supported equipment</a>, include that result too. It measures '
              'a different part of the connection from a test on your laptop.</p>\n'
              '<h3 id="will-a-new-router-fix-slow-internet-at-night">Will a new router fix slow internet at '
              'night?</h3>\n'
              '<p>It might help if you’ve isolated the problem to Wi-Fi or your router’s handling of traffic. '
              'Don’t buy one based on the time of day alone. If the slowdown also affects a wired connection, '
              'do the repeat tests and share the results before replacing equipment.</p>\n'
              '<h3 id="is-my-provider-throttling-me-at-night">Is my provider throttling me at night?</h3>\n'
              '<p>Evening slowdowns don’t establish throttling. Shared network load, a line problem or a slow '
              'route can produce similar results. If your wired tests repeatedly drop, ask your provider to '
              'investigate the dated results instead of trying to diagnose the cause from the clock.</p>\n'},
    {'slug': 'tp-link-extender-not-working',
 'full_toc_labels': True,
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'TP-Link support and the RE305 V4 manual',
 'show_hero': True,
 'body_only': True,
 'faqs': [],
 'url': '/howto/tp-link-extender-not-working/',
 'anchor_id': 'tp-link-extender-not-working',
 'featured': False,
 'badge': 'Extender Troubleshooting',
 'category': 'Wi-Fi & Mesh',
 'category_key': 'wifi',
 'meta_title': 'TP-Link Extender Not Working? When to Use 192.168.0.254',
 'meta_desc': 'TP-Link extender not working? Check the link to your router, reconnect after a Wi-Fi change, '
              'and learn when to use 192.168.0.254 or find its current IP.',
 'headline': 'TP-Link Extender Not Working? When to Use 192.168.0.254',
 'short_title': 'TP-Link Extender Not Working',
 'excerpt': 'If your TP-Link extender stopped working, connect your phone to the main router and open a '
            'webpage. If that works, check whether the extender still connects to the router. Use the '
            'extender’s current address if it’s paired; try 192.168.0.254 only when your model documents it as '
            'a setup address and you’re connected as directed.',
 'date_published': '2026-12-21',
 'date_modified': '2026-12-21',
 'publish_timestamp': '2026-12-21T09:50:27Z',
 'read_time': '5 min read',
 'tags': ['TP-Link Extender', '192.168.0.254', 'Wi-Fi Troubleshooting'],
 'image': '/images/howto/tp-link-extender-no-internet-access.webp',
 'image_alt': 'TP-Link extender beside a phone showing No internet access on the extended Wi-Fi.',
 'image_caption': '',
 'body_html': '<p>If your TP-Link extender stopped working, connect your phone to the main router and open a '
              'webpage. If that works, check whether the extender still connects to the router. Use the '
              'extender’s current address if it’s paired; try <code>192.168.0.254</code> only when your model '
              'documents it as a setup address and you’re connected as directed.</p>\n'
              '<h2 id="find-the-point-where-the-connection-fails">Find the point where the connection '
              'fails</h2>\n'
              '<p>A phone can show full Wi-Fi bars next to the extender even if the extender has lost its link '
              'to the router. The bars tell you about the phone’s connection. They don’t tell you whether the '
              'extender can reach the internet.</p>\n'
              '<div class="table-wrap"><table>\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What you see</th>\n'
              '<th>What to try first</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Internet fails beside the main router, too</td>\n'
              '<td>Fix the main connection before changing the extender.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Main Wi-Fi works; extender reports no router connection</td>\n'
              '<td>Move the extender closer, then check what changed on the router.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Extender shows a router connection, but your phone has no internet</td>\n'
              '<td>Try a second device through the extender. Check the phone if only that phone fails; check '
              'the extender path if both fail.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Extended Wi-Fi works; only the settings page fails</td>\n'
              '<td>Look up the extender’s current address. Leave the working connection alone.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>If the router and extender share a Wi-Fi name, that name alone won’t tell you which one your '
              'phone joined. To test the main router, briefly unplug the extender, reconnect beside the '
              'router, and load a page. Warn anyone using the extender first. Plug it back in before testing '
              'the extended connection.</p>\n'
              '<h2 id="did-the-wi-fi-password-change-or-did-the-extender-get-moved">Did the Wi-Fi password '
              'change, or did the extender get moved?</h2>\n'
              '<p>If you moved the extender, take it back to an outlet nearer the router. Wait for it to '
              'start, then check the router connection in Tether on a supported model, or look up the signal '
              'light for your exact hardware version. If the link comes back there, try an outlet between that '
              'spot and the problem room before changing settings.</p>\n'
              '<p>If you changed the router’s Wi-Fi name or password, a standalone extender may still be '
              'trying to join with the old details. If you can reach its settings, select the current home '
              'network and enter the new Wi-Fi password when asked for the router’s password. That’s separate '
              'from the password that opens the extender’s settings. If the router and extender are managed '
              'together in a mesh, check the router’s mesh device list first. Settings can sync on supported '
              'setups.</p>\n'
              '<p>If you replaced the router entirely, follow <a '
              'href="https://www.tp-link.com/us/support/faq/3585/" rel="nofollow noopener" '
              'target="_blank">TP-Link’s recovery steps for a replacement router</a>. For the models covered '
              'there, TP-Link directs you to reset and set up the extender again. Use the reset instructions '
              'for your own hardware revision. Don’t reset the main router.</p>\n'
              '<h2 id="1921680254-wont-open-which-address-should-you-use">192.168.0.254 won’t open: which '
              'address should you use?</h2>\n'
              '<p>On a paired extender, open your main router’s connected-device list from your regular home '
              'network. Look for an active extender entry. Match the model or the identifier shown in Tether '
              'when you can, then type that entry’s IP into the browser address bar. If a router or another '
              'product’s login opens, stop before entering credentials. Your phone’s “Router” or “Default '
              'Gateway” value usually points to the main router, not the extender.</p>\n'
              '<p>A new or reset extender is different. TP-Link lists <code>192.168.0.254</code> as a default '
              'for models such as the RE305 V4. Join the setup network named in the model’s instructions '
              'before trying the address. If your phone says “No internet access,” make sure it stayed on the '
              'setup Wi-Fi. If it keeps using cellular instead, briefly turn off mobile data, rejoin the setup '
              'Wi-Fi and try again. Turn mobile data back on when you’re done. The local page can open before '
              'the extender has internet access.</p>\n'
              '<figure><img src="/images/howto/192-168-0-254-tp-link-extender-login.webp" alt="Example TP-Link '
              'extender sign-in page with 192.168.0.254 in the browser address bar." width="1200" height="675" '
              'loading="lazy" decoding="async" '
              'style="width:100%;height:auto;border-radius:var(--radius-md)"></figure>\n'
              '<p>Use the <a href="https://routeriphub.com/extenders/tplinkrepeater-net/">TP-Link extender '
              'login guide</a> for the setup steps. A new unit may ask you to create a password rather than '
              'sign in, depending on the model and firmware.</p>\n'
              '<p>If the extender no longer appears as active in the router’s list, an old entry doesn’t prove '
              'the link is working. Try the local connection documented for your model. If you still can’t '
              'reach management or restore the link after moving closer to the router, follow the model’s '
              'recovery steps. A factory reset clears the extender’s settings, so have your current Wi-Fi '
              'credentials ready.</p>\n'
              '<h2 id="check-that-the-fix-holds-in-the-room-that-needs-it">Check that the fix holds in the '
              'room that needs it</h2>\n'
              '<p>Before moving the extender back, confirm its status shows a connection to the main router '
              'and open a page through the extended network. Repeat at the outlet where you plan to leave it. '
              'If it works close to the router but drops at that outlet, try a closer socket and use the <a '
              'href="https://routeriphub.com/howto/wifi-slow-in-one-room/">two-spot Wi-Fi test</a> to check '
              'whether the room still has a coverage problem.</p>\n'
              '<h3 id="why-can-i-connect-to-the-extender-but-still-have-no-internet">Why can I connect to the '
              'extender but still have no internet?</h3>\n'
              '<p>Your phone can join the extender even when the extender can’t reach the main router. Compare '
              'with the main router first. If the extender reports it is linked, but two devices still fail '
              'through it, follow <a href="https://www.tp-link.com/us/support/faq/2965/" rel="nofollow '
              'noopener" target="_blank">TP-Link’s connected-but-no-internet checks</a> rather than assuming '
              'the password is wrong.</p>\n'
              '<h3 id="should-i-reset-if-only-the-settings-page-wont-load">Should I reset if only the settings '
              'page won’t load?</h3>\n'
              '<p>No. If the extended Wi-Fi still works, check the extender’s current address or try Tether if '
              'your model supports it. Resetting removes a working configuration and makes you pair the '
              'extender again.</p>\n',
 'related_links': [{'title': 'TP-Link Extender Login', 'url': '/extenders/tplinkrepeater-net/'},
                   {'title': 'Wi-Fi Slow in One Room', 'url': '/howto/wifi-slow-in-one-room/'}]},
    {'slug': 'internet-lags-when-uploading',
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'Waveform and the Bufferbloat Project',
 'show_hero': True,
 'body_only': True,
 'url': '/howto/internet-lags-when-uploading/',
 'anchor_id': 'internet-lags-when-uploading',
 'featured': False,
 'badge': 'Internet Troubleshooting',
 'category': 'Wi-Fi & Mesh',
 'category_key': 'wifi',
 'meta_title': 'Why Does My Internet Lag When I Upload?',
 'meta_desc': 'Does your internet lag when you upload files? Run a bufferbloat test, compare idle and loaded '
              'ping, and try fixes for backup speeds or router queues.',
 'headline': 'Why Does My Internet Lag When I Upload?',
 'short_title': 'Internet Lags When Uploading',
 'excerpt': 'If your internet lags when you upload files, run a bufferbloat test and compare idle ping with ping '
            'during an upload. Bufferbloat is extra delay caused by packets piling up in a queue. If ping spikes '
            'on Ethernet and drops when the upload stops, try limiting the app’s upload rate first.',
 'date_published': '2026-12-21',
 'date_modified': '2026-12-21',
 'publish_timestamp': '2026-12-21T09:03:25.291325Z',
 'read_time': '5 min read',
 'tags': ['Bufferbloat', 'Upload Latency', 'Internet Speed'],
 'image': '/images/howto/bufferbloat-speedtest-example-results.webp',
 'image_alt': 'Speedtest-style example showing 20 ms idle ping and 240 ms ping during upload.',
 'image_caption': '',
 'body_html': '<p>If your internet lags when you upload files, run a bufferbloat test and compare idle ping with '
              'ping during an upload. Bufferbloat is extra delay caused by packets piling up in a queue. If ping '
              'spikes on Ethernet and drops when the upload stops, try limiting the app’s upload rate first.</p>\n'
              '<h2 id="how-to-run-a-bufferbloat-test-and-read-the-results">How to Run a Bufferbloat Test and Read '
              'the Results</h2>\n'
              '<ol type="1">\n'
              '<li><strong>Pause other big transfers.</strong> Stop backups, game updates and file transfers '
              'where you can. Let anyone using the connection know: the test can briefly interrupt calls or '
              'games. If you’re on a metered plan, remember that it transfers data both ways.</li>\n'
              '<li><strong>Connect to the main router.</strong> Plug a laptop into a LAN port on the main router '
              'rather than into a mesh satellite or extender. Turn off Wi-Fi on the laptop briefly so it uses the '
              'cable. If your wired speed unexpectedly tops out near 95 Mbps on a faster plan, <a '
              'href="/howto/ethernet-stuck-at-100-mbps/">check the Ethernet link speed</a> before using that run '
              'to set a router speed limit. If you only have Wi-Fi, start close to the main router and note that '
              'the result is wireless.</li>\n'
              '<li><strong>Record all three latency numbers.</strong> Run the <a '
              'href="https://www.waveform.com/tools/bufferbloat" rel="nofollow noopener" target="_blank">Waveform '
              'bufferbloat test</a>. Keep its tab in front and close any heavy tabs. Note unloaded latency, the '
              'extra delay during download and upload, and the measured download and upload rates. Keep the '
              'numbers even if the tool gives you a letter grade. A plus sign means added delay, not the '
              'total.</li>\n'
              '<li><strong>See if the pattern repeats.</strong> Run the same test again. Then compare with your '
              'normal setup, changing one thing at a time. One spike can be noise; look for a jump that '
              'repeatedly lines up with a busy connection.</li>\n'
              '</ol>\n'
              '<h2 id="read-the-upload-and-download-results-separately">Read the upload and download results '
              'separately</h2>\n'
              '<p>Say your idle latency is 23 ms and the tool shows <strong>+117 ms during upload</strong>. '
              'That’s about 140 ms while uploading. If download adds only 5 ms, the extra delay is mostly on '
              'upload. These are sample numbers to show how to read the report, not a pass/fail threshold.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What you see</th>\n'
              '<th>What to test next</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Idle is steady; upload adds delay over Ethernet</td>\n'
              '<td>Pause the backup that triggers the problem, or cap its upload rate. Retest before buying '
              'gear.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Download adds delay, but upload doesn’t</td>\n'
              '<td>Check big downloads and game updates first. If you try router traffic shaping, tune the '
              'download side.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Only Wi-Fi shows the spike</td>\n'
              '<td>Repeat near the main router. If it improves there, check the signal, interference or the mesh '
              'connection before changing internet settings.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Idle latency stays high or unstable over Ethernet with transfers paused</td>\n'
              '<td>Try another nearby test endpoint. If it persists across endpoints and devices, record the time '
              'and ask your ISP to investigate.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>A large increase under load is consistent with packets waiting in a queue somewhere along the '
              'path. The test can’t tell you whether that queue is in your router, the modem or the provider’s '
              'equipment. A good download speed doesn’t rule it out. Megabits per second measure how much data '
              'moves; milliseconds measure how long a response takes.</p>\n'
              '<h2 id="one-upload-gives-you-a-cheaper-experiment">One upload gives you a cheaper experiment</h2>\n'
              '<p>If a backup or sync app reliably triggers the lag, start there. Pause the transfer and see '
              'whether the call or game recovers. Resume with an upload cap if the app supports it, or schedule '
              'the job outside calls.</p>\n'
              '<p>Check the units. A backup app may ask for megabytes per second (MB/s), while the test reports '
              'megabits per second (Mbps). On a connection that repeatedly measures around <strong>16 Mbps '
              'upload</strong>, an app limit of <strong>1 MB/s</strong> caps that app at about <strong>8 '
              'Mbps</strong>. That’s a conservative example, not a setting every household should use.</p>\n'
              '<p>The backup will finish later, but other devices have more room. A better result with the backup '
              'paused is expected. To see whether the cap helped, repeat the original call or game while the '
              'capped upload is still running.</p>\n'
              '<h2 id="try-smart-queue-management-if-several-devices-cause-it">Try Smart Queue Management if '
              'several devices cause it</h2>\n'
              '<p>On a router you manage, look for Smart Queue Management (SQM) or a documented bandwidth-shaping '
              'feature. If you don’t know how to sign in, <a href="/howto/access-my-router-settings-page/">find '
              'your router settings page</a> before looking for the control. Some products put it under QoS, but '
              'a device-priority toggle alone doesn’t tell you whether it can control queues. CAKE and FQ-CoDel '
              'are names you may see on firmware that supports SQM.</p>\n'
              '<p>Write down your old settings. If your router asks for upload and download rates, use speeds '
              'your connection can sustain, not the numbers on the plan. Following the router’s instructions, '
              'start the affected direction a little below the repeatable measured rate. This lets the router '
              'manage a queue at a rate slightly below the link’s capacity. For a connection whose speed varies, '
              'measure when the problem usually happens rather than tuning against the fastest result. The <a '
              'href="https://www.bufferbloat.net/projects/bloat/wiki/What_can_I_do_about_Bufferbloat/" '
              'rel="nofollow noopener" target="_blank">Bufferbloat Project’s SQM guide</a> explains the setup '
              'trade-off.</p>\n'
              '<p>Run the same wired test again. Look for less added delay without losing more throughput than '
              'you can live with. If speed drops sharply and latency barely changes, restore the old settings. '
              'Check whether your model can shape traffic at your link speed, and whether any other devices '
              'connect straight to the ISP gateway and bypass the router doing the shaping. If your ISP locks '
              'those settings, stick with app limits first. There’s no need to factory reset the gateway or '
              'change its operating mode to run this test.</p>\n'
              '<h2 id="what-if-the-test-looks-fine-but-the-call-still-freezes">What if the test looks fine, but '
              'the call still freezes?</h2>\n'
              '<p>Run it at the time the problem usually happens and on the device that drops the call. If the '
              'wired result stays stable but your laptop struggles upstairs, <a '
              'href="/howto/wifi-slow-in-one-room/">compare Wi-Fi in two locations</a>. If only one call or game '
              'service misbehaves, try another service on the same connection before changing the whole '
              'network.</p>\n'
              '<p>If you contact your ISP, give them the idle and loaded latency, upload and download rates, time '
              'of day, and whether the test ran over Ethernet. “Every upload adds delay on two wired devices” '
              'gives them a clearer starting point than “my internet is slow.”</p>\n'
              '<h3 id="can-changing-dns-fix-bufferbloat">Can changing DNS fix bufferbloat?</h3>\n'
              '<p>It won’t shorten the packet queue that builds during an upload. A different DNS service may '
              'change how quickly a site name is looked up, but it won’t fix a repeatable jump between idle '
              'latency and latency under load.</p>\n'
              '<h3 id="do-i-need-a-faster-internet-plan">Do I need a faster internet plan?</h3>\n'
              '<p>Try capping the upload or shaping the connection first. A plan with more upload capacity may '
              'help if the household regularly needs more bandwidth at the same time, but traffic can still queue '
              'whenever a connection is full.</p>\n',
 'faqs': [],
 'bottom_line': ''},
    {'slug': 'tp-link-deco-ethernet-backhaul',
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'TP-Link Deco support documentation',
 'show_hero': True,
 'body_only': True,
 'url': '/howto/tp-link-deco-ethernet-backhaul/',
 'anchor_id': 'tp-link-deco-ethernet-backhaul',
 'featured': False,
 'badge': 'Deco Troubleshooting',
 'category': 'Wi-Fi & Mesh',
 'category_key': 'wifi',
 'meta_title': 'TP-Link Deco Slow Upstairs? Check Ethernet Backhaul',
 'meta_desc': 'Check whether your upstairs TP-Link Deco uses Ethernet or Wi-Fi backhaul, fix the wiring if '
              'needed, and test what is slowing down that part of your home.',
 'headline': 'TP-Link Deco Slow Upstairs? Check Ethernet Backhaul',
 'short_title': 'Deco Ethernet Backhaul',
 'excerpt': 'If Wi-Fi works downstairs but crawls upstairs, open the Deco app’s network map, tap the upstairs '
            'unit, and check whether it connects by Ethernet or Wi-Fi. If you’ve already plugged in a cable but '
            'the app still shows Wi-Fi, test the wired path before changing settings or resetting anything.',
 'date_published': '2026-12-21',
 'date_modified': '2026-12-21',
 'publish_timestamp': '2026-12-20T20:18:36.799606Z',
 'read_time': '4 min read',
 'tags': ['TP-Link Deco', 'Mesh Wi-Fi', 'Ethernet Backhaul'],
 'image': '/images/howto/tp-link-deco-ethernet-backhaul.webp',
 'image_alt': 'A white mesh Wi-Fi node connected to a wall Ethernet jack.',
 'image_caption': 'Port position varies by mesh model.',
 'body_html': '<p>If Wi-Fi works downstairs but crawls upstairs, open the Deco app’s network map, tap the '
              'upstairs unit, and check whether it connects by Ethernet or Wi-Fi. If you’ve already plugged in a '
              'cable but the app still shows Wi-Fi, test the wired path before changing settings or resetting '
              'anything.</p>\n'
              '<h2 id="check-the-upstairs-deco-in-the-app">Check the upstairs Deco in the app</h2>\n'
              '<p>Open the Deco app and select your network. Open its network map, then tap the satellite unit '
              'upstairs, not the main Deco. Look for the connection to the rest of the mesh. The exact label and '
              'layout may vary with your model and app version.</p>\n'
              '<p>This link between mesh units is called <strong>backhaul</strong>. Your phone can be connected '
              'to the upstairs Deco over Wi-Fi while the upstairs Deco itself connects back over Ethernet. The '
              'Wi-Fi icon on your phone doesn’t tell you how that second link works.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What the Deco app shows</th>\n'
              '<th>What to do next</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Ethernet</td>\n'
              '<td>Test near the upstairs node and compare with the same device near the main Deco.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Wi-Fi and there’s no cable</td>\n'
              '<td>Move the satellite closer to a working Deco and retest. An upstairs landing may get a better '
              'signal than the far corner of a bedroom.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Wi-Fi even though the cable is plugged in</td>\n'
              '<td>Check where the cable leads, then try a known-good cable directly between the units.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Offline or a red light</td>\n'
              '<td>Use the <a href="/howto/tp-link-deco-red-light/">Deco red-light checks</a> first. This test '
              'needs the upstairs node to be online.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<h2 id="if-its-wired-but-still-shows-wi-fi">If it’s wired but still shows Wi-Fi</h2>\n'
              '<p>First check how the system is configured. In the Deco app, go to <strong>More → Advanced → '
              'Operation Mode</strong> and note the current mode. You don’t need to switch modes for this test. '
              '<a href="https://www.tp-link.com/us/support/faq/1842/" rel="nofollow noopener" '
              'target="_blank">TP-Link’s Operation Mode guide</a> shows an example screen.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Current mode</th>\n'
              '<th>Where the upstairs cable should lead</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Router mode</td>\n'
              '<td>To a LAN port on the main Deco, or to a switch connected to that LAN port. Don’t wire the '
              'satellite to the ISP router or switch in front of the main Deco.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Access Point mode</td>\n'
              '<td>To another Deco or to the main router’s LAN. The main Deco still needs a wired connection to '
              'the existing network.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<p>If that wiring looks right, temporarily bring the upstairs unit near the main Deco and connect '
              'the two with a short, known-good Ethernet cable. Keep the main Deco’s internet cable in place. '
              'Reopen the network map and confirm whether the satellite now shows <strong>Ethernet</strong>. For '
              'supported units already added to the mesh, the wired link comes up automatically. <a '
              'href="https://www.tp-link.com/us/support/faq/1794/" rel="nofollow noopener" '
              'target="_blank">TP-Link’s backhaul guide</a> covers this check.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/deco-direct-ethernet-backhaul-test.webp" '
              'alt="Two mesh nodes linked directly by a blue Ethernet cable, with the main node’s separate uplink '
              'cable still connected." width="1200" height="675" decoding="async" loading="lazy"><figcaption>Keep '
              'the main unit’s internet cable connected and link the two nodes directly for this '
              'test.</figcaption></figure>\n'
              '<p>If Ethernet appears on the short cable, reconnect one part of the original path at a time: the '
              'wall run, then the switch, as applicable. Check the app after each change. If the short cable '
              'still shows Wi-Fi, try another available LAN port. A port assigned to IPTV can’t be used for Deco '
              'backhaul. Check your exact model and hardware revision before changing a setting.</p>\n'
              '<p>If the satellite stays on Ethernet with the short cable but drops back to Wi-Fi only when the '
              'switch is back in the path, try a different switch port or a known-compatible switch. TP-Link '
              'notes that some switches block the port during the changeover because of loop detection, or fail '
              'to pass the traffic Deco needs for backhaul. Check the switch vendor’s guidance before changing '
              'protections.</p>\n'
              '<h2 id="if-it-already-shows-ethernet-but-upstairs-is-still-slow">If it already shows Ethernet but '
              'upstairs is still slow</h2>\n'
              '<p>Run the same speed test on the same device beside the main Deco and beside the upstairs unit. '
              'Use the same test server if you can. If the app shows which node your test device is connected to, '
              'verify that it has switched upstairs before comparing results.</p>\n'
              '<p>If upstairs Wi-Fi is still slower and you have a laptop with Ethernet plus a free port on the '
              'satellite, run one more test by cable. Turn the laptop’s Wi-Fi off briefly to confirm it’s using '
              'the cable. If the wired test is faster, focus on the wireless link to your device. If the wired '
              'test is slow too, compare the wired result at the main Deco before blaming upstairs coverage.</p>\n'
              '<p>Check the port speeds on both Deco models and any switch between them. Different Deco models '
              'can share a mesh, but a unit with 100 Mbps Ethernet ports, such as a Deco E4, can still limit the '
              'wired path. If your laptop link or speed test is consistently near that ceiling, use the <a '
              'href="/howto/ethernet-stuck-at-100-mbps/">Ethernet link-speed checks</a> to narrow it down.</p>\n'
              '<h2 id="frequently-asked-questions">Frequently asked questions</h2>\n'
              '<h3 id="do-all-my-decos-need-ethernet">Do all my Decos need Ethernet?</h3>\n'
              '<p>No. A wired upstairs unit can share a mesh with unwired units. Check each satellite separately '
              'in the app.</p>\n'
              '<h3 id="does-ethernet-backhaul-turn-off-the-upstairs-wi-fi">Does Ethernet backhaul turn off the '
              'upstairs Wi-Fi?</h3>\n'
              '<p>No. It changes the connection between the Deco units. Phones and other wireless devices can '
              'still join the upstairs Deco over Wi-Fi.</p>\n',
 'faqs': [],
 'bottom_line': ''},
    {'slug': 'wifi-slow-in-one-room',
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'Apple Support and Google Nest Help',
 'show_hero': True,
 'body_only': True,
 'url': '/howto/wifi-slow-in-one-room/',
 'anchor_id': 'wifi-slow-in-one-room',
 'featured': False,
 'badge': 'Wi-Fi Troubleshooting',
 'category': 'Wi-Fi & Mesh',
 'category_key': 'wifi',
 'meta_title': 'Wi-Fi Slow in One Room? Try This Two-Spot Test',
 'meta_desc': 'Wi-Fi fast near the router but slow in one room? Test both spots on one device and see whether to '
              'move your router, mesh node, or check your connection.',
 'headline': 'Wi-Fi Slow in One Room? Try This Two-Spot Test',
 'short_title': 'Wi-Fi Slow in One Room',
 'excerpt': 'If Wi-Fi is fast near the router but slow in one room, test both spots with the same device on the '
            'same home network. Then return to the router and test once more. A repeatable drop in that room '
            'points to the Wi-Fi path or the mesh node serving it, not necessarily a slow internet plan.',
 'date_published': '2026-12-21',
 'date_modified': '2026-12-21',
 'publish_timestamp': '2026-12-20T20:18:25.995594Z',
 'read_time': '4 min read',
 'tags': ['Wi-Fi', 'Signal Coverage', 'Speed Test'],
 'image': '/images/howto/wifi-speed-test-slow-room.webp',
 'image_alt': 'A Wi-Fi router on a shelf with a person using a phone farther down a hallway.',
 'image_caption': '',
 'body_html': '<p>If Wi-Fi is fast near the router but slow in one room, test both spots with the same device on '
              'the same home network. Then return to the router and test once more. A repeatable drop in that '
              'room points to the Wi-Fi path or the mesh node serving it, not necessarily a slow internet '
              'plan.</p>\n'
              '<h2 id="set-up-one-fair-comparison">Set up one fair comparison</h2>\n'
              '<p>Use the phone or laptop that has the problem. On an iPhone, open <strong>Settings → '
              'Wi-Fi</strong> and look for the checkmark beside your home network. <a '
              'href="https://support.apple.com/en-us/111107" rel="nofollow noopener" target="_blank">Apple’s '
              'Wi-Fi steps</a> show where to find it. On another device, check the name of the currently '
              'connected network rather than assuming it joined the right one. Avoid the guest network and any '
              'similarly named network from a second router.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/iphone-connected-wifi-network-example.webp" '
              'alt="iPhone Wi-Fi settings with a checkmark next to Home Wi-Fi." width="288" height="275" '
              'loading="lazy" decoding="async" '
              'style="display:block;width:100%;max-width:288px;height:auto"><figcaption>Look for the checkmark '
              'beside your home Wi-Fi network.</figcaption></figure>\n'
              '\n'
              '<p>On a phone, temporarily turn off cellular data while testing so a weak Wi-Fi connection can’t '
              'fall back to mobile data. Turn it back on when you’re done. Pause large downloads or backups you '
              'control. Use the same speed-test app and server in both spots if the app lets you select a '
              'server.</p>\n'
              '<h2 id="test-by-the-router-then-in-the-slow-room">Test by the router, then in the slow room</h2>\n'
              '<ol type="1">\n'
              '<li><strong>Start near the main router.</strong> Run the test twice a few feet away and write down '
              'both download results. If the issue is choppy calls, record upload speed and latency too, if your '
              'test shows them.</li>\n'
              '<li><strong>Go where the problem happens.</strong> Test from the desk, sofa or bed where you '
              'normally use the device, with the door in its usual position. Wait for the Wi-Fi connection to '
              'settle, confirm the home network is still selected, then run the same two tests.</li>\n'
              '<li><strong>Return to the router.</strong> Run one more test. If the near-router result also fell, '
              'you can’t separate a location problem from a temporary change in internet speed or network load '
              'yet. Repeat later before buying or moving anything.</li>\n'
              '</ol>\n'
              '<p>If your mesh system shows which node a device is connected to, record that too. One Wi-Fi name '
              "can cover several nodes, so seeing the same name in both rooms doesn't mean your device was "
              'talking to the same unit.</p>\n'
              '<p>If your router or mesh app shows the device’s connected band, record that in each spot. A '
              'device can use <strong>5 GHz</strong> near the router and switch to <strong>2.4 GHz</strong> '
              'farther away without changing the network name. That can explain a lower result without proving '
              'the router is faulty. Leave the band settings unchanged while you compare.</p>\n'
              '<h2 id="what-your-results-tell-you">What your results tell you</h2>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>What you see</th>\n'
              '<th>What to check next</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>Fast by the router both times; slow in the room on two devices</td>\n'
              '<td>Focus on the path into the room. Move the router or nearest node into the open, then repeat '
              'from the same spot.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Slow in that room on only one device</td>\n'
              '<td>Compare with a second device on the same network and in the same spot. If the second device '
              'works, troubleshoot the first device or its node connection before spending on new gear.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Slow near the router and in the room</td>\n'
              '<td>Test a computer over Ethernet at the main router if you can. <a '
              'href="/howto/ethernet-stuck-at-100-mbps/">Check the Ethernet link speed</a> before treating the '
              'wired test as your baseline. A slow wired result on a known-good link is a reason to check the '
              'router’s internet connection or contact your provider.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>Full Wi-Fi bars near a mesh node, but speed still drops</td>\n'
              '<td>Check the link between that node and the main unit. Full bars on the phone say little about '
              'that second link. See our <a href="/howto/mesh-wifi-backhaul-optimization/">mesh backhaul and node '
              'placement guide</a>.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<h2 id="try-one-change-before-buying-an-extender">Try one change before buying an extender</h2>\n'
              '<p>First try moving the router above furniture and out of a cabinet. Walls and other obstructions '
              'can affect the signal; <a href="https://support.google.com/googlehome/answer/7578264?hl=en" '
              'rel="nofollow noopener" target="_blank">Google’s Wi-Fi placement guidance</a> explains what to '
              'look for. If you already have a wireless mesh node or extender, try an outlet closer to the main '
              'unit instead of pushing the node farther into the dead zone. Check its link in the app or on the '
              'model’s signal light and rerun the two-spot test.</p>\n'
              '<p>If that helps but the room still drops out, see how to <a '
              'href="/howto/install-wifi-extender/">place a Wi-Fi extender</a>. If Ethernet already reaches the '
              'room, consider a <a href="/howto/two-routers-access-point-mode/">wired access point</a> instead of '
              'adding another wireless relay. If a speed test is fine but calls still break up, make one call '
              'from each spot under similar conditions before declaring the problem fixed.</p>\n',
 'faqs': [],
 'bottom_line': ''},
    {'slug': 'ethernet-stuck-at-100-mbps',
 'reference_only': True,
 'owner_credit': True,
 'owner_credit_sources': 'Microsoft Support and TP-Link documentation',
 'show_hero': True,
 'body_only': True,
 'url': '/howto/ethernet-stuck-at-100-mbps/',
 'anchor_id': 'ethernet-stuck-at-100-mbps',
 'featured': False,
 'badge': 'Ethernet Troubleshooting',
 'category': 'Wi-Fi & Mesh',
 'category_key': 'wifi',
 'meta_title': 'Ethernet Stuck at 100 Mbps? Check Your Link Speed',
 'meta_desc': 'Getting around 95 Mbps on a faster plan? Check your Windows Ethernet link speed, test a cable and '
              'port, and see when to call your internet provider.',
 'headline': 'Ethernet Stuck at 100 Mbps? Check Your Link Speed',
 'short_title': 'Ethernet Link Speed',
 'excerpt': 'If your computer keeps testing around 95 Mbps on a 500 Mbps plan, check its Ethernet link speed '
            'before calling your internet provider. A reading of 100 Mbps points to a limit on that local wired '
            'connection. A reading of 1 Gbps rules out that particular link, so check the rest of the path next.',
 'date_published': '2026-12-21',
 'date_modified': '2026-12-21',
 'publish_timestamp': '2026-12-20T20:16:59.981144Z',
 'read_time': '4 min read',
 'tags': ['Ethernet', 'Windows 11', 'Internet Speed'],
 'image': '/images/howto/ethernet-stuck-at-100-mbps.webp',
 'image_alt': 'A blue Ethernet cable plugged into a router LAN port.',
 'image_caption': '',
 'body_html': '<p>If your computer keeps testing around 95 Mbps on a 500 Mbps plan, check its Ethernet link speed '
              'before calling your internet provider. A reading of 100 Mbps points to a limit on that local wired '
              'connection. A reading of 1 Gbps rules out that particular link, so check the rest of the path '
              'next.</p>\n'
              '<h2 id="first-make-sure-the-test-is-using-ethernet">First, make sure the test is using '
              'Ethernet</h2>\n'
              '<p>Plug the computer into a LAN port on the main router. A short, known-good Cat 5e or Cat 6 cable '
              'is useful here because you can temporarily leave out any wall jack, powerline adapter or switch. '
              'Leave the router’s internet cable connected. Turn off Wi-Fi on the computer for this test and '
              'check that it can still reach the internet. If it can’t, fix the wired connection before comparing '
              'download speeds.</p>\n'
              '<p>Use the same speed-test server for both runs if you have a choice, and pause big downloads you '
              'control. Restore Wi-Fi when finished.</p>\n'
              '<h2 id="find-the-link-speed-in-windows-11">Find the link speed in Windows 11</h2>\n'
              '<p>Open <strong>Settings → Network &amp; internet → Ethernet</strong>. On newer Windows 11 builds, '
              'look for <strong>Link speed (Receive/Transmit)</strong> in the Ethernet details. If you can’t find '
              'it there, press <strong>Windows + R</strong>, enter <code>ncpa.cpl</code>, press Enter, and '
              'double-click the connected <strong>Ethernet</strong> adapter. Look for <strong>Speed</strong> in '
              'the status window. If you see multiple Ethernet adapters, disconnect and reconnect the test cable '
              'to identify the active one.</p>\n'
              '<figure class="guide-figure"><img src="/images/howto/windows-11-ethernet-link-speed-example.webp" '
              'alt="Windows Ethernet settings showing 100 Mbps receive and transmit link speed." width="1200" '
              'height="472" loading="lazy" decoding="async" '
              'style="display:block;width:100%;max-width:640px;height:auto"><figcaption>Example screen: the link '
              'speed is 100 Mbps in each direction.</figcaption></figure>\n'
              '\n'
              '<p>A number such as <strong>100 Mbps</strong> or <strong>1.0 Gbps</strong> tells you what the '
              'computer negotiated with the device on the other end of the cable. It’s not the speed you bought '
              'from your internet provider. The speed test is usually below the link rate because some capacity '
              'goes to carrying the traffic itself. That’s why a result around 95 Mbps is a useful clue, not '
              'proof on its own.</p>\n'
              '<div class="table-responsive"><table class="data-table">\n'
              '<thead>\n'
              '<tr class="header">\n'
              '<th>Link speed and result</th>\n'
              '<th>What to check next</th>\n'
              '</tr>\n'
              '</thead>\n'
              '<tbody>\n'
              '<tr class="odd">\n'
              '<td>100 Mbps, with tests around 95 Mbps</td>\n'
              '<td>Replace the cable, then try another gigabit-capable LAN port. Check the link speed after each '
              'change.</td>\n'
              '</tr>\n'
              '<tr class="even">\n'
              '<td>1 Gbps or more, but tests still near 95 Mbps</td>\n'
              '<td>The computer’s wired link is not capped at 100 Mbps. Check the router’s internet-facing link '
              'and any equipment between the router and the provider.</td>\n'
              '</tr>\n'
              '<tr class="odd">\n'
              '<td>Direct connection is fast, but your usual path is slow</td>\n'
              '<td>Reconnect the wall jack, switch or adapter one at a time. The first change that brings back '
              'the slow result narrows the search.</td>\n'
              '</tr>\n'
              '</tbody>\n'
              '</table></div>\n'
              '<h2 id="check-link-speed-on-macos-or-linux">Check link speed on macOS or Linux</h2>\n'
              '<ul>\n'
              '<li><strong>macOS:</strong> With Wi-Fi off for the test, run <code>route -n get default</code> in '
              'Terminal. Note the <code>interface:</code> value, then run <code>ifconfig en0</code>, replacing '
              '<code>en0</code> with that value. On an active wired interface, the <code>media:</code> line can '
              'show <code>100baseTX</code> (100 Mbps) or <code>1000baseT</code> (1 Gbps).</li>\n'
              '<li><strong>Linux:</strong> With Wi-Fi off, run <code>ip route show default</code> and note the '
              'interface after <code>dev</code>. If it’s your physical Ethernet interface, run <code>ethtool '
              'enp3s0</code>, replacing <code>enp3s0</code> with that interface. Look for <code>Speed: '
              '100Mb/s</code> or <code>Speed: 1000Mb/s</code>. You may need to install <code>ethtool</code> '
              'first.</li>\n'
              '</ul>\n'
              '<p>The gateway value identifies the router, not the link speed. If the default route points to a '
              'VPN or virtual interface, identify the physical wired adapter instead. If the adapter doesn’t '
              'report a rate, check the port status on the device at the other end of the cable, if it has that '
              'option.</p>\n'
              '<h2 id="change-one-thing-at-a-time">Change one thing at a time</h2>\n'
              '<ol type="1">\n'
              '<li><strong>Try a cable you know has reached gigabit speeds before.</strong> Keep the same router '
              'port. If the reading rises to <strong>1.0 Gbps</strong>, repeat the speed test. The original cable '
              'or its connection was a likely cause. Take a look at both plugs and the wall jack if there is one. '
              'A loose plug or damaged contact can prevent a gigabit link from coming up. If it works with a '
              'short cable directly to the router but drops to 100 Mbps at the wall jack, focus on the jack or '
              'the cable run through the wall.</li>\n'
              '<li><strong>Try another LAN port.</strong> Check the specs for both the router port and the '
              'computer’s Ethernet or USB adapter. Some equipment supports only 100 Mbps. A new cable can’t turn '
              'a 100 Mbps port into a gigabit one. Leave <strong>Speed &amp; Duplex</strong> on <strong>Auto '
              'Negotiation</strong> if your adapter exposes that setting. The two ports need to agree on a rate. '
              'Forcing gigabit won’t fix a damaged cable or a port limited to 100 Mbps, and it can leave you '
              'without a link.</li>\n'
              '<li><strong>If the computer shows 1 Gbps but the test is still slow, check upstream.</strong> If '
              'your router shows the negotiated WAN speed, check that it’s faster than 100 Mbps. A gigabit link '
              'from the computer to the router doesn’t prove the router has a gigabit link to your modem or fiber '
              'box.</li>\n'
              '</ol>\n'
              '<h2 id="when-to-contact-your-internet-provider">When to contact your internet provider</h2>\n'
              '<p>If the computer and router’s relevant links are faster than 100 Mbps, run a second wired test '
              'at a different time or on another device if available. Tell the provider your plan speed, the '
              'download test results, when you tested and whether you were wired directly to the main router. '
              'Don’t factory-reset a working router just to diagnose a speed ceiling.</p>\n'
              '<p>If wired speeds are normal but wireless speeds are low, use the <a href="/howto/">Wi-Fi '
              'troubleshooting guides</a> to isolate the wireless side. If you need to find your router’s '
              'settings first, start with the <a href="/ip/">router IP directory</a>.</p>\n'
              '<p><strong>Sources:</strong> <a '
              'href="https://support.microsoft.com/en-au/windows/experience/connectivity-networking/fix-ethernet-connection-problems-in-windows" '
              'rel="nofollow noopener" target="_blank">Microsoft’s Ethernet troubleshooting</a> and <a '
              'href="https://www.tp-link.com/us/support/faq/2435/" rel="nofollow noopener" '
              'target="_blank">TP-Link’s guide to router port and link speeds</a>.</p>\n',
 'faqs': [],
 'bottom_line': ''},
    {'slug': 'gl-inet-beryl-ax-192-168-8-1-hotel-wifi',
 'reference_only': True,
 'url': '/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/',
 'anchor_id': 'gl-inet-beryl-ax-192-168-8-1-hotel-wifi',
 'featured': False,
 'badge': 'Travel Router Troubleshooting',
 'category': 'Wi-Fi & Mesh',
 'category_key': 'wifi',
 'meta_title': 'GL.iNet Beryl AX: 192.168.8.1 Won’t Open on Hotel Wi‑Fi',
 'headline': 'GL.iNet Beryl AX: 192.168.8.1 Won’t Open on Hotel Wi‑Fi',
 'meta_desc': 'Can’t open 192.168.8.1 at a hotel? Find your Beryl AX’s current admin IP, test the router '
              'without hotel Wi-Fi, and fix the hotel sign-in separately.',
 'short_title': 'Beryl AX Hotel Wi-Fi Login',
 'excerpt': 'Open the Beryl AX admin page on your own network first, then troubleshoot the hotel’s sign-in '
            'separately.',
 'date_published': '2026-12-16',
 'date_modified': '2026-12-17',
 'publish_timestamp': '2026-12-16T13:48:44.586Z',
 'read_time': '4 min read',
 'tags': ['GL.iNet', 'Beryl AX', '192.168.8.1', 'Hotel Wi-Fi'],
 'image': '/images/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi.webp',
 'image_alt': 'A compact blue travel router on a hotel desk.',
 'image_caption': "The Beryl’s local admin page and the hotel's Wi-Fi sign-in are two different pages. "
                  'Generated photo example.',
 'body_html': ('<p><strong>Quick answer:</strong> Join the Beryl AX’s own Wi-Fi and enter <a href="/ip/192-168-8-1/">192.168.8.1</a> in the browser address bar. The router’s admin page doesn’t need internet. If it won’t open, check the gateway on that connection or connect to the LAN port. If the admin page opens but websites don’t, troubleshoot the hotel sign-in separately.</p>\n'
              '<div class="table-responsive"><table><caption>Beryl AX and hotel Wi-Fi checks</caption><thead><tr><th scope="col">What you see</th><th scope="col">What to check next</th></tr></thead><tbody><tr><td>Your phone shows the hotel’s network name</td><td>Switch to the Beryl’s main Wi-Fi. Confirm the name again before opening the admin page.</td></tr><tr><td>You’re on the Beryl’s Wi-Fi, but the page won’t load</td><td>Check the gateway for that connection. Try the Beryl’s LAN port if Wi-Fi still doesn’t work.</td></tr><tr><td>The admin page opens, but websites don’t</td><td>Check <strong>Internet → Repeater</strong> and complete the hotel’s sign-in.</td></tr><tr><td>The Beryl reports a LAN/WAN subnet conflict</td><td>Resolve the overlap and confirm the new local admin address before retrying the hotel login.</td></tr></tbody></table></div>\n'
              '<h2>1. Get into the Beryl AX without hotel internet</h2>\n'
              '<p>Start with the Wi-Fi name. Your phone may reconnect to the hotel’s network while the Beryl has no internet. If it warns that the Beryl connection has no internet, stay connected long enough to test the local admin page.</p>\n'
              '<ol><li>Join the main Wi-Fi of your <strong>Beryl AX (GL-MT3000)</strong>. Use the Wi-Fi name and password you set, or check the router’s label if you never changed them.</li><li>On iPhone, go to <strong>Settings → Wi-Fi</strong>, tap <strong>ⓘ</strong> beside the Beryl network, and look for <strong>Router</strong>. On Windows, run <code>ipconfig</code> and read <strong>Default Gateway</strong> under the adapter connected to the Beryl. In the Beryl’s normal Router mode, try that IPv4 address if you previously changed the default. <a href="/find-router-ip/">Find your router IP</a>.</li><li>If Wi-Fi still leaves you guessing, plug a laptop into the Beryl’s <strong>LAN</strong> port and briefly turn off Wi-Fi on the laptop. Look for the IPv4 gateway under the Ethernet adapter and enter it in the browser. If Ethernet shows no gateway, confirm the cable is in the port labeled LAN and that the laptop reports an Ethernet connection before trying another address.</li></ol>\n'
              '<figure class="guide-figure"><img src="/images/howto/beryl-ax-lan-cable-check.webp" alt="An Ethernet cable connects a compact blue travel router to a laptop." width="900" height="600" loading="lazy" decoding="async"><figcaption>For a direct check, use the port labeled LAN on your own router. Generated photo example.</figcaption></figure>\n'
              '<p>Look for the GL.iNet admin screen before you enter the administrator password. If a hotel login, an unfamiliar admin page, or a browser security warning appears, don’t enter the router password. Recheck the network name and gateway first.</p>\n'
              '<p>If you previously switched the Beryl to <strong>Access Point or WDS mode</strong>, the gateway field may point to the upstream router, not the Beryl. On a network you manage, look for the Beryl’s assigned address in the upstream router’s device list. At a hotel, ask staff for help or check the Beryl’s documented way to return to Router mode on your own device. Don’t try to sign in to the hotel’s router.</p>\n'
              '<h2>2. The admin page works: now connect to hotel Wi-Fi</h2>\n'
              '<p>If the hotel allows travel routers, open <strong>Internet → Repeater</strong>, choose <strong>Connect</strong>, and select the network name the hotel gave you. Keep your phone or laptop on the Beryl’s Wi-Fi while completing the hotel’s sign-in. Once the portal accepts the code or terms, open a regular website from that same connection to check that you have internet.</p>\n'
              '<p>If Repeater says it’s connected but websites won’t load, the Beryl may have joined the hotel’s Wi-Fi without completing the hotel’s sign-in. If the router offers <strong>Login Mode for Public Hotspots</strong>, GL.iNet documents this option on firmware 4.6 and later. Use it for the hotel sign-in only. GL.iNet says this mode changes DNS to automatic and pauses some services, so check that any VPN or custom DNS you rely on is back before using the connection for sensitive work. If the portal still doesn’t appear, ask the front desk how to authorize a travel router. <a href="https://docs.gl-inet.com/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/" rel="nofollow noopener" target="_blank">GL.iNet’s hotel hotspot guide</a>.</p>\n'
              '<h2>3. If it only fails after the Beryl joins the hotel network</h2>\n'
              '<p>Reconnect directly over LAN, with the laptop’s Wi-Fi off. If that brings the admin panel back, disconnect the hotel network under <strong>Repeater</strong>, then reopen the same verified address while the Beryl is offline. If the panel still opens, you’ve confirmed that the local connection works without the hotel. If the panel is still unreachable over LAN, keep your settings intact and use GL.iNet support before trying a reset.</p>\n'
              '<p>If the Beryl reports a <strong>LAN/WAN subnet conflict</strong>, the hotel-side network and the Beryl’s local network overlap. Use <strong>Change LAN Subnet</strong> on your own Beryl and choose a range that doesn’t overlap the upstream network. For example, if the hotel uses <code>192.168.8.0/24</code> and doesn’t also use <code>192.168.10.0/24</code>, <code>192.168.10.1</code> is a possible new Beryl address. Simply changing the last number from <code>.1</code> to <code>.2</code> stays on the same <code>/24</code> network and won’t resolve the overlap.</p>\n'
              '<p>After applying the change, reconnect to the Beryl and confirm <strong>Router</strong> or <strong>Default Gateway</strong> shows the new address. Open it and confirm the GL.iNet screen loads before retrying Repeater. An old bookmark won’t update itself. <a href="https://docs.gl-inet.com/router/en/4/faq/how_to_resolve_a_subnet_conflict/" rel="nofollow noopener" target="_blank">GL.iNet’s subnet conflict instructions</a>.</p>'),
 'faqs': [['Which password do I use at 192.168.8.1?',
           'Use the administrator password you created for your Beryl AX. The Wi-Fi password gets your '
           'device onto the Beryl’s network. The hotel code or room details belong only on the hotel’s '
           'verified sign-in page. During first-time setup, the Beryl asks you to create an admin '
           'password.'],
          ['Should I reset the Beryl if the hotel sign-in won’t appear?',
           'Keep your settings for now. If you can open the Beryl’s admin page, check Repeater status and '
           'ask the hotel what its network requires. A reset erases saved settings and won’t fix an '
           'expired code or a hotel restriction on travel routers.']],
 'bottom_line': ''},
    {'slug': 'tp-link-deco-red-light',
 'reference_only': True,
 'url': '/howto/tp-link-deco-red-light/',
 'anchor_id': 'tp-link-deco-red-light',
 'featured': False,
 'badge': 'Deco Troubleshooting',
 'category': 'Wi-Fi & Mesh',
 'category_key': 'wifi',
 'meta_title': 'TP-Link Deco Red Light: What to Check on Each Unit',
 'meta_desc': 'Deco light flashing or solid red? Check whether the main unit, a satellite, or a reboot is '
              'at fault, then test the right connection before you reset.',
 'headline': 'TP-Link Deco Red Light: What to Check on Each Unit',
 'short_title': 'TP-Link Deco Red Light',
 'excerpt': 'Find out whether a red Deco points to the internet feed or a satellite link, and what to '
            'check before you reset anything.',
 'date_published': '2026-12-16',
 'date_modified': '2026-12-16',
 'publish_timestamp': '2026-12-16T13:34:56.513Z',
 'read_time': '4 min read',
 'tags': ['TP-Link Deco', 'Mesh Wi-Fi', 'Troubleshooting'],
 'image': '/images/howto/tp-link-deco-red-light.webp',
 'image_alt': 'A white mesh Wi-Fi unit with a red status light and a second unit farther down a hallway.',
 'image_caption': 'Check which unit is red before changing anything. Generated example; LED position '
                  'varies by model.',
 'body_html': "<p><strong>Quick answer:</strong> Check which Deco is red and try getting online beside the main unit. If two devices fail there, check the modem or gateway and its Ethernet connection to Deco. If the main unit works but one satellite is red, check that link. A unit that keeps restarting needs a power check first.</p>\n<div class=\"table-responsive\"><table><caption>Which Deco should you check?</caption><thead><tr><th scope=\"col\">What you see</th><th scope=\"col\">What to check first</th></tr></thead><tbody><tr><td>Main Deco is red and two devices can't get online</td><td>Check the ISP's status and the Ethernet cable feeding the main Deco.</td></tr><tr><td>Main Deco works and only one satellite is red</td><td>Check how that satellite connects to the mesh: wirelessly or over Ethernet.</td></tr><tr><td>Lights return to normal, then the same unit starts up again</td><td>Check the original power adapter and record the startup pattern.</td></tr><tr><td>Deco lights look normal, but only one device drops</td><td>Try a second device in the same spot before changing the mesh.</td></tr></tbody></table></div>\n<h2>Read the light on the right Deco</h2>\n<p>Find the main unit in the Deco app. In a typical setup it's the one wired to the modem, fiber box or ISP gateway. Test two devices near it. If one is a phone, briefly switch off mobile data so it can't hide a Wi-Fi outage by switching to cellular. Turn mobile data back on when you're done.</p>\n<p>Read the label on the unit before interpreting its light. On a Deco M5, steady red indicates a problem but doesn't tell you its cause. On an M4, pulsing red means the unit has lost its connection to the main Deco. The M3W has separate Power and Signal indicators, so make a note of which is lit. Use <a href=\"https://www.tp-link.com/us/support/faq/1464/\" rel=\"nofollow noopener\" target=\"_blank\">TP-Link's Deco LED guide</a> for your model.</p>\n<h2>Main Deco is red and the house is offline</h2>\n<ol><li>Check the provider's outage page and look for any fault light on the modem or fiber box. If the fiber box shows an optical fault, tell the provider what the light says. Leave the fiber cable connected.</li><li>Reseat the Ethernet cable between the upstream box and the main Deco. If nothing changes, try a known-good cable in the same ports. After each change, reload the same site on the device connected to Deco so you can tell what helped.</li><li>If your ISP gateway still runs its own Wi-Fi, connect a device to that network and try the same site with mobile data off. If it works on the gateway but fails on Deco, you've narrowed the fault to the Deco side or the cable between them. If both fail, tell the ISP what you checked. Skip the gateway Wi-Fi comparison for a plain modem or a gateway in bridge mode.</li></ol>\n<figure class=\"guide-figure\"><img src=\"/images/howto/deco-ethernet-cable-check.webp\" alt=\"A hand seats a blue Ethernet cable in a mesh router port.\" width=\"900\" height=\"450\" loading=\"lazy\" decoding=\"async\"><figcaption>Check the Ethernet cable at both the main Deco and the modem or gateway. Generated example; hardware varies by model.</figcaption></figure>\n<h2>Only one satellite is red</h2>\n<p>For a wireless satellite, move it into the same room as a working Deco. Wait for the app to show it online again. If the app shows which Deco your test device is connected to, make sure it is using the satellite before trying a website. A successful test while still connected to the main unit doesn't prove the satellite is back.</p>\n<p>If the satellite recovers in the same room, try a spot between that working node and the original room. Check that it stays online before putting everything back. The <a href=\"/howto/mesh-wifi-backhaul-optimization/\">mesh placement and backhaul guide</a> explains how to choose a better spot.</p>\n<p>For a wired satellite, try a known-good cable before blaming the unit. In Deco <strong>Router mode</strong>, wire a satellite on the LAN side of the main Deco, either directly or through a switch connected to that LAN. Don't connect it to the gateway ahead of the main Deco. In <strong>Access Point mode</strong>, a satellite can connect to the upstream router or another Deco. Check the app for the system's operating mode and follow that layout if you temporarily bypass a wall jack or switch.</p>\n<p>If two compatible satellites can trade places without changing the wiring layout, see whether the fault follows the same unit or stays in the room. Write down the model and hardware version if the same unit drops in both spots.</p>\n<figure class=\"guide-figure\"><img src=\"/images/howto/deco-satellite-same-room-test.webp\" alt=\"Two mesh Wi-Fi units sit on separate tables in the same living room.\" width=\"900\" height=\"600\" loading=\"lazy\" decoding=\"async\"><figcaption>Temporarily test the wireless satellite in the same room as a working Deco. Generated example; hardware varies by model.</figcaption></figure>\n<h2>Red appears during a repeated startup cycle</h2>\n<p>Watch a full cycle before changing anything. <a href=\"https://www.tp-link.com/us/support/faq/2428/\" rel=\"nofollow noopener\" target=\"_blank\">TP-Link's troubleshooting guide</a> shows one restart pattern that goes from off to yellow to red, then white or green, depending on the model. A single startup after power is restored is different from the same sequence repeating while the unit should be running.</p>\n<p>Check that the original power adapter is firmly connected. If the light cycles again, note the sequence and whether the unit dropped offline in the app at the same time. If the app shows a firmware update in progress, leave the unit powered until the update finishes.</p>",
 'faqs': [['Does a red Deco mean my ISP is down?',
           'Not by itself. If the main unit is working and one satellite is red, focus on that satellite’s '
           'connection. If two devices near the main unit both fail, check the upstream box and ISP status '
           'before assuming the Deco hardware is faulty.'],
          ['Should I factory-reset a red Deco?',
           'Leave the reset button alone while you run the checks above. A reset can erase settings or '
           'make you add the satellite again. It won’t repair an outage. Note the LED pattern, the '
           'affected unit and the check that made a difference before you call support.']],
 'bottom_line': ''},
    {'slug': 'tp-link-powerline-adapters-not-pairing',
 'reference_only': True,
 'url': '/howto/tp-link-powerline-adapters-not-pairing/',
 'anchor_id': 'tp-link-powerline-adapters-not-pairing',
 'featured': False,
 'badge': 'Powerline Troubleshooting',
 'category': 'Troubleshooting',
 'category_key': 'troubleshooting',
 'meta_title': 'TP-Link Powerline Adapters Not Pairing? Try This Test',
 'meta_desc': "TP-Link powerline adapters won’t pair? Run a same-room outlet test to tell a pairing issue from a wiring-path problem, standby mode, or an Ethernet fault.",
 'headline': 'TP-Link Powerline Adapters Not Pairing? Try This Test',
 'short_title': 'TP-Link Powerline Not Pairing',
 'excerpt': 'Test two TP-Link Powerline adapters in the same room, then use the Powerline light to narrow '
            'down an outlet or Ethernet problem.',
 'date_published': '2026-12-15',
 'date_modified': '2026-12-16',
 'publish_timestamp': '2026-12-15T18:25:35+00:00',
 'read_time': '4 min read',
 'tags': ['TP-Link', 'Powerline', 'Ethernet'],
 'image': '/images/howto/tp-link-powerline-adapters-not-pairing.webp',
 'image_alt': 'Two Powerline adapters plugged directly into wall outlets on opposite sides of a desk with '
              'a router.',
 'image_caption': 'Start with both adapters plugged directly into outlets in the same room. Photo-style '
                  'example generated with Google Flow.',
 'body_html': "<p><strong>Quick answer:</strong> Plug both adapters directly into wall outlets in the same room. Keep an Ethernet device awake and watch the Powerline light. If the light comes on there but goes out when you move one adapter, bring it back. If the light returns, try another outlet before pressing Pair again.</p>\n<h2>Run the same-room test before you reset anything</h2>\n<ol><li>Plug both adapters directly into working wall outlets. Leave power strips, extension cords, and surge protectors out of the test.</li><li>Connect one adapter to a <strong>LAN</strong> port on the router. Connect the other to a laptop or another Ethernet device you can keep awake. Confirm Ethernet is linked before you read the status lights.</li><li>Find the <strong>Powerline</strong> light in your adapter’s manual. The Power light only tells you that the adapter has power; the Ethernet light tells you whether that port has a wired connection. Neither confirms that the two adapters can see each other.</li></ol>\n<div class=\"table-responsive\"><table><caption>Same-room test results</caption><thead><tr><th scope=\"col\">Same-room result</th><th scope=\"col\">What to do next</th></tr></thead><tbody><tr><td>Powerline light comes on</td><td>The adapters can see each other. Move only the second adapter.</td></tr><tr><td>Powerline light stays dark</td><td>Check for standby and incompatible models before pressing Pair.</td></tr><tr><td>Powerline light is on, but a wired port shows no link</td><td>Reseat the cable at that end. Try a known-good cable or another LAN port.</td></tr></tbody></table></div>\n<h2>It worked in the first room. Why did it stop when you moved it?</h2>\n<p>Keep the router-side adapter where it is. Move the second adapter to the outlet you actually want to use, with the same test device awake. If the Powerline light goes out, bring that adapter back to the original outlet without pressing Pair.</p>\n<div class=\"table-responsive\"><table><caption>What the return test tells you</caption><thead><tr><th scope=\"col\">What happens on the return trip</th><th scope=\"col\">What it tells you</th></tr></thead><tbody><tr><td>The light comes back</td><td>The pair can still connect. Try another direct wall outlet near the destination. This test doesn’t tell you which breaker or part of the wiring is involved.</td></tr><tr><td>The light stays off</td><td>You haven’t reproduced the original connection. Recheck the original outlet, cable, and test device before blaming the destination.</td></tr></tbody></table></div>\n<p>If no useful outlet holds the link, look at wired Ethernet or a <a href=\"/howto/install-wifi-extender/\">Wi-Fi extender</a> placed where it can still receive a strong signal from your router.</p>\n<h2>No Powerline light, even in the same room?</h2>\n<p>Wake the device attached to the second adapter and confirm its Ethernet connection is active. On the <strong>TL-PA8010P V1</strong>, the Powerline light can go out in standby, while the Power light flashes roughly once every 15 seconds. That pattern is specific to this hardware revision. <a href=\"https://static.tp-link.com/resources/document/TL-PA8010P_KIT_V1_QIG.pdf\" rel=\"nofollow noopener\" target=\"_blank\">TP-Link TL-PA8010P V1 setup guide</a></p>\n<figure class=\"guide-figure\"><img src=\"/images/howto/powerline-adapter-indicators.webp\" alt=\"Close-up of a Powerline adapter’s status indicators and the Ethernet cable plugged into its bottom port.\" width=\"720\" height=\"540\" loading=\"lazy\" decoding=\"async\"><figcaption>Identify the Powerline and Ethernet indicators in your model’s manual before interpreting a light. Photo-style example generated with Google Flow.</figcaption></figure>\n<p>If you’re mixing adapters, read both model labels before retrying:</p>\n<div class=\"table-responsive\"><table><caption>Adapter compatibility</caption><thead><tr><th scope=\"col\">The two adapters</th><th scope=\"col\">What to check</th></tr></thead><tbody><tr><td>TP-Link PG2400P (G.hn) and a HomePlug AV or AV2 unit</td><td>They won’t pair. They use different powerline standards.</td></tr><tr><td>Two adapters documented as compatible</td><td>Use the Pair sequence for the exact models and hardware versions. Don’t guess how long to hold the button; a longer press can remove or reset the adapter on some models.</td></tr></tbody></table></div>\n<p><a href=\"https://www.tp-link.com/uk/home-networking/powerline/pg2400p-kit/\" rel=\"nofollow noopener\" target=\"_blank\">TP-Link PG2400P compatibility specs</a></p>\n<h2>The Powerline light is on, but there’s no internet</h2>\n<p>Turn off Wi-Fi on your test laptop so it can’t hide a failed Ethernet connection. Check that the router-side adapter’s Ethernet link is up. Then use a known-good cable to connect the laptop directly to a router LAN port and open a website.</p>\n<p>If the website won’t open directly, troubleshoot the router or its internet connection first. If it opens directly but fails through Powerline, repeat the same-room test and check the Ethernet link at both ends. If the laptop can <a href=\"/howto/access-my-router-settings-page/\">reach your router’s settings page</a> through the adapters but websites won’t open, the local connection is passing traffic. That alone doesn’t confirm internet access.</p>\n<p>If wired internet works through the remote adapter but its Wi-Fi doesn’t, check that extender’s network name and wireless settings. The wired test has already shown that the adapters can carry traffic.</p>",
 'faqs': [["Does a red Powerline light mean pairing failed?","On the TL-PA8010P V1, red means the adapters can see each other, but the connection is poor. Try another direct wall outlet and see whether the signal improves before re-pairing. If you have a different hardware version, use its LED chart rather than assuming red means the same thing."],["Do I need to pair them again every time I move one?","Usually, no. If the adapter reconnects when you return it to the original outlet, the pair still works. Try another wall outlet near the destination before pressing Pair. Re-pairing won’t fix a link that fails only when you move the adapter."]],
 'bottom_line': ''},
    {'slug': 'smart-plug-wont-connect-2-4-ghz-wifi',
 'reference_only': True,
 'owner_credit': True,
 'url': '/howto/smart-plug-wont-connect-2-4-ghz-wifi/',
 'anchor_id': 'smart-plug-wont-connect-2-4-ghz-wifi',
 'featured': False,
 'badge': 'Smart Home Wi-Fi',
 'category': 'Wi-Fi & Mesh',
 'category_key': 'wifi',
 'meta_title': 'Smart Plug Won’t Connect to 2.4 GHz Wi-Fi? Try These Checks',
 'meta_desc': 'Is your smart plug missing from the app, failing to join, or going offline after setup? '
              'Check the right step first without resetting your Wi-Fi router.',
 'headline': 'Smart Plug Won’t Connect to 2.4 GHz Wi-Fi? Try These Checks',
 'short_title': 'Smart Plug 2.4 GHz Wi-Fi',
 'excerpt': 'Check setup mode if the app can’t find your smart plug, or verify the 2.4 GHz network and '
            'password if the plug is found but won’t join.',
 'date_published': '2026-12-15',
 'date_modified': '2026-12-16',
 'publish_timestamp': '2026-12-15T18:00:17+00:00',
 'read_time': '3 min read',
 'tags': ['Smart Plug', '2.4 GHz', 'Wi-Fi Troubleshooting'],
 'image': '/images/howto/smart-plug-wont-connect-2-4-ghz-wifi.webp',
 'image_alt': 'A person holds a phone beside a smart plug in a wall outlet and a home Wi-Fi router.',
 'image_caption': 'Start setup near the router. Photo-style example generated with Google Flow.',
 'body_html': "<p><strong>Quick answer:</strong> Check where setup stopped before changing the router. If the app can’t find the plug, check setup mode and phone permissions. If it finds the plug but pairing fails, verify the 2.4 GHz network and password. If the plug only works near the router, test the final outlet and Wi-Fi coverage.</p>\n<div class=\"table-responsive\"><table><caption>What to check at each setup stage</caption><thead><tr><th scope=\"col\">Where setup stops</th><th scope=\"col\">First check</th><th scope=\"col\">What tells you it worked</th></tr></thead><tbody><tr><td>The app never finds the plug</td><td>Select the exact model and follow its Wi-Fi or Bluetooth setup prompt.</td><td>The app identifies the plug and asks which home network to use.</td></tr><tr><td>The app finds the plug, but setup fails after you select Wi-Fi</td><td>Confirm the 2.4 GHz network name and credentials.</td><td>The app finishes setup and the plug responds to an on/off command.</td></tr><tr><td>It pairs beside the router, then goes offline in its final outlet</td><td>Move it back to the working outlet without re-pairing.</td><td>If it reconnects there, check outlet power and Wi-Fi coverage in the final room.</td></tr><tr><td>The vendor app works, but a local hub can’t see the plug</td><td>Check the networks the plug and hub are connected to.</td><td>The hub discovers or controls the plug on a network that allows local communication.</td></tr></tbody></table></div>\n<h2>The app can’t find the plug</h2>\n<p>Start with one plug near the router and select its exact model in the manufacturer’s app. If the app asks you to join a temporary Wi-Fi network broadcast by the plug, verify the name against the app or manual, join it, then go straight back to the app. <strong>No Internet</strong> is normal on that temporary network. If your phone switches away from it before the app finds the plug, rejoin it and try the discovery step again.</p>\n<p>For Bluetooth setup, keep the phone close and check Bluetooth permission for the app. For a trusted app on iPhone or iPad, check <strong>Settings → Privacy &amp; Security → Local Network</strong> if local discovery fails. <a href=\"https://www.tp-link.com/us/support/faq/2875/\" rel=\"nofollow noopener\" target=\"_blank\">TP-Link’s Tapo setup help</a> distinguishes these setup paths. Look up your exact model’s setup light before holding the button down: a long press that resets one plug isn’t a general pairing instruction.</p>\n<figure class=\"guide-figure\"><img src=\"/images/howto/smart-plug-setup-button-closeup.webp\" alt=\"Close-up of a side setup button on an example smart plug seated in a wall outlet\" width=\"720\" height=\"540\" loading=\"lazy\" decoding=\"async\"><figcaption>Check your model for the button location and setup-light pattern. Photo-style example generated with Google Flow.</figcaption></figure>\n<h2>The app finds the plug, but it won’t join 2.4 GHz</h2>\n<p>Check the Wi-Fi name and password inside the app. A phone that’s already online may be using 5 or 6 GHz, so its connection doesn’t prove the plug can join. If the bands have separate names, pick the 2.4 GHz name. If they share one name, try normal setup before changing the router.</p>\n<p>On eero, open <strong>Settings → Troubleshooting → My device won’t connect → My device is 2.4 GHz only</strong> and finish pairing while the higher bands are paused. <a href=\"https://eero.zendesk.com/hc/en-us/articles/360049983772-How-do-I-temporarily-hide-the-5-and-6-GHz-bands\" rel=\"nofollow noopener\" target=\"_blank\">eero’s support guide</a> says they return after ten minutes, or sooner if you cancel. Once they’re back, send an on/off command from the app and confirm the plug still responds. You shouldn’t need to leave the higher bands paused.</p>\n<p>If the same error comes back, try the exact Wi-Fi name and password on another device that hasn’t saved those credentials. A successful connection checks the credentials, but it doesn’t prove that the plug supports the router’s security mode. Compare the plug’s documented security requirements with the router settings, and check whether the selected network has hit a device limit. Some guest networks reject new devices while those already connected keep working. If you need a separate compatible IoT network, keep it password-protected. Don’t remove Wi-Fi security to get through setup.</p>\n<h2>The plug joined, then went offline</h2>\n<p>Move the plug back to the outlet where setup worked and give it time to reconnect. Tap the power control in the app and check for a physical response or relay click if your model makes one. If it works there, check that the final outlet has power before blaming Wi-Fi. Test in the actual location with the door closed and any furniture back in place. Keep the saved setup for both tests so you’re only changing the location.</p>\n<p>If the vendor app still controls the plug but a local hub can’t find it, don’t pair it again yet. An app that controls the plug through the vendor’s cloud can work even when a hub on your home network can’t reach it. If they’re on different networks, check whether the <a href=\"/howto/guest-wifi-network-setup/\">guest network</a> blocks access to your home network. If both are on the same guest network, check whether it blocks devices on that network from talking to each other. Those are separate settings on some routers. Keep the protections in place and choose a network that supports the kind of control your hub needs.</p>",
 'faqs': [['Does my phone have to stay on 2.4 GHz?',
           'Usually no. Follow the app’s instructions during pairing. Afterward, the plug stays on its '
           'supported band while your phone can normally use another band on the same home network. A '
           'phone on a separate guest network may not be able to control a plug locally.'],
          ['Do I need to reset my router after changing the Wi-Fi password?',
           'No. The plug still has its old Wi-Fi details saved. Update the network in the approved app if '
           'the model offers that option, or put the plug into its documented setup mode again. Keep the '
           'router and other devices working while you reconnect the plug.']],
 'bottom_line': ''},
    {'slug': 'jio-airfiber-connected-no-internet',
 'reference_only': True,
 'body_only': True,
 'url': '/howto/jio-airfiber-connected-no-internet/',
 'anchor_id': 'jio-airfiber-connected-no-internet',
 'featured': False,
 'badge': 'Internet Troubleshooting',
 'category': 'Troubleshooting',
 'category_key': 'troubleshooting',
 'meta_title': 'Jio AirFiber Connected but No Internet? What to Check',
 'meta_desc': 'JioAirFiber Wi-Fi connects but internet won’t load? Test two devices, use MyJio Run Diagnostics, and know what to record before raising a service request.',
 'headline': 'Jio AirFiber Connected but No Internet? What to Check',
 'short_title': 'Fix Jio AirFiber Internet',
 'excerpt': 'Compare two devices, check the correct AirFiber account in MyJio, and record dropouts before raising a service request.',
 'date_published': '2026-12-14',
 'date_modified': '2026-12-18',
 'publish_timestamp': '2026-12-14T07:28:32+00:00',
 'read_time': '3 min read',
 'tags': ['Jio AirFiber', 'MyJio', 'Wi-Fi Troubleshooting'],
 'image': '/images/howto/jio-airfiber-no-internet-cover.webp',
 'image_alt': 'A phone showing a Wi-Fi icon next to an indoor gateway, beside the Jio AirFiber '
              'troubleshooting guide title.',
 'body_html': '<p>If JioAirFiber Wi-Fi connects but nothing loads, test two devices near the indoor router on the same network, with mobile data off. If only one fails, troubleshoot that device. If both fail, turn mobile data back on and run <strong>MyJio → JioCare → Run Diagnostics</strong> for your AirFiber account.</p>\n<h2 id="test-two-devices-near-the-main-router">Test two devices near the main router</h2>\n<p>Use a phone and a laptop, or two phones, near the JioAirFiber indoor router. Check that they’ve joined the same home Wi-Fi name. If you have a separate extender or guest network, don’t use that for the first test. On phones, temporarily turn off mobile data so a successful test really came through AirFiber. Restore mobile data afterward.</p>\n<p>Open two unrelated sites in a new browser tab on both devices. An app can show cached content even while internet access is down. If only one app or site fails and everything else loads, check that app or site before troubleshooting AirFiber.</p>\n<figure>\n<img src="/images/howto/jio-airfiber-two-device-test.webp" width="900" height="1200" loading="lazy" alt="Test two devices on the same Wi-Fi near the AirFiber router with mobile data off. If both fail, open MyJio over mobile data.">\n</figure>\n<div class="table-wrap" style="overflow-x:auto"><table>\n<colgroup>\n<col style="width: 50%" />\n<col style="width: 50%" />\n</colgroup>\n<thead>\n<tr class="header">\n<th>What you see</th>\n<th>What to do next</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>One device works and the other fails</td>\n<td>Leave the router settings alone. Turn Wi-Fi off and on on the affected device, then restart it if needed. Forget and rejoin only if you have the Wi-Fi password.</td>\n</tr>\n<tr class="even">\n<td>Both work near the router but fail in a distant room</td>\n<td>Troubleshoot coverage or the extender serving that room. First confirm that both devices still work beside the main router.</td>\n</tr>\n<tr class="odd">\n<td>Neither device loads websites near the router</td>\n<td>Switch the phone to mobile data and run the AirFiber diagnostics in MyJio. This test alone doesn’t prove a neighborhood outage.</td>\n</tr>\n<tr class="even">\n<td>A wired laptop on the main router works, but neither Wi-Fi device works</td>\n<td>Check the Wi-Fi side of the indoor router or extender before treating it as an upstream line problem. Use this comparison only if there’s an available port labeled LAN on your unit.</td>\n</tr>\n</tbody>\n</table></div>\n<p>For the optional wired check, plug the laptop into an available LAN port and briefly turn off the laptop’s Wi-Fi so you know which link you’re testing. Don’t disturb the AirFiber unit’s installed connection or unplug a cable to make room. If the trouble follows one phone onto another known-working Wi-Fi network, see the <a href="/howto/wifi-connected-no-internet-android-iphone/">Android and iPhone Wi-Fi checks</a>.</p>\n<h2 id="switch-your-phone-back-to-mobile-data-for-myjio">Switch your phone back to mobile data for MyJio</h2>\n<p>Turn Wi-Fi off on the phone and mobile data back on. Confirm a site opens so you know the phone can reach MyJio independently of AirFiber. If mobile data doesn’t work at that location, use another working internet connection to run the check.</p>\n<ol type="1">\n<li>Open <strong>MyJio</strong> and select the account for the <strong>AirFiber installation</strong> you’re troubleshooting, not just the mobile number logged in to the app.</li>\n<li>On the top menu, look for <strong>Home</strong> or <strong>Fiber</strong>. Jio’s two support pages use different labels for this step.</li>\n<li>Open <strong>JioCare → Run Diagnostics</strong>. Select the relevant internet service and tap <strong>Run Diagnostics</strong>. Follow the result for that connection. <a href="https://www.jio.com/help/faq/jiofiber/set-top-box/run-diagnostics/how-can-i-fix-my-jioairfiber-service-using-run-diagnostics/" target="_blank" rel="nofollow noopener">Jio’s AirFiber diagnostics guide</a></li>\n</ol>\n<figure>\n<img src="/images/howto/jio-airfiber-myjio-diagnostics.webp" width="900" height="1200" loading="lazy" alt="Illustrated MyJio path: Home or Fiber, JioCare, Run Diagnostics, then choose the internet service.">\n</figure>\n<p>If MyJio offers a fix, follow the prompts. If it asks you to restart the indoor router, let it return to its normal working state. Then reconnect to AirFiber and test the two sites again with mobile data off. That second test matters: loading MyJio over cellular does not mean the AirFiber connection is restored.</p>\n<p>You don’t need the router password to run MyJio diagnostics. If you’re checking the local network separately, <a href="/find-router-ip/">find the router address your device actually uses</a> instead of guessing a gateway IP. Keep the reset pin, outdoor unit, and installed cabling untouched. A restart is not a factory reset. If you have a pocket hotspot rather than installed AirFiber, use the <a href="/howto/jiofi-local-html-login/">JioFi guide</a>.</p>\n<h2 id="if-the-internet-comes-back-then-drops-again">If the internet comes back, then drops again</h2>\n<p>Note when each dropout begins, whether the two devices fail at the same time, and what the indoor router shows. A photo of the status lights can help Jio support, but don’t post a full equipment label or your password. Don’t infer the fault from a color alone; indicators differ by model. If diagnostics look normal after service returns, run them again while the failure is happening.</p>\n<p>If the app finds an issue it can’t fix, choose <strong>Raise a Service Request</strong>. When an engineer visit is offered, choose a slot, finish the confirmation and keep the request number. <a href="https://www.jio.com/help/faq/jiofiber/set-top-box/run-diagnostics/how-can-i-raise-a-jioairfiber-internet-complaint/" target="_blank" rel="nofollow noopener">Jio’s AirFiber service-request instructions</a> show the request flow.</p>\n<p>Tell support the date and time of the last failure, that you tested two devices next to the indoor router with mobile data off, and whether a wired test worked if you could do one. If the app doesn’t offer a service request but the same fault keeps returning, share that record with JioCare rather than repeatedly restarting or resetting the equipment.</p>',
 'faqs': [],
 'bottom_line': ''},
    {'slug': 'update-netgear-nighthawk-firmware',
     'reference_only': True,
     'body_only': True,
     'url': '/howto/update-netgear-nighthawk-firmware/',
     'anchor_id': 'update-netgear-nighthawk-firmware',
     'featured': False,
     'badge': 'Firmware & Security',
     'category': 'Security & DNS',
     'category_key': 'security',
     'meta_title': 'How to Update NETGEAR Nighthawk Router Firmware',
     'meta_desc': 'Check your exact Nighthawk model, choose the right NETGEAR firmware, and confirm the '
                  'update took after reboot. Includes app and manual update options.',
     'headline': 'How to Update NETGEAR Nighthawk Router Firmware',
     'short_title': 'Update Nighthawk Firmware',
     'excerpt': 'Find the correct firmware for your exact Nighthawk model, choose an update method, and '
                'check the installed version after reboot.',
     'date_published': '2026-12-14',
     'date_modified': '2026-12-18',
     'publish_timestamp': '2026-12-14T07:02:03+00:00',
     'read_time': '4 min read',
     'tags': ['NETGEAR', 'Nighthawk', 'Router Firmware'],
     'image': '/images/howto/netgear-nighthawk-firmware-update.webp',
     'image_alt': 'A Wi-Fi router and blue Ethernet cable beside the title How to Update NETGEAR Nighthawk '
                  'Router Firmware.',
     'body_html': '<p>Check for firmware in the Nighthawk app or the router’s web interface first. If '
                  'neither offers an update, compare the installed version with NETGEAR’s download for the '
                  '<strong>exact model on the router label</strong>. Upload manually only when the release '
                  'notes match that model, then sign back in and verify the installed version.</p>\n'
                  '<p>Take the RAX50 and RAX50v2. They’re both sold as Nighthawk AX6 AX5400 routers, but '
                  'NETGEAR lists different firmware for them. If the label says <strong>RAX50v2</strong>, '
                  'the download must list <strong>RAX50v2</strong>. A file for the original RAX50 doesn’t '
                  'become compatible because it has a recent date or a similar name.</p>\n'
                  '<figure style="max-width:440px;margin:1.25rem auto;"><img '
                  'src="/images/howto/netgear-nighthawk-rax50v2-model-label.webp" width="900" height="1200" '
                  'loading="lazy" decoding="async" alt="Illustrated router underside with its model label '
                  'magnified to show RAX50v2." '
                  'style="width:100%;height:auto;border-radius:var(--radius-md)"><figcaption>Example model '
                  'label. Check the label on your own router before downloading '
                  'firmware.</figcaption></figure>\n'
                  '\n'
                  '<h2 id="let-the-router-check-first">Let the router check first</h2>\n'
                  '<p>On a supported model, join your Nighthawk’s Wi‑Fi, open the app, tap the picture of '
                  'your router, and choose <strong>Check for Updates</strong> in Router Settings. If it '
                  'offers an update, use that route. The app selects the file, so there’s nothing for you to '
                  'match or upload.</p>\n'
                  '<p>If the app has no update button or can’t find the router, confirm your phone is on the '
                  'router’s main Wi-Fi. On a supported home router, the local web interface gives you a '
                  'second way to check. A missing button is not proof that your firmware is current.</p>\n'
                  '<p>You can also check from a wired computer. Plug an Ethernet cable into a LAN port on '
                  'the router, not the port labeled <strong>WAN</strong> or <strong>Internet</strong>, and '
                  'plug the other end into your laptop’s Ethernet jack. If your laptop only has USB‑C, use a '
                  'USB‑C-to-Ethernet adapter on the laptop end.</p>\n'
                  '<figure style="max-width:440px;margin:1.25rem auto;"><img '
                  'src="/images/howto/connect-laptop-to-router-lan.webp" width="900" height="1200" '
                  'loading="lazy" decoding="async" alt="Illustration showing an Ethernet cable linking a '
                  'laptop to a router LAN port, distinct from WAN." '
                  'style="width:100%;height:auto;border-radius:var(--radius-md)"><figcaption>Use a LAN port '
                  'on the router. Leave the WAN or Internet connection as it is.</figcaption></figure>\n'
                  '\n'
                  '<p>From the wired computer, sign in at <code>routerlogin.net</code>, confirm you see the '
                  'sign-in for your own NETGEAR router, then look under <strong>Advanced → Administration → '
                  'Router Update</strong>. Some models use <strong>Settings → Administration</strong> or '
                  'call the screen <strong>Firmware Update</strong>. Select <strong>Check</strong>. If the '
                  'login page won’t open, use the <a href="/find-router-ip/">RouterIPHub guide to finding '
                  'your router’s current address</a> before assuming there’s a firmware problem. The router '
                  'admin password is separate from the password used to join Wi-Fi or sign in to MyNETGEAR. '
                  'If a page looks unfamiliar or shows an unexpected security warning, verify the address '
                  'and connection before entering a password.</p>\n'
                  '<h2 id="when-no-update-and-the-download-page-disagree">When “no update” and the download '
                  'page disagree</h2>\n'
                  '<p>Open NETGEAR Support, search the full model from the label, and look under '
                  '<strong>Downloads</strong>. Compare the version shown on your router with the release '
                  'notes for <strong>that same model</strong>. Read the notes before skipping versions: '
                  'follow any required intermediate update or special installation instructions.</p>\n'
                  '<p>Here’s how to read the result:</p>\n'
                  '<div class="table-responsive"><table class="data-table">\n'
                  '<thead>\n'
                  '<tr class="header">\n'
                  '<th>What you see</th>\n'
                  '<th>What to do</th>\n'
                  '</tr>\n'
                  '</thead>\n'
                  '<tbody>\n'
                  '<tr class="odd">\n'
                  '<td>NETGEAR lists a newer release for your exact model, but the router doesn’t offer '
                  'it.</td>\n'
                  '<td>Follow that release’s manual update instructions.</td>\n'
                  '</tr>\n'
                  '<tr class="even">\n'
                  '<td>The file you found is for a similar model, a different revision, or an unclear '
                  'match.</td>\n'
                  '<td>Stop. Don’t upload it as a test.</td>\n'
                  '</tr>\n'
                  '<tr class="odd">\n'
                  '<td>The installed version matches the newest release for the exact model.</td>\n'
                  '<td>No manual upload is needed just because another model has a different version '
                  'number.</td>\n'
                  '</tr>\n'
                  '<tr class="even">\n'
                  '<td>The update screen shows a different version after the router restarts.</td>\n'
                  '<td>Confirm the model and read the update message and release notes before any '
                  'retry.</td>\n'
                  '</tr>\n'
                  '<tr class="odd">\n'
                  '<td>The installed version is current, but the model is marked End of Support.</td>\n'
                  '<td>You’re on the last available version, not necessarily a supported one. See <a '
                  'href="/howto/check-router-security-updates/">how to check whether your router still gets '
                  'security updates</a>.</td>\n'
                  '</tr>\n'
                  '</tbody>\n'
                  '</table></div>\n'
                  '<p>The <a href="https://kb.netgear.com/000071028/December-2026-NETGEAR-Security-Advisory" '
                  'rel="nofollow noopener" target="_blank">December 2026 NETGEAR advisory</a> is a good '
                  'example of why those distinctions matter. For one issue, it lists '
                  '<strong>V1.0.18.146</strong> for the RAX50 and <strong>V1.1.7.40</strong> for the '
                  'RAX50v2. Those are the versions NETGEAR lists as fixing that issue. They’re not a claim '
                  'about the newest release available today, and they aren’t interchangeable.</p>\n'
                  '<p>A Nighthawk <strong>cable modem router</strong> has a different boundary. NETGEAR '
                  'documents separate router and cable firmware for models such as the CAX30, CAX30S, and '
                  'CAX80. You can update the router portion using model-specific instructions, but the ISP '
                  'controls cable firmware. If only the cable version seems old, check with the ISP; don’t '
                  'try to load it through the router upload screen.</p>\n'
                  '<h2 id="if-you-need-to-upload-the-file-yourself">If you need to upload the file '
                  'yourself</h2>\n'
                  '<p>Keep your computer wired to a LAN port and pick a time when a short outage won’t '
                  'disrupt anyone. Download from the exact model’s support page and unzip the archive if '
                  'needed. In the router’s update screen, use <strong>Browse</strong> or <strong>Choose '
                  'File</strong> to select the firmware image identified in the release notes, commonly an '
                  '<code>.img</code> or <code>.chk</code> file. Follow <a '
                  'href="https://kb.netgear.com/23960" rel="nofollow noopener" target="_blank">NETGEAR’s '
                  'manual update instructions</a> and any model-specific directions.</p>\n'
                  '<p>If the router rejects the file, go back to the label and the release notes. Don’t try '
                  'a neighboring model’s file. Once the upload starts, leave the power and Ethernet '
                  'connected and let the router finish restarting. Your Wi-Fi can disappear briefly during '
                  'the restart. If the upload page stops responding while the update may still be running, '
                  'don’t unplug the router or submit the file again.</p>\n'
                  '<p><strong>Check the version, not just the Wi‑Fi icon.</strong> Sign back in and read the '
                  'installed firmware version. It should match the release you meant to install. Then open a '
                  'website from a device on your usual Wi‑Fi. If the old version still shows, check the '
                  'release notes and any message in the router’s update screen before attempting another '
                  'upload. If the version is right but a guest network or another setting you rely on is '
                  'missing, check the release notes for settings that need reconfiguration. Don’t '
                  'factory-reset just to clear a temporary disconnect.</p>',
     'faqs': [],
     'bottom_line': ''},
    {'slug': 'openwrt-24-10-end-of-life-upgrade',
     'reference_only': True,
     'url': '/howto/openwrt-24-10-end-of-life-upgrade/',
     'anchor_id': 'openwrt-24-10-end-of-life-upgrade',
     'featured': False,
     'badge': 'Firmware & Security',
     'category': 'Security & DNS',
     'category_key': 'security',
     'meta_title': 'OpenWrt 24.10 End of Life: How to Upgrade Safely',
     'meta_desc': 'OpenWrt 24.10 no longer gets security fixes. Check your router revision, choose the right '
                  'upgrade image, back up your settings, and verify the upgrade.',
     'headline': 'OpenWrt 24.10 End of Life: How to Upgrade Safely',
     'short_title': 'Upgrade from OpenWrt 24.10',
     'excerpt': 'Check your exact hardware revision, choose the correct OpenWrt upgrade image, and verify '
                'that your connection and settings work after reboot.',
     'date_published': '2026-12-14',
     'date_modified': '2026-12-18',
     'publish_timestamp': '2026-12-14T06:44:11+00:00',
     'read_time': '4 min read',
     'tags': ['OpenWrt', 'Router Firmware', 'Router Security'],
     'image': '/images/howto/openwrt-24-10-end-of-life-upgrade.webp',
     'image_alt': 'Home router connected by Ethernet beside the headline OpenWrt 24.10 End of Life: How to '
                  'Upgrade Safely',
     'body_html': '<p>If your router runs OpenWrt 24.10, look up its exact model and hardware revision '
                  'before downloading anything. Upgrade only if OpenWrt offers a maintained image and a '
                  'documented path for that device. Back up your settings first, and stop if the firmware '
                  'check flags an unexpected mismatch.</p>\n'
                  '<p>The <a '
                  'href="https://lists.openwrt.org/pipermail/openwrt-announce/2026-December/000091.html" '
                  'rel="nofollow noopener" target="_blank">December 8 OpenWrt security policy '
                  'announcement</a> confirms that 24.10 reached end of life in September 2026 and identifies '
                  '25.12 as the maintained stable series at that date. The project planned one final 24.10.9 '
                  'build that would leave some known issues unfixed. Even if that build appears in '
                  'Downloads, it doesn’t bring back regular security updates for 24.10.</p>\n'
                  '<h2 id="1-match-the-device-before-you-download-anything">1. Match the device before you '
                  'download anything</h2>\n'
                  '<p>Look at the label on the router for the full model and revision. Then sign in to LuCI, '
                  'OpenWrt’s web interface, and note the installed version, device model, and target from '
                  'the status overview. You’re checking the hardware <strong>and</strong> the build already '
                  'running on it.</p>\n'
                  '<p>Enter the full model in the <a href="https://firmware-selector.openwrt.org/" '
                  'rel="nofollow noopener" target="_blank">OpenWrt Firmware Selector</a>. Pick the '
                  'maintained stable series and confirm the exact hardware entry. If the selector shows '
                  'separate V1 and V2 results, don’t choose the first one by habit. If you can’t map your '
                  'label and installed target to one entry, pause and check the device’s installation '
                  'notes.</p>\n'
                  '<p>Before you proceed, compare the model, revision and target in the selector with what '
                  'the router reports. Similar product names can refer to different hardware. If the exact '
                  "model has no maintained image, don't download one from a neighboring entry.</p>\n"
                  '<div class="table-responsive"><table class="data-table">\n'
                  '<thead>\n'
                  '<tr class="header">\n'
                  '<th>What you have</th>\n'
                  '<th>What to do before downloading</th>\n'
                  '</tr>\n'
                  '</thead>\n'
                  '<tbody>\n'
                  '<tr class="odd">\n'
                  '<td>OpenWrt 24.10 and an exact supported match</td>\n'
                  '<td>Open that device’s instructions and check the upgrade image and any model-specific '
                  'exceptions.</td>\n'
                  '</tr>\n'
                  '<tr class="even">\n'
                  '<td>OpenWrt 23.05 or earlier</td>\n'
                  "<td>Don't assume a direct upgrade to 25.12 is supported. Find the documented path for the "
                  'device and current release.</td>\n'
                  '</tr>\n'
                  '<tr class="odd">\n'
                  '<td>Vendor firmware or no exact supported match</td>\n'
                  '<td>Vendor firmware needs its own installation instructions. Stop if the hardware has no '
                  "maintained image, and plan a supported replacement if it's your main router.</td>\n"
                  '</tr>\n'
                  '</tbody>\n'
                  '</table></div>\n'
                  '<p>For a typical router already running OpenWrt, the upgrade image is labeled '
                  '<strong>SYSUPGRADE</strong>. A <strong>FACTORY</strong> image is commonly intended for a '
                  'first installation from vendor firmware. Some devices have a different upgrade path or '
                  'storage layout, so use the device notes to settle any uncertainty before flashing.</p>\n'
                  '<h2 id="2-decide-what-to-keep-before-you-flash">2. Decide what to keep before you '
                  'flash</h2>\n'
                  '<p>Download a configuration backup from <strong>System → Backup / Flash Firmware</strong> '
                  'and save it somewhere other than the router. A backup of settings won’t reinstall the old '
                  'firmware. Separately record anything you’d need to get the household back online: the '
                  'router’s LAN address, WAN connection type, ISP VLAN if one is required, Wi-Fi names, and '
                  'any packages you added. Keep passwords and backups private. Have the model’s recovery '
                  'instructions available offline before starting; you may not have internet access while '
                  'the router is down. If you can’t recover the connection yourself, arrange a fallback '
                  'before flashing.</p>\n'
                  '<p>Now read the release notes for the version you chose and the instructions for your '
                  'device. Check them for any exception to carrying over your configuration. OpenWrt says '
                  'most devices can carry their configuration from 24.10 to 25.12, but there are exceptions. '
                  'The Bananapi BPI-R4, for example, has changed network interface names and requires '
                  'upgrading without preserving the configuration. That’s the kind of detail the '
                  '<strong>Keep settings</strong> checkbox can’t decide for you.</p>\n'
                  '<ul>\n'
                  '<li><strong>Keep settings</strong> if the device and release notes say the upgrade '
                  'supports it.</li>\n'
                  '<li><strong>Start fresh</strong> if the notes tell you to. Re-enter your settings '
                  'selectively; don’t immediately restore the full old backup and bring the incompatible '
                  'network configuration back with it.</li>\n'
                  '<li><strong>Check extra packages separately.</strong> Keeping settings doesn’t mean every '
                  'add-on is installed afterward. OpenWrt 25.12 uses <code>apk</code>; commands written for '
                  '<code>opkg</code> on 24.10 aren’t interchangeable.</li>\n'
                  '</ul>\n'
                  '<figure><img src="/images/howto/openwrt-before-you-flash.webp" width="1200" height="675" '
                  'loading="lazy" decoding="async" alt="Before you flash: match the hardware, back up '
                  'settings, and connect by Ethernet."></figure>\n'
                  '\n'
                  '<h2 id="3-flash-by-ethernet-and-verify-the-result">3. Flash by Ethernet and verify the '
                  'result</h2>\n'
                  '<p>Use a computer connected to a LAN port and choose a time when a brief internet outage '
                  'is tolerable. Check the downloaded file against the published SHA-256 checksum if one is '
                  'provided. In LuCI’s <strong>Backup / Flash Firmware</strong> screen, upload the correct '
                  'upgrade image and review the compatibility check before confirming. If LuCI rejects the '
                  'image, stop and check the device instructions again. Don’t use a force option to get past '
                  'an unexplained mismatch. Leave power and Ethernet connected while the router flashes and '
                  'reboots. A dropped browser connection during the restart is not, by itself, a failed '
                  'flash. Wait for the model’s normal status indicators before trying to sign in again.</p>\n'
                  '<p>After it comes back, sign in from the wired computer and check the <strong>firmware '
                  'version</strong> in LuCI. Then test that a client can reach the internet, open a website '
                  'by name, and join the intended Wi-Fi network. If you have a guest network, VLAN, or VPN, '
                  'test what you actually use before ending the maintenance window. Seeing a new version '
                  'number alone doesn’t tell you those services came back.</p>\n'
                  '<p>If the router comes up but the old login address doesn’t answer, check the wired '
                  'computer’s current gateway first. If it has changed, use the active wired connection’s <a '
                  'href="/find-router-ip/">current gateway</a> and verify that LuCI identifies your router. '
                  'If the wired computer gets no usable address or the router doesn’t finish starting, '
                  'follow the exact device’s recovery instructions. Don’t reset or try a different firmware '
                  'image to see what happens.</p>',
     'faqs': [('Is OpenWrt 24.10 still safe if it says no updates are available?',
               'No update being offered tells you nothing about ongoing security support. The December '
               'policy says 24.10 is out of regular maintenance. Check the current supported series and '
               'whether it provides a supported image for your exact router.'),
              ('Can I use the factory image to upgrade from 24.10?',
               'Usually you use the sysupgrade image when OpenWrt is already installed. Follow your device’s '
               'instructions if they specify a different method.'),
              ('Will the upgrade keep my installed packages?',
               'Not necessarily. Back up your configuration and keep a list of packages you installed. Check '
               'the essential add-ons against the target release before you start. Once the basic connection '
               'is working again, restore or reinstall only the add-ons you need and test that each starts.'),
              ('Can I jump from OpenWrt 23.05 straight to 25.12?',
               'OpenWrt does not officially support that direct sysupgrade. Use the documented upgrade path '
               'for your device rather than applying these 24.10 instructions to an older release.'),
              ('What if my router has no supported stable image?',
               'Don’t flash an image for another model or revision. Check the device notes for a supported '
               'path. If there isn’t one, plan to replace your main router with a supported device.')],
     'bottom_line': 'Not sure whether your router runs OpenWrt or its manufacturer’s original firmware? '
                    'Start with <a href="/howto/check-router-security-updates/">Is Your Router Still Getting '
                    'Security Updates?</a> to work out which support source applies to your device. For an '
                    'OpenWrt upgrade, check the exact model before choosing the file, the release notes '
                    'before keeping settings, and both the version and your normal network tasks after '
                    'reboot.'},
    {'slug': 'check-router-security-updates',
     'reference_only': True,
     'url': '/howto/check-router-security-updates/',
     'anchor_id': 'check-router-security-updates',
     'featured': False,
     'badge': 'Firmware & Security',
     'category': 'Security & DNS',
     'category_key': 'security',
     'meta_title': 'Is Your Router Still Getting Security Updates?',
     'meta_desc': 'Find your router’s exact model, hardware revision, and firmware version. Check official '
                  'support status and learn when to update, ask your ISP, or replace it.',
     'headline': 'Is Your Router Still Getting Security Updates?',
     'short_title': 'Check Router Security Updates',
     'excerpt': 'Find your exact router model and firmware version, check official security support, and '
                'decide whether to update, contact your ISP, or replace it.',
     'date_published': '2026-12-14',
     'date_modified': '2026-12-18',
     'publish_timestamp': '2026-12-14T06:08:31+00:00',
     'read_time': '4 min read',
     'tags': ['Router Firmware', 'Router Security', 'OpenWrt'],
     'image': '/images/howto/check-router-security-updates.webp',
     'image_alt': 'Home Wi-Fi router beside a laptop, with the article title Is Your Router Still Getting '
                  'Security Updates?',
     'body_html': '<p>Check two things: whether your router is running the newest stable firmware for its '
                  'exact model and hardware revision, and whether its maker still provides security fixes. '
                  'Use the manufacturer’s lifecycle information for a retail router. If your internet '
                  'provider manages the gateway, ask the provider about that model.</p>\n'
                  '<p>A router can keep working after security updates stop. And an app saying “you’re up to '
                  'date” may only mean there’s no newer firmware being offered to your device. It doesn’t '
                  'tell you whether the manufacturer will fix the next security issue.</p>\n'
                  '<h2 id="1-write-down-three-details-before-you-search">1. Write down three details before '
                  'you search</h2>\n'
                  '<ul>\n'
                  '<li><strong>Model:</strong> Use the full model number on the label, not the name of your '
                  'Wi-Fi network or the product family printed on the front.</li>\n'
                  '<li><strong>Hardware revision:</strong> Look for a marking such as “Ver: 2.0” or “V2.” '
                  'Two routers sold under the same name may need different firmware. If the support site '
                  'also asks for a region, use the region for your unit.</li>\n'
                  '<li><strong>Installed firmware:</strong> Look in the router app or under Status, System, '
                  'or Administration in the router’s settings. Copy the full version and build number, if '
                  'shown.</li>\n'
                  '</ul>\n'
                  '<figure><img src="/images/howto/router-firmware-model-revision-example.webp" width="1200" '
                  'height="675" loading="lazy" decoding="async" alt="Illustrative router label showing model '
                  'and hardware revision beside settings showing the installed firmware version and build '
                  'number."></figure>\n'
                  '\n'
                  '<p>For a mesh kit, check each type of unit if the main router and satellites have '
                  'different model numbers. Record only the model, revision, region and firmware in your '
                  'notes; don’t post a full label photo containing the default password or serial '
                  'number.</p>\n'
                  '<p>The distinction matters. If your label says <strong>V2</strong> and the support page '
                  'defaults to <strong>V1</strong>, switch the page to V2 before reading the release notes '
                  'or downloading anything. A newer file for V1 doesn’t tell you anything about the support '
                  'status of your V2 unit.</p>\n'
                  '<h2 id="2-check-support-status-separately-from-the-installed-version">2. Check support '
                  'status separately from the installed version</h2>\n'
                  '<p>Find the manufacturer’s official downloads page for your model and revision. Open the '
                  'firmware release notes and look for a date, a version number, and fixes that apply to '
                  'your device. Then look for the manufacturer’s end-of-life or security-support list. <a '
                  'href="https://www.asus.com/support/faq/1047671/" rel="nofollow noopener" '
                  'target="_blank">ASUS’s lifecycle guidance</a> is one example of where a vendor explains '
                  'which devices no longer receive updates.</p>\n'
                  '<p>For TP-Link home products, start at its <a '
                  'href="https://www.tp-link.com/us/support/faq/3562/" rel="nofollow noopener" '
                  'target="_blank">end-of-life lookup</a>. Match the model, revision and region. If a '
                  'listing distinguishes the sales milestone from the end-of-support date, use the support '
                  'date to judge security coverage.</p>\n'
                  '<div class="table-responsive"><table class="data-table">\n'
                  '<thead>\n'
                  '<tr class="header">\n'
                  '<th>What you find</th>\n'
                  '<th>What it tells you</th>\n'
                  '<th>What to do</th>\n'
                  '</tr>\n'
                  '</thead>\n'
                  '<tbody>\n'
                  '<tr class="odd">\n'
                  '<td>Support is active and a newer stable build matches your unit</td>\n'
                  '<td>An update is available</td>\n'
                  '<td>Read its release notes and follow the official update instructions.</td>\n'
                  '</tr>\n'
                  '<tr class="even">\n'
                  '<td>Support is active and your build matches</td>\n'
                  '<td>No newer stable build is listed for your unit</td>\n'
                  '<td>Leave it installed and watch for model-specific advisories.</td>\n'
                  '</tr>\n'
                  '<tr class="odd">\n'
                  '<td>Vendor confirms security support has ended</td>\n'
                  "<td>That last download may still be online, but future fixes aren't promised</td>\n"
                  "<td>Plan to replace the unsupported router. Don't let a successful update check delay the "
                  'plan.</td>\n'
                  '</tr>\n'
                  '<tr class="even">\n'
                  '<td>No matching policy entry, or only an old build</td>\n'
                  '<td>Status is unconfirmed</td>\n'
                  "<td>Ask support about the exact model, revision and region. Absence from a list doesn't "
                  'establish coverage.</td>\n'
                  '</tr>\n'
                  '</tbody>\n'
                  '</table></div>\n'
                  '<p>If your ISP manages the gateway, ask: “Does this exact gateway model still receive '
                  'security patches, and is there a support end date or a supported replacement?” An app may '
                  'say updates are automatic without answering that question. Don’t flash retail firmware '
                  'onto provider-managed equipment unless the provider explicitly instructs you to.</p>\n'
                  '<h2 id="3-if-you-run-openwrt-check-two-things">3. If you run OpenWrt, check two '
                  'things</h2>\n'
                  '<p>Check whether <strong>your installed OpenWrt release series</strong> still receives '
                  'fixes and whether <strong>your exact router revision</strong> is supported by a '
                  'maintained release. The two answers can differ.</p>\n'
                  '<p>Even if the router maker has stopped updating its own firmware, the OpenWrt project '
                  'may still support some hardware revisions. Check the exact device in the Firmware '
                  'Selector and read its device-specific notes. Then check the support status of the release '
                  'series you installed. If you’re on 24.10, see the <a '
                  'href="/howto/openwrt-24-10-end-of-life-upgrade/">OpenWrt 24.10 end-of-life guide</a> for '
                  "the dated policy and how to check an upgrade path. Don't treat an image for a similarly "
                  'named revision as a match.</p>\n'
                  '<h2 id="before-you-install-anything">Before you install anything</h2>\n'
                  '<p>Match the model, revision, and region. Back up your settings if the manufacturer '
                  'recommends it, and keep power on throughout the update. Use the official update path; '
                  'avoid third-party download mirrors and files meant for a similarly named router. After '
                  'the router restarts, reopen its app or settings and compare the reported firmware version '
                  'and build number with the release you meant to install. If the old build is still shown, '
                  'check the manufacturer’s instructions before trying again.</p>\n'
                  '<p>If your router is unsupported and you can’t replace it immediately, turn off '
                  'internet-facing remote administration and remove port forwards you no longer need. Those '
                  'steps reduce exposure; they don’t replace security patches. If you shop for a '
                  'replacement, look for a published security-support date for the exact regional model '
                  'rather than assuming a newer Wi-Fi generation buys a longer support window.</p>',
     'faqs': [('Does changing my Wi-Fi password fix outdated firmware?',
               'No. It protects access to your Wi-Fi but doesn’t patch bugs in the router’s software.'),
              ('Does a factory reset install newer firmware?',
               'No. It typically clears your settings and leaves the installed firmware version in place.'),
              ('Is the model name on the box enough?',
               'Not always. Check the label on the device itself for the full model and hardware revision.'),
              ('Should I install a beta just because it’s newer?',
               'For routine maintenance, use the vendor’s recommended stable release for your device. Follow '
               'different instructions only if a manufacturer advisory specifically directs you to.'),
              ('What if my ISP says the firmware updates automatically?',
               'Ask whether your specific gateway model still receives security fixes. Automatic '
               'installation and ongoing support are separate questions.')],
     'bottom_line': 'Need to find your device’s settings first? Start with the <a href="/ip/">RouterIPHub IP '
                    'address directory</a> and use the guide for the address your own network reports.'},
    {'slug': 'fritz-repeater-not-working',
 'url': '/extenders/fritz-repeater-not-working/',
 'anchor_id': 'fritz-repeater-not-working',
 'reference_only': True,
 'featured': False,
 'badge': 'Extender Login',
 'category': 'Login & Access',
 'category_key': 'login',
 'meta_title': 'fritz.repeater Not Working? Find Your FRITZ!Repeater’s IP',
 'meta_desc': 'Fix fritz.repeater when it won’t open. Use the FRITZ!Box Mesh Overview or find your repeater’s '
              'current IP without resetting it.',
 'headline': 'fritz.repeater Not Working? Find Your FRITZ!Repeater’s IP',
 'short_title': 'Fix fritz.repeater',
 'excerpt': 'Open your FRITZ!Repeater settings from the FRITZ!Box Mesh Overview or find the repeater’s '
            'current IP on another router.',
 'date_published': '2026-12-11',
 'date_modified': '2026-12-11',
 'read_time': '5 min read',
 'tags': ['FRITZ!Repeater', 'Wi-Fi Extender', 'Troubleshooting'],
 'image': '/images/extenders/fritz-repeater-not-working.webp',
 'image_alt': 'Two ways to open FRITZ!Repeater settings: select it in FRITZ!Box Mesh Overview, or find its current IP if using another router.',
 'image_caption': 'For an already connected repeater, select it in the FRITZ!Box Mesh Overview. With another router, find the repeater in that router’s connected-device list and use its current IP.',
 'body_html': '<p>If <code>fritz.repeater</code> won’t open after setup, start with the address the repeater '
              'uses now. On a FRITZ!Box mesh, open the repeater from <strong>Home Network → Mesh</strong>. On '
              'another router, find the repeater in the connected-device list and open the IP shown there. If '
              'devices connected through the repeater still have internet, the shortcut can be the only thing '
              'that’s broken. You shouldn’t have to reset the repeater to get its settings back.</p>\n'
              '<h2>Check your connection and the browser address</h2>\n'
              '<p>Join the main home Wi-Fi or connect by Ethernet to the home network. Guest Wi-Fi may let '
              'you browse the web while blocking local settings pages. On a phone, double-check which Wi-Fi '
              'network you joined. Then type <code>http://fritz.repeater</code> in the browser’s address bar. '
              'Include <code>http://</code> so the browser opens an address instead of starting a search. Use '
              'the address only on your own network; a public search result asking for your device password '
              'isn’t the repeater.</p>\n'
              '<p>If the name still doesn’t load, go straight to the Mesh Overview or assigned-IP check '
              'below. If the right device page opens but comes up blank or only partly loads, try a private '
              'window or a different browser before clearing your usual browser data. See <a '
              'href="https://uk.fritz.com/service/knowledge-base/dok/FRITZ-Mesh-Set-4200/420_User-interface-of-FRITZ-Repeater-cannot-be-opened/">FRITZ’s '
              'interface troubleshooting guide</a> for more checks.</p>\n'
              '<h2>Using a FRITZ!Box? Open the repeater from Mesh Overview</h2>\n'
              '<ol><li>Open <code>http://fritz.box</code> or your FRITZ!Box’s current local IP. If your setup '
              'uses a different FRITZ! device as the Mesh Master, start with that device.</li>\n'
              '<li>Go to <strong>Home Network → Mesh</strong> and find your repeater. If you have more than '
              'one, check the model and device label before choosing an entry.</li>\n'
              '<li>Select the repeater’s name or link to open its settings. If it’s marked offline, check the '
              'connection first rather than repeatedly trying the link.</li></ol>\n'
              '<p>If the screen says FRITZ!Box after you open it, you’re still on the router. Follow the '
              'repeater’s entry from Mesh Overview to get to the right device. A router IP copied from your '
              'phone’s Wi-Fi details will generally take you to the router, too. It’s a starting point for '
              'finding the repeater, not the repeater’s own address. See the <a '
              'href="https://fritz.com/en/apps/knowledge-base/FRITZ-Box-7583-VDSL/412_Opening-the-user-interface-of-FRITZ-Repeater/">official '
              'Mesh Overview steps</a>.</p>\n'
              '<h2>Using another router? Find the repeater’s assigned IP</h2>\n'
              '<p>Open the main router’s management page and look for <strong>Connected Devices</strong>, '
              '<strong>Attached Devices</strong>, or <strong>DHCP Clients</strong>. Find the repeater by name '
              'or match the device identifier against its label if the name is unclear. Enter the repeater’s '
              'listed IPv4 address in your browser with <code>http://</code> in front. For instance, if your '
              'router lists the repeater at <code>192.168.10.23</code>, enter '
              '<code>http://192.168.10.23</code>. Use the address on your own device list, not the '
              'example.</p>\n'
              '<p>Some routers don’t turn device names into local addresses, so <code>fritz.repeater</code> '
              'can fail even while the IP opens normally. Use the assigned IP in that case. If you saved a '
              'bookmark before replacing the router or changing its network, look up the current IP again '
              'rather than assuming the bookmark still points to the repeater. Need to find the main router '
              'first? Start with <a href="/find-router-ip/">how to find your router’s IP address</a>.</p>\n'
              '<h2>Use 192.168.178.2 only when your model and setup match</h2>\n'
              '<p><a '
              'href="https://fritz.com/en/apps/knowledge-base/fritz-wlan-repeater-n-g-int/412_Opening-the-user-interface-of-FRITZ-Repeater">FRITZ '
              'lists 192.168.178.2 as a factory-settings address</a> for documented models including the 1200 '
              'AX and 2400. If yours is new or already at factory settings, follow the setup instructions for '
              'that exact model, join its setup network, and try the factory address if documented. Once it’s '
              'paired, use the address shown by the router. There’s no reason to reset a working unit just to '
              'make the factory address usable again.</p>\n'
              '<h2>If the repeater is offline, fix the connection first</h2>\n'
              '<p>If neither Mesh Overview nor the router’s device list shows the repeater as online, check '
              'power and the link back to the router. For a wireless setup, try a socket nearer the router '
              'and check the connection indicator using the model’s manual. If it’s wired, check that the '
              'Ethernet cable is seated at both ends. Then refresh the device list and try its updated IP or '
              'Mesh link. If the repeater still doesn’t come online, use FRITZ’s setup instructions for your '
              'model and connection type. A factory reset erases the setup, so leave it until you’re ready to '
              'configure the repeater again.</p>\n'
              '<h2>Common setup mistakes to avoid</h2>\n'
              '<ul><li><strong>Opening the router instead:</strong> <code>fritz.box</code> opens the '
              'FRITZ!Box, not the repeater. Choose the repeater from Mesh Overview.</li><li><strong>Reusing '
              'an old bookmark:</strong> A router replacement or a different DHCP assignment can make the '
              'saved address stale. Look up the current IP first.</li><li><strong>Resetting when only the '
              'shortcut fails:</strong> If the assigned IP still opens settings, keep your current '
              'configuration. For other models, see the <a href="/extenders/">Wi-Fi extender setup '
              'directory</a>.</li></ul>',
 'faqs': [['Why does typing fritz.repeater send me to a search engine?',
           'Type the complete address http://fritz.repeater into the browser’s address bar while connected to '
           'your home network. If it still doesn’t open, try the repeater’s current IP.'],
          ['Why is my Wi-Fi working if fritz.repeater won’t open?',
           'The repeater can keep passing traffic when the shortcut name fails. If its IP opens directly, you '
           'don’t need to change the Wi-Fi setup.'],
          ['Why did 192.168.178.2 stop working after I paired my repeater?',
           'That’s a factory-settings address on certain models. Once paired, your network may assign the '
           'repeater a different address. Check the Mesh Overview or device list.'],
          ['Why does the default gateway open my router instead of my repeater?',
           'The gateway is normally the router on your network. The repeater has a separate management '
           'address; look it up in the router interface.'],
          ['Should I reset my FRITZ!Repeater if it doesn’t appear online?',
           'Check power and its wireless or Ethernet connection first. Follow the model-specific reconnect '
           'instructions. Reset only as a last resort, because you’ll need to set it up again.']],
 'bottom_line': 'Use the FRITZ!Box Mesh Overview or the repeater’s listed IP after pairing. Keep the factory '
                'address for supported devices in factory settings.',
 'publish_timestamp': '2026-12-11T20:36:48+00:00'},
    {'slug': 'tplinkmodem-net-not-working',
 'reference_only': True,
 'url': '/howto/tplinkmodem-net-not-working/',
 'anchor_id': 'tplinkmodem-net-not-working',
 'featured': False,
 'badge': 'Modem Login',
 'category': 'Login & Access',
 'category_key': 'login',
 'meta_title': 'tplinkmodem.net Not Working? Fix the TP-Link Modem Login',
 'meta_desc': 'Fix tplinkmodem.net when it won’t load. Check your TP-Link model, find its current local IP, and reopen the modem settings without a factory reset.',
 'headline': 'tplinkmodem.net Not Working? Fix the TP-Link Modem Login',
 'short_title': 'Fix the TP-Link Modem Login',
 'excerpt': 'Find the right TP-Link modem address, fix a login page that will not open, and troubleshoot '
            'without a factory reset.',
 'date_published': '2026-12-10',
 'date_modified': '2026-12-18',
 'read_time': '5 min read',
 'tags': ['TP-Link', 'Modem Login', 'Troubleshooting'],
 'image': '/images/howto/tplinkmodem-net-not-working.webp',
 'image_alt': 'Troubleshooting diagram for tplinkmodem.net: confirm the TP-Link modem router model and use its documented local address.',
 'image_caption': 'The local address depends on your exact modem router and hardware version. Check its manual while connected to the modem router.',
 'body_html': '<div class="answer-box"><p><strong>Quick answer:</strong> Connect to the TP-Link modem’s main Wi-Fi or a LAN port, then type the local address from its manual into the browser. Many models use <a href="/ip/192-168-1-1/">192.168.1.1</a>. If that IP opens the expected dashboard but <code>tplinkmodem.net</code> won’t load, use the IP. You don’t need to reset the modem.</p></div>\n<p>The label identifies the model and hardware version so you can find the right manual. If the modem’s address was changed, the manual’s default may no longer match.</p>\n<h2 id="check-which-tp-link-device-you-have">Check which TP-Link device you have</h2>\n<ul>\n<li><strong>DSL modem router:</strong> TP-Link documents <code>tplinkmodem.net</code> for supported DSL modem routers. Check the hardware version on the label as well as the model name. The screens and sign-in steps can differ across versions. See <a href="https://www.tp-link.com/uk/support/faq/114/" target="_blank" rel="nofollow noopener">TP-Link’s DSL login guide</a>.</li>\n<li><strong>4G or 5G modem router:</strong> The same hostname appears in TP-Link’s <a href="https://service-provider.tp-link.com/faq/164/" target="_blank" rel="nofollow noopener">5G/4G router login guide</a>. This applies to supported modem routers, not every TP-Link device that takes a SIM. For a pocket hotspot, check the specific model instructions rather than assuming it uses the modem hostname. TP-Link’s guide also distinguishes older multi-mode models such as the TL-MR3020: their documented address can depend on the operating mode, not just the model name.</li>\n<li><strong>Standalone Archer router, Deco or range extender:</strong> For a standalone Archer, start with <code>tplinkwifi.net</code> or the address in its manual. For Deco, start with the Deco app; TP-Link lists <code>tplinkdeco.net</code> for compatible web management. Supported extenders use <code>tplinkrepeater.net</code>. The <a href="https://www.tp-link.com/us/support/faq/2394/" target="_blank" rel="nofollow noopener">TP-Link login address list</a> separates these device families. An Archer name on its own doesn’t tell you which address to use.</li>\n</ul>\n<h2 id="open-the-modem-s-local-login">Open the modem’s local login</h2>\n<ol type="1">\n<li><strong>Connect to the device itself.</strong> Join the modem’s main Wi-Fi network or plug a computer into one of its LAN ports. Avoid mobile data and guest Wi-Fi for this test. If your usual Wi-Fi comes from a separate router or mesh, use a spare LAN port on the modem if available and turn off Wi-Fi on that computer temporarily so it tests only the cable. On a phone that falls back to mobile data when Wi-Fi has no internet, temporarily turn mobile data off, then confirm the phone still shows the modem’s Wi-Fi network name.</li>\n<li><strong>Use the browser address bar.</strong> Type <code>tplinkmodem.net</code> there rather than following a search result. Use the scheme shown in your exact model’s instructions if the browser doesn’t open it correctly. If the name fails, type the documented management IP instead. If the modem is your active router and its address was changed, use <a href="/find-router-ip/">the default gateway lookup guide</a> and read the gateway for the connection you just joined. If the gateway belongs to a different router, don’t guess the modem’s address by trying nearby numbers.</li>\n<li><strong>Make sure it’s your device before entering a password.</strong> Check whether the page matches your modem’s model or familiar dashboard. Use the local administrator password you created or follow the model’s sign-in instructions. The password that connects you to Wi-Fi is not necessarily the one that opens the settings page. Stop if you land on a public sign-in form or another router’s dashboard.</li>\n</ol>\n<h2 id="match-the-fix-to-what-you-see">Match the fix to what you see</h2>\n<div class="table-wrap" tabindex="0" role="region" aria-label="Browser results and next steps" style="overflow-x:auto"><table>\n<colgroup>\n<col style="width: 50%" />\n<col style="width: 50%" />\n</colgroup>\n<thead>\n<tr class="header">\n<th scope="col">Browser result</th>\n<th scope="col">What to check next</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>The local IP works, the hostname doesn’t.</td>\n<td>Use the IP. Try a different browser only if you want to recover the shortcut.</td>\n</tr>\n<tr class="even">\n<td>Neither address responds.</td>\n<td>Check the connection to the modem and compare a second device.</td>\n</tr>\n<tr class="odd">\n<td>The page opens but it’s the wrong dashboard.</td>\n<td>Confirm which device routes your connection. Stop before entering credentials.</td>\n</tr>\n<tr class="even">\n<td>The right page opens but rejects your password.</td>\n<td>The connection is working. Follow the model’s admin-password recovery, not the Wi-Fi setup steps.</td>\n</tr>\n</tbody>\n</table></div>\n<ul>\n<li><strong>The IP works but the hostname fails.</strong> Stay on the same connection and use the working IP. If you want to restore the hostname, try a different browser first. Some browsers use Secure DNS that can bypass the router’s local name lookup. There’s no need to turn off browser protections if the correct IP already works. A search results page isn’t the modem rejecting its hostname; retype the model’s documented address, including the scheme if specified, in the address bar.</li>\n<li><strong>Both addresses time out.</strong> Check whether the modem actually shows up as your connected Wi-Fi network or whether the Ethernet connection is active. Try one connection at a time. If you’re using a personal VPN and can disconnect it, retry briefly without it, then reconnect. Test the same address from a second device on the modem’s network. If it opens there, focus on the first device’s connection or browser rather than resetting the modem.</li>\n<li><strong>The address opens your mesh or ISP router instead.</strong> A gateway lookup tells you which device is routing your current connection, not the location of every device in your home. In bridge mode the modem may not be your gateway at all. Use its documented management method or ask the ISP if it manages the unit. Don’t turn off bridge mode just to open a settings page. If the model has no documented local management path in that mode, ask your provider rather than changing addressing or cabling by trial and error.</li>\n</ul>\n<h2 id="common-setup-mistakes-that-cost-time">Common setup mistakes that cost time</h2>\n<ul>\n<li><strong>Using a WAN port instead of a LAN port for the test.</strong> For a direct test, the computer goes into the modem’s LAN port. Leave the DSL, fiber or internet-side connection in place. You don’t need to rewire your internet service to check your local login.</li>\n<li><strong>Changing internet settings to fix a login problem.</strong> PPPoE credentials, VLAN tags, DNS and DSL mode won’t correct a password rejected by the local admin page. Note whether the error is a timeout or an actual password prompt before changing anything.</li>\n<li><strong>Resetting before checking what you would lose.</strong> A restart and a factory reset are different. A restart can help if the dashboard stops responding; a factory reset can erase custom Wi-Fi and provider settings. If your ISP supplied the modem, ask whether it needs to reprovision the unit before considering a reset.</li>\n</ul>\n',
 'faqs': [('Can I open tplinkmodem.net if my internet is down?', 'Yes, the settings are local. Your device still needs a working connection to the modem by Wi-Fi or Ethernet. A broken DSL line or cellular connection doesn’t by itself prevent local access. If the hostname still fails, use the documented local IP on the same connection; a public search page can’t open the modem for you.'), ('What if 192.168.1.1 opens a different router?', 'Close the page without signing in. Connect to the TP-Link modem directly and confirm its documented address. If it is bridged, follow the model or provider’s management instructions rather than using the other router’s gateway.'), ('Is tplinkmodem.net the same as tplinkwifi.net?', 'No. TP-Link documents tplinkmodem.net for supported DSL, 4G and 5G modem routers and tplinkwifi.net for standalone Archer and other supported routers. Look up the exact model if you are unsure.'), ('Why does the browser show a privacy warning?', 'Some local management interfaces use certificates a browser doesn’t recognize. Verify your network, the exact address and the model instructions before entering credentials. If you can’t establish the page is your modem, stop there.'), ('What if the correct page opens but my password is rejected?', 'Check that you’re using the local administrator login, not the Wi-Fi key or ISP account password. Follow the recovery instructions for that model. For an ISP-managed modem, contact the provider before you reset anything. If it’s your own modem and the guide specifies creating a password on first setup, follow that prompt only on the confirmed local dashboard.')],
 'bottom_line': 'Connect directly to the modem router, check the address for your model, and use the working local IP if the hostname fails. Save a factory reset for problems you cannot resolve through the model’s recovery instructions.'},
    {'slug': 'jiofi-local-html-login',
 'reference_only': True,
 'url': '/howto/jiofi-local-html-login/',
 'anchor_id': 'jiofi-local-html-login',
 'featured': False,
 'badge': 'Hotspot Login',
 'category': 'Login & Access',
 'category_key': 'login',
 'meta_title': 'jiofi.local.html Login: What to Do if It Won’t Open',
 'meta_desc': 'Open jiofi.local.html on your JioFi hotspot, find its current IP if the page won’t load, and change the Wi-Fi password without guessing the admin login.',
 'headline': 'jiofi.local.html Login: What to Do if It Won’t Open',
 'short_title': 'JioFi Hotspot Login',
 'excerpt': 'Open the JioFi local settings, find its current router address if the page fails, and change '
            'the Wi-Fi password without resetting.',
 'date_published': '2026-12-10',
 'date_modified': '2026-12-18',
 'read_time': '4 min read',
 'tags': ['JioFi', 'Hotspot Login', 'JioFi Wi-Fi'],
 'image': '/images/howto/jiofi-local-html-login.webp',
 'image_alt': 'JioFi hotspot beside a phone showing jiofi.local.html in the browser address bar.',
 'image_caption': '',
 'body_html': '<div class="answer-box"><p><strong>Quick answer:</strong> Join your JioFi hotspot’s Wi-Fi and type <code>http://jiofi.local.html</code> directly in your browser’s address bar. This opens the hotspot’s local settings, not your MyJio account. If the page doesn’t load, first check that you’re connected to the hotspot. Then try the router address shown for that Wi-Fi connection. A depleted data plan doesn’t stop the local login.</p></div>\n<p><strong>Check which device you have.</strong> This guide is for the pocket JioFi hotspot, including the JMR1140 and M2S. For a home connection, use <a href="https://www.jio.com/help/faq/jiofiber/manage-jiofiber/device/how-to-change-jiofiber-router-wifissid-password-received-with-jiofiber-connection/" target="_blank" rel="nofollow noopener">MyJio for JioFiber Wi-Fi settings</a> or <a href="https://www.jio.com/help/faq/jio-apps/jiohome/mynetwork/how-do-i-change-the-wi-fi-password/" target="_blank" rel="nofollow noopener">JioHome for JioAirFiber Wi-Fi settings</a>.</p>\n<h2 id="open-the-jiofi-login-page">Open the JioFi login page</h2>\n<ol type="1">\n<li>Turn the hotspot on and wait for its Wi-Fi network name to appear. Join that network. On supported models with factory settings, <a href="https://www.jio.com/help/faq/devices/jiofi/how-do-i-use-my-jiofi-device/" target="_blank" rel="nofollow noopener">Jio’s connection guide</a> shows where to find the initial Wi-Fi password inside the battery cover. If you changed it, use the current password instead. Confirm the phone shows <strong>Connected</strong> beside the hotspot’s network name, even if it also says there’s no internet.</li>\n<li>Type the full local address with http://. If you see search results, retype the full address, including <code>http://</code>, in the address bar. Stop if the browser lands on a public page asking for your Jio account details; the local settings don’t need that account. Jio documents this local hostname in its <a href="https://jep-asset.akamaized.net/jio/faqs/JioFi%20LED/jmr_1140_qsg-fifth.pdf#page=11" target="_blank" rel="nofollow noopener">JMR1140 quick-start guide</a> and <a href="https://jep-asset.akamaized.net/jio/faqs/JioFi%20LED/m2s_qsg-sixth.pdf#page=12" target="_blank" rel="nofollow noopener">M2S quick-start guide</a>.</li>\n<li>Choose <strong>Login</strong> on the hotspot page. Use the admin password you set or the instructions for your exact model if it still has factory settings. The password that joins the hotspot’s Wi-Fi, the admin password for its settings, and your MyJio sign-in are separate.</li>\n</ol>\n<h2 id="if-the-jiofi-page-won-t-open">If the JioFi page won’t open</h2>\n<div class="table-wrap" tabindex="0" role="region" aria-label="Browser results and next steps" style="overflow-x:auto"><table>\n<colgroup>\n<col style="width: 50%" />\n<col style="width: 50%" />\n</colgroup>\n<thead>\n<tr class="header">\n<th scope="col">What you see</th>\n<th scope="col">Where to look first</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>No JioFi network appears on either of two nearby devices.</td>\n<td>Check power and wake the hotspot. The browser isn’t involved yet.</td>\n</tr>\n<tr class="even">\n<td>Wi-Fi is connected but the hostname doesn’t load.</td>\n<td>Stay on JioFi Wi-Fi and try the router address your device reports.</td>\n</tr>\n<tr class="odd">\n<td>The JioFi page opens but websites don’t.</td>\n<td>Check mobile signal, SIM activation and data balance.</td>\n</tr>\n<tr class="even">\n<td>The page shows the expected JioFi login but rejects your password.</td>\n<td>Use the model’s admin-login recovery instructions. Don’t change the Wi-Fi key to fix it.</td>\n</tr>\n</tbody>\n</table></div>\n<p><strong>The Wi-Fi name is missing:</strong> Check the battery and wake the hotspot. On the M2S and JMR1140, Jio documents a short press of the power button to wake a sleeping unit. The M2S can stop broadcasting its Wi-Fi name while asleep. Refresh the network list after waking it. If a second nearby device also can’t see the network, focus on the hotspot rather than changing the first phone’s browser or DNS settings.</p>\n<p><strong>The browser searches or times out:</strong> Reopen Wi-Fi settings and confirm the phone hasn’t switched to another saved network. Give the page one more try on JioFi Wi-Fi even if the phone says there’s no internet. If the phone keeps switching to mobile data, briefly turn mobile data off while testing and turn it back on when done.</p>\n<p><strong>The hostname still fails:</strong> Use <a href="/find-router-ip/">the router address lookup guide</a> while connected to JioFi. On an iPhone, tap the info button beside the Wi-Fi network and read the <strong>Router</strong> field. On Windows, run <code>ipconfig</code> and look at <strong>Default Gateway</strong> for the active Wi-Fi adapter, not for Ethernet or a VPN. If you just switched from another network, check the Wi-Fi name before trusting the address. If the address shown is <code>192.168.225.1</code>, type <code>http://192.168.225.1</code>. If it shows a different IPv4 address, use that one. Don’t change your phone’s IP to match an example. If the address opens the expected JioFi page but the hostname still fails, use the address for this session. There’s no need to reset the hotspot or change DNS just to get the shortcut back.</p>\n<p><strong>The page opens but websites don’t:</strong> You’ve confirmed the local connection. Now check the hotspot’s mobile signal, SIM activation and available data. Use <a href="https://www.jio.com/help/faq/devices/jiofi/what-does-jiofi-led-indicators-signify-details-about-battery-signal-strength-wi-fi-status/" target="_blank" rel="nofollow noopener">Jio’s indicator guide</a> for your model. A reset won’t fix an exhausted plan or poor mobile reception. If another connected device can browse, focus on the first device instead.</p>\n<h2 id="change-the-wi-fi-password-without-a-reset">Change the Wi-Fi password without a reset</h2>\n<p>In the web interface, look for the wireless settings and the security key for your network (SSID). Write down the new key somewhere secure before saving it. If you’re changing the key for one shared pocket hotspot, warn anyone using it first. Saving the key can disconnect the device you’re using to manage the hotspot as well. That’s expected: select your JioFi network again and enter the new key, then reopen the settings page to confirm you’re connected. If you changed the network name too, look for the new name.</p>\n<h2 id="common-mistakes-to-avoid">Common mistakes to avoid</h2>\n<ul>\n<li><strong>Changing the admin password when you meant to change Wi-Fi.</strong> One protects the settings page; the other controls which devices can join. Check the label beside the field before saving.</li>\n<li><strong>Resetting when one device won’t connect.</strong> First try another device on the same hotspot. If it works, forget the JioFi network on the failing device and reconnect with the current key. Don’t wipe the hotspot just to clear one device’s saved password.</li>\n<li><strong>Trying a fixed address from an old tutorial.</strong> Use the gateway your connected device reports. If you open another router’s dashboard or an unfamiliar page, stop before entering credentials.</li>\n</ul>\n',
 'faqs': [('Can I open jiofi.local.html with no data left?', 'Yes, the settings page runs on the hotspot. You still need to join its Wi-Fi, but loading the local page doesn’t require a working mobile internet connection.'), ('Why does my phone disconnect after I save a new Wi-Fi password?', 'It may still have the old key saved. Select the hotspot and enter the new key. If it won’t ask for one, forget that network first.'), ('Is the password inside the battery cover my admin password?', 'Jio’s connection guide uses it to join Wi-Fi on supported models. Follow your exact model’s documentation for the separate web admin sign-in.'), ('Can I use 192.168.225.1 instead of the hostname?', 'Use it if it matches the gateway your connected device shows or the address documented for your exact setup. Don’t assume all JioFi hotspots use it.'), ('What if I’ve forgotten the admin password?', 'Try the password you set and check your model’s recovery instructions. A factory reset is the last resort. It clears custom settings, so check that you can read the factory Wi-Fi details and have the model’s setup instructions before you reset. Plan to reconnect your devices afterward.')],
 'bottom_line': 'Join your JioFi Wi-Fi, type `http://jiofi.local.html`, and sign in with the hotspot’s admin password. If the address won’t load, check your current router address before resetting.'},
    {'slug': 'attwifimanager-login',
 'reference_only': True,
 'url': '/howto/attwifimanager-login/',
 'anchor_id': 'attwifimanager-login',
 'featured': False,
 'badge': 'Hotspot Login',
 'category': 'Login & Access',
 'category_key': 'login',
 'meta_title': 'ATTWiFiManager Login: Open Your AT&T Hotspot Settings',
 'meta_desc': 'Open ATTWiFiManager on a compatible AT&T Nighthawk hotspot. Find the right local address, fix a page that won’t load, and identify the right password.',
 'headline': 'ATTWiFiManager Login: Open Your AT&T Hotspot Settings',
 'short_title': 'ATTWiFiManager Login',
 'excerpt': 'Open the local settings page on a compatible AT&T Nighthawk hotspot, find the current address, '
            'and troubleshoot before resetting.',
 'date_published': '2026-12-10',
 'date_modified': '2026-12-18',
 'read_time': '3 min read',
 'tags': ['ATTWiFiManager', 'AT&T', 'Mobile Hotspot'],
 'image': '/images/howto/attwifimanager-login.webp',
 'image_alt': 'Illustration of a portable Wi-Fi hotspot beside a laptop with attwifimanager in the browser '
              'address bar.',
 'image_caption': 'Illustration of the local browser address, not an actual hotspot dashboard.',
 'body_html': '<div class="answer-box"><p><strong>Quick answer:</strong> To open ATTWiFiManager, join your AT&amp;T hotspot’s Wi-Fi and type <code>http://attwifimanager</code> directly into your browser’s address bar. If the browser searches the web or opens a different router, check the connected Wi-Fi network before entering a password. If the name still fails, use the hotspot’s current local IP.</p></div>\n<h2 id="use-the-address-for-your-hotspot-model">Use the address for your hotspot model</h2>\n<div class="table-wrap" tabindex="0" role="region" aria-label="Local management addresses by model" style="overflow-x:auto"><table>\n<colgroup>\n<col style="width: 50%" />\n<col style="width: 50%" />\n</colgroup>\n<thead>\n<tr class="header">\n<th scope="col">Device</th>\n<th scope="col">Address to check</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>Nighthawk LTE (MR1100)</td>\n<td>AT&amp;T lists <code>http://attwifimanager</code> and <code>http://192.168.1.1</code> in its <a href="https://www.att.com/device-support/article/147739/Netgear/mr1100/" target="_blank" rel="nofollow noopener">MR1100 Web Manager guide</a>.</td>\n</tr>\n<tr class="even">\n<td>Nighthawk M6 (MR6110)</td>\n<td>Start with <code>http://attwifimanager</code>. The <a href="https://www.att.com/idpassets/images/support/device-support/Piranha-and-Aku-User-Guide-final-4-4-2022.pdf#page=18" target="_blank" rel="nofollow noopener">M6 manual</a> also lists <code>http://192.168.1.1</code>; use the current local IP if you changed the hotspot’s address.</td>\n</tr>\n<tr class="odd">\n<td>AT&amp;T home or business gateway</td>\n<td>Look up the exact model. AT&amp;T documents <code>attwifi.manager</code>, with a dot, for its <a href="https://www.att.com/device-support/article/147826/at%26t/air-for-business-5g-gateway/" target="_blank" rel="nofollow noopener">Internet Air for Business gateway</a>. That isn’t the Nighthawk address.</td>\n</tr>\n</tbody>\n</table></div>\n<p>An M6, an M6 Pro, and an AT&amp;T home gateway are not interchangeable. Check the model number on your unit or its documentation before following a model-specific recovery guide.</p>\n<h2 id="sign-in-with-the-right-password">Sign in with the right password</h2>\n<ol type="1">\n<li>Wake the hotspot. Join its Wi-Fi using the network name and Wi-Fi key shown on the device or its label. Confirm the network name in your phone or computer’s Wi-Fi settings before you open the browser.</li>\n<li>Type the full local address, including http://, in the address bar. Don’t pick a search result that asks you to sign in. If your browser searches, check that you entered the complete address in the address bar.</li>\n<li>Enter the hotspot’s <strong>admin password</strong>. It’s separate from the Wi-Fi key and your myAT&amp;T password. If the hotspot is still on its factory settings, check the exact model’s documentation. Confirm the page is the expected local hotspot login before entering credentials. If it looks like a public AT&amp;T account page or another router, stop and check the connection.</li>\n</ol>\n<h2 id="what-if-attwifimanager-won-t-load">What if ATTWiFiManager won’t load?</h2>\n<p><strong>A different router opens:</strong> Disconnect from home Wi-Fi or Ethernet and reconnect to the hotspot. Many devices use <a href="/ip/192-168-1-1/">192.168.1.1</a>. Use <a href="/find-router-ip/">the gateway lookup guide</a> to find the active connection’s address. On an iPhone, check <strong>Router</strong> in the details for that Wi-Fi network. On Windows, read <strong>Default Gateway</strong> under the connected Wi-Fi adapter. The address from an Ethernet or VPN adapter won’t tell you where to find your hotspot.</p>\n<p><strong>The page times out:</strong> Stay on the hotspot Wi-Fi even if your phone says it has no internet. Temporarily turn off mobile data on a phone that keeps falling back to cellular, then confirm it still shows the hotspot name. Try the local IP from a second device on that same Wi-Fi. If the second device works, check the first device’s network and browser before rebooting the hotspot. If the name fails and the current IP opens, you can keep using the IP.</p>\n<p><strong>The page opens, but websites don’t:</strong> The local Wi-Fi link is working. Check the signal or mobile connection status on the hotspot and see if a second connected device can browse before blaming the admin page.</p>\n<p><strong>The password fails:</strong> If you’re looking at the right local login screen, focus on the admin password rather than trying new IP addresses. Check the model’s recovery process before a reset. A factory reset erases custom settings and forces you to reconnect your devices. If you need to reset your own hotspot, have the starting Wi-Fi details and setup instructions ready first. <a href="https://www.att.com/device-support/article/149704/Netgear/nighthawk-m6/" target="_blank" rel="nofollow noopener">AT&amp;T M6 reset guide</a></p>\n',
 'faqs': [('Can I open ATTWiFiManager without internet access?', 'Yes. The settings page runs on the hotspot. Stay connected to its Wi-Fi and enter the local address in your browser.'), ('Is the admin password the same as the Wi-Fi password?', 'No. The Wi-Fi password joins the network; the admin password signs in to the settings page. Follow the instructions for your model.')],
 'bottom_line': 'Connect to your hotspot, type `http://attwifimanager`, and use its admin password. If the hostname does not load, check the current gateway before considering a reset.'},
    {'slug': 'wifi-connected-no-internet-windows',
     'reference_only': True,
     'url': '/howto/wifi-connected-no-internet-windows/',
     'anchor_id': 'wifi-connected-no-internet-windows',
     'featured': False,
     'badge': 'Windows Troubleshooting',
     'category': 'Wi-Fi & Mesh',
     'category_key': 'wifi',
     'meta_title': 'Wi-Fi Connected but No Internet: Windows 11 Fixes',
     'meta_desc': 'Wi-Fi connected but no internet on Windows 11? Check your router gateway, public IP access, '
                  'and DNS to see where the connection fails before resetting.',
     'headline': 'Wi-Fi Connected but No Internet: Windows 11 Fixes',
     'short_title': 'Windows Wi-Fi: No Internet',
     'excerpt': 'Use Windows commands and one comparison device to pinpoint where the connection fails. Each '
                'result points to a concrete next step.',
     'date_published': '2026-12-09',
     'date_modified': '2026-12-18',
     'read_time': '7 min read',
     'tags': ['Windows 11', 'No Internet', 'Wi-Fi Troubleshooting'],
     'image': '/images/howto/wifi-connected-no-internet-windows.webp',
     'body_html': '<div class="answer-box"><p><strong>Quick answer:</strong> Try two unrelated websites on a phone connected to the same Wi-Fi, with mobile data off. If they load on the phone but not on your Windows 11 PC, check the PC’s gateway, then test a public IP and DNS. If neither device can browse, try Ethernet before changing Windows settings.</p></div>\n<p>Start with the checks below. Leave the router’s reset button alone, and save Windows Network reset for last.</p>\n<h2 id="quick-diagnostic-table">What does “No internet, secured” mean?</h2>\n<p>Windows has joined a protected Wi-Fi network, but its internet check hasn’t passed. The PC can still be connected to the router while the router has lost its upstream connection. A guest network waiting for sign-in or a work proxy blocking the Windows check can show the same warning, so see whether two unrelated websites actually fail.</p>\n<h3 id="quick-triage-reference">Quick triage reference</h3>\n<div class="table-wrap" tabindex="0" role="region" aria-label="Connection checks and next steps" style="overflow-x:auto"><table>\n<colgroup>\n<col style="width: 50%" />\n<col style="width: 50%" />\n</colgroup>\n<thead>\n<tr class="header">\n<th scope="col">What You See</th>\n<th scope="col">What to Check Next</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>Phone works on the same Wi-Fi; PC does not.</td>\n<td>Start with <a href="#check-gateway">the PC’s address and gateway</a>.</td>\n</tr>\n<tr class="even">\n<td>Phone fails on Wi-Fi but works on mobile data.</td>\n<td><a href="#all-devices-offline">Test Ethernet on the main router</a> before calling the provider.</td>\n</tr>\n<tr class="odd">\n<td>Wi-Fi IPv4 starts with <code>169.254.</code> and has no IPv4 gateway.</td>\n<td>Start with the local address lease. Check the address lease first if browsing also fails. IPv6 may still work.</td>\n</tr>\n<tr class="even">\n<td>A numeric IP accepts TCP on port 443, but DNS queries time out.</td>\n<td><a href="#check-dns">Compare DNS resolvers</a> before touching Windows network reset.</td>\n</tr>\n<tr class="odd">\n<td>Two websites work despite the warning icon.</td>\n<td><a href="#status-only">Check for a captive portal or a blocked Windows probe</a>.</td>\n</tr>\n</tbody>\n</table></div>\n<h2 id="check-gateway">1. Check whether the PC can reach its router</h2>\n<p>Open <strong>Windows Terminal</strong> and choose a <strong>PowerShell</strong> tab. Run <a href="https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig" target="_blank" rel="nofollow noopener"><code>ipconfig</code></a>. Read the section for your active Wi-Fi adapter; ignore adapter blocks marked disconnected and don’t use the gateway from an Ethernet or VPN adapter.</p>\n<pre><code>ipconfig</code></pre>\n<ul>\n<li><strong><code>169.254.x.x</code> with no IPv4 default gateway:</strong> On a network that uses DHCP, this combination usually means Windows didn’t obtain an IPv4 lease. It doesn’t rule out usable IPv6. If websites still load, don’t assume the entire connection is down or set a static address to get rid of the warning. Rejoin the right Wi-Fi near the main router. If the network uses automatic addressing, try <code>ipconfig /renew "Wi-Fi"</code> (replace <code>Wi-Fi</code> with your adapter name if different). <strong>Verify:</strong> Run <code>ipconfig</code> again. The Wi-Fi adapter should show an IPv4 address outside <code>169.254.x.x</code> and a populated IPv4 Default Gateway. If either is missing and browsing still fails, compare another device on the same network before changing anything else.</li>\n<li><strong>A local IPv4 address and a gateway:</strong> Ping the listed gateway. The example below uses <code>192.168.1.1</code>; substitute the address Windows actually shows.</li>\n</ul>\n<pre><code>ping -n 4 192.168.1.1</code></pre>\n<p>Replies confirm that this PC can reach the router over the local network. A timeout alone doesn’t prove your Wi-Fi is broken; a router can ignore pings. Try the usual local management page on a router you own. Enter the actual gateway in the browser’s address bar, not the search field. Confirm you see the expected router login or status page before entering credentials. If that also fails, see whether another device can reach it from the same Wi-Fi.</p>\n<p>If reconnecting doesn’t help and only this PC is affected, save the Wi-Fi password, then open <strong>Settings → Network &amp; internet → Wi-Fi → Manage known networks</strong>. Forget the network and rejoin it. <strong>Verify:</strong> Confirm Windows shows <strong>Connected</strong> on the intended network. Rerun <code>ipconfig</code> to check the Wi-Fi IPv4 address and Default Gateway, then retry the gateway test.</p>\n<h2 id="check-internet-route">2. Test an internet address without DNS</h2>\n<p>Run the following <a href="https://learn.microsoft.com/en-us/powershell/module/nettcpip/test-netconnection" target="_blank" rel="nofollow noopener">PowerShell connectivity test</a>. It opens a TCP connection to <a href="https://developers.cloudflare.com/1.1.1.1/encryption/dns-over-https/" target="_blank" rel="nofollow noopener">Cloudflare’s public resolver on port 443</a> using its numeric address. It doesn’t perform a DNS query or prove your browser can load a page.</p>\n<pre><code>Test-NetConnection 1.1.1.1 -Port 443</code></pre>\n<h3 id="verify-the-wifi-interface">Verify the test actually used Wi-Fi</h3>\n<p>On a PC with more than one connection, list the physical adapters first. Compare the wireless adapter’s <code>Name</code> with the TCP test’s <code>InterfaceAlias</code>. A laptop may use a label such as <code>Wi-Fi 2</code>. If the TCP result omits the adapter details, add <code>-InformationLevel Detailed</code> to the command.</p>\n<pre><code>Get-NetAdapter -Physical | Format-Table Name, InterfaceDescription, Status</code></pre>\n<p>If the result shows Ethernet or a VPN path, it doesn’t confirm Wi-Fi. On a personal device, unplug Ethernet and temporarily disconnect a personal VPN if it’s safe to do so. Repeat the TCP test, confirm the wireless <code>InterfaceAlias</code> and compare the reported <code>SourceAddress</code> with the Wi-Fi IPv4 address from <code>ipconfig</code>. Reconnect the VPN afterward. Leave managed VPN settings alone.</p>\n<p><code>-InterfaceAlias</code> isn’t an input to this TCP test. Microsoft documents <code>-ConstrainInterface</code> for <a href="https://learn.microsoft.com/en-us/powershell/module/nettcpip/test-netconnection?view=windowsserver2025-ps" target="_blank" rel="nofollow noopener">route diagnostics</a>, a separate mode that can’t be combined with <code>-Port</code>.</p>\n<ul>\n<li><strong><code>TcpTestSucceeded : True</code>:</strong> This PC reached at least one internet endpoint over IPv4. Interpret that success only for the adapter shown in <code>InterfaceAlias</code>.</li>\n<li><strong><code>TcpTestSucceeded : False</code>:</strong> This endpoint didn’t respond over that path. It could be blocked on a managed or captive network, so treat a failed test as a clue. On home Wi-Fi, compare another device or a wired connection. If normal browsing works, don’t troubleshoot based on a single failed TCP test. If it fails, compare the PC on a trusted phone hotspot that you’ve confirmed has mobile internet. Note that the hotspot test may use mobile data.</li>\n</ul>\n<div class="table-wrap" tabindex="0" role="region" aria-label="Compare home Wi-Fi and a trusted hotspot" style="overflow-x:auto"><table>\n<colgroup>\n<col style="width: 50%" />\n<col style="width: 50%" />\n</colgroup>\n<thead>\n<tr class="header">\n<th scope="col">What the comparison shows</th>\n<th scope="col">Where to look next</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>PC works on the hotspot; another device works on home Wi-Fi.</td>\n<td>Inspect the PC’s saved home network and DHCP lease. The PC can still connect on a different network.</td>\n</tr>\n<tr class="even">\n<td>PC fails on both, but other devices browse on those networks.</td>\n<td>Focus on the PC. Start with Get Help and check whether the issue affects every app or only the browser.</td>\n</tr>\n<tr class="odd">\n<td>Other devices also fail at home; the PC works on the hotspot.</td>\n<td>Test the main router over Ethernet before troubleshooting the PC further.</td>\n</tr>\n</tbody>\n</table></div>\n<h2 id="check-dns">3. Compare DNS without changing any settings</h2>\n<p>On your own home network, look up the same public name twice. The first <a href="https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup" target="_blank" rel="nofollow noopener"><code>nslookup</code></a> uses the default DNS server shown in its output. The second queries Cloudflare at <code>1.1.1.1</code> for that lookup only. Skip the second query on a managed network that requires its own DNS.</p>\n<pre><code>nslookup www.microsoft.com\nnslookup www.microsoft.com 1.1.1.1</code></pre>\n<p><strong>Example:</strong> The TCP test passes, the first lookup repeatedly reports <code>DNS request timed out</code>, and the second returns addresses. That points to the configured resolver or the path to it. Check the <code>Server</code> and <code>Address</code> lines before making a change; <code>Server: Unknown</code> alone isn’t a DNS failure if the requested name resolves.</p>\n<p>If the PC has an old manual DNS entry and your home network normally supplies DNS automatically, restore <strong>Automatic (DHCP)</strong> under <strong>DNS server assignment</strong> in the Wi-Fi network’s properties. Retest the first lookup. If several devices fail through the same router-provided resolver, check the router’s DNS settings or ask the provider before changing every device.</p>\n<p>If both queries resolve but only your browser fails, try another browser or app. A browser’s Secure DNS can use a different resolver from the one shown by the command. Extensions, proxies, or VPNs can also affect one app differently. Start by comparing browsers, rather than changing the router’s DNS for everyone. If the second lookup times out, the network may block direct public DNS; that result alone doesn’t justify changing the resolver.</p>\n<h2 id="all-devices-offline">If every device is offline, try Ethernet before calling the ISP</h2>\n<p>Plug a computer into a <strong>LAN</strong> port on the main router, switch Wi-Fi off on that computer, and try two websites. If they load, the router still has an internet path. Reconnect close to the main router and, if your router or app shows the connected mesh node, confirm you’re testing the main unit instead of the extender that keeps dropping.</p>\n<p>If Ethernet fails too, use mobile data to check the provider’s outage page. On your router, look for the Internet or WAN status, and check the WAN cable if you have a separate modem or fiber ONT. A private WAN address can be normal behind another router or on a provider’s shared network. A WAN status of disconnected, or no WAN address on a connection that normally has one, is stronger evidence.</p>\n<p>Restart the equipment using the provider’s instructions. With a separate modem and router, power on the modem first. <strong>Verify:</strong> Wait for the modem’s Online/Internet indicator to reach its normal steady state, as described by the provider, before powering the router back on. Once the router reports its WAN connection is up, retry the same two websites from Ethernet and Wi-Fi. If both connections still fail, give support the outage start time, the wired-test result, and the WAN status. Don’t factory-reset the equipment.</p>\n<h2 id="status-only">If websites work but Windows still says “No internet”</h2>\n<p>Check for a sign-in or terms page on hotel or public Wi-Fi. Use the network name and sign-in instructions provided by the venue. Otherwise, test another browser and a couple of unrelated sites; if they work, the warning may reflect a failed <a href="https://learn.microsoft.com/en-us/windows-server/networking/ncsi/ncsi-troubleshooting-guide" target="_blank" rel="nofollow noopener">Windows connectivity probe</a> instead of an outage.</p>\n<p>On a work or school PC, send the result to IT. Don’t disable the probe or bypass security controls to clear an icon. On a personal PC that fails on several known-good networks, use <strong>Get Help</strong> and the Windows network troubleshooter. Save <a href="https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows" target="_blank" rel="nofollow noopener">Network reset</a> for last. The Windows 11 path is <strong>Settings → Network &amp; internet → Advanced network settings → Network reset</strong>. It reinstalls network adapters and restores their defaults. Have the Wi-Fi password handy, and check what you need to reconnect a VPN or rebuild a virtual switch before proceeding. It doesn’t reset your router.</p>\n<p>Related guides: <a href="/find-router-ip/">Find your router’s IP address</a> · <a href="/howto/wifi-connected-no-internet-android-iphone/">Troubleshoot Wi-Fi on Android or iPhone</a>.</p>\n',
     'faqs': [('Why does my phone have internet when my Windows 11 PC doesn’t?', 'If mobile data is off and your phone can load two websites on the same Wi-Fi, the router’s internet connection is working for that phone. On the PC, check its Wi-Fi address and gateway first. If those are fine, check which adapter Windows used and whether DNS resolves.'), ('Does a 169.254 address mean my internet provider is down?', 'On a network that uses DHCP, a 169.254 IPv4 address usually points to a missing IPv4 lease on the local network. A home router can still give out local addresses during an ISP outage, and some networks can still carry IPv6 traffic despite an IPv4 problem. Rejoin Wi-Fi near the main router and compare the PC’s default gateway and address with another connected device.'), ('Will switching to 1.1.1.1 fix Wi-Fi with no internet?', 'It can help when the PC can reach an internet IP but its configured DNS resolver fails. Compare answers from both resolvers first. A different DNS server won’t give the PC a missing gateway, restore a lost broadband connection, or complete a hotel Wi-Fi sign-in.')],
     'bottom_line': 'Verify the local gateway before testing a public IP. A successful TCP test followed by repeated lookup failures makes DNS a good next check. One failed endpoint alone isn’t enough to call it an outage. If two devices and a wired connection all fail, check WAN status and give your provider those results.'},
    {
        "slug": "lpb-piso-wifi-10-0-0-1",
        "url": "/howto/lpb-piso-wifi-10-0-0-1/",
        "anchor_id": "lpb-piso-wifi-10-0-0-1",
        "featured": True,
        "badge": "Piso Wifi",
        "category": "Login & Access",
        "category_key": "login",
        "meta_title": 'LPB Piso Wifi 10.0.0.1: Admin Login, Pause Time & Portal Fix',
        "meta_desc": 'Find the LPB Piso Wifi customer portal, check Pause Time or voucher issues, and learn when to ask the operator instead of trying the admin login.',
        "headline": "LPB Piso Wifi 10.0.0.1: Admin Login, Pause Time & Portal Fix",
        "short_title": "LPB Piso Wifi 10.0.0.1",
        "excerpt": 'Find the LPB Piso Wifi customer portal, check Pause Time or voucher issues, and learn when to ask the operator instead of trying the admin login.',
        "date_published": "2026-12-09",
        "date_modified": '2026-12-18',
        "read_time": "6 min read",
        "tags": ["10.0.0.1", "LPB Piso Wifi", "Pause Time", "Captive Portal"],
        "image": None,
        "body_html": '<div class="answer-box"><p><strong>Quick answer:</strong> Join the Piso Wifi network named on the machine and open the sign-in prompt. If the operator lists <a href="/ip/10-0-0-1/">10.0.0.1</a>, enter it in the browser’s address bar. Buy or pause time on the customer portal. If the page shows an administrator login instead, stop and ask the operator.</p></div>\n<p>LPB is prepaid Wi-Fi software, so the portal controls your time as well as network access. The same private IP can open a completely different device on another network. Confirm the Wi-Fi name and the machine’s posted portal before buying time or entering a voucher.</p>\n<h2 id="customer-portal-vs-vendo-admin-know-which-url-you-need">Customer Portal vs. Vendo Admin: Know Which URL You Need</h2>\n<div class="table-wrap" tabindex="0" role="region" aria-label="Troubleshooting reference" style="overflow-x:auto"><table>\n<colgroup>\n<col style="width: 33%" />\n<col style="width: 33%" />\n<col style="width: 33%" />\n</colgroup>\n<thead>\n<tr class="header">\n<th scope="col">Who’s using it?</th>\n<th scope="col">Where to start</th>\n<th scope="col">What to expect</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>Customer buying time</td>\n<td>Join the posted Wi-Fi network and open its sign-in prompt or posted address.</td>\n<td>A customer page with the available payment options and any remaining time.</td>\n</tr>\n<tr class="even">\n<td>Returning customer</td>\n<td>Rejoin the same network, then open the same portal.</td>\n<td>A session balance or resume control if your machine and session support it.</td>\n</tr>\n<tr class="odd">\n<td>Owner managing their machine</td>\n<td>Use the management address in your installation notes or the official LPB dashboard for that installation.</td>\n<td>Admin sign-in and settings. Treat a public customer connection and the management interface as separate.</td>\n</tr>\n</tbody>\n</table></div>\n<p>If you just inserted a coin and the screen asks you to enter an administrator password, you’re not at the customer checkout. Go back to the posted instructions. Don’t enter your phone unlock code, email password, or router credentials in a Piso Wifi page.</p>\n<h2 id="how-to-use-10-0-0-1-for-pause-time-and-insert-coin-customers">How to Use <code>10.0.0.1</code> for Pause Time &amp; Insert Coin (Customers)</h2>\n<ol type="1">\n<li>Open Wi-Fi settings and choose the network name posted on the machine. If your phone opens a <strong>Sign in to network</strong> screen, try it first. If that screen doesn’t appear, type the posted portal address in the browser’s address bar. Open <code>http://10.0.0.1</code> only if the operator lists that address.</li>\n<li>Check the portal name and the available rate. If you see <strong>Insert Coin</strong> or a voucher option, follow the instructions for that unit. Wait for the portal to indicate that it’s ready before inserting coins.</li>\n<li>Confirm the balance or timer actually changed after payment. If it didn’t, note the machine, the time and the amount, and contact the operator before paying a second time. A blank page doesn’t tell you whether the machine credited the first payment.</li>\n<li>If <strong>Pause Time</strong> is available, tap it before leaving and wait for the portal to confirm the session paused. Rejoin the network and use the portal’s resume control when you return. <a href="https://www.lpbpisowifi.com/" target="_blank" rel="nofollow noopener">LPB describes pause and resume for its cloud session feature</a>; the availability and appearance can depend on the installation.</li>\n</ol>\n<p>If you can’t see your old balance, check that you joined the same network and are using the same device or voucher. A phone can present a different private Wi-Fi address over time, and different sessions can also expire or follow different rules. Leave the phone’s privacy settings alone; ask the operator to check the payment or balance. <strong>Don’t test a missing session by buying more time.</strong></p>\n<h2 id="how-to-log-in-at-10-0-0-1-admin-machine-owners">How to Log In at <code>10.0.0.1/admin</code> (Machine Owners)</h2>\n<p>This section is for owners and authorized operators. Use the management address and sign-in details from your own installation. Some older setups are documented with a local admin path, but the URL in a generic guide cannot verify what your installation uses. Check the unit’s assigned identity in LPB’s management dashboard or your distributor’s setup notes.</p>\n<ol type="1">\n<li>Connect from the management network as documented for your machine. Use a laptop you control, and stop if the page is for another device.</li>\n<li>Sign in with your own administrator account. Don’t use internet password lists as a recovery method. If a unit still uses its factory setup, confirm the appropriate onboarding procedure through your distributor and set a unique management password as directed.</li>\n<li>Check the model and software version before changing portal settings. Before any update or recovery action, record the current configuration and preserve whatever backup the installed version supports.</li>\n</ol>\n<h3 id="enabling-or-disabling-pause-time-in-lpb-admin">Enabling or Disabling Pause Time in LPB Admin</h3>\n<p>Confirm the pause option is supported for your version and payment mode. Use the official settings for your machine rather than an older screenshot that may show a different portal or menu order. After saving an authorized change, verify through the published customer page on your own unit that the expected button appears or disappears. Check both the action and its confirmation. If the page doesn’t update, confirm you edited the correct machine and portal before changing other settings.</p>\n<h2 id="why-10-0-0-1-wont-load-on-lpb-piso-wifi-client-vs-hardware-fixes">Why <code>10.0.0.1</code> Won’t Load on LPB Piso Wifi (Client vs. Hardware Fixes)</h2>\n<div class="table-wrap" tabindex="0" role="region" aria-label="Troubleshooting reference" style="overflow-x:auto"><table>\n<colgroup>\n<col style="width: 50%" />\n<col style="width: 50%" />\n</colgroup>\n<thead>\n<tr class="header">\n<th scope="col">What you see</th>\n<th scope="col">Check before changing anything</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>Phone shows no internet but stays on the Piso Wifi network.</td>\n<td>Try the normal Wi-Fi sign-in prompt. A local portal can load before you have paid internet access.</td>\n</tr>\n<tr class="even">\n<td>Browser shows search results or another router.</td>\n<td>Confirm the Wi-Fi name and type the machine’s posted address in the address bar. Do not enter credentials on the other page.</td>\n</tr>\n<tr class="odd">\n<td>Just one phone cannot see the portal.</td>\n<td>Compare with another phone on the same network. If the second phone works, focus on the first device rather than the machine.</td>\n</tr>\n<tr class="even">\n<td>No customer device connects, or none gets a local address.</td>\n<td>Customers should contact the operator. Operators can check power and Ethernet link indicators against their equipment manuals before restarting or changing settings.</td>\n</tr>\n</tbody>\n</table></div>\n<p>If a phone falls back to cellular during the test, briefly turn mobile data off and restore it afterward. For a numeric local address, you don’t need to change DNS or turn off Private DNS. Don’t force a redirect through an unrelated website or ignore an unexpected security warning.</p>\n<p>On your own unit, note what each device does: cannot join the network, joins without an address, or joins but cannot open the portal. Those observations help distinguish Wi-Fi or local addressing from the portal itself. An IP outside a familiar range does not by itself prove the hardware is broken; some installations use a different subnet. Check the expected network in your own configuration before changing equipment or storage.</p>\n<h2 id="wait-before-resetting-lpb-has-no-ldquo-router-reset-button-rdquo">Wait Before Resetting: LPB Has No “Router Reset Button”</h2>\n<p>An external access point’s reset button normally affects that access point, not the LPB account or billing software on a separate controller. Wiping a working AP may take customers offline and still leave the operator locked out. Treat each box and its settings separately.</p>\n<p>If you own the machine and can’t sign in, gather its software version, error message and your known-working setup notes. Keep any license and account details private. Ask your distributor or LPB support for the documented recovery procedure and check how to restore configuration and billing records before following any reset or reinstallation instructions.</p>\n',
        "faqs": [('What is the default admin login and password for LPB Piso Wifi 10.0.0.1?', 'Use the official onboarding instructions for your installed version or ask your distributor. The customer portal does not need an administrator password. On equipment you own, replace factory credentials during setup rather than relying on values from old tutorials.'), ("Why won't 10.0.0.1 open on my phone when connected to Piso Wifi?", 'Confirm the machine lists that address and your phone is still on its Wi-Fi. Try the network’s sign-in prompt, then the documented address. If a second device on that same Wi-Fi also fails, ask the operator to check the portal.'), ('Why did my Pause Time button or remaining minutes disappear?', 'It could be the session expired, the machine has different options, or the portal no longer recognizes your session. Rejoin the same network, check your voucher or session details, and ask the operator to verify your balance before paying again.'), ('Is 10.0.0.1 the same for customers and vendo owners?', 'Some installations use the same gateway address for different pages, but payment and management are separate. Use the posted customer portal for buying time and the operator’s documented sign-in only if you manage that machine.'), ('Can I reset LPB Piso Wifi by pressing a reset pinhole on the Wi-Fi antenna?', 'Resetting an external access point can wipe its own settings without recovering the LPB controller. Follow the distributor’s recovery procedure for the affected unit, and preserve any supported backups first.')],
        "bottom_line": 'Join the posted Wi-Fi network and use its own customer portal. Confirm that the portal shows the minutes you paid for before paying again. If you operate the unit, verify the management address and recovery steps for that installation instead of relying on an old password list or resetting a separate access point.',
    },
    {
        "slug": "install-wifi-extender",
        "url": "/howto/install-wifi-extender/",
        "anchor_id": "install-wifi-extender",
        "featured": True,
        "badge": "Wi-Fi Extenders",
        "category": "Wi-Fi & Mesh",
        "category_key": "wifi",
        "meta_title": "How to Install a WiFi Extender: A Step-by-Step Guide",
        "meta_desc": "Install a WiFi extender in minutes via app, browser (tplinkrepeater.net or mywifiext.net), or WPS. Fix placement dead zones, AP mode, and connection drops.",
        "headline": "How to Install a WiFi Extender: A Step-by-Step Guide",
        "short_title": "Install a WiFi Extender",
        "excerpt": "Pair your extender near the router, follow your model’s WPS order or setup wizard, then move it to an outlet where it still gets a good router signal.",
        "date_published": "2026-12-09",
        "date_modified": '2026-12-18',
        "read_time": "6 min read",
        "tags": ["Wi-Fi Extender", "WPS Setup", "AP Mode", "Dead Zones"],
        "image": "/images/howto/wifi-extender-initial-setup-near-router.webp",
        "body_html": INSTALL_WIFI_EXTENDER_BODY,
        "faqs": [('What is a Wi-Fi extender and how does it work?',
                  'A Wi-Fi extender receives the existing wireless signal from your main router and rebroadcasts '
                  'it to rooms with weak coverage. Placing it roughly halfway between your router and the dead '
                  'zone extends usable Wi-Fi range without pulling new Ethernet cables through walls.'),
                 ('Can a Wi-Fi extender increase my internet speed?',
                  'An extender can improve the speed you actually get in a weak room, but it can’t raise the '
                  'speed of the connection feeding it. A wireless relay can cost airtime, particularly when both '
                  'hops share a channel. A wired access point skips the relay; its Ethernet port and Wi-Fi link '
                  'still matter.'),
                 ('Do I set up a Wi-Fi extender near the router or in the dead zone?',
                  'Pair in the same room as the router. After pairing, move the extender toward the weak room, '
                  'but keep it within good range of the router. Confirm the router-link indicator using your '
                  'model’s LED chart and test from the room you want to cover.'),
                 ("Why won't tplinkrepeater.net or mywifiext.net load?",
                  'During setup, join the extender’s documented setup network and enter its local address. After '
                  'pairing, some models still accept the hostname. If it fails, find the extender’s current IP '
                  'in your router’s connected-device list.'),
                 ('Should a Wi-Fi extender have the same name as my router?',
                  'Use a separate name during setup if you want to tell the two connections apart. A shared name '
                  'is convenient later, but doesn’t guarantee roaming. For coordinated roaming, confirm that '
                  'both devices support the same mesh system on their current firmware.')],
        "bottom_line": 'Start near your router, then choose an outlet that still gets a good signal. Check the LED meaning in your model’s manual. If you have Ethernet back to the router and your extender supports Access Point mode, wired mode avoids the wireless relay hop.',
    },
    {
        "slug": "access-my-router-settings-page",
        "url": "/howto/access-my-router-settings-page/",
        "anchor_id": "access-router-settings",
        "featured": True,
        "badge": "Featured Guide",
        "category": "Login & Access",
        "category_key": "login",
        "meta_title": "How Do I Access My Router Settings Page? — Login & Fixes",
        "meta_desc": "Access your router settings page by connecting to your home network and opening its management address. Find your router IP, sign in, and fix common login issues.",
        "headline": "How Do I Access My Router Settings Page?",
        "short_title": "Access Router Settings Page",
        "excerpt": "Connect to your home Wi-Fi or LAN, enter your router management IP (192.168.1.1, 192.168.0.1, or 10.0.0.1), find credentials on your label, and resolve rejected logins.",
        "date_published": "2026-11-12",
        "date_modified": '2026-12-18',
        "read_time": "6 min read",
        "tags": ["192.168.1.1", "192.168.0.1", "Admin Panel", "Login Fixes"],
        "image": "/images/howto/access-router-settings-page-steps.webp",
        "body_html": ACCESS_SETTINGS_BODY,
        "faqs": [('What is the most common router settings-page address?',
                  'The most common addresses are 192.168.1.1 and 192.168.0.1. Some routers and gateways use '
                  'different addresses, such as 10.0.0.1 or 192.168.1.254.'),
                 ('Do I need internet access to open router settings?',
                  'A supported local web interface can work even when your internet service is down. Your phone '
                  'or computer still needs a working connection to the router, and the model must allow local '
                  'web access. Some provider apps or cloud-managed systems may require internet for their own '
                  'sign-in.'),
                 ('What username and password should I use?',
                  'Use the current administrator password for this router and enter a username only if the model '
                  'asks for one. A label that shows only a Wi-Fi key does not supply the administrator '
                  'password.'),
                 ('Why can I connect to Wi-Fi but not open the router page?',
                  'You may be using the wrong management address, connected to a different device, or using a '
                  'browser setting that blocks the local address. Confirm the gateway address and try a direct '
                  'Ethernet connection.'),
                 ('Can I access router settings from my phone?',
                  "Yes. Connect your phone to the router's Wi-Fi network, open a browser, and enter the router's "
                  'management address in the address bar.'),
                 ('Is the router settings page safe to use?',
                  'Use a trusted local connection and a strong, unique admin password. Check that the page '
                  'belongs to your router before signing in. Stop if the page looks unfamiliar or the browser '
                  'shows an unexpected security warning, and verify the address and any certificate instructions '
                  'with the manufacturer.')],
        "bottom_line": 'Find the address for the device you intend to manage, then check the screen before signing in. If the login page opens but rejects your password, the connection is no longer the first thing to troubleshoot; check the current admin credential and the manufacturer’s recovery options.',
    },
    {
        "slug": "why-is-192-168-1-1-not-working",
        "url": "/howto/why-is-192-168-1-1-not-working/",
        "anchor_id": "192-168-1-1-not-working",
        "featured": False,
        "badge": "Troubleshooting",
        "category": "Login & Access",
        "category_key": "login",
        "meta_title": "Why Is 192.168.1.1 Not Working? — Browser Fixes",
        "meta_desc": "If 192.168.1.1 is not working in your browser, check your network connection, router address, browser settings, VPN, and administrator login. Fix it step by step.",
        "headline": "Why Is 192.168.1.1 Not Working in My Browser?",
        "short_title": "192.168.1.1 Not Working",
        "excerpt": "Resolve 192.168.1.1 timeouts and site-unreachable errors by checking your local Wi-Fi or Ethernet link, gateway address, VPN, proxy, private DNS, and router status lights.",
        "date_published": "2026-11-12",
        "date_modified": '2026-12-18',
        "read_time": "6 min read",
        "tags": ["192.168.1.1", "Browser Fixes", "VPN / Proxy", "Gateway"],
        "image": "/images/howto/access-router-settings-page-steps.webp",
        "body_html": WHY_192_168_1_1_NOT_WORKING_BODY,
        "faqs": [['Why is 192.168.1.1 not opening?',
                  'Your device may not be connected to the router, the router may use a different address, or '
                  'a VPN, proxy, or browser setting may be blocking access. Start by confirming the '
                  'connection and gateway address.'],
                 ['Is 192.168.1.1 the same for every router?',
                  'No. Many routers use 192.168.1.1, but others use 192.168.0.1, 10.0.0.1, 192.168.1.254, or '
                  'another address.'],
                 ['Can I open 192.168.1.1 without Wi-Fi?',
                  "You need a connection to the router's local network. Use Wi-Fi or an Ethernet cable. "
                  'Mobile data will not open a local router page.'],
                 ['Why does 192.168.1.1 say “site can’t be reached”?',
                  'The browser couldn’t load a page at that address. Verify the gateway, try a second device '
                  'on your main network, and confirm the right router. A timeout doesn’t show whether the '
                  'address is wrong or the page simply didn’t answer.'],
                 ['Does 192.168.1.1 require internet?',
                  'No. You can open the router settings page from the local network even if the internet '
                  'service is temporarily unavailable.'],
                 ['What should I do if the login page opens but my password fails?',
                  'Use the administrator password, not the Wi-Fi password. If you changed the password '
                  'previously, use the current custom password.']],
        "bottom_line": 'Start with the active connection’s gateway instead of guessing addresses. Confirm the expected login screen before entering a password. If the verified address still fails on Wi-Fi and direct Ethernet, check the model’s support instructions before changing settings or resetting it.',
    },
    {
        "slug": "why-cant-i-access-my-bt-hub-manager",
        "url": "/howto/why-cant-i-access-my-bt-hub-manager/",
        "anchor_id": "bt-hub-manager-fixes",
        "featured": False,
        "badge": "ISP Hub Fixes",
        "category": "Login & Access",
        "category_key": "login",
        "meta_title": 'Why Can’t I Access My BT Hub Manager?',
        "meta_desc": "Can't open BT Hub Manager? Check the Hub's network and address, verify browser warnings, and find the right admin password or recovery option for your model.",
        "headline": "Why Can’t I Access My BT Hub Manager?",
        "short_title": "BT Hub Manager Fixes",
        "excerpt": "Can't open BT Hub Manager? Check the Hub's network and address, verify browser warnings, and find the right admin password or recovery option for your model.",
        "date_published": "2026-11-12",
        "date_modified": '2026-12-18',
        "read_time": "6 min read",
        "tags": ["192.168.1.254", "BT Hub Manager", "bthomehub.home", "HTTPS"],
        "image": "/images/howto/bt-hub-manager-192-168-1-254-access-guide.webp",
        "body_html": '<div class="answer-box"><p><strong>Quick answer:</strong> Connect to your BT Hub’s Wi-Fi or a LAN port and type <a href="/ip/192-168-1-254/">192.168.1.254</a> into the browser address bar. Confirm the BT Hub Manager page appears before entering the admin password. If you see another router’s login or a security warning you can’t verify, stop and check the connection.</p></div>\n<p><a href="https://www.bt.com/help/broadband/learn-about-broadband/learn-about-the-bt-hub-manager" target="_blank" rel="nofollow noopener">BT’s Hub Manager guide</a> also lists <code>http://bthomehub.home</code>. Try the connection and address checks before resetting your Hub.</p>\n<figure class="guide-figure">\n<img src="/images/howto/bt-hub-manager-192-168-1-254-access-guide.webp" width="1200" height="675" fetchpriority="high" alt="BT Hub Manager access diagram showing a BT Hub connected to a laptop opening 192.168.1.254 or bthomehub.home alongside the pull-out rear Settings Card listing the Hub Admin Password">\n<figcaption>\nConnect locally to your BT Hub to reach 192.168.1.254 or bthomehub.home, and locate the Hub Admin Password on the pull-out rear Settings Card.\n</figcaption>\n</figure>\n<h2 id="quick-answer">Quick Answer</h2>\n<div class="table-wrap" tabindex="0" role="region" aria-label="Troubleshooting reference" style="overflow-x:auto"><table>\n<colgroup>\n<col style="width: 50%" />\n<col style="width: 50%" />\n</colgroup>\n<thead>\n<tr class="header">\n<th scope="col">Likely cause</th>\n<th scope="col">What to do</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>Not connected to the BT Hub</td>\n<td>Connect to the Hub’s Wi-Fi or use an Ethernet cable</td>\n</tr>\n<tr class="even">\n<td>Browser shows a security warning</td>\n<td>Stop before entering credentials; verify the address and your local connection</td>\n</tr>\n<tr class="odd">\n<td>VPN or proxy is active</td>\n<td>Try a second device on the Hub; leave managed settings alone</td>\n</tr>\n<tr class="even">\n<td>Wrong address entered</td>\n<td>Use <a href="/ip/192-168-1-254/"><code>192.168.1.254</code></a> or <code>bthomehub.home</code></td>\n</tr>\n<tr class="odd">\n<td>Admin password rejected</td>\n<td>Use the current admin password, not the Wi-Fi password</td>\n</tr>\n<tr class="even">\n<td>Hub is unresponsive</td>\n<td>Restart the Hub</td>\n</tr>\n</tbody>\n</table></div>\n<p>BT Hub Manager is a local management page. It must be opened from a device connected to the Hub’s network, not through mobile data.</p>\n<h2 id="bt-hub-manager-login-details">BT Hub Manager Login Details</h2>\n<div class="table-wrap" tabindex="0" role="region" aria-label="Troubleshooting reference" style="overflow-x:auto"><table>\n<colgroup>\n<col style="width: 50%" />\n<col style="width: 50%" />\n</colgroup>\n<thead>\n<tr class="header">\n<th scope="col">Setting</th>\n<th scope="col">What to use</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>Hub Manager address</td>\n<td><a href="/ip/192-168-1-254/"><code>192.168.1.254</code></a></td>\n</tr>\n<tr class="even">\n<td>Alternative address</td>\n<td><code>http://bthomehub.home</code></td>\n</tr>\n<tr class="odd">\n<td>Confirm before sign-in</td>\n<td>The page should show your BT Hub, not a public login or a different router</td>\n</tr>\n<tr class="even">\n<td>Admin password location</td>\n<td>Hub settings card on the back of the Hub</td>\n</tr>\n<tr class="odd">\n<td>Wi-Fi password</td>\n<td>Separate from the Hub admin password</td>\n</tr>\n<tr class="even">\n<td>Custom admin password</td>\n<td>Use the password you created, if changed</td>\n</tr>\n</tbody>\n</table></div>\n<p>The Hub admin password protects settings. On supported models the original is on the Hub settings card; if you changed it, use the current admin password.</p>\n<h2 id="step-by-step-open-bt-hub-manager">Step-by-Step: Open BT Hub Manager</h2>\n<h3 id="connect-to-the-bt-hub">1. Connect to the BT Hub</h3>\n<p>Connect your phone, tablet, or computer to the BT Hub’s Wi-Fi network. For a more reliable test, connect a computer directly to one of the Hub’s Ethernet ports.</p>\n<p>Hub Manager is local. If your phone switches to cellular because Wi-Fi has no internet, briefly turn mobile data off and check that you’re still joined to the Hub. On a computer using Ethernet, turn Wi-Fi off briefly to confirm the wired path, then restore it after testing.</p>\n<h3 id="open-the-hub-manager-address">2. Open the Hub Manager address</h3>\n<p>In a new browser tab, enter <code>192.168.1.254</code>. You can also use <code>http://bthomehub.home</code>. Type the address directly into the browser’s address bar, not into a search engine.</p>\n<h3 id="verify-an-unexpected-browser-warning">3. Verify an unexpected browser warning</h3>\n<p>Stop before entering credentials. Confirm the address in BT’s instructions for your exact Hub and make sure you’re connected to your own network. Ask BT support if you can’t verify the warning.</p>\n<h3 id="enter-the-admin-password">4. Enter the admin password</h3>\n<p>When prompted, enter the Hub admin password:</p>\n<ul>\n<li>If you have not changed it, use the password on the Hub settings card on the back of the Hub.</li>\n<li>If you changed it previously, use your current custom admin password.</li>\n<li>Do not use the Wi-Fi password unless it is the same password you deliberately set for Hub Manager.</li>\n</ul>\n<h2 id="if-the-page-will-not-open">If the Page Will Not Open</h2>\n<h3 id="confirm-the-connection">1. Confirm the connection</h3>\n<p>Make sure you are connected to the correct BT Hub. If you have a mesh system, extender, powerline adapter, or another router, you may be connected to a different network device.</p>\n<p>Use an Ethernet cable directly to the BT Hub when possible. This removes Wi-Fi signal issues from the troubleshooting process.</p>\n<h3 id="try-the-alternative-address">2. Try the alternative address</h3>\n<p>If <code>192.168.1.254</code> does not open, try <code>http://bthomehub.home</code>. This is an alternative way to reach Hub Manager.</p>\n<h3 id="check-the-address-carefully">3. Check the address carefully</h3>\n<p>Enter the address directly in the browser’s address bar rather than searching for it.</p>\n<p>Use this address</p>\n<ul>\n<li><code>http://192.168.1.254</code></li>\n<li><code>http://bthomehub.home</code></li>\n</ul>\n<p>Avoid incorrect entries</p>\n<ul>\n<li><code>192.168.l.254</code></li>\n<li><code>192.168.1.254.com</code></li>\n<li><code>192.168.1.254 router login</code></li>\n<li><code>192.168.1.254/admin</code> when you only want the main Hub Manager page</li>\n</ul>\n<h3 id="disconnect-vpn-and-proxy">4. Disconnect VPN and proxy</h3>\n<p>If a personal VPN changes your network path, compare a second device first. You can briefly disconnect your own personal VPN if it is safe to do so, test the local page, then reconnect it. Don’t disable a corporate VPN or proxy; use your own device on the Hub’s Wi-Fi or ask IT.</p>\n<h3 id="try-another-browser-or-device">5. Try another browser or device</h3>\n<p>Test the same address in another browser or on a second device connected to the same BT Hub. If one opens Hub Manager, the Hub is reachable on that network; focus on which network or browser the first device was using. If both fail, try the wired test before interrupting everyone with a restart.</p>\n<h3 id="restart-the-hub">6. Restart the Hub</h3>\n<p>Restart the Hub using BT’s instructions for your model. This interrupts internet access for other people using it. When the lights return to their normal state, confirm your device has rejoined the Hub and try <code>192.168.1.254</code> again.</p>\n<p>A restart preserves your Hub settings. Do not confuse it with a factory reset.</p>\n<h2 id="if-the-admin-password-is-rejected">If the Admin Password Is Rejected</h2>\n<h3 id="check-the-correct-password-field">Check the correct password field</h3>\n<p>Look for the <strong>admin password</strong>, not the Wi-Fi password. The admin password opens Hub Manager settings; the Wi-Fi password connects devices to the wireless network.</p>\n<h3 id="check-the-hub-model">Check the Hub model</h3>\n<p>The location varies by model. <a href="https://www.bt.com/help/broadband/manage-service/where-do-i-find-the-default-admin-password-for-my-bt-hub-" target="_blank" rel="nofollow noopener">BT’s settings-card guide</a> identifies what to look for; our <a href="/isp/bt-smart-hub-manager-login-admin-access/">BT Smart Hub Gateway Portal guide</a> has related model notes.</p>\n<div class="table-wrap" tabindex="0" role="region" aria-label="Troubleshooting reference" style="overflow-x:auto"><table>\n<thead>\n<tr class="header">\n<th scope="col">Hub model</th>\n<th scope="col">Default admin password location</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>BT Smart Hub 3</td>\n<td>Hub settings card</td>\n</tr>\n<tr class="even">\n<td>BT Smart Hub 2</td>\n<td>Hub settings card on the back</td>\n</tr>\n<tr class="odd">\n<td>BT Smart Hub</td>\n<td>Hub settings card on the back</td>\n</tr>\n<tr class="even">\n<td>BT Home Hub 4 or Hub 5</td>\n<td>Hub settings card or label on the base</td>\n</tr>\n<tr class="odd">\n<td>BT Home Hub 3</td>\n<td>Hub settings card or label on the base</td>\n</tr>\n</tbody>\n</table></div>\n<h3 id="consider-whether-the-password-was-changed">Consider whether the password was changed</h3>\n<p>If you previously changed the admin password, the original password on the settings card will no longer work. Use the current password instead.</p>\n<h3 id="use-the-password-reset-option-if-available">Use the password-reset option if available</h3>\n<p>If you cannot remember the changed admin password, check <a href="https://www.bt.com/help/broadband/fix-a-problem/log-in-issues/i-can-t-log-in-to-bt-hub-manager/how-can-i-set-up-or-change-the-admin-password-on-my-bt-hub-" target="_blank" rel="nofollow noopener">BT’s password recovery guidance</a> for your exact model. A supported admin-password recovery can preserve other settings. If BT’s instructions conflict for your unit, ask BT before attempting an override or a reset.</p>\n<h2 id="why-you-may-reach-a-different-router-page">Why You May Reach a Different Router Page</h2>\n<p>If you have another router, mesh system, or extender, your device may be connected to a network that uses a different gateway address. In that case, <code>192.168.1.254</code> may not be the address of the device you are trying to manage. Use your device’s <a href="/find-router-ip/">gateway address</a> to see which router is handling your connection. If the gateway opens another router, don’t treat it as the BT Hub. Connect directly to the Hub and retry its documented address. The gateway of your current network identifies its router; it does not list every device you can manage.</p>\n<h2 id="when-to-factory-reset-the-bt-hub">When to Factory Reset the BT Hub</h2>\n<p>Do not factory reset the Hub as the first fix. Before resetting:</p>\n<ul>\n<li>Confirm you are connected to the BT Hub.</li>\n<li>Try <code>192.168.1.254</code> and <code>bthomehub.home</code>.</li>\n<li>Compare a second device on the same Hub without changing managed settings.</li>\n<li>Try another browser or device.</li>\n<li>Restart the Hub.</li>\n<li>Check the correct admin password.</li>\n</ul>\n<p>A factory reset can remove custom Hub settings, including Wi-Fi names, passwords, and other configuration. Record anything you need before resetting, and follow the reset instructions for your exact Hub model (<a href="/howto/30-second-hard-factory-reset/">review safe reset practices</a>).</p>\n<h2 id="common-mistakes">Common Mistakes</h2>\n<ul>\n<li>Using mobile data instead of connecting to the BT Hub.</li>\n<li>Assuming the Wi-Fi password is the Hub admin password.</li>\n<li>Entering credentials after an unexpected browser warning or on an unfamiliar sign-in page.</li>\n<li>Trying <code>192.168.1.1</code> when the BT Hub uses <code>192.168.1.254</code>.</li>\n<li>Assuming results through a different router, VPN, or proxy reflect the direct connection to the Hub.</li>\n<li>Factory resetting before trying the simpler access fixes.</li>\n</ul>\n',
        "faqs": [('What is the BT Hub Manager address?', 'The standard address is 192.168.1.254. You can also use http://bthomehub.home.'), ('Why does my browser say the BT Hub connection is not private?', 'An unexpected browser warning means you should stop before entering credentials. Confirm the address and connection instructions for your exact BT Hub, or contact BT support.'), ('What is the default BT Hub admin password?', 'It is printed on the Hub settings card on the back of the Hub, unless you changed it. The location can vary slightly by Hub model.'), ('Is the BT Hub admin password the same as the Wi-Fi password?', 'No. The admin password opens Hub Manager settings; the Wi-Fi password connects devices to the wireless network.'), ('Can I access BT Hub Manager from outside my home?', "No. Hub Manager is a local management interface and must be accessed from a device connected to the Hub's network."), ('Should I reset my BT Hub if 192.168.1.254 does not work?', 'Not immediately. Check the connection and address, then compare another device on the same Hub. If both fail, test over Ethernet and consider a restart. If the page opens but rejects the password, follow the model’s password recovery instead.')],
        "bottom_line": 'Connect to your BT Hub and confirm that 192.168.1.254 or http://bthomehub.home opens the expected Hub Manager page. Leave credentials blank if a warning or the page can’t be verified. If two directly connected devices can’t open it, try Ethernet before a restart. If the expected page loads but rejects the admin password, use BT’s recovery instructions for your model.',
    },
    {
        "slug": "change-tenda-wifi-password-without-previous-password",
        "url": "/howto/change-tenda-wifi-password-without-previous-password/",
        "anchor_id": "tenda-wifi-password-reset",
        "featured": False,
        "badge": "Tenda Recovery",
        "category": "Wi-Fi & Mesh",
        "category_key": "wifi",
        "meta_title": 'Change a Tenda Wi-Fi Password Without the Old One',
        "meta_desc": 'Find a saved Tenda Wi-Fi password or set a new one with router admin access. If you forgot the admin password, check your model’s steps before a reset.',
        "headline": "Change a Tenda Wi-Fi Password Without the Old One",
        "short_title": "Change Tenda WiFi Password",
        "excerpt": "Find a saved Wi-Fi password, change it with router admin access, or check your exact Tenda model’s recovery options before resetting.",
        "date_published": "2026-11-12",
        "date_modified": '2026-12-18',
        "read_time": "4 min read",
        "tags": ["Tenda", "Wi-Fi Password", "192.168.0.1", "Factory Reset"],
        "image": "/og-image.png",
        "body_html": '<div class="answer-box"><p><strong>Quick answer:</strong> If you can sign in as administrator, you can set a new Tenda Wi-Fi password without the old Wi-Fi password. If you only want to connect one more device, check a phone or computer that already saved the network first. A factory reset is for when the documented recovery options don’t work.</p></div>\n<h2 id="quick-answer">Quick Answer</h2>\n<div class="table-wrap" tabindex="0" role="region" aria-label="Password problems and next steps" style="overflow-x:auto"><table>\n<colgroup>\n<col style="width: 50%" />\n<col style="width: 50%" />\n</colgroup>\n<thead>\n<tr class="header">\n<th scope="col">Your situation</th>\n<th scope="col">What to try first</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>Need to connect another device</td>\n<td>Look up the saved Wi-Fi password on a device you own.</td>\n</tr>\n<tr class="even">\n<td>Can sign in to the router</td>\n<td>Open Wi-Fi settings and set a new password.</td>\n</tr>\n<tr class="odd">\n<td>Forgot the router admin password</td>\n<td>Check the recovery instructions for your exact model before resetting.</td>\n</tr>\n<tr class="even">\n<td>Can’t open the settings page at all</td>\n<td>Check the connection and router address first. You haven’t reached the password step.</td>\n</tr>\n</tbody>\n</table></div>\n<h2 id="before-you-start">Which Password Do You Need?</h2>\n<p>The <strong>Wi-Fi password</strong> joins devices to the network. The <strong>router administrator password</strong> opens the router settings. Your Tenda WiFi app account password signs you in to the app; it may be different from both. An app screen that asks you to enter the existing management password is a password-change screen, not proof the app can recover a forgotten one.</p>\n<h2 id="option-1-use-the-tenda-wifi-app">Find a Saved Wi-Fi Password</h2>\n<p>On your own iPhone running iOS 16 or later, open <strong>Settings → Wi-Fi</strong>. Tap the <strong>info button</strong> next to your network, tap <strong>Password</strong>, then use Face ID, Touch ID or your passcode. Confirm the network name before copying the password. Your phone may have saved both the main and guest networks. A saved password may be out of date if someone changed it. See <a href="https://support.apple.com/en-us/104961" target="_blank" rel="nofollow noopener">Apple’s steps for saved Wi-Fi passwords</a>.</p>\n<h2 id="option-3-change-the-wi-fi-password-while-connected">Change the Wi-Fi Password if You Can Sign In</h2>\n<ol type="1">\n<li>Connect to your router’s main network. If you can’t join Wi-Fi, connect a computer to a LAN port by Ethernet.</li>\n<li>Open the management address documented for your model. Some Tenda routers use <code>tendawifi.com</code> or <a href="/ip/192-168-0-1/">192.168.0.1</a>; if the address has changed, <a href="/find-router-ip/">check your device’s gateway address</a>.</li>\n<li>Sign in as administrator and open the wireless settings. Look for <strong>WiFi Settings</strong> or <strong>WiFi Name &amp; Password</strong>, depending on the model.</li>\n<li>Check which network you’re editing before saving. If you only mean to change the main Wi-Fi password, leave the guest network alone. Tell anyone using the main network that they’ll need the new password.</li>\n<li>Save a new, unique Wi-Fi password and reconnect one phone or laptop first. Open a website to confirm it has internet again, then reconnect the other devices. If one keeps trying the old password, forget that network on that device and join it again.</li>\n</ol>\n<p>For example, Tenda’s <a href="https://www.tendacn.com/prod/api/download/4408#page=2" target="_blank" rel="nofollow noopener">RX9/TX9 quick-start guide</a> lists <strong>WiFi Settings → WiFi Name &amp; Password</strong>. Use your manual for a different router or hardware revision.</p>\n<h2 id="option-2-use-forgot-password-in-the-web-login">If You Forgot the Router Administrator Password</h2>\n<p>Find the model and hardware revision on the label, then look it up in the <a href="https://globalsite.tendacn.com/website/service/download" target="_blank" rel="nofollow noopener">Tenda Download Center</a>. Use app or browser recovery only if the manual documents that option for your model. If the recovery instructions require physical access or a reset, don’t assume changing the app account password will also change the router password. Being connected to Wi-Fi does not give you administrator access.</p>\n<h2 id="if-you-cannot-access-the-router-at-all">If the Router Page Won’t Open</h2>\n<p>Check that you’re on the main network or connected by Ethernet, then confirm the address and protocol in your model’s documentation. If an unexpected login or certificate warning appears, stop and verify the address before entering any password. A page that won’t open doesn’t mean the router needs a reset. For an Ethernet test, briefly turn off Wi-Fi on that computer and check that the browser opens the expected Tenda login. If the reported gateway opens your ISP’s router instead, reconnect directly to the Tenda and follow its manual for the current mode. The main network gateway isn’t always the Tenda’s management address.</p>\n<h2 id="option-4-factory-reset-the-tenda-router">Factory Reset Only as a Last Resort</h2>\n<p>A reset erases custom settings and can take the household offline until setup is complete. If your provider supplied the router, contact it first. Before resetting your own router, make sure you have any internet setup details you’ll need and follow the exact model manual for the reset button, timing and indicator lights. If your service needs settings such as a PPPoE login or VLAN tag, confirm you can restore them before you proceed. Keep a second way to read the setup instructions if home internet goes down.</p>\n<h2 id="set-a-new-wi-fi-password-after-reset">Reconnect After a Reset</h2>\n<p>Use the initial setup procedure for your model to restore internet access and set separate administrator and Wi-Fi passwords. Confirm one device can connect and get online before reconnecting everything else. If the device can join Wi-Fi but can’t browse, check whether the router’s internet connection needs to be set up before changing the new Wi-Fi key again.</p>\n<h2 id="create-a-strong-new-password">Choose a Unique Password</h2>\n<p>Use a long password you don’t use for any other account. Store the router administrator and Wi-Fi passwords separately so you know which one to use next time.</p>\n<h2 id="common-mistakes">Before You Reach for Reset</h2>\n<p>If another device still has a working saved Wi-Fi password, try that first. If you can already open router settings, change the Wi-Fi password there; there is no need to reset the whole router.</p>\n',
        "faqs": [('Can I change my Tenda Wi-Fi password without the old password?', 'Yes. If you can sign in to the router as administrator, you can set a new Wi-Fi password without entering the old Wi-Fi password.'), ('Does resetting a Tenda router delete the Wi-Fi password?', 'Yes. A factory reset restores default settings, so your previous custom Wi-Fi name and password are removed. You will need to set up the router again.'), ('What is the default Tenda router login?', 'Check your exact model’s label or manual for first-time setup. If an administrator password was set during setup, use that password.'), ('What is the Tenda router management address?', 'Use the address and protocol in your model’s manual, or check your device’s active gateway if the address was changed.'), ('Will changing the Wi-Fi password disconnect my devices?', 'Yes. Devices connected to the old Wi-Fi password will disconnect and must reconnect using the new password.'), ('Can I recover the administrator password through the Tenda WiFi app?', 'Use the app only if your model’s manual documents a forgotten-password recovery flow. If the screen asks for the current management password, that’s a change form and won’t help if you’ve forgotten it.')],
        "bottom_line": 'If you only need to join your Wi-Fi, check a device that already saved the password. To change the password, sign in as administrator. If you are locked out, check your exact model’s recovery instructions before resetting.',
    },
    {
        "slug": "change-wifi-password",
        "url": "/howto/change-wifi-password/",
        "anchor_id": "change-wifi",
        "featured": False,
        "badge": "Wi-Fi Security",
        "category": "Wi-Fi & Mesh",
        "category_key": "wifi",
        "meta_title": 'How to Change Your Wi-Fi Name (SSID) & Password',
        "meta_desc": 'Change your Wi-Fi name or password in your router app or settings page. Reconnect your devices, keep the admin password separate, and use guest Wi-Fi.',
        "headline": 'How to Change Your Wi-Fi Name (SSID) & Password',
        "short_title": "Change Wi-Fi Password",
        "excerpt": 'Change your main or guest Wi-Fi credentials without changing your router’s admin password, then reconnect one device at a time.',
        "date_published": "2026-02-15",
        "date_modified": '2026-12-18',
        "read_time": "4 min read",
        "tags": ["SSID", "WPA3-Personal", "Wi-Fi Password"],
        "body_html": """
<p style="font-size:1.075rem;color:var(--text-secondary);line-height:1.75;">Open your router or internet provider’s app, or sign in to the router’s local settings page. Under <strong>Wi-Fi</strong> or <strong>Wireless</strong>, choose the network you want to change, enter the new password, and save. Devices using that network will need the new password. Changing Wi-Fi credentials does not change your router’s admin login.</p>
<h2 id="step-by-step-ssid-and-passphrase-update">Step-by-Step SSID &amp; Passphrase Update</h2>
<ol type="1">
<li><strong>Choose the right network.</strong> Decide whether you’re updating the main Wi-Fi, the guest network or a separately named band. If you’re only changing the password, leave <strong>Network Name (SSID)</strong> alone. Renaming it causes devices to look for a new network as well as requiring them to authenticate.</li>
<li><strong>Open the router settings.</strong> For equipment managed through an app, start there. For a browser-managed router, connect to the main network or plug into one of the router’s LAN ports and open the address it actually uses. <a href="/howto/access-my-router-settings-page/">Find your router’s management address</a> rather than assuming it’s <a href="/ip/192-168-1-1/">192.168.1.1</a>. Confirm the expected router screen before entering credentials.</li>
<li><strong>Sign in as the administrator.</strong> Use the admin password you set or the individual setup instructions supplied with your equipment. The label may list multiple passwords; look for the one specifically for management. If you don’t have it, use the manufacturer or provider’s recovery instructions instead of guessing or resetting the router first.</li>
<li><strong>Find the wireless password field.</strong> Go to the settings for the network name you chose in step one. Depending on your equipment, the setting may be called <strong>Wi-Fi Password</strong>, <strong>Passphrase</strong> or <strong>Network Key</strong>. Don’t change the Internet/WAN login or the password under <strong>Administration</strong>.</li>
<li><strong>Keep the security mode unless you have a reason to change it.</strong> If it already uses supported WPA2-AES or WPA3 settings, changing only the passphrase is easier to verify. If you are upgrading, use WPA3-Personal where all devices support it, the WPA2/WPA3 transition mode when appropriate, or WPA2-Personal with AES for compatible older devices. Avoid WEP, TKIP and open security on a private home network. <a href="https://support.apple.com/en-us/102766#security" target="_blank" rel="nofollow noopener">Apple’s router guidance</a> explains the compatibility trade-offs. A device that struggles after a security-mode change may need a compatible mode rather than a different password.</li>
<li><strong>Enter a long, unique passphrase and save.</strong> Use a password manager or choose a passphrase you don’t reuse. Store it securely before you apply the setting. If the router’s minimum rules reject it, check the message for permitted length and characters. Applying changes over Wi-Fi may disconnect the device you’re using; a wired LAN connection helps maintain access, although the router might still restart.</li>
<li><strong>Test one device first.</strong> Rejoin the intended network on your phone or laptop with the new password. Check that it really is on Wi-Fi rather than falling back to mobile data, then open a site. If it keeps trying the old credentials, use <strong>Forget This Network</strong> or the equivalent, select the network again and enter the new passphrase. Once that works, reconnect everything else.</li>
</ol>
<div class="table-wrap" style="overflow-x:auto"><table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th>Router setup</th>
<th>Where to look</th>
<th>What to check before saving</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Browser-managed router</td>
<td><strong>Wi-Fi</strong> or <strong>Wireless</strong> in the local settings. On the Archer AXE75 example in <a href="https://www.tp-link.com/us/support/faq/1217/" target="_blank" rel="nofollow noopener">TP-Link’s guide</a>, choose the wireless settings for the corresponding band.</td>
<td>The SSID shown is the one your devices actually use.</td>
</tr>
<tr class="even">
<td>App-managed router or mesh</td>
<td>Open the manufacturer or provider app and select the home network. Google Nest Wifi and Google Wifi use the Wi-Fi network settings in Google Home.</td>
<td>You’ve selected the right home/network and are editing Wi-Fi, not your app account password.</td>
</tr>
<tr class="odd">
<td>Separately named bands or guest network</td>
<td>Open the relevant network’s own settings. Some routers group bands under one shared name.</td>
<td>Updating one SSID may not change the others. Leave unrelated settings as they are unless you mean to change those networks too.</td>
</tr>
</tbody>
</table></div>
<h2 id="before-and-after-changing-credentials">Before &amp; After Changing Credentials</h2>
<ul>
<li><strong>Plan for devices that won’t prompt.</strong> A phone usually offers to reconnect. A printer, camera, smart plug or extender may need its app or setup screen to learn the new credentials. Start by checking how to update Wi-Fi on the device, rather than factory-resetting it. Check the device’s status again after you connect it; being able to join from a phone doesn’t mean the other device has already rejoined.</li>
<li><strong>Keep guests separate if you can.</strong> Use a <a href="/howto/guest-wifi-network-setup/">guest network</a> for visitors instead of sharing the main passphrase. If you use a <a href="/tools/wifi-qr-code/">Wi-Fi QR code</a>, regenerate it after changing that network’s password and retire the old printout. Treat the new code like the password: anyone with a copy can read or use the credentials.</li>
<li><strong>Deal with one change at a time.</strong> If you also switch security modes or merge separate bands, it’s harder to tell why an older device stopped joining. Finish and verify the password change first, then decide whether another change is needed.</li>
<li><strong>If only one device won’t reconnect, leave the rest alone.</strong> Make sure it is selecting the right SSID, forget the saved network on that device where appropriate, and retry the new password. If every device fails, use the manufacturer app or a wired LAN connection to recheck which network you edited before trying broader changes.</li>
</ul>
""",
        "faqs": [('Will changing my Wi-Fi password disconnect all devices?', "Devices using the Wi-Fi network you changed need to reconnect with the new passphrase. Devices using a different unchanged network don't need new credentials. Wired devices aren't authenticated with the Wi-Fi password, although they can briefly lose service if the router restarts while applying the change."), ('Does changing the Wi-Fi password change the router login password?', 'No. The Wi-Fi password lets devices join a network. The router login controls who can change the settings. Use separate passwords and check which one a prompt asks for before entering it.')],
        "bottom_line": 'Change the passphrase under the intended network’s Wi-Fi settings, save it securely and reconnect one device before updating the rest. Leave other settings alone unless you need to change them. If your goal is to give visitors access, change or create a guest network rather than handing out the main password.',
    },
    {
        "slug": "30-second-hard-factory-reset",
        "url": "/howto/30-second-hard-factory-reset/",
        "anchor_id": "hard-reset",
        "featured": False,
        "badge": "Recovery",
        "category": "Resets & Recovery",
        "category_key": "recovery",
        "meta_title": 'How to Factory Reset Your Router Safely',
        "meta_desc": 'Learn when to restart instead of factory-resetting your router, what settings to save, how to check your model’s instructions, and how to get back online.',
        "headline": 'How to Factory Reset Your Router Safely',
        "short_title": "Router Factory Reset",
        "excerpt": 'Know when to restart, what to save before a factory reset, and how to get back online using the instructions for your model.',
        "date_published": "2026-02-15",
        "date_modified": '2026-12-18',
        "read_time": "4 min read",
        "tags": ["Factory Reset", "Lost Password", "Pinhole Reset"],
        "body_html": """
<p style="font-size:1.075rem;color:var(--text-secondary);line-height:1.75;">Restart the router first if you’re troubleshooting a connection. A restart keeps saved settings; a factory reset erases them. Use a factory reset only if a restart and the model’s recovery options haven’t helped, or you’re clearing the router before passing it on. Check how you’ll set it up again before pressing Reset.</p>
<h2 id="checklist-before-pressing-reset">Checklist Before Pressing Reset</h2>
<div class="table-wrap" style="overflow-x:auto"><table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th>What you’re trying to fix</th>
<th>What to try before a factory reset</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>All devices lost internet</td>
<td>Check your provider for an outage. If there isn’t one, try a normal restart and wait for the connection to come back.</td>
</tr>
<tr class="even">
<td>One phone or laptop can’t connect</td>
<td>Test another device on the same Wi-Fi. If it works, troubleshoot the affected device before touching the router.</td>
</tr>
<tr class="odd">
<td>You forgot the Wi-Fi password</td>
<td>On your own network, use a device that already saved it, or <a href="/howto/change-wifi-password/">change the Wi-Fi password</a> if you can still sign in to the router.</td>
</tr>
<tr class="even">
<td>You can’t open the settings page</td>
<td><a href="/find-router-ip/">Find the gateway address your device is actually using</a>. Verify the screen belongs to your router before signing in. Look for the model’s login recovery steps if the admin password fails.</td>
</tr>
<tr class="odd">
<td>You’re selling or giving away the router</td>
<td>Check how to remove it from your account as well as how to erase local settings. For rented equipment, follow the provider’s return instructions.</td>
</tr>
</tbody>
</table></div>
<p>Write down the <strong>model and hardware revision</strong>. A provider-branded gateway can run different software from a retail model even if the boxes look alike. If the provider supplied yours, ask what a reset will remove and whether it can restore your connection without a technician.</p>
<p>If you can reach the settings, save the configuration or record what you need to rebuild it: Wi-Fi names, provider connection information, bridge or access-point mode, and settings you rely on for calls or other services. Store any backup securely. If you’re resetting to get rid of a suspected bad configuration, don’t immediately restore it wholesale.</p>
<p>Plan for a temporary outage. Let people know if they’re working or using a service that depends on that connection. Have the manufacturer’s setup instructions available on a phone or another offline device so you don’t need the router’s internet connection to find them.</p>
<h2 id="step-by-step-reset-procedure">Step-by-Step Reset Procedure</h2>
<ol type="1">
<li><strong>Find the official procedure for your exact version.</strong> Use the model number, hardware revision and any provider branding. Check whether the instructions start in the app, in the browser, or at a physical button on the unit.</li>
<li><strong>Choose the documented factory reset method.</strong> If you can still sign in, the settings page or app may provide an explicit <strong>Factory Reset</strong> or <strong>Restore Factory Defaults</strong> option. Read the confirmation. A button labeled <strong>Restart</strong> or <strong>Reboot</strong> won’t erase the configuration.</li>
<li><strong>For a physical reset, read the entire procedure first.</strong> Verify which hole or button the directions mean, whether the router should already be powered on, what signals you to release it, and how the device indicates setup is ready. Some routers share Reset with WPS. Don’t borrow the hold time or light color from a different model, and don’t use a universal “30-30-30” sequence.</li>
<li><strong>Let the reset finish.</strong> Leave the device powered while it resets unless the official procedure explicitly says otherwise. Don’t press Reset again just because Wi-Fi temporarily disappears. Use the model’s setup-ready indicator or wait period rather than guessing from a brief light change.</li>
</ol>
<p><a href="https://www.tp-link.com/us/support/faq/140/" target="_blank" rel="nofollow noopener">TP-Link’s factory-reset index</a> breaks the steps out by product and button type. <a href="https://support.google.com/googlehome/answer/6246619" target="_blank" rel="nofollow noopener">Google’s Nest Wifi reset guide</a> separates the app and physical-button paths and explains what happens to app and cloud data. Use the entry for your device rather than assuming both methods do the same thing.</p>
<h2 id="what-happens-after-reboot">What Happens After Reboot?</h2>
<p>Follow the first-time setup for your model. Some devices broadcast the setup network printed on the label; others prompt you to use an app or create a new admin password. Connect to the expected setup network or use a LAN cable, then confirm you’re on the correct setup screen before entering credentials.</p>
<p>Restore the provider’s internet settings if they’re needed. Then set a Wi-Fi name and password, keep the admin password separate, and test a single device. Confirm it’s using Wi-Fi and can load a website. If it joins Wi-Fi but never gets online, check the router’s Internet status or contact the provider before resetting again. Setup-ready Wi-Fi does not mean the broadband connection is active.</p>
<p>If the router is working, reconnect your remaining devices. Restore only settings you still need. If you’re handing the device to someone else, stop at the documented reset or account-removal confirmation instead of putting your own credentials back.</p>
""",
        "faqs": [('How long should I hold the router reset button?', 'There’s no universal hold time. Use the official procedure for your exact model and hardware revision. It should tell you where to press, whether the device should be powered on, and the light or other cue that means you should release the button.'), ('Will a factory reset disconnect my internet service?', 'It will interrupt the local network during the reset, and it can erase settings needed to reconnect. It doesn’t cancel your internet subscription. For an ISP gateway, ask what the ISP restores automatically and what you’ll need to enter or set up afterward.')],
        "bottom_line": 'Restart first if you’re troubleshooting. If you need to erase the configuration, plan how you’ll reconnect, then follow the factory-reset instructions for the exact model. After setup, check one device for Wi-Fi and internet access before reconnecting the rest.',
    },
    {'slug': 'two-routers-access-point-mode',
     'url': '/howto/two-routers-access-point-mode/',
     'anchor_id': 'access-point',
     'featured': False,
     'badge': 'Network Topology',
     'category': 'Wi-Fi & Mesh',
     'category_key': 'wifi',
     'meta_title': 'How to Connect Two Routers Together (Access Point Mode)',
     'meta_desc': 'Use a second router as a wired access point. Learn when to use built-in AP mode or '
                  'LAN-to-LAN setup, and verify that your main router still assigns addresses.',
     'headline': 'How to Connect Two Routers Together (Access Point Mode)',
     'short_title': 'Two Routers AP Mode',
     'excerpt': 'Choose built-in access-point mode or a manual LAN-to-LAN setup, then verify the client '
                'uses the main router as its gateway.',
     'date_published': '2026-02-15',
     'date_modified': '2026-12-18',
     'read_time': '5 min read',
     'tags': ['Access Point', 'Double NAT', 'LAN-to-LAN'],
     'body_html': '<p>Use the second router’s built-in <strong>Access Point (AP) Mode</strong> if it has '
                  'one, and connect the Ethernet cable to the port its manual specifies. If there’s no AP '
                  'mode, use a manual LAN-to-LAN setup only if the second router lets you change its LAN '
                  'address and turn off its DHCP server. Leave the main router in charge.</p>\n'
                  '<p>The cable alone doesn’t determine how the second box behaves. A WAN port in '
                  '<strong>router mode</strong> normally puts clients behind a second router; the same port '
                  'can be the correct uplink on a model that repurposes it in <strong>AP mode</strong>. '
                  'Check the mode setting before moving cables.</p>\n'
                  '<h2 id="access-point-configuration-steps">Access Point Configuration Steps</h2>\n'
                  '<div class="table-wrap"><table>\n'
                  '<colgroup>\n'
                  '<col style="width: 33%" />\n'
                  '<col style="width: 33%" />\n'
                  '<col style="width: 33%" />\n'
                  '</colgroup>\n'
                  '<thead>\n'
                  '<tr class="header">\n'
                  '<th>What the second router supports</th>\n'
                  '<th>Which instructions to use</th>\n'
                  '<th>Uplink from the main router</th>\n'
                  '</tr>\n'
                  '</thead>\n'
                  '<tbody>\n'
                  '<tr class="odd">\n'
                  '<td>Built-in AP mode</td>\n'
                  '<td>Enable the mode and follow the setup wizard</td>\n'
                  '<td>Main router LAN → the AP port specified for your model</td>\n'
                  '</tr>\n'
                  '<tr class="even">\n'
                  '<td>No AP mode, but editable LAN address and DHCP settings</td>\n'
                  '<td>Configure the second router manually before joining the networks</td>\n'
                  '<td>Main router LAN → secondary router LAN</td>\n'
                  '</tr>\n'
                  '<tr class="odd">\n'
                  '<td>Neither option is documented or available</td>\n'
                  '<td>Stop and check the exact model or use a dedicated access point</td>\n'
                  '<td>Don’t connect two routers with conflicting LAN settings</td>\n'
                  '</tr>\n'
                  '</tbody>\n'
                  '</table></div>\n'
                  '<ol type="1">\n'
                  '<li><strong>Set up the second router separately.</strong> First check the <a '
                  'href="/find-router-ip/">main router’s current address</a>. If you need the manual '
                  'method, also find its subnet mask and DHCP range in its settings. Then connect a laptop '
                  'to a LAN port on the second router, leaving the Ethernet link between routers unplugged. '
                  'Temporarily turn off the laptop’s Wi-Fi if it’s still connected to the main router. '
                  'Confirm you’ve opened the second router’s settings before changing anything.</li>\n'
                  '<li><strong>Look for built-in AP mode.</strong> Select it if your model supports it. The '
                  '<a href="https://www.asus.com/support/faq/1015009/" rel="nofollow noopener" '
                  'target="_blank">ASUS AP-mode instructions</a> show one example: let the main router '
                  'assign an address, then connect to the supported WAN or LAN uplink on the AP. Do not '
                  'apply the manual address and DHCP steps below on top of the built-in setup unless the '
                  'model instructions call for them. After connecting, check that the settings page reports '
                  '<strong>Access Point Mode</strong>.</li>\n'
                  '<li><strong>Manual only: give Router 2 its own LAN address.</strong> Follow the manual '
                  'path in <a href="https://www.tp-link.com/us/support/faq/1384/" rel="nofollow noopener" '
                  'target="_blank">TP-Link’s AP setup guide</a> for supported devices. Use a free address '
                  'on Router 1’s subnet but outside its automatic address pool. For example, with Router 1 '
                  'at <code>192.168.1.1/24</code> and a pool of <code>192.168.1.100</code> to '
                  '<code>192.168.1.254</code>, you could use <a '
                  'href="/ip/192-168-1-2/"><code>192.168.1.2</code></a> for Router 2 <strong>if it isn’t '
                  'already assigned or reserved</strong>. Write it down. You may have to reconnect and open '
                  'the new address after saving.</li>\n'
                  '<li><strong>Manual only: turn off DHCP on Router 2.</strong> Disable its <strong>DHCP '
                  'Server</strong> before connecting both routers. Leave DHCP enabled on Router 1. If your '
                  'laptop loses its connection to Router 2 at this point, that doesn’t mean the setting '
                  'failed: no device on the isolated cable is handing out new addresses. After making the '
                  'uplink, reconnect the laptop so the main router can give it a fresh lease.</li>\n'
                  '<li><strong>Give the access point a Wi-Fi name.</strong> A different name makes the '
                  'first connection test easy: you can tell exactly which unit the phone joined. You can '
                  'use the same name, password and compatible security settings later, but devices decide '
                  'when to switch; matching names won’t add mesh roaming. If you set 2.4 GHz channels '
                  'manually, avoid using the same busy channel on nearby access points.</li>\n'
                  '<li><strong>Connect one Ethernet uplink.</strong> With built-in AP mode, use the '
                  'designated port in the model guide. With the manual setup, run an Ethernet cable between '
                  'one <strong>LAN</strong> port on each router and leave the secondary WAN/Internet port '
                  'unused. Read the printed port labels rather than relying on color.</li>\n'
                  '</ol>\n'
                  '<h2 id="verifying-zero-double-nat">Verifying Zero Double NAT</h2>\n'
                  '<p>Start with a client on the second router’s Wi-Fi. In the client’s network details, '
                  'check the IP, subnet and <strong>Router</strong> or <strong>Default Gateway</strong> '
                  'field. In the example above, the client should receive an address in the main subnet and '
                  'show <code>192.168.1.1</code> as its gateway. The secondary access point has its own '
                  'management address, which isn’t the client’s gateway.</p>\n'
                  '<div class="table-wrap"><table>\n'
                  '<colgroup>\n'
                  '<col style="width: 50%" />\n'
                  '<col style="width: 50%" />\n'
                  '</colgroup>\n'
                  '<thead>\n'
                  '<tr class="header">\n'
                  '<th>What you see</th>\n'
                  '<th>What to check next</th>\n'
                  '</tr>\n'
                  '</thead>\n'
                  '<tbody>\n'
                  '<tr class="odd">\n'
                  '<td>The client gets an address from the main network and lists Router 1 as gateway</td>\n'
                  '<td>Load a fresh webpage over Wi-Fi. For a phone, briefly turn off mobile data so it '
                  'can’t mask a failed Wi-Fi connection.</td>\n'
                  '</tr>\n'
                  '<tr class="even">\n'
                  '<td>The client still lists Router 2 as gateway on a different subnet</td>\n'
                  '<td>Recheck the operating mode, the selected uplink port and, for manual conversion, '
                  'whether Router 2’s DHCP server is disabled. Reconnect the client before reading the '
                  'address again.</td>\n'
                  '</tr>\n'
                  '<tr class="odd">\n'
                  '<td>Internet works, but the old Router 2 login address no longer opens</td>\n'
                  '<td>Look up the AP in Router 1’s connected devices if it uses automatic addressing. For '
                  'manual setup, use the address you assigned. The gateway field normally points to Router '
                  '1, not to the AP.</td>\n'
                  '</tr>\n'
                  '</tbody>\n'
                  '</table></div>\n'
                  '<p>If your mask is different from the example, use the <a '
                  'href="/tools/subnet-calculator/">subnet calculator</a> to check the address range. Local '
                  'printing and casting can still depend on guest-network isolation or device settings. '
                  'This check tells you whether the second box is acting as a separate router. It does not '
                  'prove that an upstream ISP gateway or carrier network isn’t using NAT.</p>',
     'faqs': [('Which port do I plug the Ethernet cable into on the second router?',
               'Use the model’s documented uplink in built-in AP mode. Some devices, including the ASUS '
               'example, permit WAN or LAN. With manual conversion, connect LAN on the main router to LAN '
               'on the second router, leaving the second router’s WAN port empty.'),
              ('Why must I disable DHCP on the second router?',
               'In a manual LAN-to-LAN setup, the two boxes share one network. If both assign addresses, '
               'some devices can receive the wrong gateway or other settings. Keep the main router’s DHCP '
               'server enabled. In built-in AP mode, follow the model instructions rather than manually '
               'disabling features the mode already handles.')],
     'bottom_line': 'Choose built-in AP mode when your model supports it and follow its uplink '
                    'instructions. For a manual conversion, use an unused address in the main subnet, '
                    'disable the secondary DHCP server and connect LAN-to-LAN. Confirm the client can '
                    'browse and uses the main router as gateway; save the AP’s separate address for future '
                    'changes.'},
    {
        "slug": "port-forwarding-gaming-servers",
        "url": "/howto/port-forwarding-gaming-servers/",
        "anchor_id": "port-forwarding",
        "featured": False,
        "badge": "Gaming & NAT",
        "category": "Security & DNS",
        "category_key": "security",
        "meta_title": 'How to Configure Port Forwarding for Gaming & Servers',
        "meta_desc": 'Set up a small port-forwarding rule for your own game server. Check local access, the documented port and protocol, and whether your ISP supports inbound IPv4.',
        "headline": "How to Configure Port Forwarding for Gaming & Servers",
        "short_title": "Port Forwarding Guide",
        "excerpt": 'Set up a small port-forwarding rule for your own game server. Check local access, the documented port and protocol, and whether your ISP supports inbound IPv4.',
        "date_published": "2026-02-15",
        "date_modified": '2026-12-18',
        "read_time": "5 min read",
        "tags": ["Port Forwarding", "DHCP Reservation", "Gaming NAT"],
        "body_html": '<div class="answer-box"><p><strong>Quick answer:</strong> Most online games don’t need manual port forwarding. If you’re hosting a game server on your own network, first make sure it works locally and that your ISP supports incoming IPv4 connections. Then forward only the port and protocol the game documents. Remove that rule when you stop hosting.</p></div>\n<p>A forwarding rule sends incoming traffic on a specific external port to an application on one device. It doesn’t grant permission to join the game by itself. Keep the server updated, turn on the game’s access controls or allowlist where available, and don’t publish router settings, remote desktop, cameras, or storage management pages just to reach them away from home.</p>\n<h2 id="step-by-step-port-forwarding-setup">Step-by-Step Port Forwarding Setup</h2>\n<ol type="1">\n<li><strong>Test the server locally first.</strong> Start the game server and connect from another device on your home network. If that fails, check the game configuration and its host firewall before editing the router. A forwarding rule cannot start a stopped server.</li>\n<li><strong>Reserve the server’s current LAN address.</strong> Use DHCP reservation on the router that gives out addresses. Pick the actual server from the client list; its wired and wireless interfaces can have different addresses. Reconnect it and confirm the same local IP is assigned. You don’t need to manually set a static IP on the server as well.</li>\n<li><strong>Make one narrow rule on your own router.</strong> Look for <strong>Port Forwarding</strong> or <strong>Virtual Servers</strong> in your model’s help. <a href="https://www.tp-link.com/us/support/faq/1379/" target="_blank" rel="nofollow noopener">TP-Link’s guide</a> shows how the labels vary by router. Use the game publisher’s current server instructions for the external port, the server’s listening port and whether it needs TCP or UDP. Use the reserved LAN address as the destination. Don’t select a broad range or both protocols unless the publisher requires it.</li>\n<li><strong>Check the host firewall and verify with the game.</strong> Keep the firewall enabled. If needed, allow the game server’s specific traffic as documented for that host. Use a device you control on a separate connection to try the game itself. A test from the same Wi-Fi using your public address may fail even when the rule works, because not every router sends that connection back inside.</li>\n<li><strong>Remove the rule when you’re done.</strong> On your router, disable or delete the rule and remove any temporary host firewall exception you added. Check the router’s list for older rules you no longer use.</li>\n</ol>\n<h2 id="why-port-forwarding-fails-even-with-correct-rules">Why Port Forwarding Fails Even With Correct Rules</h2>\n<div class="table-wrap" tabindex="0" role="region" aria-label="Troubleshooting reference" style="overflow-x:auto"><table>\n<colgroup>\n<col style="width: 50%" />\n<col style="width: 50%" />\n</colgroup>\n<thead>\n<tr class="header">\n<th scope="col">What you see</th>\n<th scope="col">What it tells you</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>Even a device on your home Wi-Fi can’t join.</td>\n<td>Check that the server is running and using the expected port and protocol. Fix local access first.</td>\n</tr>\n<tr class="even">\n<td>Local players can join; the external player can’t.</td>\n<td>Check the saved rule and the address currently assigned to the server. Then see whether your router is behind another gateway or the ISP uses shared IPv4.</td>\n</tr>\n<tr class="odd">\n<td>A check reports a TCP port closed for a UDP-only game.</td>\n<td>It’s checking the wrong protocol. Use the game or server’s documented test rather than relying on a generic port checker.</td>\n</tr>\n<tr class="even">\n<td>Joining by the public address fails only from inside the same home.</td>\n<td>Test from a separate connection. The router may not support sending incoming connections back to the LAN.</td>\n</tr>\n</tbody>\n</table></div>\n<p><strong>Double NAT:</strong> If an ISP gateway sits in front of your personal router, your router may have a private WAN address even though the gateway has a public one. Check which box performs routing before adding a second rule. If you only use the second router for Wi-Fi, access-point mode can avoid double NAT. If you want your own router in charge, check the provider’s <a href="/howto/fiber-ont-bridge-mode-setup/">supported bridge or passthrough options</a> and don’t change the provider gateway without the right instructions.</p>\n<p><strong>Shared IPv4:</strong> A WAN address in <code>100.64.0.0/10</code> is a clue that your ISP may use carrier-grade NAT. Under CGNAT, forwarding at your router alone cannot make an unsolicited inbound IPv4 connection work. Ask the provider what plans support incoming connections, or use the game’s supported hosted server or relay. Don’t try to clear the problem by opening more ports or disabling the firewall.</p>\n<h3 id="references-for-the-faqs">References for the FAQs</h3>\n<ul>\n<li><a href="https://www.t-mobile.com/support/home-internet/connect" target="_blank" rel="nofollow noopener">T-Mobile’s Home Internet help</a></li>\n<li><a href="https://starlink.com/support/article/1192f3ef-2a17-31d9-261a-a59d215629f4" target="_blank" rel="nofollow noopener">Starlink documents shared IPv4 by default</a></li>\n</ul>\n',
        "faqs": [('Should I assign a static IP before forwarding a port?', 'Use a stable local address for the server. A DHCP reservation is usually the simpler option on a home router: the router gives the server the same address without manual network settings on the host. After reconnecting the server, confirm the reserved address matches the rule.'), ("Why won't my forwarded port work on T-Mobile 5G or Starlink?", 'T-Mobile’s Home Internet help says its gateways don’t offer port-forwarding controls. Starlink documents shared IPv4 by default and different options depending on equipment and service. Check the provider’s instructions for your line before changing local rules.')],
        "bottom_line": 'If you don’t host a server, leave forwarding alone unless the game publisher says you need it. For your own server, prove it works locally, reserve its address, make the smallest rule the game needs and verify with an authorized client on a separate connection. If the ISP doesn’t support incoming IPv4, more router rules won’t fix it.',
    },
    {
        "slug": "change-router-dns",
        "url": "/howto/change-router-dns/",
        "anchor_id": "change-dns",
        "featured": False,
        "badge": "DNS & Privacy",
        "category": "Security & DNS",
        "category_key": "security",
        "meta_title": 'How to Change Router DNS Settings',
        "meta_desc": 'Change router DNS without changing your internet connection type. Compare public resolvers, find the WAN or DHCP setting, and verify it on one device.',
        "headline": 'How to Change Router DNS Settings',
        "short_title": "Change Router DNS",
        "excerpt": 'Choose whether to change upstream router DNS or advertise a resolver to devices; test and undo the change when needed.',
        "date_published": "2026-02-15",
        "date_modified": '2026-12-18',
        "read_time": "4 min read",
        "tags": ["1.1.1.1", "Quad9", "AdGuard DNS", "Privacy"],
        "body_html": """
<p style="font-size:1.075rem;color:var(--text-secondary);line-height:1.75;">To change router DNS, open the router’s settings and look for DNS under <strong>Internet/WAN</strong> or <strong>LAN/DHCP</strong>. The first changes the resolver the router uses upstream; the second can tell clients which resolver to use directly. Save your current settings first, change one setting, then test a device on your network.</p>
<h2 id="recommended-public-dns-resolvers">Recommended Public DNS Resolvers</h2>
<p>Use both addresses from one provider and one filtering option. A device might use the second address even if the first is reachable. Mixing a filtering resolver with an unfiltered one makes the result inconsistent.</p>
<div class="table-wrap" style="overflow-x:auto"><table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th>Resolver</th>
<th>IPv4 pair</th>
<th>Why you might choose it</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Cloudflare standard</td>
<td><code>1.1.1.1</code>, <code>1.0.0.1</code></td>
<td>Unfiltered public DNS. Cloudflare’s Families options use different addresses.</td>
</tr>
<tr class="even">
<td>Google Public DNS</td>
<td><code>8.8.8.8</code>, <code>8.8.4.4</code></td>
<td>General-purpose public DNS with DNSSEC validation.</td>
</tr>
<tr class="odd">
<td>Quad9 recommended</td>
<td><code>9.9.9.9</code>, <code>149.112.112.112</code></td>
<td>Blocks domains that Quad9’s threat feeds classify as malicious.</td>
</tr>
<tr class="even">
<td>AdGuard DNS default</td>
<td><code>94.140.14.14</code>, <code>94.140.15.15</code></td>
<td>Blocks some ad and tracker domains. It won’t block everything or remove ads that share an address with content you use.</td>
</tr>
</tbody>
</table></div>
<p>There isn’t a fastest option for every network. DNS can affect how quickly a name lookup finishes, but it doesn’t raise the speed of your internet plan or fix weak Wi-Fi. A filtering resolver may also block a site or service you expect to use. For a first comparison, test on one device before changing settings for everyone.</p>
<p>On a network that uses both IPv4 and IPv6, your clients can learn IPv6 DNS separately. Use the resolver’s documented IPv6 pair if your router offers a corresponding setting, rather than putting an IPv4 address into an IPv6 field. Don’t turn off IPv6 just to make the test fit. <a href="https://developers.google.com/speed/public-dns/docs/using" target="_blank" rel="nofollow noopener">Google Public DNS setup documentation</a> shows how settings differ by device and IP version.</p>
<h2 id="how-to-apply-custom-dns-on-your-router">How to Apply Custom DNS on Your Router</h2>
<h3 id="choose-whether-to-change-the-router-or-one-device">1. Choose whether to change the router or one device</h3>
<p>If only one phone or browser has a problem, first check that device. A router change is useful when you administer the network and want a common setting for devices that use automatic DNS. If the whole network went offline suddenly, <a href="/howto/wifi-connected-no-internet-android-iphone/">check the connection first</a>. A new resolver won’t restore a disconnected line.</p>
<h3 id="find-the-right-dns-controls">2. Find the right DNS controls</h3>
<p>Open the <a href="/howto/access-my-router-settings-page/">router settings page</a> from your own network. Confirm you reached the expected router before signing in. If your router actually uses <a href="/ip/192-168-1-1/">192.168.1.1</a>, open that address directly; otherwise use the address shown on your device. Record the current DNS mode and addresses, or save a private copy of the relevant settings. Then check the model instructions. <a href="https://www.tp-link.com/us/support/faq/1712/" target="_blank" rel="nofollow noopener">TP-Link’s DNS guide</a> separates its wireless-router Internet setting from DHCP settings on its DSL modem routers.</p>
<div class="table-wrap" style="overflow-x:auto"><table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th>Setting</th>
<th>What it can change</th>
<th>What you might see on a client</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Internet/WAN DNS</td>
<td>The router’s upstream resolver, if it provides DNS to clients.</td>
<td>The client may still show the router’s LAN address as DNS. That can be normal if the router forwards lookups.</td>
</tr>
<tr class="even">
<td>LAN/DHCP DNS</td>
<td>The DNS servers handed to clients as they receive or renew a lease.</td>
<td>A client set to automatic DNS may show the provider’s IP addresses after reconnecting.</td>
</tr>
<tr class="odd">
<td>Device or browser DNS</td>
<td>Resolver for that device or browser, according to its own settings.</td>
<td>The client or app may continue using its custom DNS, even after a router change.</td>
</tr>
</tbody>
</table></div>
<p>If your printer or server uses a private hostname, keep local name resolution in mind. Pointing clients straight to public DNS can stop names supplied by the router or network from resolving. Test any local service you depend on before rolling the change out.</p>
<h3 id="enter-the-pair-and-apply">3. Enter the pair and apply</h3>
<p>Choose manual DNS in the <strong>DNS</strong> control, enter both addresses and save. Don’t switch the whole WAN connection to static IP just to make DNS fields editable. Address fields take numbers; an encrypted DNS feature may instead ask for a hostname or HTTPS endpoint. Use it only if your router and chosen resolver support the same protocol. Typing a public resolver’s IP into a regular DNS field doesn’t encrypt the connection.</p>
<h3 id="verify-from-one-client">4. Verify from one client</h3>
<p>Reconnect one device that uses automatic network settings or renew its lease as the device maker recommends. Check its DNS setting, then open two unrelated websites. If you changed WAN DNS and the client still lists the router, check the upstream DNS value in the router rather than treating that display as a failure. A manual lookup against a specific server checks that server; it doesn’t prove the browser is using it.</p>
<p>Browser Secure DNS, a VPN, or a per-device DNS profile can override the router setting. Compare the app or device you actually use. If one website still opens an outdated address, the <a href="/howto/how-to-flush-dns-cache/">DNS cache guide</a> explains when clearing a local cache helps. There’s no need to flush every device automatically.</p>
<h3 id="roll-back-if-normal-sites-stop-loading">5. Roll back if normal sites stop loading</h3>
<p>Return the setting to its previous automatic or custom value, save, and reconnect the test device. If a local hostname broke after a LAN/DHCP edit, restore the previous DHCP DNS setting first. Check how the provider supplies DNS if your gateway does not expose the setting. Don’t factory-reset the router or change how the gateway connects just to undo a DNS edit.</p>
""",
        "faqs": [('Does changing router DNS affect local devices like 192.168.1.1?', 'A numeric IP such as 192.168.1.1 doesn’t need a DNS lookup. A local device name can still depend on the router or a local DNS server. Test names and network services you use before applying public DNS to all clients.'), ('Why does my ISP router grey out the DNS settings?', 'Some provider-managed gateways restrict those controls. Check the model’s documentation or ask the provider whether the setting is available. If you only need a different resolver on one device you manage, try the device’s settings rather than changing the gateway’s operating mode.')],
        "bottom_line": 'Choose whether the router or the devices should make lookups, enter one matching resolver pair, and test. Write down the old setting so you can undo the change if public sites or local device names stop working.',
    },
    {'slug': 'guest-wifi-network-setup',
     'url': '/howto/guest-wifi-network-setup/',
     'anchor_id': 'guest-network',
     'featured': False,
     'badge': 'Security',
     'category': 'Security & DNS',
     'category_key': 'security',
     'meta_title': 'How to Set Up a Secure Guest Wi-Fi Network',
     'meta_desc': 'Set up guest Wi-Fi with a separate password, block access to your main network, and '
                  'check that visitors can get online without reaching your private devices.',
     'headline': 'How to Set Up a Secure Guest Wi-Fi Network',
     'short_title': 'Guest Wi-Fi Setup',
     'excerpt': 'Set up a separate guest network and verify what visitors can reach from it.',
     'date_published': '2026-02-15',
     'date_modified': '2026-12-17',
     'read_time': '4 min read',
     'tags': ['Guest Network', 'AP Isolation', 'IoT Security'],
     'body_html': '<p><strong>Quick answer:</strong> Create a guest Wi-Fi network with its own password and '
                  'turn off guest access to your main network. A setting that stops guests from seeing one '
                  'another is a separate control. Test from a guest-connected device: the internet should '
                  'work, but a known private device should stay unreachable.</p>\n'
                  '<h2>Configuring Client-Isolated Guest Wi-Fi</h2>\n'
                  '<ol>\n'
                  '<li>From your main network, open your router’s app or <a href="/find-router-ip/">admin '
                  'page</a> and find <strong>Guest Network</strong>. If you use a separate access point or '
                  'a mesh in AP mode, check which device manages guest access.</li>\n'
                  '<li>Choose which bands to offer. Turn on 2.4 GHz if a device needs it; newer phones and '
                  'laptops don’t need a separate guest network for each band unless your setup calls for '
                  'it.</li>\n'
                  '<li>Give guests a recognizable Wi-Fi name, such as <code>Home_Guest</code>, so they know '
                  'which one to join.</li>\n'
                  '<li>Set a different password from your main Wi-Fi and use WPA2-Personal or '
                  'WPA3-Personal, as supported. If you print a <a href="/tools/wifi-qr-code/">Wi-Fi QR '
                  'code</a>, generate it for the guest network only. Anyone who can scan the code can use '
                  'the guest password.</li>\n'
                  '<li>Turn off guest access to your main or local network. On the <a '
                  'href="https://static.tp-link.com/upload/manual/2025/202501/20250109/1910013878_Archer%20AX73_UG_REV2.0.1.pdf#page=48" '
                  'rel="nofollow noopener" target="_blank">Archer AX73 V2</a>, TP-Link documents '
                  '<strong>Allow guests to access your local network</strong> and <strong>Allow guests to '
                  'see each other</strong> as separate controls. AP or client isolation alone is not proof '
                  'that guests can’t reach a wired device. On <a '
                  'href="https://www.asus.com/us/support/faq/1057745/" rel="nofollow noopener" '
                  'target="_blank">supported ASUS setups in AP mode</a>, the upstream router enforces that '
                  'separation.</li>\n'
                  '</ol>\n'
                  '<p>On your own network, join the guest Wi-Fi with a phone and turn off mobile data '
                  'briefly so you know the test uses Wi-Fi. Load a public website, then try opening a known '
                  'private device’s page that works on your main Wi-Fi, such as a printer’s status page. If '
                  'the private page still loads, don’t share the guest password yet. If it doesn’t, you’ve '
                  'verified that one check, not every device or service.</p>\n'
                  '<h2>Bonus: Isolating Smart Home IoT Devices</h2>\n'
                  '<p>Use a guest or dedicated smart-home network only if you’ve checked what it separates '
                  'and how your devices are controlled. Some devices work through the manufacturer’s app '
                  'over the internet. A local hub or casting device may need to communicate directly with '
                  'the device. If the app works but the hub can’t find the device, <a '
                  'href="/howto/smart-plug-wont-connect-2-4-ghz-wifi/">check which networks they’re on</a> '
                  'before changing isolation settings.</p>',
     'faqs': [('Can guest Wi-Fi users open my router admin page (192.168.1.1)?',
               'It depends on the router and its settings. On your own network, check your router’s known '
               'admin address from guest Wi-Fi. If the sign-in appears, don’t enter credentials there. '
               'Switch back to your main Wi-Fi and check whether your model has a separate setting for '
               'management access.'),
              ('Should smart home devices go on the guest network?',
               'Sometimes. A plug that only needs internet access may work there. A device that relies on '
               'local discovery can stop showing up in a hub or phone app. Test the control you actually '
               'need after moving one device, instead of moving everything at once.')],
     'bottom_line': 'Keep a separate guest password and verify guests get internet without reaching the '
                    'private devices you checked. Don’t rely on the guest Wi-Fi name or a client isolation '
                    'toggle to tell you what the network blocks.',
     'show_hero': True,
     'image': '/images/howto/guest-wifi-network-setup.webp',
     'image_alt': 'A hand holds a smartphone beside a home Wi-Fi router on a wooden table.',
     'image_caption': 'A phone is all you need to check that your guest Wi-Fi can get online.'},
    {
        "slug": "wifi-7-6ghz-setup-guide",
        "url": "/howto/wifi-7-6ghz-setup-guide/",
        "anchor_id": "wifi7-setup",
        "featured": False,
        "badge": "Next-Gen Wireless",
        "category": "Wi-Fi & Mesh",
        "category_key": "wifi",
        "meta_title": 'Wi-Fi 7 and Wi-Fi 6E: How to Set Up 6 GHz',
        "meta_desc": 'Set up 6 GHz Wi-Fi on a Wi-Fi 7 or 6E router. Check device support, choose secure settings, verify the band, and know when 320 MHz or MLO can help.',
        "headline": 'Wi-Fi 7 and Wi-Fi 6E: How to Set Up 6 GHz',
        "short_title": "Wi-Fi 7 & 6 GHz Setup",
        "excerpt": 'Enable a compatible 6 GHz network, verify the client band, and test channel width or multi-link operation only if supported.',
        "date_published": "2026-03-01",
        "date_modified": '2026-12-18',
        "read_time": "5 min read",
        "tags": ["Wi-Fi 7", "6 GHz", "320 MHz", "MLO"],
        "body_html": """
<p style="font-size:1.075rem;color:var(--text-secondary);line-height:1.75;">To set up 6 GHz Wi-Fi, check that both your router and the device you’re connecting support the band. Enable the router’s 6 GHz network and use WPA3-Personal for a password-protected home network. Start with automatic channel width, connect one device close to the router, and verify it actually joined at 6 GHz.</p>
<h2 id="essential-wi-fi-7-configuration-steps">Essential Wi-Fi 7 Configuration Steps</h2>
<p><strong>Check the specifications, not just the box label.</strong> Wi-Fi 6E adds 6 GHz to Wi-Fi 6. Wi-Fi 7 can also use 6 GHz, but a particular Wi-Fi 7 router may have only 2.4 GHz and 5 GHz radios. Look for 6 GHz in the specifications for both your router and client, and check the client’s operating system and driver. The band has to be available for that device and region.</p>
<div class="table-wrap" style="overflow-x:auto"><table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th>Router and client combination</th>
<th>What to test first</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Router has 6 GHz; client supports Wi-Fi 6E</td>
<td>Join the 6 GHz network and verify the band. Don’t expect Wi-Fi 7 MLO or 320 MHz operation on that client.</td>
</tr>
<tr class="even">
<td>Router has 6 GHz; client supports Wi-Fi 7 and 6 GHz</td>
<td>Confirm a normal 6 GHz connection first. Test MLO or 320 MHz separately if both devices support the feature.</td>
</tr>
<tr class="odd">
<td>Either device lacks 6 GHz, or support isn’t enabled in the region</td>
<td>Use a supported 5 GHz or 2.4 GHz network. Changing the Wi-Fi name or password can’t add a missing radio.</td>
</tr>
<tr class="even">
<td>Older printer, camera or smart plug</td>
<td>Keep a compatible 2.4 GHz or 5 GHz network for it. Don’t weaken 6 GHz security to make an older device join.</td>
</tr>
</tbody>
</table></div>
<ol type="1">
<li><strong>Enable the 6 GHz radio.</strong> Open the <a href="/howto/access-my-router-settings-page/">router’s settings</a> and confirm you are on the expected device before signing in. Look for 6 GHz under Wireless or Wi-Fi. For home Wi-Fi with a password, select <strong>WPA3-Personal</strong> where the router requires it for 6 GHz. Leave older devices on a compatible network. If you change the network name or password, follow the <a href="/howto/change-wifi-password/">Wi-Fi credentials guide</a> and keep a way back into settings.</li>
<li><strong>Connect one compatible client close to the router.</strong> If your model lets you assign a separate 6 GHz name, it can make the first test easier. Some models expect a shared network name or manage the band automatically. If the name is shared, look at the client’s current band in the router’s connected-devices view instead of assuming that seeing the network means you joined 6 GHz.</li>
<li><strong>Leave channel width on Auto initially.</strong> A 320 MHz channel is a Wi-Fi 7 option, not a requirement. Both ends need to support it, and the region and available spectrum must permit it. A 160 MHz or narrower connection can be stable and useful. If changing width makes the client stop joining or performance drops, return to Auto and verify the band again.</li>
<li><strong>Try Multi-Link Operation only after the base connection works.</strong> MLO lets compatible Wi-Fi 7 devices use more than one link. Which radios are used and whether links are active simultaneously depend on hardware and software. A shared network name alone doesn’t prove MLO is in use. Look for a multi-link status indicator in the router or client. Some mesh nodes have different capabilities from the main router; check the manufacturer before enabling MLO across a mixed system.</li>
<li><strong>Measure the path you actually care about.</strong> Check the negotiated Wi-Fi and wired link rates before interpreting a speed test. A 1 Gbps Ethernet port or internet plan can cap an internet test even when the Wi-Fi link is faster. Test close to the router first, then from your usual spot. No channel-width setting guarantees a particular download speed or gaming latency.</li>
</ol>
<p>On a capable Windows PC, Microsoft documents Wi-Fi 7 support starting with <strong>Windows 11, version 24H2</strong>. In <strong>Settings → Network &amp; internet → Wi-Fi</strong>, check the properties of the active connection for the band and protocol. In a shared-name network, check the connection you actually made rather than relying on the router’s advertised maximum. See <a href="https://support.microsoft.com/en-us/windows/experience/connectivity-networking/faster-and-more-secure-wi-fi-in-windows" target="_blank" rel="nofollow noopener">Microsoft’s Wi-Fi support notes</a>.</p>
<h2 id="6-ghz-range-wall-attenuation-and-afc-notes">6 GHz Range, Wall Attenuation &amp; AFC Notes</h2>
<p>If the client joins 6 GHz near the router but falls back to 5 GHz in an upstairs or distant room, check placement before changing security or channel settings. Walls, floors and distance can make a short-range connection unreliable even when the router and client are both compatible. Compare the band and performance from both locations. If the near-router test works, you’ve established that the band works; the remaining problem may be coverage rather than setup.</p>
<p><strong>AFC is not a range boost toggle.</strong> Automated Frequency Coordination has a role in certain certified standard-power deployments in the U.S. It is different from ordinary low-power indoor operation. Use the router’s approved mode for where you live and the manufacturer’s instructions for the exact model. Don’t change the country setting to reveal extra channels or power options.</p>
<p>If the client never sees or joins 6 GHz even next to the router, recheck the exact device specs, supported region, Wi-Fi driver and WPA3 setting. Try the main router before testing a mesh node. <a href="https://www.intel.com/content/www/us/en/support/articles/000059385/wireless/intel-wi-fi-6e-products.html" target="_blank" rel="nofollow noopener">Intel’s 6 GHz troubleshooting note</a> explains why the adapter alone isn’t sufficient.</p>
""",
        "faqs": [("Why won't my older laptop see the 6 GHz Wi-Fi SSID?", 'Many older Wi-Fi 5 and Wi-Fi 6 adapters don’t have a 6 GHz radio. Even with a Wi-Fi 6E or suitable Wi-Fi 7 adapter, check the operating system, driver, device’s regional support and the router’s 6 GHz security settings.'), ('Does Multi-Link Operation (MLO) require WPA3?', 'A password-protected 6 GHz network uses WPA3-Personal. MLO isn’t a single universal security menu for all routers and band combinations. Check the MLO network options for your router and client, especially on mixed-band or mixed-generation mesh setups. Don’t downgrade security to force MLO.')],
        "bottom_line": 'Verify that one client actually joins 6 GHz before adjusting channel width or turning on MLO. Start with automatic width and the required security mode. If it only works near the router, troubleshoot coverage. If it never joins, check model support, software and region first.',
    },
    {
        "slug": "mesh-wifi-backhaul-optimization",
        "url": "/howto/mesh-wifi-backhaul-optimization/",
        "anchor_id": "mesh-optimization",
        "featured": False,
        "badge": "Mesh Networking",
        "category": "Wi-Fi & Mesh",
        "category_key": "wifi",
        "meta_title": 'Mesh Wi-Fi Backhaul and Node Placement Guide',
        "meta_desc": 'Improve mesh Wi-Fi by checking each node’s uplink. Compare wired and wireless backhaul, verify the wiring, and place nodes where their connection holds.',
        "headline": 'Mesh Wi-Fi Backhaul and Node Placement Guide',
        "short_title": "Mesh Backhaul Guide",
        "excerpt": 'Check the actual uplink of a mesh node and choose compatible wired backhaul or better wireless placement.',
        "date_published": "2026-03-01",
        "date_modified": '2026-12-18',
        "read_time": "4 min read",
        "tags": ["Mesh Wi-Fi", "Wired Backhaul", "Orbi / Deco / Eero"],
        "body_html": """
<p style="font-size:1.075rem;color:var(--text-secondary);line-height:1.75;">Mesh backhaul is the link between a satellite and the rest of the network. If a room has strong Wi-Fi but still feels slow, check that link in the mesh app. Use Ethernet where the node and layout support it. If the node is wireless, move it toward the main unit until its connection improves.</p>
<h2 id="wired-ethernet-backhaul-vs-dedicated-wireless-backhaul">Wired Ethernet Backhaul vs. Dedicated Wireless Backhaul</h2>
<p>A phone’s Wi-Fi bars describe its connection to a nearby unit, not the connection from that unit back to the gateway. You can have full bars next to a satellite and slow internet if the satellite’s own link is weak. Check which node your test device is connected to and whether that node reports Ethernet or Wi-Fi backhaul.</p>
<div class="table-wrap" style="overflow-x:auto"><table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th>Backhaul</th>
<th>When it makes sense</th>
<th>What to verify</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Ethernet</td>
<td>The satellite supports wired backhaul and you have a suitable cable or live wall jack.</td>
<td>The mesh app reports <strong>Ethernet</strong> or <strong>Wired</strong> for that specific node; the Ethernet link negotiates at the expected rate.</td>
</tr>
<tr class="even">
<td>Wireless</td>
<td>You can place the satellite where it still has a solid connection to the rest of the mesh.</td>
<td>The node reports a healthy uplink from its installed location. Moving it one room closer improves the result more than adding it deeper into the dead zone.</td>
</tr>
<tr class="odd">
<td>Dedicated wireless radio</td>
<td>Your exact mesh system reserves a radio for some node-to-node traffic.</td>
<td>Check the model’s backhaul behavior. Having three bands doesn’t guarantee one band is always reserved for backhaul.</td>
</tr>
<tr class="even">
<td>MoCA over existing coax</td>
<td>Running Ethernet isn’t practical and the coax plant, splitters and services are compatible.</td>
<td>Confirm the adapters establish a link and the mesh node sees Ethernet. Ask your provider about compatibility, especially if the coax shares a cable or TV service.</td>
</tr>
</tbody>
</table></div>
<p>In <strong>router mode</strong>, the usual pattern is <strong>provider device → main mesh router → its LAN port or downstream switch → satellite</strong>. Don’t put the satellite on an upstream switch just because that cable is easier to reach. For example, <a href="https://www.tp-link.com/us/support/faq/1794/" target="_blank" rel="nofollow noopener">TP-Link’s Deco wiring guide</a> requires Router-mode satellites to be on the main Deco’s LAN side. Deco Access Point mode can use a different topology because the upstream router manages the LAN. Follow the directions for the model and mode you actually have.</p>
<p>Not every node with a familiar brand name can be wired. <a href="https://support.google.com/googlehome/answer/7215624" target="_blank" rel="nofollow noopener">Google’s hardwiring guide</a> distinguishes Ethernet-capable units from the Nest Wifi point that has no Ethernet port. Check the node itself; the primary router’s Ethernet ports tell you nothing about the ports on the satellite.</p>
<p><strong>If a wired node still shows Wireless</strong>, first try a known-good cable directly from the supported LAN side to that node. If direct wiring works but the wall jack doesn’t, check the wall run and any switch in between. If a new cable makes nodes drop out, remove that cable and check for a loop or wiring that places the satellite on the wrong side of the main unit. Don’t reconnect two paths to the same device just to see if it increases speed.</p>
<h2 id="three-mesh-placement-and-tuning-rules">Three Mesh Placement &amp; Tuning Rules</h2>
<h3 id="place-wireless-nodes-where-they-still-have-a-good-uplink">1. Place wireless nodes where they still have a good uplink</h3>
<p>Start between the main router and the weak room, on the connected side of the wall or floor that causes the loss. The right distance depends on the building. A point that works through an open hallway may struggle across a concrete floor, even at the same distance.</p>
<p>Check the app’s node status after the satellite has finished reconnecting. Test from the affected room with the same client and check which node it joined. Move one satellite and retest before repositioning the others. If the only useful location for coverage also has a weak wireless uplink, that is a good candidate for Ethernet rather than another wireless hop stacked behind it.</p>
<h3 id="fix-backhaul-before-changing-roaming-settings">2. Fix backhaul before changing roaming settings</h3>
<p>A client that clings to a distant node and a satellite with a weak uplink are two different problems. Prefer a steady backhaul first. If coverage works at a standstill but a call drops while you move, check which node the phone is using before and after the move. The client helps decide when it roams; the mesh app can’t guarantee every device will switch at the same spot.</p>
<p>If you try a model’s fast-roaming option, change it by itself and test the phones and older devices you rely on. Some clients don’t handle 802.11r well. If an older client stops joining after you enabled it, restore the previous setting before changing security or resetting the network. Don’t assume band steering, beamforming and fast roaming are one switch, or that enabling all of them improves the uplink.</p>
<h3 id="decide-which-box-should-run-the-network">3. Decide which box should run the network</h3>
<p>If the provider gateway stays in router mode and you want the mesh to extend the same LAN, use the mesh product’s supported <a href="/howto/two-routers-access-point-mode/">access-point mode</a>. If you need the mesh to handle routing, check the provider model’s documented bridge or passthrough options first. Routing mode affects which side of the main unit satellites and switches belong on. Neither choice is a substitute for a good node link.</p>
<p>You don’t have to turn off the provider’s Wi-Fi to improve backhaul. If everyone has moved to the mesh and you no longer need the old Wi-Fi, you can disable it separately. If a printer or other device is still connected there, move it and verify it works first. A test phone accidentally connected to the provider SSID won’t tell you how the mesh is performing.</p>
""",
        "faqs": [('Where should I place a wireless mesh satellite?', 'Start between the main node and the weak room, where the app still reports a good uplink. Test the room from there. If the satellite is already in a dead zone, move it toward the main node or use a compatible wired connection instead.'), ('Can I wire just one mesh node with Ethernet and leave another wireless?', 'Many systems support a mix, but check the exact models and wiring instructions. Confirm the wired unit reports Ethernet in the app, and check that the wireless unit still has a strong connection. Don’t assume wiring one unit makes every satellite wired.')],
        "bottom_line": 'Check the satellite’s uplink and the node your device is actually using. Use Ethernet with the supported wiring layout, or move a wireless node where its uplink is strong. Retest from the weak room before changing roaming or router modes.',
    },
    {
        "slug": "fiber-ont-bridge-mode-setup",
        "url": "/howto/fiber-ont-bridge-mode-setup/",
        "anchor_id": "ont-bridging",
        "featured": False,
        "badge": "ISP & Fiber",
        "category": "Resets & ISP Bridge",
        "category_key": "recovery",
        "meta_title": 'Fiber ONT Setup & ISP Gateway Bridge / IP Passthrough Guide',
        "meta_desc": 'Choose between access-point mode, AT&T IP Passthrough and ISP bridge mode. Check what your equipment supports before you change a working fiber setup.',
        "headline": "Fiber ONT Setup & ISP Gateway Bridge / IP Passthrough Guide",
        "short_title": "Fiber ONT Bridging",
        "excerpt": 'Choose between access-point mode, AT&T IP Passthrough and ISP bridge mode. Check what your equipment supports before you change a working fiber setup.',
        "date_published": "2026-03-01",
        "date_modified": '2026-12-18',
        "read_time": "5 min read",
        "tags": ["IP Passthrough", "Bridge Mode", "Fiber ONT", "Double NAT"],
        "body_html": '<div class="answer-box"><p><strong>Quick answer:</strong> If you only need better Wi-Fi, keep the ISP gateway routing and use your own router in access-point mode. If your router needs to manage the connection itself, check which mode your provider supports. AT&amp;T IP Passthrough, a separate Fios ONT, and a cable gateway’s Bridge Mode work differently.</p></div>\n<p>An optical network terminal (ONT) converts the fiber connection to a form your network equipment can use. It can be a separate box or part of a gateway. Bridge Mode typically turns off routing in the provider’s gateway; IP Passthrough hands the connection’s IPv4 address to one router while the provider gateway stays in the setup. Neither setting promises a public IP, and the ISP’s equipment and service rules still apply.</p>\n<div class="table-wrap" tabindex="0" role="region" aria-label="Troubleshooting reference" style="overflow-x:auto"><table>\n<colgroup>\n<col style="width: 33%" />\n<col style="width: 33%" />\n<col style="width: 33%" />\n</colgroup>\n<thead>\n<tr class="header">\n<th scope="col">Provider</th>\n<th scope="col">Equipment or address to check</th>\n<th scope="col">What to confirm</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td><a href="/isp/att-fiber-gateway-login-admin-access/">AT&amp;T Fiber</a></td>\n<td>BGW320 or BGW210; <a href="/ip/192-168-1-254/">192.168.1.254</a> on an unchanged gateway</td>\n<td>Use IP Passthrough if supported. The BGW remains connected to the line.</td>\n</tr>\n<tr class="even">\n<td><a href="/isp/verizon-fios-gateway-login-admin-access/">Verizon Fios</a></td>\n<td>Separate ONT and Fios router; the router commonly uses <a href="/ip/192-168-1-1/">192.168.1.1</a></td>\n<td>Confirm whether ONT Ethernet is active and whether your service configuration supports a personal router. Ask about TV equipment and other bundled services before changing cables.</td>\n</tr>\n<tr class="odd">\n<td><a href="/isp/centurylink-modem-login-admin-access/">CenturyLink / Quantum Fiber</a></td>\n<td>Look up the gateway or SmartNID model; use its documented local address</td>\n<td>Confirm whether transparent bridging is supported and where the provider expects any VLAN tagging. <a href="https://www.centurylink.com/home/help/internet/modems-and-routers/advanced-setup/wan-settings.html" target="_blank" rel="nofollow noopener">CenturyLink’s WAN guide</a> directs users to support for the transport setting in their area. Don’t assume a single VLAN works for all lines.</td>\n</tr>\n<tr class="even">\n<td><a href="/isp/xfinity-gateway-login-admin-access/">Xfinity xFi</a></td>\n<td>Cable gateway in this example; <a href="/ip/10-0-0-1/">10.0.0.1</a> is a common local address</td>\n<td><a href="https://www.xfinity.com/support/articles/wireless-gateway-enable-disable-bridge-mode" target="_blank" rel="nofollow noopener">Xfinity documents Bridge Mode</a> separately. It turns off gateway routing and the private Wi-Fi network. Check service and equipment limitations before changing modes.</td>\n</tr>\n</tbody>\n</table></div>\n<p>Before you start, record the working cable layout and gateway settings. Check that you have the required equipment and that you know how to restore the old configuration. If the provider manages the box or the necessary option isn’t visible, contact the provider rather than changing unrelated settings. Leave the optical connection alone.</p>\n<h2 id="how-to-configure-atandt-fiber-bgw320-ip-passthrough">How to Configure AT&amp;T Fiber BGW320 IP Passthrough</h2>\n<p>Use this section for an AT&amp;T gateway you’re authorized to manage. If you only want your new router to broadcast Wi-Fi, <a href="/howto/two-routers-access-point-mode/">set it up as an access point</a> instead.</p>\n<ol type="1">\n<li>Keep the BGW connected as it is. Run Ethernet from a BGW <strong>LAN</strong> port to the <strong>WAN</strong> port of your own router. Confirm the Ethernet link before making a setting change.</li>\n<li>Open the BGW’s local admin page from its network and check that the screen is the expected gateway. Open <strong>Firewall → IP Passthrough</strong> and use the gateway’s Device Access Code if prompted.</li>\n<li>For a gateway with those options, choose <strong>Passthrough</strong> and <strong>DHCPS-fixed</strong>. <a href="https://www.att.com/support/smallbusiness/article-modal/internet/KM1188700/" target="_blank" rel="nofollow noopener">AT&amp;T’s IP Passthrough instructions</a> describe selecting the one device that should receive the IPv4 lease. Match the entry to your router’s <strong>WAN</strong> MAC address shown on its status page. Don’t select a laptop, switch, or the router’s Wi-Fi interface.</li>\n<li>Save the setting and let your router obtain or renew its automatic WAN lease. If needed, follow the provider’s restart guidance. Check the WAN status page, then confirm that a phone or computer connected <strong>to your router</strong> can browse.</li>\n<li>Leave the gateway’s Wi-Fi alone for that first test. After both access and service work, you can decide whether to keep it for a device that still depends on it or turn it off to avoid broadcasting an extra network. Don’t disable packet filters or turn off your own router’s firewall for this setup.</li>\n</ol>\n<p>If your router receives a private address from the AT&amp;T gateway, first check that you selected the correct WAN interface and that the lease has updated. If it still doesn’t look right, ask AT&amp;T to confirm the expected address for your line rather than changing firewall rules or assuming all plans behave the same. If internet access is lost, revert the setting you changed using the gateway’s documented steps and return to the known-working cable layout. Avoid a factory reset just to undo a single change.</p>\n',
        "faqs": [("What happens if I don't enable Bridge Mode when plugging in my own router?", 'If both devices are acting as routers, your home can have two layers of NAT. Normal browsing may still work, but some games and incoming connections might not. If your main goal is Wi-Fi coverage, use access-point mode on your own device and leave the existing gateway in charge of routing.'), ('Should I turn off Wi-Fi on the ISP gateway after enabling IP Passthrough?', 'It’s optional with AT&T IP Passthrough. First verify your own router’s Wi-Fi and internet access, and check whether anything still uses the ISP gateway network. A different mode can behave differently: Xfinity Bridge Mode disables the gateway’s private Wi-Fi as part of the switch.')],
        "bottom_line": 'Keep the provider’s working setup if all you need is better coverage. If your own router needs to take over routing, confirm your exact equipment and the provider-supported mode, make one change at a time, and verify a wired or wireless client on your router can browse before removing the old network.',
    },
    {
        "slug": "ipv6-default-gateway-discovery",
        "url": "/howto/ipv6-default-gateway-discovery/",
        "anchor_id": "ipv6-gateway",
        "featured": False,
        "badge": "IPv6 Networking",
        "category": "Resets & ISP Bridge",
        "category_key": "recovery",
        "meta_title": 'IPv6 Default Gateway: Find Your Link-Local Next Hop',
        "meta_desc": 'Find your IPv6 default gateway on Windows, macOS or Linux. Learn why the next hop often starts with fe80: and why it may not open your router’s login page.',
        "headline": 'IPv6 Default Gateway: Find Your Link-Local Next Hop',
        "short_title": "IPv6 Gateway Discovery",
        "excerpt": "Learn why IPv6 routers show link-local fe80:: addresses instead of 192.168.1.1, and find your active IPv6 default route on Windows, macOS, and Linux.",
        "date_published": "2026-03-01",
        "date_modified": '2026-12-18',
        "read_time": "4 min read",
        "tags": ["IPv6", "fe80::1", "Link-Local", "Terminal"],
        "body_html": """
<p style="font-size:1.075rem;color:var(--text-secondary);line-height:1.75;">To find your IPv6 default gateway, look for the default route on the Wi-Fi or Ethernet adapter you’re using. Its next hop will often start with <code>fe80:</code>. That’s normal. The next hop tells you where IPv6 traffic goes, but it doesn’t tell you which address to open for router settings.</p>
<h2 id="ipv6-gateway-architecture-highlights">IPv6 Gateway Architecture Highlights</h2>
<p><strong>The gateway and your device can both have link-local addresses.</strong> An address from <code>fe80::/10</code> is usable on the local link. When you see a link-local address in your adapter’s address list, that one belongs to your device. To find the router, look at the <strong>next hop</strong> in the route table. It can be <code>fe80::1</code> or another address.</p>
<p><strong>How the route gets there.</strong> On many networks, the router sends IPv6 Router Advertisements from its link-local address. A nonzero router lifetime tells the device it can consider the sender as a default router. These messages use IPv6 multicast or, in some cases, a unicast reply; they aren’t broadcasts. IPv4 can learn its own gateway through DHCP or use manual settings. The two defaults can coexist: your IPv4 gateway could be <a href="/ip/192-168-1-1/"><code>192.168.1.1</code></a> while IPv6 uses a separate next hop. See <a href="https://www.rfc-editor.org/rfc/rfc4861.html#section-6.3.4" target="_blank" rel="nofollow noopener">IPv6 Neighbor Discovery, section 6.3.4</a>.</p>
<p><strong>Opening router settings is a separate task.</strong> Use the model’s documented app, hostname or management IP. A link-local address belongs to a particular interface, which is why you might see a suffix such as <code>%en0</code>. Don’t assume a route-table value is a working browser URL. The <a href="https://www.rfc-editor.org/rfc/rfc9844.html#section-5" target="_blank" rel="nofollow noopener">IPv6 zone identifier standard</a> doesn’t define how to fetch one in a browser.</p>
<h2 id="find-your-ipv6-default-gateway-in-terminal">Find Your IPv6 Default Gateway in Terminal</h2>
<p>Run the command for your computer while it’s connected to the network you want to check. These commands display routes; they don’t change any settings.</p>
<p><strong>Windows PowerShell</strong></p>
<pre class="code-preview-box"><code>Get-NetRoute -AddressFamily IPv6 -DestinationPrefix &#39;::/0&#39; |
    Format-Table InterfaceAlias, InterfaceIndex, NextHop</code></pre>
<p>Find the row for the Wi-Fi or Ethernet adapter you’re actually using. Then read its <strong>NextHop</strong>. If you see a VPN adapter as well as Wi-Fi, those are different routes; don’t use the first row as proof that it belongs to the home router.</p>
<p><strong>macOS Terminal</strong></p>
<pre class="code-preview-box"><code>netstat -rn -f inet6 | grep &#39;^default&#39;</code></pre>
<p>Find the <code>default</code> row associated with the active network interface and read its <strong>Gateway</strong> column. An address like <code>fe80::1%en0</code> combines a next-hop address and a local interface identifier. The interface name is an example, not a fixed value for every Mac.</p>
<p><strong>Linux Terminal</strong></p>
<pre class="code-preview-box"><code>ip -6 route show default</code></pre>
<p>Read the address after <code>via</code> and the interface after <code>dev</code>, if shown. If you see multiple routes, match the interface to the Wi-Fi or cable you’re troubleshooting instead of assuming any one entry belongs to your router.</p>
<div class="table-wrap" style="overflow-x:auto"><table>
<thead>
<tr class="header">
<th>What you see</th>
<th>How to read it</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>A <code>fe80:</code> next hop on the right adapter</td>
<td>Normal for IPv6. It doesn’t prove that the internet works or that the router accepts web logins there.</td>
</tr>
<tr class="even">
<td>Default routes on multiple adapters</td>
<td>Check which adapter you’re troubleshooting. A VPN or another network connection may have a separate default.</td>
</tr>
<tr class="odd">
<td>No IPv6 default on that adapter</td>
<td>You haven’t found a default IPv6 path on that link. IPv4 may still be working; don’t disable IPv6 based on this result alone.</td>
</tr>
</tbody>
</table></div>
""",
        "faqs": [('Why is my IPv6 default gateway fe80::1 instead of 192.168.1.1?', 'Those are addresses from different protocols. Your router can have a link-local IPv6 next hop such as fe80::1 and a private IPv4 management address such as 192.168.1.1 at the same time. Neither address is mandatory for your model.'), ('Can I open my router login page using an IPv6 link-local address?', 'Don’t assume the next hop is a login address. Use the app, hostname or management address your router maker or provider documents. If you see an unexpected sign-in page or certificate warning, verify that you’ve reached the right device before entering your credentials.')],
        "bottom_line": 'Use the route table to see how your device reaches other IPv6 networks. If you’re trying to change a Wi-Fi setting or open a dashboard, follow the <a href="https://routeriphub.com/howto/access-my-router-settings-page/">router settings guide</a> and check the <a href="https://routeriphub.com/find-router-ip/">address your device actually reports</a> rather than guessing from an example.',
    },

    {
        "slug": "how-to-flush-dns-cache",
        "url": "/howto/how-to-flush-dns-cache/",
        "anchor_id": "flush-dns-cache",
        "featured": False,
        "badge": "DNS & Network Troubleshooting",
        "category": "Security & DNS",
        "category_key": "security",
        "meta_title": 'How to Flush DNS Cache on Windows, Mac, and Chrome',
        "meta_desc": 'Clear the DNS cache on Windows, Mac or Chrome. See when a flush helps, what to expect, and how to narrow down a name lookup error that keeps coming back.',
        "headline": 'How to Flush DNS Cache on Windows, Mac, and Chrome',
        "short_title": "Flush DNS Cache",
        "excerpt": 'Clear the local DNS cache, then compare browsers, devices and networks to find where a name lookup fails.',
        "date_published": "2026-11-13",
        "date_modified": '2026-12-18',
        "read_time": "5 min read",
        "tags": ["Flush DNS", "Windows 11", "macOS", "Chrome", "DNS Troubleshooting"],
        "image": '/images/howto/windows-flush-dns-command-prompt.webp',
        "faqs": [('What does flushing the DNS cache actually do?', 'It removes the cached lookup entries for the layer you clear. Windows’ command clears the Windows DNS resolver cache. Chrome’s button clears its host cache. Neither clears the DNS service’s cache or updates a website’s records.'), ('When should I flush my DNS cache?', 'Try it when one device or browser still cannot resolve an address that works elsewhere, especially after a hostname change. A comparison with another device is more useful than repeatedly flushing when the same error appears everywhere.'), ('Does flushing DNS delete my browsing history or saved passwords?', 'No. The cache commands in this guide don’t clear browser history, saved passwords or cookies. You don’t need to use Chrome’s Delete browsing data control.'), ("What does 'Successfully flushed the DNS Resolver Cache' mean?", 'It means the Windows cache command completed. It doesn’t confirm that the hostname now resolves or that the website is reachable. Reopen the address to check that separately.'), ("Why do I need to clear Chrome's DNS cache separately from Windows or Mac?", 'You may not need to. Try Chrome’s host cache if the problem appears in Chrome but the same address already works in another browser, or if the operating-system flush did not change what Chrome shows.'), ('What if flushing DNS does not fix my connection error?', 'Compare the same hostname in another browser, on another device, then on a different network. The pattern helps distinguish a browser, home connection or website problem. Don’t factory-reset your router for a single failing website.')],
        "bottom_line": 'Clear the cache where the problem shows up, then retry the same address. If a single hostname fails from multiple networks, a local cache flush is unlikely to fix it. If every site fails only on your Wi-Fi, troubleshoot the connection before changing DNS.',
        "body_html": """
<p style="font-size:1.075rem;color:var(--text-secondary);line-height:1.75;">If one website fails to open on your computer but works on another device on the same Wi-Fi, a stale DNS entry is one possibility. On Windows, run <code>ipconfig /flushdns</code>. If only Chrome fails, clear its host cache first. On a Mac that uses <code>mDNSResponder</code>, see the Terminal steps below.</p>
<div class="table-wrap" style="overflow-x:auto"><table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th>Where it fails</th>
<th>What to clear</th>
<th>What you should see</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Several Windows apps</td>
<td>Windows DNS resolver cache: <code>ipconfig /flushdns</code></td>
<td>Windows confirms that the DNS Resolver Cache was flushed.</td>
</tr>
<tr class="even">
<td>Several Mac apps</td>
<td>Follow the Mac steps below if your version uses <code>mDNSResponder</code></td>
<td>Check for errors, then retry the same hostname.</td>
</tr>
<tr class="odd">
<td>Only Chrome on this device</td>
<td>Chrome host cache: <code>chrome://net-internals/#dns</code></td>
<td>The <strong>Clear host cache</strong> button may not show a success message. Retry the site.</td>
</tr>
</tbody>
</table></div>
<p>DNS is how your device looks up the address for a hostname. A local cache can remember an old answer or a failed lookup. Clearing the cache makes that device or app drop what it remembered; the DNS service it asks next may still have its own cached answer. That’s why flushing won’t correct a typo, publish a missing record, or bring an offline website back.</p>
<h2 id="windows-dns-flush">Windows</h2>
<h3 id="windows-11-and-windows-10">Windows 11 and Windows 10</h3>
<ol type="1">
<li>Open Start, search for <strong>Command Prompt</strong>, and select <strong>Run as administrator</strong>. If this is a managed computer, don’t bypass the administrator prompt.</li>
<li>Run <code>ipconfig /flushdns</code> and press Enter.</li>
<li>Look for <strong>Successfully flushed the DNS Resolver Cache</strong>. Open the exact hostname again and see whether the browser still shows the same error. If Chrome alone still fails, follow the Chrome steps below.</li>
</ol>
<p><a href="https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig" target="_blank" rel="nofollow noopener">Microsoft’s ipconfig documentation</a> explains that the command clears cached entries, including negative entries (cached failed lookups). It doesn’t change adapter settings, choose a different DNS server or clear the caches of other devices. If your command shows an error, don’t assume the cache was cleared.</p>
<figure>
<img src="/images/howto/windows-flush-dns-command-prompt.webp" width="1200" height="675" loading="lazy" alt="Example of Windows Command Prompt showing ipconfig /flushdns and the DNS Resolver Cache success message">
<figcaption>
Example: Windows confirms the resolver cache flush. Test the site separately.
</figcaption>
</figure>
<h3 id="windows-8-and-windows-7">Windows 8 and Windows 7</h3>
<p>On these older Windows versions, open Start, find <strong>Command Prompt</strong>, right-click it, and select <strong>Run as administrator</strong>. Use <code>ipconfig /flushdns</code> and look for the confirmation. Reopen the same site. The command won’t fix a browser that can no longer connect to a modern site, and it isn’t a reason to keep using an unsupported Windows release online.</p>
<h2 id="mac-dns-flush">Mac</h2>
<h3 id="macos-with-mdnsresponder">macOS with mDNSResponder</h3>
<p>Check <strong>Apple menu → About This Mac</strong> so you know which version you’re troubleshooting. If only one app fails, quit and reopen that app before changing anything system-wide. If several apps on this Mac disagree with another device on the same Wi-Fi, a local cache check makes more sense.</p>
<p>If your Mac uses <code>mDNSResponder</code> as its system resolver and you have administrator access, open <strong>Terminal</strong> and run:</p>
<pre class="code-preview-box"><code>sudo killall -HUP mDNSResponder</code></pre>
<p>The <code>-HUP</code> part matters. It sends a signal to the named service; it is not a command to force it to quit. <a href="https://github.com/apple-oss-distributions/mDNSResponder/blob/mDNSResponder-2559.40.32/mDNSMacOSX/daemon.c#L621-L634" target="_blank" rel="nofollow noopener">Apple’s published macOS resolver source</a> shows the handler purging cached records and restarting DNS queries in that release. Don’t assume all older releases use the same service.</p>
<p>If Terminal asks for your password, it won’t echo what you type. Only proceed on a Mac you administer. A quiet return to the prompt doesn’t confirm that the site is fixed. Reopen the same hostname. If Terminal reports that no matching process was found or you don’t have permission, stop rather than trying a different service name.</p>
<h3 id="older-macos-versions">Older macOS Versions</h3>
<p>Don’t assume the same Terminal instructions apply to every old Mac. Some past releases used different services. Confirm instructions for the exact version before using an administrator command. For a lower-risk first step, quit and reopen the affected apps, or restart the Mac if the problem affects multiple apps and you can interrupt your work. Retry the same hostname before changing DNS settings.</p>
<h2 id="google-chrome-dns-flush">Google Chrome</h2>
<p>If another browser on the same device opens the site but Chrome doesn’t, start with Chrome rather than the router.</p>
<ol type="1">
<li>Enter <code>chrome://net-internals/#dns</code> in Chrome’s address bar.</li>
<li>Click <strong>Clear host cache</strong>. It may do nothing visible when clicked.</li>
<li>Open the same hostname again. If you’re comparing browsers, make sure both use the same hostname, including any <code>www.</code> prefix.</li>
</ol>
<p>The <strong>Sockets</strong> tab at <code>chrome://net-internals/#sockets</code> has a separate <strong>Flush socket pools</strong> control. You generally don’t need it to clear Chrome’s host cache. If you still suspect a reused connection, save active browser work and quit and reopen Chrome. Flushing open connections can interrupt tabs in use. Don’t clear your cookies, browsing history or saved passwords just to troubleshoot a hostname.</p>
<p>On a managed browser, the internal page may be unavailable. If it doesn’t open, compare with another browser and ask your administrator rather than changing policies or installing an extension.</p>
<h2 id="when-to-flush-dns">When to Flush DNS</h2>
<p>DNS can also be working when a site shows <strong>HTTP 403</strong>, <strong>404</strong> or a certificate warning. Those are different failure modes. A cache flush isn’t a reason to bypass a browser warning. If a router login fails at a numeric address such as <a href="/ip/192-168-1-1/">192.168.1.1</a>, the numeric address itself doesn’t need DNS lookup. Start with the <a href="/howto/access-my-router-settings-page/">router access checks</a> instead.</p>
<p>The cleanest clues are a recently moved website still opening on its old server on just one device, or a hostname that used to fail but now works on another device. Check the exact URL first. If almost everything fails, see whether the device has internet access before assuming DNS is at fault.</p>
<div class="table-wrap" style="overflow-x:auto"><table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th>Symptom</th>
<th>First check</th>
<th>What the result tells you</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>DNS_PROBE_FINISHED_NXDOMAIN</code></td>
<td>Check the spelling and compare the same hostname on another device.</td>
<td>If both devices fail, a missing record or upstream answer is possible. Repeated local flushes are unlikely to help.</td>
</tr>
<tr class="even">
<td><code>ERR_NAME_NOT_RESOLVED</code></td>
<td>Try the exact address in a second browser.</td>
<td>If only Chrome fails, clear Chrome’s host cache. If both fail, compare another device before changing settings.</td>
</tr>
<tr class="odd">
<td><code>DNS_PROBE_STARTED</code> doesn’t go away</td>
<td>Try an unrelated known-working site.</td>
<td>If multiple sites fail, troubleshoot the connection or resolver first. The message alone doesn’t identify the cause.</td>
</tr>
<tr class="even">
<td><code>DNS_PROBE_FINISHED_BAD_CONFIG</code></td>
<td>Check whether this is a work/VPN network or a home device with manually configured DNS.</td>
<td>Don’t overwrite required settings. On a home device, compare with a working device first.</td>
</tr>
</tbody>
</table></div>
<h2 id="if-the-problem-continues">If the Problem Continues</h2>
<ul>
<li><strong>Only this device fails:</strong> Try a second browser and compare with another device on the same network. If you recently changed a browser setting, check that before making router-wide changes.</li>
<li><strong>Everything on home Wi-Fi fails, but cellular works:</strong> Check whether other websites work on Wi-Fi. If none do, start with <a href="/howto/wifi-connected-no-internet-android-iphone/">Wi-Fi connected but no internet</a>. If you reboot the router, use its power control or unplug and reconnect it. Expect a brief outage for everyone on the network. Wait for the internet indicator to return to its usual state before retesting. Don’t press the factory-reset button, which can erase its configuration.</li>
<li><strong>The same domain fails on unrelated networks:</strong> If you own the domain, compare DNS answers using the <a href="/tools/dns-propagation/">DNS Propagation Checker</a>. A result there is a comparison point, not proof of what your browser is using. If you don’t own the site and other sites work, the site operator may need to fix the record. When a record has just changed, an upstream resolver may keep the previous answer until its cache lifetime expires. A local flush doesn’t shorten that wait.</li>
<li><strong>The problem only occurs on a VPN or work network:</strong> Ask the network administrator before changing DNS or disabling required protections. Some private hostnames only resolve through the approved connection. For your own home equipment, review the <a href="/howto/change-router-dns/">router DNS guide</a> before making a change that affects everyone.</li>
</ul>
""",
    },

    {
        "slug": "which-port-plug-router-att-gateway",
        "url": "/howto/which-port-plug-router-att-gateway/",
        "anchor_id": "att-gateway-router-port",
        "featured": False,
        "badge": "AT&T Fiber Setup & Bridging",
        "category": "Resets & ISP Bridge",
        "category_key": "recovery",
        "meta_title": 'Which Port Do I Plug My Router Into on an AT&T Gateway?',
        "meta_desc": 'Connect your router to the right AT&T gateway LAN port. Compare the BGW320 blue and yellow ports, check link speed, and see when IP Passthrough helps.',
        "headline": 'Which Port Do I Plug My Router Into on an AT&T Gateway?',
        "short_title": "AT&T Gateway Router Ports",
        "excerpt": 'Connect a personal router to the right AT&T Ethernet port and check the link rate before deciding whether you need IP Passthrough.',
        "date_published": "2026-11-13",
        "date_modified": '2026-12-18',
        "read_time": "5 min read",
        "tags": ["AT&T Gateway", "BGW320", "Router Setup", "IP Passthrough", "Double NAT"],
        "image": None,
        "faqs": [('Which port do I plug into on an AT&T BGW320 gateway?', "Connect a gateway Ethernet LAN port to your own router's WAN port. Use the blue 5Gb LAN port when you need and can negotiate more than gigabit. A yellow LAN port works for gigabit service or for a router with a gigabit WAN port."), ('Can I plug my router into the green or fiber port on an AT&T gateway?', "No. The phone connector and the optical connection aren't Ethernet LAN outputs. On a model with a separate red ONT Ethernet port, that jack is an incoming connection, not a port for your personal router."), ('What is the blue Ethernet port on the AT&T BGW320?', "It's the multi-gig Ethernet LAN port, labeled 5Gb on BGW320 hardware. It can give a compatible router more than a gigabit of wired link capacity. Actual throughput depends on what speed the ports negotiate and on the rest of the network."), ('Why is my internet limited to 1 Gbps on an AT&T 2 Gig or 5 Gig plan?', "Check the wired link rate in your router's WAN status. A yellow gigabit gateway port or gigabit-only router port explains a 1 Gbps link. If the WAN link is faster, look at the router's LAN port, the test device and any switch between them."), ('Why do I need to enable IP Passthrough on my AT&T gateway?', "You normally don't need it just to get online or extend Wi-Fi. Use it when your supported gateway needs to supply its WAN IPv4 address to your own router. If you only want more Wi-Fi coverage on the same network, access-point mode is usually the simpler fit."), ('Will IP Passthrough turn off Wi-Fi on my AT&T gateway?', 'No. The gateway Wi-Fi settings are separate. Leave them enabled if devices still use them. If you decide to disable them, move those clients and arrange a wired way to manage the gateway first.')],
        "bottom_line": 'Connect LAN on the AT&amp;T gateway to WAN on your router. Confirm the link first, then the router’s WAN address, then that a client can browse. A BGW320’s blue 5Gb port is useful when both ends support multi-gig Ethernet. Change IP Passthrough only when you need the personal router to receive the WAN IPv4 address.',
        "body_html": """
<p style="font-size:1.075rem;color:var(--text-secondary);line-height:1.75;">Connect an <strong>Ethernet LAN port on the AT&amp;T gateway</strong> to the <strong>WAN or Internet port on your own router</strong>. On a BGW320, use the blue 5Gb LAN port when both devices support a link above 1 Gbps. A yellow gigabit LAN port works for a standard gigabit connection. Leave the incoming fiber or ONT cable where it is.</p>
<h2 id="correct-connection">Correct Connection</h2>
<pre class="code-preview-box"><code>AT&amp;T gateway Ethernet LAN → Ethernet cable → your router WAN / Internet</code></pre>
<p>The AT&amp;T gateway still handles the connection to your internet service. The cable above connects your router to that gateway; it doesn’t replace the fiber or the gateway itself. If the AT&amp;T connection already works, leave its incoming connection and power alone while seating the new Ethernet cable.</p>
<p>Make sure your router is in <strong>router mode</strong> for this diagram. If you’re adding Wi-Fi coverage and want the AT&amp;T gateway to keep managing all devices, use your router’s documented <a href="/howto/two-routers-access-point-mode/">access-point mode</a>. Its uplink port can differ from the router-mode port. Follow the app or manual rather than assuming every access point uses the same jack.</p>
<h2 id="which-att-port-to-use">Which AT&amp;T Port to Use</h2>
<p>The BGW320 has three yellow gigabit LAN ports and a blue LAN port labeled <strong>5Gb</strong>. Follow labels rather than resemblance: the red <strong>ONT</strong> jack can accept an Ethernet plug, but it is the gateway’s incoming WAN port. The <a href="https://fccid.io/2ADZRBGW320/User-Manual/User-Manual-4471406.pdf#page=38" target="_blank" rel="nofollow noopener">Nokia BGW320-505 product guide</a> shows these jacks separately. Check the label on your unit, particularly if its ports look different from a product photo.</p>
<div class="table-wrap" style="overflow-x:auto"><table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<thead>
<tr class="header">
<th>Your connection</th>
<th>AT&amp;T gateway end</th>
<th>Your router end</th>
<th>What to check</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>BGW320 with gigabit service or a gigabit-only router</td>
<td>A yellow Ethernet LAN port</td>
<td>WAN / Internet</td>
<td>The router reports a link at 1 Gbps, if it shows a link-rate value.</td>
</tr>
<tr class="even">
<td>BGW320 with faster service and a compatible router</td>
<td>Blue 5Gb Ethernet LAN port</td>
<td>The port assigned as multi-gig WAN</td>
<td>Check the actual negotiated rate. A port advertised at a higher maximum may not support every intermediate Ethernet speed.</td>
</tr>
<tr class="odd">
<td>BGW210 or another gateway</td>
<td>A port the model labels Ethernet LAN</td>
<td>WAN / Internet</td>
<td>Use your model’s manual to identify LAN ports and their speed. Don’t assume it has the BGW320’s blue port.</td>
</tr>
</tbody>
</table></div>
<p>A link rated at 1 Gbps normally delivers less than 1 Gbps of measured application traffic. That figure describes the cable between these two devices, not the speed of every device connected straight to the AT&amp;T gateway. With a 2.5 Gbps WAN link, for example, a single connection behind your router can’t use a full 5 Gbps of service. Check the router’s WAN <strong>and</strong> LAN capabilities if one wired computer needs multi-gig speeds.</p>
<h3 id="do-not-plug-your-router-into-these-sockets">Do Not Plug Your Router Into These Sockets</h3>
<ul>
<li>The <strong>fiber/SFP</strong> bay or <strong>red ONT</strong> port is for the connection coming into the gateway. Don’t unplug or move the existing service cable.</li>
<li>The <strong>phone</strong> jack is for voice service. It doesn’t hand off internet service to your router.</li>
<li>A <strong>USB</strong> connector and the power input also aren’t network ports. Use an Ethernet jack labeled LAN.</li>
</ul>
<h2 id="how-to-connect-your-router">How to Connect Your Router (Step-by-Step)</h2>
<h3 id="check-that-the-gateway-works">Check That the Gateway Works</h3>
<p>Before changing anything, open a known-working site from a device connected to the AT&amp;T gateway. If that connection already fails, a second router won’t restore it. Resolve the gateway or service problem first. Write down which mode your personal router is in if you may need to undo the setup.</p>
<h3 id="connect-ethernet-cable-to-att-gateway-lan">Connect Ethernet Cable to AT&amp;T Gateway LAN</h3>
<p>Choose an unused LAN port and push in the connector until it clicks. Use a known-good Ethernet cable rated for the speeds and distance in your setup. For a multi-gig plan on BGW320, start with the blue jack, then measure the link rather than assuming that buying a different cable will fix it.</p>
<h3 id="connect-opposite-end-to-router-waninternet-port">Connect Opposite End to Router WAN/Internet Port</h3>
<p>Look for <strong>WAN</strong>, <strong>Internet</strong> or a globe icon. On hardware with a configurable WAN/LAN jack, the label alone isn’t enough: select the intended port in the router’s setup screen. Leave the rest of the router’s LAN ports available for your own wired devices.</p>
<h3 id="if-needed-restart-the-att-gateway-first">If Needed, Restart the AT&amp;T Gateway First</h3>
<p>A reboot isn’t required just to insert a cable. If a link or lease won’t come up and you choose to reboot, expect service to pause for everyone using it. Restart the gateway first and wait for its service indicator to reach the normal state documented for that model. Don’t use the factory-reset button.</p>
<h3 id="power-on-your-third-party-router">Power On Your Third-Party Router</h3>
<p>If it was already on, check its WAN status before rebooting it. In a normal setup behind this gateway the router’s WAN should obtain addressing automatically. On a BGW320, a lit Ethernet link indicator shows a connected device; it doesn’t prove that your router has an address or that internet service is up.</p>
<h3 id="connect-your-device-and-test-access">Connect Your Device and Test Access</h3>
<p>Join the personal router’s Wi-Fi by name or plug the test computer into one of its LAN ports. Open two websites and check the personal router’s WAN page. If websites load but the WAN IPv4 address is in the gateway’s private LAN range, that’s a working connection behind another router. It’s a separate question whether you want to change that routing arrangement.</p>
<h2 id="avoid-double-nat">Avoid Double NAT: When IP Passthrough Helps</h2>
<p>If both boxes are routing, traffic from your personal router’s LAN may be translated twice. This is called double NAT. Everyday browsing can work under double NAT, so a working setup doesn’t need to change just because two boxes are connected.</p>
<div class="table-wrap" style="overflow-x:auto"><table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th>What you want</th>
<th>Configuration worth considering</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>More Wi-Fi coverage with one home network</td>
<td>Keep the AT&amp;T gateway routing and use the other unit’s supported access-point mode.</td>
</tr>
<tr class="even">
<td>A separate network for your own router and no need for incoming access</td>
<td>Router mode can work behind the gateway without changing passthrough. Ensure the two LAN subnets differ.</td>
</tr>
<tr class="odd">
<td>Personal router handles your network and needs the gateway-assigned WAN IPv4 address</td>
<td>On a supported model, consider IP Passthrough to the router’s WAN interface. Keep the personal router’s firewall on.</td>
</tr>
</tbody>
</table></div>
<p>Double NAT can complicate some inbound connections or games. It does not automatically break every VPN, game or smart-home device. IP Passthrough is also not the same as removing the AT&amp;T gateway or bridging every downstream device. It hands the gateway-assigned WAN address to the selected device; other clients can still use the gateway’s private network.</p>
<h2 id="enable-ip-passthrough">How to Enable IP Passthrough on an AT&amp;T Gateway</h2>
<p>These steps apply to BGW210/BGW320 firmware with <strong>Firewall → IP Passthrough</strong>. If the control isn’t present, check your exact model with AT&amp;T rather than substituting another model’s procedure. Do the change while you can still connect to the gateway directly, and note the current setting so you can roll it back.</p>
<h3 id="connect-to-the-att-gateway">Connect to the AT&amp;T Gateway</h3>
<p>Use a gateway LAN port or its Wi-Fi. If the personal router is already connected, make sure you’re connected to the gateway itself for these changes, not just the router’s downstream Wi-Fi.</p>
<h3 id="open-the-gateway-management-page">Open the Gateway Management Page</h3>
<p>On the gateway’s network, type <a href="/ip/192-168-1-254/">192.168.1.254</a> in the address bar using the local management address for your model. Confirm the screen belongs to your own AT&amp;T gateway before entering anything. If that address doesn’t open, use the gateway’s label or <a href="/isp/att-fiber-gateway-login-admin-access/">model login help</a> rather than forcing a different address.</p>
<h3 id="navigate-to-firewall-settings">Navigate to Firewall Settings</h3>
<p>Open <strong>Firewall</strong> and then <strong>IP Passthrough</strong>. Don’t disable packet filters or your router’s firewall to get through these steps. AT&amp;T documents a dedicated setting for the selected device.</p>
<h3 id="authenticate-with-device-access-code">Authenticate with Device Access Code</h3>
<p>If prompted, use the gateway’s <strong>Device Access Code</strong>, or the replacement you set. It isn’t necessarily the Wi-Fi password. Keep it private and don’t post a photo of the label when troubleshooting.</p>
<h3 id="configure-passthrough-parameters">Configure Passthrough Parameters</h3>
<p>In <strong>Allocation Mode</strong>, choose <strong>Passthrough</strong>. In <strong>Passthrough Mode</strong>, choose <strong>DHCPS-fixed</strong>. Pick the personal router’s actual <strong>WAN MAC address</strong> for the Ethernet WAN port you’re using, then save the setting. Get the MAC from its Internet or WAN status page or the documentation for that port. The Wi-Fi or LAN MAC may be different, and guessing from the last character can select the wrong device.</p>
<p>The personal router’s Internet connection should be set to obtain its address via DHCP. The fixed choice on the gateway identifies the one device receiving the lease; it doesn’t mean you should manually type a static WAN address into your own router. See <a href="https://www.att.com/support/article/internet/KM1322413/" target="_blank" rel="nofollow noopener">AT&amp;T’s model guidance</a>.</p>
<h3 id="decide-whether-to-keep-att-gateway-wi-fi">Decide Whether to Keep AT&amp;T Gateway Wi-Fi</h3>
<p>IP Passthrough doesn’t turn off the gateway’s Wi-Fi. Keep it on if devices still depend on it. If you intend to use only the personal router’s network, move those devices first and confirm you can reach the gateway by Ethernet before disabling its Wi-Fi. This is a separate choice, not a passthrough requirement.</p>
<h3 id="save-settings-and-renew-the-routers-wan-lease">Save Settings and Renew the Router’s WAN Lease</h3>
<p>Follow any restart prompt from the gateway, let it reconnect, then renew the personal router’s WAN lease or restart that router. Check its WAN IPv4 address against the gateway’s broadband IPv4 address and open a website from the personal router’s network. That confirms the address and ordinary internet connection; it doesn’t guarantee any particular inbound service works.</p>
<p>If the setting interrupts service, reconnect directly to the AT&amp;T gateway and restore the allocation mode you recorded. Save it and renew the router’s lease again. A factory reset isn’t needed to reverse this change.</p>
<h2 id="common-mistakes">Common Mistakes to Avoid</h2>
<p><strong>Overlapping LAN subnets.</strong> If the personal router’s LAN and the AT&amp;T gateway LAN are both using the same private subnet, the router may not know which side to reach. In router mode, put the personal LAN on a free private subnet using its own setup guide. Changing that address will disconnect current clients briefly. If you just want one network, use access-point mode instead.</p>
<p><strong>Treating WAN link rate as a speed test.</strong> The port status can show a 2.5 Gbps link while Wi-Fi or a downstream Ethernet port is slower. Check each link in the path. If the WAN status itself shows 100 Mbps unexpectedly, reseat the plug and try a known-good cable and port before changing firewall or IP settings.</p>
<p><strong>Mixing separate networks unintentionally.</strong> Devices on AT&amp;T Wi-Fi and devices behind the personal router can still reach the internet. They may not discover each other locally. For devices such as a phone and its printer, try joining both to the same LAN before troubleshooting the hardware.</p>
<h2 id="troubleshooting">Troubleshooting Connection Issues</h2>
<div class="table-wrap" style="overflow-x:auto"><table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th>What you see</th>
<th>First check</th>
<th>What to do next</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>No Ethernet link</td>
<td>Check that both devices have power, both plugs click in, and the router jack is assigned to WAN.</td>
<td>Try a known-good cable; test an alternate LAN port. Don’t move the service cable.</td>
</tr>
<tr class="even">
<td>Link is up but your router has no WAN address</td>
<td>Confirm its Internet type is DHCP and that the gateway already works directly.</td>
<td>Renew the router’s WAN lease and check that the two LAN subnets aren’t overlapping.</td>
</tr>
<tr class="odd">
<td>Personal router has a private WAN IPv4 and internet works</td>
<td>Check whether IP Passthrough was configured, and whether it was needed.</td>
<td>Leave a working setup alone if you only need everyday internet. If you configured passthrough, confirm the selected WAN MAC and renew the lease.</td>
</tr>
<tr class="even">
<td>Speed stops near gigabit</td>
<td>Read both the negotiated WAN rate and the test computer’s wired link rate.</td>
<td>Check for a yellow gigabit gateway port, a gigabit-only router port or an intermediate switch.</td>
</tr>
<tr class="odd">
<td>Gateway works but a printer or local app can’t see a device</td>
<td>Check which Wi-Fi or LAN each device uses.</td>
<td>Put them on the same intended network before trying settings changes.</td>
</tr>
</tbody>
</table></div>
<p>If the gateway connection works by itself but fails through your router, keep the test on Ethernet until you know which step fails. A Wi-Fi device can remain attached to the wrong saved network even after you move the cable. Check the network name before attributing a speed result to the new router. For the first speed check, pause large downloads and compare a wired test behind the personal router with a wired test at the gateway. If either Ethernet adapter reports only 1 Gbps, that test cannot establish whether the service itself is delivering 2 or 5 Gbps.</p>
""",
    },

    {
        "slug": "how-to-enable-upnp-router-gaming-consoles",
        "url": "/howto/how-to-enable-upnp-router-gaming-consoles/",
        "anchor_id": "enable-upnp-gaming",
        "featured": False,
        "badge": "Gaming & NAT",
        "category": "Security & DNS",
        "category_key": "security",
        "meta_title": 'How Do I Enable UPnP on My Router for Gaming Consoles?',
        "meta_desc": 'Find UPnP on your home router, compare NAT results on PS5, Xbox or Switch, and check whether double NAT explains why multiplayer or voice chat still fails.',
        "headline": "How Do I Enable UPnP on My Router for Gaming Consoles?",
        "short_title": "Enable UPnP for Gaming",
        "excerpt": 'Find UPnP on your home router, compare NAT results on PS5, Xbox or Switch, and check whether double NAT explains why multiplayer or voice chat still fails.',
        "date_published": "2026-11-14",
        "date_modified": '2026-12-18',
        "read_time": "5 min read",
        "tags": ["UPnP", "Gaming NAT", "PS5", "Xbox Series X", "Nintendo Switch"],
        "image": None,
        "faqs": [('What is UPnP on a router and why is it important for gaming?', 'On supported routers, UPnP lets a console request an incoming port mapping automatically. It can matter for certain peer-to-peer features, such as hosting or joining a particular lobby. A game that uses a relay or dedicated server may work fine with the feature off.'), ('Does enabling UPnP give my console an Open NAT type?', "It can change the result, but there's no guarantee. The game, router and any upstream NAT all matter. Compare the same console's report before and after, and check whether the specific multiplayer or chat feature now works."), ('Is UPnP safe to enable on a home router?', "There's a trade-off: local apps that can reach the router's UPnP service may be able to request mappings too. Leave it off when you don't need it. If you use it, keep the router updated, use a trusted home network, and review what the router has mapped if it shows a list."), ('Should I use UPnP or manual port forwarding for console gaming?', "Neither is needed for a game that works. For a specific NAT problem, start with the console maker's diagnostic guidance. On a home router you administer, a reversible UPnP test is easier to compare than adding a bundle of rules. Try only one method at a time."), ('What should I do if my router does not have a UPnP setting?', "Look up its exact model and operating mode, then check the official app or provider support page. An access point may not show the switch because a different box handles routing. If the provider doesn't offer the setting, ask what it supports rather than looking for a hidden menu."), ('Why is my NAT type still Strict even with UPnP enabled?', "The router might have accepted a local mapping while another router or the ISP still controls the upstream connection. Check for two routing devices first, and ask the provider about shared addressing if there's only one. Don't disable the firewall to see whether the label changes.")],
        "bottom_line": "Run the console's network test before and after changing UPnP, then retry the exact task that failed. Keep the change only if it helps on a trusted home network. If it doesn't, restore the original setting and use the error message to decide what to check next.",
        "body_html": '<div class="answer-box"><p>If one console can\'t host a lobby or join party chat, run its NAT test before changing your router. Try Universal Plug and Play (UPnP) only on a trusted home network you manage. Enable it on the router doing NAT, retest the console, and turn it back off if the problem doesn\'t improve.</p></div>\n<p><strong>Quick Answer: How to Enable UPnP for Gaming Consoles</strong></p>\n<p>Open your own router\'s admin page or app and find its UPnP switch, often under NAT or advanced settings. Save the change, relaunch the affected game, and compare the console\'s NAT result and the feature that was failing. If both worked before, leave the setting alone.</p>\n<h2 id="what-upnp-does">What UPnP Does</h2>\n<p>When a compatible game or console needs a direct incoming connection, it can ask a router with UPnP enabled for a port mapping. The router translates traffic arriving at that port to a particular device on your home network. Without the mapping, the router normally has no way to know which device should receive an unsolicited connection.</p>\n<p>This matters most when you\'re hosting a session or connecting directly to another player. Some games use dedicated servers or relay traffic instead, and may work fine with UPnP off. A mapping on your home router doesn\'t change the Wi-Fi signal, make downloads faster, or alter settings at your internet provider.</p>\n<h2 id="when-to-enable-upnp">When to Enable UPnP</h2>\n<p>Test the thing that\'s failing before changing anything. It\'s possible to download an update and still have trouble hosting. It\'s also possible to see a less permissive NAT result while the games and chat you use work normally.</p>\n<div class="table-wrap" tabindex="0" role="region" aria-label="Troubleshooting reference" style="overflow-x:auto"><table>\n<colgroup>\n<col style="width: 50%" />\n<col style="width: 50%" />\n</colgroup>\n<thead>\n<tr class="header">\n<th scope="col">What you see</th>\n<th scope="col">What to check first</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>One game can\'t connect, but others work</td>\n<td>Check the game\'s service status and try another lobby. A router-wide change is a poor first move for a single outage.</td>\n</tr>\n<tr class="even">\n<td>Matchmaking or party chat repeatedly fails, and the console flags restrictive NAT</td>\n<td>Note the current NAT result. A short UPnP test on your own trusted network can help separate a mapping issue from other causes.</td>\n</tr>\n<tr class="odd">\n<td>Games lag or the console loses Wi-Fi</td>\n<td>Try Ethernet if available and repeat the same activity. If drops stop on the cable, investigate Wi-Fi before changing NAT.</td>\n</tr>\n<tr class="even">\n<td>Xbox reports Double NAT, or you have an ISP gateway plus your own router</td>\n<td>Identify which boxes are in router mode. A mapping on just one may not reach through the other.</td>\n</tr>\n</tbody>\n</table></div>\n<p>If you\'re gaming in a dorm, hotel, or on another network you don\'t administer, leave its settings alone and ask the network operator what it supports.</p>\n<h2 id="how-to-enable-upnp">How to Enable UPnP on a Standard Router</h2>\n<h3 id="connect-to-your-local-network">Connect to Your Local Network</h3>\n<p>Join your main home Wi-Fi or use Ethernet. If the console is on a guest network, check which network it is actually connected to. Don\'t disable guest isolation to force the test. On a trusted home network, connect the console to the main network for a like-for-like test.</p>\n<h3 id="open-your-router-management-portal">Open Your Router Management Portal</h3>\n<p>Use your router\'s official app, or check the <strong>Router</strong> or <strong>Default Gateway</strong> address on a connected device and enter it in the browser address bar. See <a href="/find-router-ip/">how to find your router IP</a> if you don\'t know it. Before entering a password, confirm that the login page or status page matches your device.</p>\n<h3 id="sign-in-with-admin-credentials">Sign In with Admin Credentials</h3>\n<p>Use the router admin credentials you set or the provider account for the official app. Your Wi-Fi password may be different. If the expected local page doesn\'t open, use the <a href="/howto/why-is-192-168-1-1-not-working/">router login troubleshooting guide</a> rather than guessing a different address or skipping an unexpected certificate warning.</p>\n<h3 id="navigate-to-the-upnp-menu">Navigate to the UPnP Menu</h3>\n<p>Use the NAT router, which may be the ISP gateway even when your mesh provides the Wi-Fi. A mesh in bridge or access-point mode normally isn\'t the device doing NAT. Consult the manual for the exact model if the setting isn\'t where you expect it.</p>\n<h3 id="turn-upnp-on-and-save">Turn UPnP On and Save</h3>\n<p>Note its starting state, turn the switch on and save. Reopen the screen to check that it stayed on. Keep the firewall and remote administration settings as they were. If UPnP was already enabled, don\'t add manual rules on top of it to see what sticks; move to the troubleshooting checks below.</p>\n<h3 id="reboot-the-router-and-gaming-console">Reboot the Router and Gaming Console</h3>\n<p>Fully close the game and restart the console if the first retest is unchanged. Restart the router only if its instructions require it or you need to rule out a stale state; doing so briefly disconnects everyone. Wait for internet access to return, then rerun the NAT test and retry the same lobby or chat.</p>\n<h2 id="popular-routers">Enable UPnP on Popular Router Brands</h2>\n<div class="table-wrap" tabindex="0" role="region" aria-label="Troubleshooting reference" style="overflow-x:auto"><table>\n<colgroup>\n<col style="width: 33%" />\n<col style="width: 33%" />\n<col style="width: 33%" />\n</colgroup>\n<thead>\n<tr class="header">\n<th scope="col">Router or app</th>\n<th scope="col">Where to look on supported models</th>\n<th scope="col">What to confirm</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>TP-Link Archer</td>\n<td><strong>Advanced → NAT Forwarding → UPnP</strong></td>\n<td>Match your Archer model and hardware revision. If there\'s a service list, it shows what the router has mapped, not whether a friend can join.</td>\n</tr>\n<tr class="even">\n<td>TP-Link Deco</td>\n<td><strong>More → Advanced → NAT Forwarding → UPnP</strong> in the Deco app</td>\n<td>If your Deco is an access point, check the upstream router instead.</td>\n</tr>\n<tr class="odd">\n<td>NETGEAR Nighthawk or Orbi</td>\n<td><strong>Advanced → Advanced Setup → UPnP</strong> on models that expose it</td>\n<td>Leave advertisement settings at their existing values while testing. Change only the UPnP switch.</td>\n</tr>\n<tr class="even">\n<td>ASUS RT-Series or ROG Rapture</td>\n<td><strong>WAN → Internet Connection → Enable UPnP</strong> in supported ASUS web interfaces</td>\n<td>Look in the WAN internet connection settings, not the separate Virtual Server page.</td>\n</tr>\n<tr class="odd">\n<td>Linksys Velop or Hydra</td>\n<td><strong>Connectivity → Administration</strong> on supported Smart WiFi web interfaces</td>\n<td>Menu availability varies. Don\'t turn on unrelated options such as allowing local devices to disable internet access.</td>\n</tr>\n<tr class="even">\n<td>Spectrum Wi-Fi 6 routers</td>\n<td><strong>Advanced Settings</strong> for the assigned router in <strong>My Spectrum</strong>, where available</td>\n<td>If the switch is missing, check Spectrum\'s documentation for your equipment. Don\'t assume all Spectrum gateways offer it.</td>\n</tr>\n</tbody>\n</table></div>\n<h2 id="console-setup">How to Verify NAT Type on Gaming Consoles</h2>\n<div class="table-wrap" tabindex="0" role="region" aria-label="Troubleshooting reference" style="overflow-x:auto"><table>\n<colgroup>\n<col style="width: 33%" />\n<col style="width: 33%" />\n<col style="width: 33%" />\n</colgroup>\n<thead>\n<tr class="header">\n<th scope="col">Console</th>\n<th scope="col">Where to run the test</th>\n<th scope="col">How to interpret it</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>PlayStation 5 (PS5)</td>\n<td><strong>Settings → Network → Connection Status → Test Internet Connection</strong></td>\n<td>Type 3 can interfere with some connection features. Type 2 can work behind a home router and doesn\'t prove UPnP is on. Don\'t chase Type 1 by taking the console outside the firewall.</td>\n</tr>\n<tr class="even">\n<td>Xbox Series X|S &amp; Xbox One</td>\n<td><strong>Settings → General → Network settings → Test NAT type</strong></td>\n<td>Record Open, Moderate, or Strict, and note any separate <strong>Double NAT</strong> or <strong>UPnP not successful</strong> message. Test multiplayer or party chat separately.</td>\n</tr>\n<tr class="odd">\n<td>Nintendo Switch</td>\n<td><strong>System Settings → Internet → Test Connection</strong></td>\n<td>Record the letter-grade NAT result. Results don\'t translate directly to Xbox or PlayStation labels; compare before and after on the same Switch.</td>\n</tr>\n</tbody>\n</table></div>\n<p><strong>A fair before-and-after test:</strong> Keep the console on the same Wi-Fi network or Ethernet connection for both runs. Write down the NAT result and error message, then use the same game account and try the same activity with the same friend if possible. If you changed the Wi-Fi connection, switched game servers, and toggled UPnP all at once, you won\'t know which change mattered.</p>\n<p>A console\'s network test can tell you whether it got online and what kind of NAT result it saw. It can\'t confirm every game\'s lobby or chat behavior. PlayStation Network sign-in failing, for example, is a different observation from signing in successfully and not being able to join just one friend\'s lobby.</p>\n<p>If the NAT label improves but the original symptom is still there, check the game or platform\'s status and the exact error message. Conversely, if the feature works even though the label didn\'t change, a different label isn\'t a reason by itself to make more changes.</p>\n<h2 id="upnp-vs-port-forwarding">UPnP vs. Manual Port Forwarding: Which Should You Use?</h2>\n<div class="table-wrap" tabindex="0" role="region" aria-label="Troubleshooting reference" style="overflow-x:auto"><table>\n<colgroup>\n<col style="width: 33%" />\n<col style="width: 33%" />\n<col style="width: 33%" />\n</colgroup>\n<thead>\n<tr class="header">\n<th scope="col">Question</th>\n<th scope="col">UPnP</th>\n<th scope="col">Manual port forwarding</th>\n</tr>\n</thead>\n<tbody>\n<tr class="odd">\n<td>Who chooses what gets mapped?</td>\n<td>A compatible app or device asks the router for a mapping.</td>\n<td>You specify the service and device yourself.</td>\n</tr>\n<tr class="even">\n<td>What happens after the session?</td>\n<td>Lifetime and cleanup depend on the client and router; don\'t assume the entry disappears immediately.</td>\n<td>The rule generally stays configured until you remove or disable it.</td>\n</tr>\n<tr class="odd">\n<td>What if two consoles need the same external port?</td>\n<td>A router can\'t send one external port and protocol to two devices at once. A game that uses alternatives may still work.</td>\n<td>A fixed rule points to one destination. Don\'t duplicate it for another console.</td>\n</tr>\n<tr class="even">\n<td>Does it fix NAT outside your home router?</td>\n<td>No.</td>\n<td>No.</td>\n</tr>\n</tbody>\n</table></div>\n<p>Leave both off when your games already work. If the console\'s test and your symptoms point to NAT, try one change at a time. <a href="/howto/port-forwarding-gaming-servers/">Manual port forwarding</a> is a separate option for a documented service, not an automatic substitute when the UPnP switch is missing.</p>\n<h2 id="troubleshooting">Troubleshooting UPnP &amp; NAT Issues</h2>\n<p><strong>Two routers in a row:</strong> An ISP gateway can still be routing even when you use a separate mesh for Wi-Fi. Check the operating mode of both devices and whether the downstream router\'s internet address is coming from the ISP gateway. There\'s no need to reset either box to identify that arrangement. If you only need the second device for coverage, check whether it supports <a href="/howto/two-routers-access-point-mode/">access-point mode</a> and which features it loses in that mode. Ask your provider before changing its equipment.</p>\n<p><strong>One console works, a second doesn\'t:</strong> Test each console on its own, then test both at the same time. If the failure appears only when both are playing, look for a game or console option documented for that situation. Note which device fails and avoid stacking manual rules on top of UPnP; that makes it harder to tell which mapping the router is using.</p>\n<p><strong>Provider-side NAT:</strong> If there is no second home router and your gateway shows a shared WAN address, ask the provider whether your service uses carrier-grade NAT (CGNAT). A local port mapping doesn\'t change provider-side NAT. Give the provider your console result and error message rather than assuming you need to pay for a static address.</p>\n<p><strong>UPnP is already on but doesn\'t help:</strong> Confirm the console is on the network of that router, check for a manufacturer firmware update, and retest after restarting the console. If your router shows a mapping list, a relevant entry tells you the router accepted a request, not that external peers can reach it. An empty list while the game is closed says very little.</p>\n<p><strong>You\'re done testing:</strong> Restore the original setting if there was no clear improvement. Keep remote admin and DMZ off for this test, and don\'t disable the router\'s firewall. On routers with a properly <a href="/howto/guest-wifi-network-setup/">isolated guest network</a>, keep visitors and devices you don\'t trust separate from the main network.</p>\n<h3 id="manufacturer-references">Manufacturer references</h3>\n<ul>\n<li><a href="https://www.tp-link.com/us/blog/2531/" target="_blank" rel="nofollow noopener">TP-Link: UPnP on Archer and Deco</a></li>\n<li><a href="https://kb.netgear.com/24306/What-is-UPnP-and-how-do-I-enable-it-on-my-NETGEAR-router" target="_blank" rel="nofollow noopener">NETGEAR: UPnP settings</a></li>\n<li><a href="https://www.asus.com/us/support/faq/1011715/" target="_blank" rel="nofollow noopener">ASUS: WAN settings</a></li>\n<li><a href="https://support.linksys.com/kb/article/292-en/" target="_blank" rel="nofollow noopener">Linksys: Smart WiFi Connectivity settings</a></li>\n<li><a href="https://www.spectrum.net/support/internet/managing-advanced-settings-my-spectrum-app" target="_blank" rel="nofollow noopener">Spectrum: Advanced settings in My Spectrum</a></li>\n<li><a href="https://www.playstation.com/en-au/support/error-codes/ps5/np-104627-0/" target="_blank" rel="nofollow noopener">PlayStation: PS5 connection test</a></li>\n<li><a href="https://en-americas-support.nintendo.com/app/answers/detail/a_id/22462/~/how-to-use-the-internet-connection-test-on-nintendo-switch" target="_blank" rel="nofollow noopener">Nintendo: connection test</a></li>\n</ul>\n'
    },    {
        "slug": "wifi-connected-no-internet-android-iphone",
        "url": "/howto/wifi-connected-no-internet-android-iphone/",
        "anchor_id": "wifi-connected-no-internet-android-iphone",
        "featured": False,
        "badge": "Mobile & Wi-Fi Troubleshooting",
        "category": "Wi-Fi & Mesh",
        "category_key": "wifi",
        "meta_title": 'Wi-Fi Connected but No Internet on Android & iPhone',
        "meta_desc": 'Wi-Fi connects but sites won’t load on Android or iPhone? Test another device, check public Wi-Fi sign-in, and trace phone, router, or provider issues.',
        "headline": 'Wi-Fi Connected but No Internet on Android & iPhone',
        "short_title": "Fix Wi-Fi Connected but No Internet",
        "excerpt": 'Find out why Wi-Fi connects but the internet fails on an Android or iPhone; test another device before changing settings.',
        "date_published": "2026-03-28",
        "date_modified": '2026-12-18',
        "read_time": "8 min read",
        "tags": ["Wi-Fi", "Android", "iPhone", "DNS", "Troubleshooting"],
        "image": "/images/howto/wifi-connected-no-internet-troubleshooting.webp",
        "image_alt": "A hand holds a smartphone with a blank screen beside a home Wi-Fi router.",
        "faqs": [('Why does my phone say Connected without internet or No internet connection?', 'The phone has joined Wi-Fi but hasn’t confirmed internet access. The network may require sign-in, have an upstream outage, or block the phone’s connectivity check. Try two sites and a second device on the same network to narrow it down.'), ('Will resetting network settings delete my photos, messages, or apps?', 'The network-only reset does not erase those items. It does remove or reset network settings, and the exact effects depend on the phone and reset option. Read the confirmation and make sure you haven’t selected a full phone erase.'), ('Why does Wi-Fi work on my laptop or TV but not on my phone?', 'First make sure they’re using the same network name. Then test your phone on a different known-working Wi-Fi network. That distinction is more useful than changing router settings when everyone else can get online.'), ('How do I know if the Wi-Fi problem is my phone or my router?', 'Try the same sites on a second device on the same Wi-Fi. If both fail, try a wired device where possible. If only the phone fails, see whether it works on another network before assuming the phone itself needs repair.'), ('Why do apps like WhatsApp work on Wi-Fi but web browsers will not open pages?', 'The app might show cached content, use cellular data, or reach a different service that still works. With cellular temporarily off, compare two unrelated sites and verify the app can fetch something new. Browser-only failures don’t prove a DNS outage.'), ('What is the difference between Android Private DNS and iPhone Manual DNS?', 'Android Private DNS is a device setting that can specify an encrypted DNS provider by hostname. Manual DNS in iPhone Wi-Fi settings applies to the selected network. Apps, VPNs and installed profiles may use separate settings.')],
        "bottom_line": 'Use the second-device test before you start changing settings. When both devices fail, check the home connection or finish the public network’s sign-in. When one phone fails, start with reconnecting it. Save network resets and router changes for cases where the simpler checks point to them.',
        "body_html": """
<p style="font-size:1.075rem;color:var(--text-secondary);line-height:1.75;">If your Android or iPhone is connected to Wi-Fi but pages won’t load, test a second device on the same network first. If both fail, check the router or internet provider. If only your phone fails, reconnect it and check its network settings. On hotel or airport Wi-Fi, finish the sign-in before changing anything.</p>
<figure class="guide-figure">
<img src="/images/howto/wifi-connected-no-internet-troubleshooting.webp" width="1200" height="675" fetchpriority="high" alt="A hand holds a smartphone with a blank screen beside a home Wi-Fi router.">
<figcaption>
Test another device on the same Wi-Fi before changing router settings.
</figcaption>
</figure>
<h2 id="quick-diagnostic-table">Quick Diagnostic Table</h2>
<p>The Wi-Fi symbol tells you the phone joined a network. It doesn’t prove the network can reach the internet. Use the results below to decide whether to work on the phone, the Wi-Fi, or the internet connection.</p>
<div class="table-wrap" style="overflow-x:auto"><table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th>What happens</th>
<th>What it narrows down</th>
<th>Try this next</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Only this phone fails on home Wi-Fi</td>
<td>The phone or its connection to this particular network needs a closer look.</td>
<td>Test the phone on another known-working Wi-Fi network. Check the saved connection before changing the router.</td>
</tr>
<tr class="even">
<td>Two devices on the same home Wi-Fi can’t load two unrelated sites</td>
<td>It’s less likely that one app or one phone is the cause.</td>
<td>Check your gateway status and provider outage information.</td>
</tr>
<tr class="odd">
<td>Home Wi-Fi fails, but a wired computer works</td>
<td>The internet reaches at least one wired device; the wireless path or network settings may differ.</td>
<td>Check the Wi-Fi network name, signal and guest settings before touching WAN settings.</td>
</tr>
<tr class="even">
<td>A hotel, airport or café network shows “No internet”</td>
<td>A sign-in, time limit or device limit may apply.</td>
<td>Look for the network’s sign-in prompt and confirm the network with staff.</td>
</tr>
<tr class="odd">
<td>One website fails, but other pages open</td>
<td>The whole connection isn’t down.</td>
<td>Try the same address on another device. Check the site or browser before changing DNS.</td>
</tr>
<tr class="even">
<td>The problem started just after you changed VPN, DNS or router settings</td>
<td>The last change gives you a specific, reversible test.</td>
<td>Restore that one setting where authorized, then retry the same pages.</td>
</tr>
</tbody>
</table></div>
<h2 id="first-steps">First Steps</h2>
<p>Open Wi-Fi settings and check the exact network name. You may be on a guest network, an extender’s separately named network, or a remembered hotspot rather than your usual home Wi-Fi. Stand near the router for the first test so an unreliable signal at the edge of coverage doesn’t confuse the result.</p>
<p>Open two unrelated websites in a fresh browser tab. An app that still shows messages or photos may be displaying content it already loaded. If the phone can switch to cellular, briefly turn off mobile data while testing if you can do so without interrupting anything important, then restore it. Do the same on the second phone, or use a Wi-Fi-only laptop. This makes a successful test mean the <strong>Wi-Fi</strong> worked.</p>
<h3 id="turn-wi-fi-off-and-on">Turn Wi-Fi Off and On</h3>
<p>On Android, open <strong>Settings</strong> and find <strong>Internet</strong> or <strong>Wi-Fi</strong>. On a Pixel, start at <strong>Network &amp; internet → Internet</strong>; other phones can use a different menu name. On iPhone, open <strong>Settings → Wi-Fi</strong> and use the switch there. Turn Wi-Fi off, turn it back on and select the intended network if it doesn’t reconnect by itself.</p>
<p>Check that the phone shows the expected network name, then reload both test pages. You don’t need to wait an exact number of seconds. If the phone repeatedly joins a different network, choose manually and resolve that mix-up first.</p>
<h3 id="restart-your-phone">Restart Your Phone</h3>
<p>If a second device works on the same Wi-Fi and toggling Wi-Fi didn’t help, restart your phone using its normal power controls. For Android, use the power menu or your model’s documented restart method; the side-button combination isn’t the same on every device. For iPhone, use the normal shutdown and startup steps for your model. A normal restart does not erase your settings.</p>
<p>After the phone starts, rejoin the network and try the same pages. If the phone works now, stop rather than changing DNS or clearing all your network settings. If the phone works everywhere except this Wi-Fi, keep the next checks specific to that network.</p>
<h3 id="finish-public-wi-fi-sign-in">Finish Public Wi-Fi Sign-in</h3>
<p>On public Wi-Fi, wait for the sign-in screen after joining. If it doesn’t appear, open the Wi-Fi details and look for the sign-in option or ask the venue for the official network name and login instructions. On iPhone, the network’s info button may offer <strong>Join Network</strong>. If you selected <strong>Without Internet</strong> earlier, reconnect and finish the network’s welcome screen.</p>
<p>Use only the network and sign-in page you expect. If the portal asks for unexpected sensitive information or the browser warns that the page isn’t safe, stop and ask the venue instead of bypassing the warning. If other visitors can get online but yours expires after a few minutes, ask whether the venue limits the number of devices per room, ticket or account.</p>
<h2 id="restart-the-router">Restart the Router</h2>
<p>Restart the router if more than one device is affected, or if you’ve narrowed the issue to your own home Wi-Fi. Check the provider’s outage page first using cellular data if available. While an outage is confirmed, restarting repeatedly won’t bring the line back.</p>
<p>Use the equipment’s documented restart control, or its power cable if the provider’s instructions call for that. This temporarily affects everyone on the network, including devices that might rely on it for calls or monitoring. If there is a separate modem or fiber unit, check the provider’s instructions for what to restart and in what order. Don’t disconnect the fiber cable or press a recessed Reset button.</p>
<p>Wait for the normal <strong>service-ready state for your model</strong>. Some equipment has a single status light; others report internet or broadband status separately. Check the label or device manual instead of assuming a particular color always means connected. Once service looks ready, test the same two pages on two devices. If nothing changed, write down what the device reports rather than restarting again.</p>
<h2 id="forget-and-reconnect-to-wi-fi">Forget and Reconnect to Wi-Fi</h2>
<p>Forget <strong>only the affected network</strong> if the phone can’t reconnect properly after a restart or after its password changed. Check that you have the correct Wi-Fi password first. On school or office Wi-Fi, ask the administrator before removing a connection that uses a profile or certificate.</p>
<h3 id="forget-network-on-android">Forget Network on Android</h3>
<ol type="1">
<li>In <strong>Settings</strong>, open <strong>Internet</strong> or <strong>Wi-Fi</strong>.</li>
<li>Select the affected saved network. Look for <strong>Forget</strong> in its details or in the saved-network list.</li>
<li>Choose the network again, enter the correct password and confirm the phone rejoins.</li>
<li>Try the same two websites. If the phone won’t join at all, check the password or sign-in instructions before troubleshooting internet access.</li>
</ol>
<h3 id="forget-network-on-iphone">Forget Network on iPhone</h3>
<ol type="1">
<li>Go to <strong>Settings → Wi-Fi</strong> and tap the info button next to the affected network.</li>
<li>Choose <strong>Forget This Network</strong>, if available, and confirm.</li>
<li>Select the same network again and enter the Wi-Fi password. Check for a network sign-in prompt if this is a public hotspot.</li>
<li>Look for the checkmark beside the expected network and retest the sites. The checkmark alone doesn’t confirm internet access.</li>
</ol>
<h2 id="check-other-devices">Check Other Devices</h2>
<p>For the cleanest comparison, use the same network name, the same two sites, and roughly the same location. A laptop connected to the main network can work while your phone is on a guest network with different restrictions. Likewise, a phone that automatically switches to mobile data can make an outage look like a Wi-Fi problem affecting only one device.</p>
<div class="table-wrap" style="overflow-x:auto"><table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th>Comparison</th>
<th>How to interpret it</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Another device works on the same SSID, and your phone works on a different Wi-Fi network</td>
<td>Focus on the phone’s relationship with the original network: saved credentials, the guest network, a connection limit, or a recent setting change.</td>
</tr>
<tr class="even">
<td>Your phone fails on two unrelated Wi-Fi networks that work for other devices</td>
<td>Phone settings, software or hardware are stronger candidates. Work through the device checks and use manufacturer support if it persists.</td>
</tr>
<tr class="odd">
<td>Two devices fail over both home Wi-Fi and direct wired LAN</td>
<td>Contact your provider or check the gateway’s service status. This result does not by itself tell you whether it’s a modem, line, or account issue.</td>
</tr>
<tr class="even">
<td>Direct wired LAN works but multiple Wi-Fi devices fail</td>
<td>Check the router’s wireless status, SSID and access point or mesh connection. Don’t change the internet connection type just because Wi-Fi is failing.</td>
</tr>
</tbody>
</table></div>
<h2 id="fix-dns-settings">Fix DNS Settings</h2>
<p>DNS translates names such as your bank’s website into network addresses. A failed lookup is one possible reason pages don’t open. A captive portal, a browser-specific issue, a broken upstream connection or a VPN that isn’t connected can look similar. Don’t switch DNS servers just because the phone says “No internet.”</p>
<p>First, confirm the problem affects more than one hostname. If you recently changed DNS on your own phone, restore the previous known-working setting, try the same addresses, and see whether the error changes. If every device fails on the same Wi-Fi, test the gateway or service before editing each phone.</p>
<h3 id="change-dns-on-android">Change DNS on Android</h3>
<p>On a supported Android phone, search <strong>Settings</strong> for <strong>Private DNS</strong>. For Pixel, look under <strong>Network &amp; internet</strong>. If you entered a custom provider hostname and the issue began afterward, note what was there and switch to <strong>Automatic</strong> for a short comparison on your own device. A provider hostname field expects a hostname, not a raw IPv4 address.</p>
<p>Open the same two sites again. If Automatic works, that points to a difference in how your custom resolver is reached, not necessarily a fault on the router. If nothing changes, return to the configuration you intended to use. Don’t override managed or work DNS settings. Ask the administrator if the options are controlled or the failed names are private services.</p>
<h3 id="change-dns-on-iphone">Change DNS on iPhone</h3>
<p>For a personal Wi-Fi network, open <strong>Settings → Wi-Fi</strong> and tap the info button beside the affected network. If <strong>Configure DNS</strong> is available and someone set it to <strong>Manual</strong>, make a note of the current entries and compare with <strong>Automatic</strong>. This control is for the selected Wi-Fi network; it isn’t the same as a DNS app, VPN or work profile that manages the device more broadly.</p>
<p>Try the two addresses again after saving. If only one site fails on multiple devices and networks, a local DNS change is less likely to be useful. For a computer on the same connection, the <a href="/howto/how-to-flush-dns-cache/">DNS cache guide</a> explains how to distinguish a stale local lookup from an upstream one.</p>
<h2 id="reset-network-settings">Reset Network Settings</h2>
<p>Save this for a phone that keeps failing after the targeted checks. It’s broader than forgetting one network. Make sure you can reconnect to important Wi-Fi networks and restore any settings you rely on. On a managed phone, ask the administrator before running a reset. You should not have to erase all content or factory-reset the router for this step.</p>
<div class="table-wrap" style="overflow-x:auto"><table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th>Phone</th>
<th>What to expect</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>iPhone</td>
<td>Apple says <strong>Reset Network Settings</strong> removes saved Wi-Fi networks and passwords and resets cellular, VPN and APN settings. Note any settings you’ll need to restore.</td>
</tr>
<tr class="even">
<td>Android</td>
<td>The reset menus and what they reset vary by device. A combined Wi-Fi/Bluetooth reset can remove saved networks and pairings. A mobile network reset may be separate. Read the confirmation on your model.</td>
</tr>
</tbody>
</table></div>
<p>On iPhone, open <strong>Settings → General → Transfer or Reset iPhone → Reset → Reset Network Settings</strong>. Don’t pick <strong>Erase All Content and Settings</strong>. On Android, search Settings for <strong>Reset options</strong> and check the specific choice related to Wi-Fi. If the screen lists more settings than you intend to clear, stop and check the device’s support instructions.</p>
<p>After the reset finishes, reconnect to a trusted network, enter its password and test in the browser before restoring an optional custom DNS setting or personal VPN. If the phone still fails on several known-working networks, contact Apple or the Android phone maker instead of trying another reset.</p>
<h2 id="check-router-settings">Check Router Settings</h2>
<p>Use this section after the second-device check points toward the network. Confirm the router’s normal power and internet status in its app, on its screen or through its model-specific indicators. On a separate gateway and router, check that the Ethernet connection to the router’s WAN/Internet port is seated. Leave provider fiber or coax connections alone unless support instructs you otherwise.</p>
<p>For a settings check, <a href="/find-router-ip/">find the router address the device reports</a> and open the expected management screen before entering credentials. If the gateway address happens to be <a href="/ip/192-168-1-1/">192.168.1.1</a>, that usually reaches a local device and does not prove the internet is up. Look for an Internet/WAN status or model-specific diagnostics. If a change you just made caused the outage, undo that one change if you know the previous value.</p>
<p>If your phone connects to one Wi-Fi network on the router but not another, compare the names, or move closer to the primary access point and test again. A restricted guest network, a paused device in a parental-control app, or an offline mesh node can affect some devices while the gateway is up. Don’t disable security or <a href="/howto/30-second-hard-factory-reset/">factory reset the router</a> as a first response to one phone’s connection problem.</p>
<h2 id="check-vpn-and-dns-separately">Check VPN and DNS separately</h2>
<p>A VPN connection and a DNS setting are different checks. If a problem began after changing either one, compare a single change at a time on a network you trust. A work VPN may intentionally block traffic when it can’t connect. Don’t disable a required VPN, profile or protection; ask your IT administrator.</p>
<h3 id="on-android">On Android</h3>
<p>Check the VPN app or Android’s VPN settings first. On your personal phone, if you normally use a VPN you control, reconnect it and see whether the browser works. If its settings allow a short comparison without it on a trusted network, restore it immediately after testing. Check <strong>Private DNS</strong> separately, especially if you entered a custom hostname shortly before the failure.</p>
<h3 id="on-iphone">On iPhone</h3>
<p>Check whether a VPN app or installed profile is managing the connection. If it’s a personal VPN and you can test without it safely, compare on your trusted Wi-Fi, then re-enable it. Don’t delete work or school profiles to troubleshoot a home connection. Apply the per-network DNS check separately so you know which change, if any, affected the result.</p>
<h2 id="update-your-phone">Update Your Phone</h2>
<p>If the issue follows the phone across networks, check for software updates using a connection that works. On iPhone, look under <strong>Settings → General → Software Update</strong>. On Android, search Settings for <strong>System update</strong> or <strong>Software update</strong> and follow the device maker’s instructions. Don’t start a large update over cellular without checking your data plan. After installing any available update, reconnect and run the same comparison.</p>
<p>If pages are slow rather than completely unavailable, try near the main router and then where you usually use the phone. A failure that reliably appears only farther away is a different problem from a failure right beside the router. Note whether the phone is on a mesh node or extender and whether the issue follows that node. If a wired device works and Wi-Fi works beside the main router, the internet feed is probably not the first thing to change.</p>
<p>If one browser or app alone is broken, test another browser, then check the affected app’s own settings or service status. Don’t clear all browsing data or reset the phone to repair one site until you’ve checked whether the same site fails elsewhere.</p>
<h2 id="when-to-contact-your-internet-provider">When to Contact Your Internet Provider</h2>
<p>Contact the provider when at least two devices on your home network consistently fail, especially if a wired test also fails or the gateway reports it can’t connect. Share the gateway model, the status it shows, approximately when the problem started and whether a normal restart changed anything. Never include your router password or a full device-label photo in a public support post.</p>
<p>If the same phone fails on unrelated networks that work for other devices, contact the phone maker instead. If only a hotel or workplace network fails, ask that network’s operator. <a href="https://support.apple.com/en-us/111786" target="_blank" rel="nofollow noopener">Apple’s Wi-Fi troubleshooting guidance</a> and <a href="https://support.google.com/pixelphone/answer/6183600" target="_blank" rel="nofollow noopener">Google’s Pixel Wi-Fi guide</a> both use second-network testing to narrow down the problem.</p>
<h2 id="frequently-asked-questions">Frequently Asked Questions</h2>
<p>Use these answers to distinguish a failed Wi-Fi connection, an internet outage and a change to the phone’s network settings.</p>
""",
    },
    {'slug': 'spectrum-router-blinking-red-light',
     'url': '/howto/spectrum-router-blinking-red-light/',
     'anchor_id': 'spectrum-router-blinking-red-light',
     'featured': False,
     'badge': 'Spectrum Diagnostics',
     'category': 'Resets & ISP Bridge',
     'category_key': 'recovery',
     'meta_title': 'What Does a Blinking Red Light Mean on a Spectrum Router or Modem?',
     'meta_desc': 'See what a blinking red Spectrum router light means, how to read the modem’s Online light, '
                  'and what to check before you restart or reset your setup.',
     'headline': 'What Does a Blinking Red Light Mean on a Spectrum Router or Modem?',
     'short_title': 'Spectrum Router Blinking Red Light',
     'excerpt': 'Match the red light to your Spectrum model, then check the modem, cables, or service status '
                'before restarting.',
     'date_published': '2026-03-29',
     'date_modified': '2026-12-18',
     'read_time': '7 min read',
     'tags': ['Spectrum', 'Router', 'Modem', 'Red Light', 'Troubleshooting'],
     'faqs': [('Why is my Spectrum router or modem blinking red?',
               'On the documented Advanced WiFi 6 router, a red pulse indicates no internet connection. On '
               'Spectrum’s documented WiFi 7 models, a slowly fading red light can mean management access is '
               'unavailable while the connection still works. On a D3.1 eMTA modem, a blinking red Battery light '
               'can indicate a low optional battery.'),
              ('How long should I wait for a Spectrum router to connect after a restart?',
               'Give it several minutes. In a two-box setup, wait for the modem’s normal steady Online light '
               'before restarting the router. If the router shows the firmware-update pattern, leave it powered. '
               'Verify that a device can load a site before deciding service is back.'),
              ('What is the difference between a blinking red light and a solid red light on Spectrum equipment?',
               'The meaning is model- and light-specific. A red pulse on the documented Advanced WiFi 6 router '
               'indicates no internet. Solid red signals router trouble on the documented WiFi 7 models; a '
               'steady red Battery light on the eMTA modem can indicate low charge. Don’t use a router’s chart '
               'to interpret a modem’s light.'),
              ('Should I press the red Reset button when the light is blinking red?',
               'No.\xa0Check for an outage and confirm the cables first. If a restart is appropriate, use the '
               'power cord or My Spectrum’s restart option as directed. Only factory-reset after confirming the '
               'model procedure and preparing to restore the settings.'),
              ('Can a loose coaxial cable cause the blinking red light?',
               'It can interrupt the modem’s connection, leaving the separate router without internet. If the '
               'modem isn’t online, check its indoor coax connection. If the modem is already online, start with '
               'the Ethernet connection to the router instead.'),
              ('How can I tell if the issue is a Spectrum area outage or my hardware?',
               'Look in My Spectrum for an alert for your address. If there’s no alert, record the exact light '
               'on each box and whether a second device can load a page. Share those observations with Spectrum '
               'if the connection problem persists.')],
     'bottom_line': 'Match the light to your model and try opening a fresh webpage over Wi-Fi. If internet still '
                    'works and the WiFi 7 light slowly fades red, check router management instead of treating it '
                    'as a line outage. If internet is down, check the modem’s <strong>Online</strong> light. If '
                    'it’s steady in the normal color for your modem, check Ethernet to the router’s '
                    '<strong>Internet</strong> port. If it won’t settle, check the service alert and indoor '
                    'coax. Use a fresh webpage to confirm recovery, not just a change of light.',
     'body_html': '<h2 id="quick-answer-what-a-blinking-red-light-means-on-spectrum-devices">Quick Answer: What '
                  'a Blinking Red Light Means on Spectrum Devices</h2>\n'
                  '<p>On Spectrum’s documented Advanced WiFi 6 router, a red pulse means no internet. On the '
                  'WiFi 7 SBE1V1K or SBE1V1R, slow red fading can mean the connection is up but management '
                  'access is unavailable. Try a fresh webpage on your Wi-Fi first. If it won’t load, check the '
                  'modem’s <strong>Online</strong> light before restarting or resetting anything.</p>\n'
                  '<p>Find the printed name beside the light before you use a color chart. The front status '
                  'light on the Wi-Fi router, the <strong>Online</strong> light on a cable modem, and the '
                  '<strong>Battery</strong> light on a voice modem report different things. Start with the one '
                  'on the box you’re troubleshooting.</p>\n'
                  '<h2 id="quick-diagnostic-table">Quick Diagnostic Table</h2>\n'
                  '<p>The first four rows refer to the front status light on the Advanced WiFi 6 router '
                  'described in <a '
                  'href="https://drupal-cms.spectrum.net/sites/default/files/2024-09/20240729%20WiFi%206%20User%20Guide.pdf#page=4" '
                  'rel="nofollow noopener" target="_blank">Spectrum’s WiFi 6 router guide</a>. Match the device '
                  'label to your guide if the light behaves differently.</p>\n'
                  '<div class="table-wrap" style="overflow-x:auto" tabindex="0" role="region" aria-label="Quick '
                  'Spectrum troubleshooting checks"><table>\n'
                  '<colgroup>\n'
                  '<col style="width: 33%" />\n'
                  '<col style="width: 33%" />\n'
                  '<col style="width: 33%" />\n'
                  '</colgroup>\n'
                  '<thead>\n'
                  '<tr class="header">\n'
                  '<th>What you see</th>\n'
                  '<th>What you can tell</th>\n'
                  '<th>First check</th>\n'
                  '</tr>\n'
                  '</thead>\n'
                  '<tbody>\n'
                  '<tr class="odd">\n'
                  '<td>Router slowly pulses red</td>\n'
                  '<td>It reports no internet; this does not locate the fault</td>\n'
                  '<td>Check the separate modem’s Online light, then the router’s Internet cable</td>\n'
                  '</tr>\n'
                  '<tr class="even">\n'
                  '<td>Router flashes or pulses blue or green during startup</td>\n'
                  '<td>It is starting up or connecting</td>\n'
                  '<td>Leave it powered and watch for the connected light described in its guide</td>\n'
                  '</tr>\n'
                  '<tr class="odd">\n'
                  '<td>Router stays blue or green</td>\n'
                  '<td>The router reports that it is connected</td>\n'
                  '<td>Reopen a site on two devices; if only one fails, troubleshoot that device</td>\n'
                  '</tr>\n'
                  '<tr class="even">\n'
                  '<td>Router alternates red with blue or green</td>\n'
                  '<td>The documented router is updating</td>\n'
                  '<td>Leave it plugged in and let it restart on its own</td>\n'
                  '</tr>\n'
                  '<tr class="odd">\n'
                  '<td>WiFi 7 SBE1V1K or SBE1V1R slowly fades red</td>\n'
                  '<td>Network connectivity may still work; router management is unavailable</td>\n'
                  '<td>Try a fresh webpage with mobile data off. If it loads, leave the cables alone and check '
                  'equipment status in My Spectrum</td>\n'
                  '</tr>\n'
                  '<tr class="even">\n'
                  '<td>WiFi 7 SBE1V1K or SBE1V1R shows solid red</td>\n'
                  '<td>The router reports trouble; the light alone doesn’t identify the cause</td>\n'
                  '<td>Check whether two devices get online and report the exact pattern if it persists</td>\n'
                  '</tr>\n'
                  '<tr class="odd">\n'
                  '<td>Cable modem’s Online light never settles</td>\n'
                  '<td>The modem has not shown its normal online state</td>\n'
                  '<td>Check for an outage and reseat accessible indoor coax</td>\n'
                  '</tr>\n'
                  '<tr class="even">\n'
                  '<td>A device has no power light and appears off</td>\n'
                  '<td>It may not be receiving power</td>\n'
                  '<td>Check its own adapter, plug, and outlet before moving network cables</td>\n'
                  '</tr>\n'
                  '</tbody>\n'
                  '</table></div>\n'
                  '<p>LED reference • Check the device label</p>\n'
                  '<div id="spectrum-simulator"></div>\n'
                  '<h3 id="spectrum-router-modem-led-status-guide">Spectrum Router &amp; Modem LED Status '
                  'Guide</h3>\n'
                  '<p>Use this as an example, not a live reading of your equipment. The router colors above '
                  'apply to the documented Advanced WiFi 6 router. The <a '
                  'href="https://d15yx0mnc9teae.cloudfront.net/sites/default/files/20240320%20WiFi%207%20User%20Guide.pdf#page=4" '
                  'rel="nofollow noopener" target="_blank">Spectrum WiFi 7 router guide</a> distinguishes a '
                  'slowly fading red light from solid red and alternating red and blue during an update. The '
                  'modem examples below are from the Spectrum D3.1 eMTA user guide, page 6.</p>\n'
                  '<div id="spectrum-animated-graphic"></div>\n'
                  '<div class="table-wrap" style="overflow-x:auto" tabindex="0" role="region" '
                  'aria-label="Spectrum router and modem light meanings"><table>\n'
                  '<colgroup>\n'
                  '<col style="width: 33%" />\n'
                  '<col style="width: 33%" />\n'
                  '<col style="width: 33%" />\n'
                  '</colgroup>\n'
                  '<thead>\n'
                  '<tr class="header">\n'
                  '<th>Read this label</th>\n'
                  '<th>Example light pattern</th>\n'
                  '<th>What to check next</th>\n'
                  '</tr>\n'
                  '</thead>\n'
                  '<tbody>\n'
                  '<tr class="odd">\n'
                  '<td><strong>Online</strong>, D3.1 eMTA</td>\n'
                  '<td>Moving between blue and white</td>\n'
                  '<td>The modem is still determining its connection; wait for a stable state</td>\n'
                  '</tr>\n'
                  '<tr class="even">\n'
                  '<td><strong>Online</strong>, D3.1 eMTA</td>\n'
                  '<td>Steady white or steady blue</td>\n'
                  '<td>Both can be normal. White indicates a DOCSIS 3.0 connection; blue indicates DOCSIS '
                  '3.1</td>\n'
                  '</tr>\n'
                  '<tr class="odd">\n'
                  '<td><strong>Battery</strong>, D3.1 eMTA with an optional battery</td>\n'
                  '<td>Red or flashing red</td>\n'
                  '<td>Check the battery status, especially if you use Spectrum Home Phone. Read '
                  '<strong>Online</strong> separately</td>\n'
                  '</tr>\n'
                  '<tr class="even">\n'
                  '<td><strong>Front status</strong>, documented Advanced WiFi 6 router</td>\n'
                  '<td>Pulsing red</td>\n'
                  '<td>Check the upstream connection before resetting the router</td>\n'
                  '</tr>\n'
                  '</tbody>\n'
                  '</table></div>\n'
                  '<h4 id="blinking-red-check-the-modem-before-the-router">Blinking Red: Check the Modem Before '
                  'the Router</h4>\n'
                  '<p>A red router light plus a <strong>steady white Online light</strong> on a D3.1 eMTA is not '
                  'the same as two boxes being offline. The modem’s white light can be normal. In that case, '
                  'start with the Ethernet link between the boxes and check the equipment status in My Spectrum. '
                  'A blinking red <strong>Battery</strong> light on that modem is not proof of a coax fault '
                  'either.</p>\n'
                  '<h2 id="what-the-red-light-means">What the Red Light Means</h2>\n'
                  '<p>With separate devices, the cable modem links your home to Spectrum over the coax line. The '
                  'router uses Ethernet to reach that modem and provides your home Wi-Fi. A phone can join the '
                  'Wi-Fi network at full signal while the router still has no working internet connection.</p>\n'
                  '<p>The useful distinction is whether the modem shows a normal <strong>Online</strong> light. '
                  'If it doesn’t, changing Wi-Fi passwords, DNS, or the router login address won’t make the '
                  'modem connect. If it does, avoid disturbing the coax until you’ve checked the Ethernet path. '
                  'The online light shows a modem state, not a guarantee that your web traffic is working.</p>\n'
                  '<p>If you have one combined gateway, use its model guide to find the internet or online '
                  'indicator. If you have Spectrum fiber, look for an Ethernet connection from the fiber '
                  'equipment instead of a screw-on coax lead. Do not disconnect the fiber itself to troubleshoot '
                  'a router light.</p>\n'
                  '<h2 id="first-steps">First Steps</h2>\n'
                  '<h3 id="check-the-cables">1. Check the Cables</h3>\n'
                  '<ol type="1">\n'
                  '<li>Check which box has the light. The cable modem normally has a round screw-on coax '
                  'connector; a separate Wi-Fi router uses a rectangular Ethernet port for its internet '
                  'connection.</li>\n'
                  '<li>Make sure each box is on its own supplied power adapter. If the power light is out, make '
                  'sure the plug is seated and the outlet is working before touching the data cables.</li>\n'
                  '<li>On a cable installation, check the connection you can safely reach at the '
                  '<strong>modem</strong> and <strong>indoor wall outlet</strong>. Use your fingers to snug a '
                  'loose coax connector. Don’t use a wrench or open an outside box.</li>\n'
                  '<li>Press the Ethernet plugs into the modem’s Ethernet port and the router’s '
                  '<strong>Internet</strong> or <strong>WAN</strong> port until they seat. A plug that clicks '
                  'into a numbered <strong>LAN</strong> port is in the wrong place for this link.</li>\n'
                  '<li>If the modem shows a steady Online light and the router still pulses red, try a '
                  'known-good Ethernet cable between the same ports. Change one thing at a time so you can tell '
                  'whether the cable made a difference.</li>\n'
                  '</ol>\n'
                  '<p>If an Ethernet link light is visible, use it as a hint that the boxes can see each other. '
                  'Color and placement vary; even a lit link does not confirm internet service. If you find a '
                  'damaged connector, report it instead of forcing it back into place.</p>\n'
                  '<h3 id="restart-the-device">2. Restart the Device</h3>\n'
                  '<p>Check for a reported outage and make sure the router isn’t showing the documented update '
                  'pattern first. If your modem also provides a home phone line or uses backup power, follow '
                  'Spectrum’s instructions for that equipment; unplugging it can interrupt calls, and backup '
                  'power may keep it running.</p>\n'
                  '<ol type="1">\n'
                  '<li>For a standard two-box setup, unplug the router and modem from power. Wait at least one '
                  'minute before restoring power to the modem.</li>\n'
                  '<li>Plug the modem back in <strong>first</strong>. Watch the light labeled '
                  '<strong>Online</strong>, not just the Power light. Wait for the normal steady Online state '
                  'for your model.</li>\n'
                  '<li>Reconnect the router to power and let it finish starting. Check for its normal connected '
                  'light.</li>\n'
                  '<li>Join the main Wi-Fi network, temporarily turn off mobile data on the test phone if it can '
                  'switch automatically, and load a fresh web page. If possible, try a second device. Restore '
                  'cellular data when you finish.</li>\n'
                  '</ol>\n'
                  '<p>With a combined gateway, there is only one power cord to reconnect. If the modem never '
                  'gets to its normal Online state, no amount of restarting the separate router will move the '
                  'diagnosis forward. Record the lights and check the outage and equipment status.</p>\n'
                  '<p>A failed web test just after restart can come from reconnecting to the wrong network. If '
                  'you have a mesh system or an extender, run the first check near the main router and verify '
                  'the Wi-Fi name in your phone settings. If the phone works there but drops offline further '
                  'away, note the room and which extender is nearby. That’s a different result from the main '
                  'router and two nearby devices losing internet together.</p>\n'
                  '<p>For a wired cross-check, plug a computer into a <strong>LAN</strong> port on the main '
                  'router, not the modem. Turn off Wi-Fi on the computer briefly so it can’t switch networks and '
                  'mask the result. If a new page loads over Ethernet but not over the main Wi-Fi, you can focus '
                  'on the wireless network rather than restarting the modem again. Re-enable Wi-Fi after the '
                  'test.</p>\n'
                  '<h2 id="troubleshooting-decision-flowchart">Troubleshooting Decision Flowchart</h2>\n'
                  '<p>Use the equipment status and a simple web test together. That helps distinguish a Wi-Fi '
                  'problem inside your home from a problem getting service to the router.</p>\n'
                  '<div class="table-wrap" style="overflow-x:auto" tabindex="0" role="region" '
                  'aria-label="Spectrum restart and recovery checks"><table>\n'
                  '<colgroup>\n'
                  '<col style="width: 33%" />\n'
                  '<col style="width: 33%" />\n'
                  '<col style="width: 33%" />\n'
                  '</colgroup>\n'
                  '<thead>\n'
                  '<tr class="header">\n'
                  '<th>Check in this order</th>\n'
                  '<th>If yes</th>\n'
                  '<th>If no</th>\n'
                  '</tr>\n'
                  '</thead>\n'
                  '<tbody>\n'
                  '<tr class="odd">\n'
                  '<td>Is there an outage for your service address?</td>\n'
                  '<td>Wait for Spectrum’s restoration update; don’t factory-reset</td>\n'
                  '<td>Check the modem’s Online light</td>\n'
                  '</tr>\n'
                  '<tr class="even">\n'
                  '<td>Is the modem Online light steady in its normal color?</td>\n'
                  '<td>Verify the modem-to-router Ethernet cable and WAN port</td>\n'
                  '<td>Check indoor coax and report the modem state if it persists after a restart</td>\n'
                  '</tr>\n'
                  '<tr class="odd">\n'
                  '<td>Can both test devices load a fresh page?</td>\n'
                  '<td>Stop troubleshooting; no further reset is needed</td>\n'
                  '<td>Compare the two devices in the next row</td>\n'
                  '</tr>\n'
                  '<tr class="even">\n'
                  '<td>Does one device work while another fails?</td>\n'
                  '<td>Use the <a href="/howto/wifi-connected-no-internet-android-iphone/">phone Wi-Fi '
                  'troubleshooting guide</a> if only your phone is affected</td>\n'
                  '<td>If neither works, check equipment status and contact support if needed</td>\n'
                  '</tr>\n'
                  '</tbody>\n'
                  '</table></div>\n'
                  '<h2 id="check-for-a-spectrum-outage">Check for a Spectrum Outage</h2>\n'
                  '<p>Open <strong>My Spectrum</strong> on mobile data and check for a service alert at the '
                  'affected address. You can also sign in to Spectrum.net on a connection that works. If the app '
                  'doesn’t load while your phone is connected to the affected Wi-Fi, switch Wi-Fi off briefly '
                  'and try again.</p>\n'
                  '<p>Check the address if your account manages more than one location. When Spectrum lists an '
                  'outage, use the status it provides. No alert just means no outage is listed for you at that '
                  'moment. If everything went offline at once and the modem’s Online light still won’t settle '
                  'after a restart, report what you see; don’t treat the missing alert as proof that your router '
                  'is broken.</p>\n'
                  '<h2 id="wait-for-the-device-to-reconnect">Wait for the Device to Reconnect</h2>\n'
                  '<p>Watch the order in which the lights settle. Power comes up first; seeing Power on the '
                  'modem is not the same as seeing <strong>Online</strong>. On the documented Advanced WiFi 6 '
                  'router, a startup or connecting pattern can precede a steady connected light. If it '
                  'alternates red with blue or green, leave it powered while the update finishes.</p>\n'
                  '<p>Allow several minutes instead of starting a second reboot as soon as the lights flash. If '
                  'the modem is steady but the router remains red, check the modem-to-router cable and try '
                  'another cable if available. If both look normal but only your Windows PC cannot open a fresh '
                  'page, use <a href="/howto/wifi-connected-no-internet-windows/">the Windows '
                  'connected-but-no-internet checks</a>.</p>\n'
                  '<p>If service comes back and then drops again, take a note of the time and which light '
                  'changes first. A modem Online light falling back into its connecting pattern along with the '
                  'outage is more useful to Spectrum than “Wi-Fi got slow.” If the modem light stays steady and '
                  'only the router changes, include that instead. There’s no need to unplug equipment while you '
                  'record it.</p>\n'
                  '<h2 id="check-the-device-location-and-overheating">Check the Device Location &amp; '
                  'Overheating</h2>\n'
                  '<p>Give both devices space around their vents. A shelf in the open is better than a closed '
                  'cabinet, underneath a pile of papers, or directly beside a heat source. If changing the '
                  'position pulls on a cable, reseat it before judging the result.</p>\n'
                  '<p>Spectrum’s Advanced WiFi 6 guide shows a separate red-and-white pattern for overheating on '
                  'the documented router. Don’t use a red-only pulse to diagnose heat. If a device repeatedly '
                  'reports overheating in a ventilated spot, contact Spectrum. If you see visible damage or '
                  'smell burning, stop using it rather than starting another test.</p>\n'
                  '<h2 id="check-your-spectrum-account-status">Check Your Spectrum Account Status</h2>\n'
                  '<p>Open the equipment list in My Spectrum and check whether the box you’re looking at is the '
                  'one registered for that address. This matters after a move, new installation, or replacement, '
                  'especially if the old and new boxes look alike. Use the activation steps for your replacement '
                  'if Spectrum prompts you to activate it.</p>\n'
                  '<p>A status light by itself cannot tell you whether a bill is overdue or a replacement was '
                  'activated. Read the actual alert in your account. If the listed device looks wrong, contact '
                  'Spectrum through your signed-in account; don’t post the whole equipment sticker publicly, '
                  'since it can contain identifiers and the default Wi-Fi password.</p>\n'
                  '<h2 id="factory-reset-last-resort">Factory Reset: Last Resort</h2>\n'
                  '<p>A restart leaves your usual settings in place. A factory reset can erase your custom Wi-Fi '
                  'name and password and other network settings, so devices may need to reconnect. It won’t '
                  'repair a line outage or reconnect a loose WAN plug.</p>\n'
                  '<p>If Spectrum recommends resetting after it has checked the connection, confirm the device '
                  'model and follow its own reset instructions. Some equipment uses the same button for a '
                  'restart and a factory reset, with hold time deciding which you get. Before pressing it, make '
                  'sure you can sign in to your Spectrum account and that you have a plan to reconnect essential '
                  'devices. See the <a href="/howto/30-second-hard-factory-reset/">router factory reset '
                  'guide</a> for what to record first.</p>\n'
                  '<h2 id="when-to-contact-spectrum-support">When to Contact Spectrum Support</h2>\n'
                  '<p>Use My Spectrum or Spectrum’s support site if the modem stays offline after one restart or '
                  'the router still reports no internet with a normal modem light and a known-good Ethernet '
                  'cable. Have the equipment model, exact light label, color pattern, outage status, and any '
                  'recent equipment change ready.</p>\n'
                  '<p>Start with the result you actually saw: “The modem’s Online light never became steady '
                  'after the restart,” or “The modem light is steady white, but the router pulses red even with '
                  'a second Ethernet cable.” That lets support investigate different paths. If the lights show '
                  'connected but only one device fails, tell them that too. The router’s local login address is '
                  'not a substitute for this check.</p>\n'
                  '<p>Before asking for a replacement, say whether this is the first setup or whether that exact '
                  'equipment previously worked at this address. A newly delivered modem with an unresolved '
                  'activation prompt needs a different check from a modem that ran for months and went offline '
                  'after service work. If you’re using your own router behind the Spectrum modem, give support '
                  'both model names so you’re looking at the same box when they ask about the light.</p>\n'
                  '<h2 id="common-misunderstandings">Common Misunderstandings</h2>\n'
                  '<h3 id="a-blinking-red-light-does-not-always-mean-a-broken-router">A Blinking Red Light Does '
                  'Not Always Mean a Broken Router</h3>\n'
                  '<p>The router can be powered and serving Wi-Fi while it has no route to the internet. Check '
                  'the status of the equipment feeding it. If you need to change the network name after service '
                  'returns, see the <a href="/isp/spectrum-router-login-admin-access/">Spectrum router '
                  'management guide</a> for model-specific access.</p>\n'
                  '<h3 id="restarting-is-different-from-resetting">Restarting Is Different From Resetting</h3>\n'
                  '<p>Unplugging and reconnecting power normally keeps your setup; a factory reset returns '
                  'settings to defaults. If you only intend to restart, use the app’s restart option or the '
                  'power cycle for your equipment, rather than guessing how long to hold a Reset button.</p>\n'
                  '<h3 id="a-red-light-does-not-always-mean-you-must-replace-the-device">A Red Light Does Not '
                  'Always Mean You Must Replace the Device</h3>\n'
                  '<p>A router replacement won’t fix an area outage or put Ethernet into the correct port. If '
                  'the modem is online, try the known-good cable before requesting a replacement. If the modem '
                  'can’t get online, give Spectrum the modem light pattern first so it can check service and '
                  'activation.</p>\n'
                  '<h2 id="frequently-asked-questions">Frequently Asked Questions</h2>\n'
                  '<p>The most useful detail is the label beside the light. Use the answers below for the '
                  'router’s status indicator, the modem’s Online light, or a separate Battery light as '
                  'indicated.</p>'},

]

EXTERNAL_HUB_GUIDE_CARD = {
    "url": "/find-router-ip/",
    "anchor_id": "find-router-ip-card",
    "badge": "Diagnostics",
    "category": "Login & Access",
    "category_key": "login",
    "headline": "How to Find Your Router IP Address on Any Device",
    "excerpt": "Step-by-step Windows ipconfig, macOS Terminal netstat, Linux ip route, iPhone Wi-Fi, and Android gateway discovery instructions when 192.168.1.1 fails.",
    "date_published": "2026-02-15",
    "read_time": "5 min read",
    "tags": ["ipconfig", "Windows", "macOS", "iOS / Android"],
}
