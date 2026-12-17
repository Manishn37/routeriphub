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
 'meta_desc': 'Check why Jio AirFiber Wi-Fi connects but internet won’t load. Test a second device, run '
              'MyJio diagnostics, and know when to raise a service request.',
 'headline': 'Jio AirFiber Connected but No Internet? What to Check',
 'short_title': 'Fix Jio AirFiber Internet',
 'excerpt': 'Test two devices near the AirFiber router, isolate a Wi-Fi problem, and use MyJio to check the '
            'connection and raise a service request.',
 'date_published': '2026-12-14',
 'date_modified': '2026-12-14',
 'publish_timestamp': '2026-12-14T07:28:32+00:00',
 'read_time': '3 min read',
 'tags': ['Jio AirFiber', 'MyJio', 'Wi-Fi Troubleshooting'],
 'image': '/images/howto/jio-airfiber-no-internet-cover.webp',
 'image_alt': 'A phone showing a Wi-Fi icon next to an indoor gateway, beside the Jio AirFiber '
              'troubleshooting guide title.',
 'body_html': '<p>Your phone shows the Wi-Fi icon, but nothing loads. That icon tells you the phone joined '
              'the router’s network. It doesn’t tell you whether the router can reach the internet.</p>\n'
              '<p>Before you touch the reset button, try one other device on the same Wi-Fi. What happens on '
              'that second device tells you where to look next.</p>\n'
              '<h2>Test two devices near the main router</h2>\n'
              '<p>Stand near the AirFiber router and connect a phone and a laptop, or two phones, to the '
              'same home Wi-Fi. On the phones, turn mobile data off just for this test so they can’t quietly '
              'switch to cellular. Try opening two unrelated websites that aren’t already open.</p>\n'
              '<figure style="max-width:440px;margin:1.25rem auto;"><img '
              'src="/images/howto/jio-airfiber-two-device-test.webp" width="900" height="1200" '
              'loading="lazy" decoding="async" alt="Use two devices on the same Wi-Fi near the router with '
              'mobile data off. If only one fails, check that device. If both fail, switch to mobile data '
              'and open MyJio." style="width:100%;height:auto;border-radius:var(--radius-md)"></figure>\n'
              '<ul><li><strong>One device works.</strong> Leave the router alone for now. On the device that '
              'fails, turn Wi-Fi off and back on, then reconnect to your home network. If it still fails, '
              'restart that device. Forget and rejoin the network only if you know the Wi-Fi password.</li>\n'
              '<li><strong>Both work near the router but fail in one room.</strong> Look at Wi-Fi coverage '
              'or the extender serving that room. Test the main router’s Wi-Fi before restarting or changing '
              'anything on the extender.</li>\n'
              '<li><strong>Both fail next to the router.</strong> A shared problem is more likely. That '
              'still doesn’t prove there’s an outage in your area. Run the service check in '
              'MyJio.</li></ul>\n'
              '<p>If websites work and only one app fails on both devices, troubleshoot the app before '
              'treating it as an AirFiber outage.</p>\n'
              '<h2>Switch your phone back to mobile data for MyJio</h2>\n'
              '<p>Turn off Wi-Fi on the phone temporarily and turn mobile data back on so MyJio can load. '
              'Open <strong>MyJio</strong> and select your AirFiber account, not your mobile number. At the '
              'top, look for <strong>Home</strong> or <strong>Fiber</strong>; Jio uses both names in its '
              'support instructions. Then open <strong>JioCare → Run Diagnostics</strong>, choose the '
              'internet service, and start the test. <a '
              'href="https://www.jio.com/help/faq/jiofiber/set-top-box/run-diagnostics/how-can-i-fix-my-jioairfiber-service-using-run-diagnostics/" '
              'target="_blank" rel="noopener nofollow">Jio’s AirFiber diagnostics guide</a></p>\n'
              '<figure style="max-width:440px;margin:1.25rem auto;"><img '
              'src="/images/howto/jio-airfiber-myjio-diagnostics.webp" width="900" height="1200" '
              'loading="lazy" decoding="async" alt="Illustrated MyJio path: Home or Fiber, then JioCare, Run '
              'Diagnostics, and choose the internet service." '
              'style="width:100%;height:auto;border-radius:var(--radius-md)"></figure>\n'
              '<p>Follow the fix MyJio offers. If it asks you to restart the indoor router, let the router '
              'come back up before testing again on Wi-Fi with mobile data off. Restarting and factory '
              'resetting are different things. Leave the reset pin, outdoor unit, and rooftop cabling alone '
              'while you diagnose the problem.</p>\n'
              '<p>You don’t need a router password for the MyJio check. If you’re separately troubleshooting '
              'something on your local network, <a href="/find-router-ip/">find the router address your '
              'device is actually using</a> instead of guessing one. If you’re using a pocket hotspot, the '
              '<a href="/howto/jiofi-local-html-login/">JioFi login guide</a> covers that product '
              'separately.</p>\n'
              '<h2>If the internet comes back, then drops again</h2>\n'
              '<p>Write down the time it drops and whether both Wi-Fi devices fail together. A photo of the '
              'router’s lights can help support see what happened. Don’t assume a light colour means the '
              'same thing on every model. If MyJio reports no problem between dropouts, try it again while '
              'the connection is down.</p>\n'
              '<p>When the app detects a fault it can’t fix, choose <strong>Raise a Service '
              'Request</strong>. If MyJio offers an engineer visit, choose an available slot and finish the '
              'confirmation. Keep the request number if the app shows one. Tell support you tested two '
              'devices near the main router with mobile data off, and give the time of the last failure. '
              'That gives them something specific to investigate. <a '
              'href="https://www.jio.com/help/faq/jiofiber/set-top-box/run-diagnostics/how-can-i-raise-a-jioairfiber-internet-complaint/" '
              'target="_blank" rel="noopener nofollow">Jio’s AirFiber service-request instructions</a></p>',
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
 'meta_desc': 'Fix tplinkmodem.net when it won’t load. Check your TP-Link model, find its current local IP, '
              'and reopen the modem settings without a factory reset.',
 'headline': 'tplinkmodem.net Not Working? Fix the TP-Link Modem Login',
 'short_title': 'Fix the TP-Link Modem Login',
 'excerpt': 'Find the right TP-Link modem address, fix a login page that will not open, and troubleshoot '
            'without a factory reset.',
 'date_published': '2026-12-10',
 'date_modified': '2026-12-10',
 'read_time': '5 min read',
 'tags': ['TP-Link', 'Modem Login', 'Troubleshooting'],
 'image': '/images/howto/tplinkmodem-net-not-working.webp',
 'image_alt': 'Troubleshooting diagram for tplinkmodem.net: confirm the TP-Link modem router model and use its documented local address.',
 'image_caption': 'The local address depends on your exact modem router and hardware version. Check its manual while connected to the modem router.',
 'body_html': '<p>If <code>tplinkmodem.net</code> won’t open, connect directly to your TP-Link modem router '
              'and try the management address listed on its label or in its manual. <a '
              'href="https://routeriphub.com/ip/192-168-1-1/">192.168.1.1</a> is a common default for '
              'TP-Link modem routers, but it isn’t the right address for every setup. If the IP opens the '
              'right dashboard and the hostname doesn’t, use the IP. You don’t need to reset the modem just '
              'to restore the shortcut.</p>\n'
              '<h2>Check which TP-Link device you have</h2>\n'
              '<ul>\n'
              '<li><strong>DSL modem router:</strong> TP-Link documents <code>tplinkmodem.net</code> for '
              'models such as the Archer VR400 V4 and Archer VX1800v. Check the hardware version on the '
              'label as well as the model name. The screens and sign-in steps can differ across versions. '
              'See <a href="https://www.tp-link.com/uk/support/faq/5410/">TP-Link’s DSL setup '
              'guide</a>.</li>\n'
              '<li><strong>4G or 5G modem router:</strong> The same hostname appears in TP-Link’s <a '
              'href="https://service-provider.tp-link.com/faq/164/">5G/4G router login guide</a>. This '
              'applies to supported modem routers, not every TP-Link device that takes a SIM. For a pocket '
              'hotspot, check the specific model instructions rather than assuming it uses the modem '
              'hostname.</li>\n'
              '<li><strong>Standalone Archer router, Deco or range extender:</strong> For a standalone '
              'Archer, start with <code>tplinkwifi.net</code> or the address in its manual. For Deco, start '
              'with the Deco app; TP-Link lists <code>tplinkdeco.net</code> for compatible web management. '
              'Supported extenders use <code>tplinkrepeater.net</code>. The <a '
              'href="https://www.tp-link.com/us/support/faq/2394/">TP-Link login address list</a> separates '
              'these device families. An Archer name on its own doesn’t tell you which address to use.</li>\n'
              '</ul>\n'
              '<h2>Open the modem’s local login</h2>\n'
              '<ol>\n'
              '<li><strong>Connect to the device itself.</strong> Join the modem’s main Wi-Fi network or '
              'plug a computer into one of its LAN ports. Avoid mobile data and guest Wi-Fi for this test. '
              'If your usual Wi-Fi comes from a separate router or mesh, use a spare LAN port on the modem '
              'if available and turn off Wi-Fi on that computer temporarily so it tests only the '
              'cable.</li>\n'
              '<li><strong>Use the browser address bar.</strong> Type <code>tplinkmodem.net</code> there '
              'rather than following a search result. Use the scheme shown in your exact model’s '
              'instructions if the browser doesn’t open it correctly. If the name fails, type the documented '
              'management IP instead. If the modem is your active router and its address was changed, use <a '
              'href="https://routeriphub.com/find-router-ip/">the default gateway lookup guide</a> and read '
              'the gateway for the connection you just joined.</li>\n'
              '<li><strong>Make sure it’s your device before entering a password.</strong> Check whether the '
              'page matches your modem’s model or familiar dashboard. Use the local administrator password '
              'you created or follow the model’s sign-in instructions. The password that connects you to '
              'Wi-Fi is not necessarily the one that opens the settings page. Stop if you land on a public '
              'sign-in form or another router’s dashboard.</li>\n'
              '</ol>\n'
              '<h2>Match the fix to what you see</h2>\n'
              '<ul>\n'
              '<li><strong>The IP works but the hostname fails.</strong> Stay on the same connection and use '
              'the working IP. If you want to restore the hostname, try a different browser first. Some '
              'browsers use Secure DNS that can bypass the router’s local name lookup. There’s no need to '
              'turn off browser protections if the correct IP already works.</li>\n'
              '<li><strong>Both addresses time out.</strong> Check whether the modem actually shows up as '
              'your connected Wi-Fi network or whether the Ethernet connection is active. Try one connection '
              'at a time. If you’re using a personal VPN and can disconnect it, retry briefly without it, '
              'then reconnect. Test the same address from a second device on the modem’s network. If it '
              'opens there, focus on the first device’s connection or browser rather than resetting the '
              'modem.</li>\n'
              '<li><strong>The address opens your mesh or ISP router instead.</strong> A gateway lookup '
              'tells you which device is routing your current connection, not the location of every device '
              'in your home. In bridge mode the modem may not be your gateway at all. Use its documented '
              'management method or ask the ISP if it manages the unit. Don’t turn off bridge mode just to '
              'open a settings page.</li>\n'
              '</ul>\n'
              '<h2>Common setup mistakes that cost time</h2>\n'
              '<ul>\n'
              '<li><strong>Using a WAN port instead of a LAN port for the test.</strong> For a direct test, '
              'the computer goes into the modem’s LAN port. Leave the DSL, fiber or internet-side connection '
              'in place. You don’t need to rewire your internet service to check your local login.</li>\n'
              '<li><strong>Changing internet settings to fix a login problem.</strong> PPPoE credentials, '
              'VLAN tags, DNS and DSL mode won’t correct a password rejected by the local admin page. Note '
              'whether the error is a timeout or an actual password prompt before changing anything.</li>\n'
              '<li><strong>Resetting before checking what you would lose.</strong> A restart and a factory '
              'reset are different. A restart can help if the dashboard stops responding; a factory reset '
              'can erase custom Wi-Fi and provider settings. If your ISP supplied the modem, ask whether it '
              'needs to reprovision the unit before considering a reset.</li>\n'
              '</ul>',
 'faqs': [('Can I open tplinkmodem.net if my internet is down?',
           'Yes, the settings are local. Your device still needs a working connection to the modem by Wi-Fi '
           'or Ethernet. A broken DSL line or mobile internet connection doesn’t by itself prevent access to '
           'the local dashboard.'),
          ('What if 192.168.1.1 opens a different router?',
           'Close the page without signing in. Connect to the TP-Link modem directly and confirm its '
           'documented address. If it is bridged, follow the model or provider’s management instructions '
           'rather than using the other router’s gateway.'),
          ('Is tplinkmodem.net the same as tplinkwifi.net?',
           'No. TP-Link documents tplinkmodem.net for supported DSL, 4G and 5G modem routers and '
           'tplinkwifi.net for standalone Archer and other supported routers. Look up the exact model if you '
           'are unsure.'),
          ('Why does the browser show a privacy warning?',
           'Some local management interfaces use certificates a browser doesn’t recognize. Verify your '
           'network, the exact address and the model instructions before entering credentials. If you can’t '
           'establish the page is your modem, stop there.'),
          ('What if the correct page opens but my password is rejected?',
           'Check that you’re using the local administrator login, not the Wi-Fi key or ISP account '
           'password. Follow the recovery instructions for that model. For an ISP-managed modem, contact the '
           'provider before you reset anything.')],
 'bottom_line': 'Connect directly to the modem router, check the address for your model, and use the working '
                'local IP if the hostname fails. Save a factory reset for problems you cannot resolve '
                'through the model’s recovery instructions.'},
    {'slug': 'jiofi-local-html-login',
 'reference_only': True,
 'url': '/howto/jiofi-local-html-login/',
 'anchor_id': 'jiofi-local-html-login',
 'featured': False,
 'badge': 'Hotspot Login',
 'category': 'Login & Access',
 'category_key': 'login',
 'meta_title': 'jiofi.local.html Login: What to Do if It Won’t Open',
 'meta_desc': 'Open jiofi.local.html on your JioFi hotspot, find its current IP if the page won’t load, and '
              'change the Wi-Fi password without guessing the admin login.',
 'headline': 'jiofi.local.html Login: What to Do if It Won’t Open',
 'short_title': 'JioFi Hotspot Login',
 'excerpt': 'Open the JioFi local settings, find its current router address if the page fails, and change '
            'the Wi-Fi password without resetting.',
 'date_published': '2026-12-10',
 'date_modified': '2026-12-10',
 'read_time': '4 min read',
 'tags': ['JioFi', 'Hotspot Login', 'JioFi Wi-Fi'],
 'image': '/images/howto/jiofi-local-html-login.webp',
 'image_alt': 'JioFi hotspot beside a phone showing jiofi.local.html in the browser address bar.',
 'image_caption': '',
 'body_html': '<p>Join your JioFi hotspot’s Wi-Fi and type <code>http://jiofi.local.html</code> directly in '
              'your browser’s address bar. This opens the hotspot’s local settings, not your MyJio account. '
              'If the page doesn’t load, first check that you’re connected to the hotspot. Then try the '
              'router address shown for that Wi-Fi connection.</p>\n'
              '<p><strong>Check which device you have.</strong> This guide is for the pocket JioFi hotspot, '
              'including the JMR1140 and M2S. For a home connection, use <a '
              'href="https://www.jio.com/help/faq/jiofiber/manage-jiofiber/device/how-to-change-jiofiber-router-wifissid-password-received-with-jiofiber-connection/">MyJio '
              'for JioFiber Wi-Fi settings</a> or <a '
              'href="https://www.jio.com/help/faq/jio-apps/jiohome/mynetwork/how-do-i-change-the-wi-fi-password/">JioHome '
              'for JioAirFiber Wi-Fi settings</a>.</p>\n'
              '<h2>Open the JioFi login page</h2>\n'
              '<ol>\n'
              '<li>Turn the hotspot on and wait for its Wi-Fi network name to appear. Join that network. On '
              'supported models with factory settings, <a '
              'href="https://www.jio.com/help/faq/devices/jiofi/how-do-i-use-my-jiofi-device/">Jio’s '
              'connection guide</a> shows where to find the initial Wi-Fi password inside the battery cover. '
              'If you changed it, use the current password instead.</li>\n'
              '<li>Type the full local address with http://. Don’t open a search result that asks for your '
              'Jio credentials. Jio documents this local hostname in its <a '
              'href="https://jep-asset.akamaized.net/jio/faqs/JioFi%20LED/jmr_1140_qsg-fifth.pdf#page=11">JMR1140 '
              'quick-start guide</a> and <a '
              'href="https://jep-asset.akamaized.net/jio/faqs/JioFi%20LED/m2s_qsg-sixth.pdf#page=12">M2S '
              'quick-start guide</a>.</li>\n'
              '<li>Choose <strong>Login</strong> on the hotspot page. Use the admin password you set or the '
              'instructions for your exact model if it still has factory settings. The password that joins '
              'the hotspot’s Wi-Fi, the admin password for its settings, and your MyJio sign-in are '
              'separate.</li>\n'
              '</ol>\n'
              '<h2>If the JioFi page won’t open</h2>\n'
              '<p><strong>The Wi-Fi name is missing:</strong> Check the battery and wake the hotspot. If an '
              'M2S is asleep, briefly press the power button to wake its Wi-Fi, then refresh the network '
              'list on your phone. If a second nearby device also can’t see the network, focus on the '
              'hotspot rather than changing the first phone’s browser or DNS settings.</p>\n'
              '<p><strong>The browser searches or times out:</strong> Reopen Wi-Fi settings and confirm the '
              'phone hasn’t switched to another saved network. Give the page one more try on JioFi Wi-Fi '
              'even if the phone says there’s no internet. If the phone keeps switching to mobile data, '
              'briefly turn mobile data off while testing and turn it back on when done.</p>\n'
              '<p><strong>The hostname still fails:</strong> Use <a '
              'href="https://routeriphub.com/find-router-ip/">the router address lookup guide</a> while '
              'connected to JioFi. On an iPhone, tap the info button beside the Wi-Fi network and read the '
              '<strong>Router</strong> field. On Windows, look at <strong>Default Gateway</strong> for the '
              'active Wi-Fi adapter, not for Ethernet or a VPN. If the address shown is '
              '<code>192.168.225.1</code>, type <code>http://192.168.225.1</code>. If it shows a different '
              'IPv4 address, use that one. Don’t change your phone’s IP to match an example.</p>\n'
              '<p><strong>The page opens but websites don’t:</strong> You’ve confirmed the local connection. '
              'Now check the hotspot’s mobile signal, SIM activation and available data. Use <a '
              'href="https://www.jio.com/help/faq/devices/jiofi/what-does-jiofi-led-indicators-signify-details-about-battery-signal-strength-wi-fi-status/">Jio’s '
              'indicator guide</a> for your model. A reset won’t fix an exhausted plan or poor mobile '
              'reception. If another connected device can browse, focus on the first device instead.</p>\n'
              '<h2>Change the Wi-Fi password without a reset</h2>\n'
              '<p>In the web interface, look for the wireless settings and the security key for your network '
              '(SSID). Write down the new key somewhere secure before saving it. Changing the key can '
              'disconnect the device you’re using to manage the hotspot. That’s expected: select your JioFi '
              'network again and enter the new key, then reopen the settings page to confirm you’re '
              'connected. If you changed the network name too, look for the new name.</p>\n'
              '<h2>Common mistakes to avoid</h2>\n'
              '<ul>\n'
              '<li><strong>Changing the admin password when you meant to change Wi-Fi.</strong> One protects '
              'the settings page; the other controls which devices can join. Check the label beside the '
              'field before saving.</li>\n'
              '<li><strong>Resetting when one device won’t connect.</strong> First try another device on the '
              'same hotspot. If it works, forget the JioFi network on the failing device and reconnect with '
              'the current key. Don’t wipe the hotspot just to clear one device’s saved password.</li>\n'
              '<li><strong>Trying a fixed address from an old tutorial.</strong> Use the gateway your '
              'connected device reports. If you open another router’s dashboard or an unfamiliar page, stop '
              'before entering credentials.</li>\n'
              '</ul>',
 'faqs': [('Can I open jiofi.local.html with no data left?',
           'Yes, the settings page runs on the hotspot. You still need to join its Wi-Fi, but loading the '
           'local page doesn’t require a working mobile internet connection.'),
          ('Why does my phone disconnect after I save a new Wi-Fi password?',
           'It may still have the old key saved. Select the hotspot and enter the new key. If it won’t ask '
           'for one, forget that network first.'),
          ('Is the password inside the battery cover my admin password?',
           'Jio’s connection guide uses it to join Wi-Fi on supported models. Follow your exact model’s '
           'documentation for the separate web admin sign-in.'),
          ('Can I use 192.168.225.1 instead of the hostname?',
           'Use it if it matches the gateway your connected device shows or the address documented for your '
           'exact setup. Don’t assume all JioFi hotspots use it.'),
          ('What if I’ve forgotten the admin password?',
           'Try the password you set and check your model’s recovery instructions. A factory reset is the '
           'last resort: it clears custom settings and you’ll need to reconnect your devices.')],
 'bottom_line': 'Join your JioFi Wi-Fi, type <code>http://jiofi.local.html</code>, and sign in with the '
                'hotspot’s admin password. If the address won’t load, check your current router address '
                'before resetting.'},
    {'slug': 'attwifimanager-login',
 'reference_only': True,
 'url': '/howto/attwifimanager-login/',
 'anchor_id': 'attwifimanager-login',
 'featured': False,
 'badge': 'Hotspot Login',
 'category': 'Login & Access',
 'category_key': 'login',
 'meta_title': 'ATTWiFiManager Login: Open Your AT&T Hotspot Settings',
 'meta_desc': 'Open ATTWiFiManager on a compatible AT&T Nighthawk hotspot. Find the right local address, fix '
              'a page that won’t load, and identify the right password.',
 'headline': 'ATTWiFiManager Login: Open Your AT&T Hotspot Settings',
 'short_title': 'ATTWiFiManager Login',
 'excerpt': 'Open the local settings page on a compatible AT&T Nighthawk hotspot, find the current address, '
            'and troubleshoot before resetting.',
 'date_published': '2026-12-10',
 'date_modified': '2026-12-10',
 'read_time': '3 min read',
 'tags': ['ATTWiFiManager', 'AT&T', 'Mobile Hotspot'],
 'image': '/images/howto/attwifimanager-login.webp',
 'image_alt': 'Illustration of a portable Wi-Fi hotspot beside a laptop with attwifimanager in the browser '
              'address bar.',
 'image_caption': 'Illustration of the local browser address, not an actual hotspot dashboard.',
 'body_html': '<p>To open ATTWiFiManager, join your AT&amp;T hotspot’s Wi-Fi and type '
              '<code>http://attwifimanager</code> directly into your browser’s address bar. If the browser '
              'searches the web or opens a different router, check the connected Wi-Fi network before '
              'entering a password.</p>\n'
              '<h2>Use the address for your hotspot model</h2>\n'
              '<ul>\n'
              '<li><strong>Nighthawk LTE (MR1100):</strong> AT&amp;T documents '
              '<code>http://attwifimanager</code> and <code>http://192.168.1.1</code>. <a '
              'href="https://www.att.com/device-support/article/147739/Netgear/mr1100/">AT&amp;T MR1100 Web '
              'Manager</a></li>\n'
              '<li><strong>Nighthawk M6 (MR6110):</strong> AT&amp;T’s walkthrough uses '
              '<code>http://attwifimanager</code>. The M6 manual also lists <code>http://192.168.1.1</code>. '
              'Use the current local IP if the hotspot’s LAN address was changed. <a '
              'href="https://www.att.com/device-support/article/149685/netgear/nighthawk-m6/">AT&amp;T M6 '
              'walkthrough</a> and <a '
              'href="https://www.att.com/idpassets/images/support/device-support/Piranha-and-Aku-User-Guide-final-4-4-2022.pdf#page=18">M6 '
              'manual</a></li>\n'
              '<li><strong>AT&amp;T home or business gateway:</strong> Check the model’s instructions '
              'instead. The similarly named <code>attwifi.manager</code>, with a dot, appears in AT&amp;T’s '
              'Internet Air for Business documentation. It is not the Nighthawk address. <a '
              'href="https://www.att.com/device-support/article/147826/at%26t/air-for-business-5g-gateway/">AT&amp;T '
              'Internet Air for Business guide</a></li>\n'
              '</ul>\n'
              '<h2>Sign in with the right password</h2>\n'
              '<ol>\n'
              '<li>Wake the hotspot. Join its Wi-Fi using the network name and Wi-Fi key shown on the device '
              'or its label.</li>\n'
              '<li>Type the full local address, including http://, in the address bar. Don’t pick a search '
              'result that asks you to sign in.</li>\n'
              '<li>Enter the hotspot’s <strong>admin password</strong>. It’s separate from the Wi-Fi key and '
              'your myAT&amp;T password. If the hotspot is still on its factory settings, check the exact '
              'model’s documentation. Confirm the dashboard is for your hotspot before changing '
              'settings.</li>\n'
              '</ol>\n'
              '<h2>What if ATTWiFiManager won’t load?</h2>\n'
              '<p><strong>A different router opens:</strong> Disconnect from home Wi-Fi or Ethernet and '
              'reconnect to the hotspot. Many devices use <a '
              'href="https://routeriphub.com/ip/192-168-1-1/">192.168.1.1</a>. Use <a '
              'href="https://routeriphub.com/find-router-ip/">the gateway lookup guide</a> to find the '
              'active connection’s address.</p>\n'
              '<p><strong>The page times out:</strong> Stay on the hotspot Wi-Fi even if your phone says it '
              'has no internet. Try another browser or another device on the same hotspot network. If the '
              'name fails and the current IP opens, you can keep using the IP.</p>\n'
              '<p><strong>The password fails:</strong> Check the model’s recovery process before a reset. A '
              'factory reset erases custom settings and forces you to reconnect your devices. <a '
              'href="https://www.att.com/device-support/article/149704/Netgear/nighthawk-m6/">AT&amp;T M6 '
              'reset guide</a></p>',
 'faqs': [('Can I open ATTWiFiManager without internet access?',
           'Yes. The settings page runs on the hotspot. Stay connected to its Wi-Fi and enter the local '
           'address in your browser.'),
          ('Is the admin password the same as the Wi-Fi password?',
           'No. The Wi-Fi password joins the network; the admin password signs in to the settings page. '
           'Follow the instructions for your model.')],
 'bottom_line': 'Connect to your hotspot, type <code>http://attwifimanager</code>, and use its admin '
                'password. If the hostname does not load, check the current gateway before considering a '
                'reset.'},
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
     'date_modified': '2026-12-09',
     'read_time': '7 min read',
     'tags': ['Windows 11', 'No Internet', 'Wi-Fi Troubleshooting'],
     'image': '/images/howto/wifi-connected-no-internet-windows.webp',
     'body_html': '<div class="answer-box">\n'
                  '<p><strong>Quick answer:</strong> If Windows 11 says Wi-Fi is connected but nothing loads, '
                  'try the same site on a phone connected to the same Wi-Fi with mobile data off. If the phone '
                  'works, test the PC’s default gateway, then a public IP address, then DNS. If both devices '
                  'fail, check the router and your internet provider first.</p>\n'
                  '</div>\n'
                  '<p>Leave the reset button alone. These checks don’t change your settings.</p>\n'
                  '\n'
                  '<h2 id="quick-diagnostic-table">What does “No internet, secured” mean?</h2>\n'
                  '<p>Windows has joined a protected Wi-Fi network, but its internet check hasn’t passed. The PC '
                  'can still be connected to the router while the router has lost its upstream connection. A '
                  'guest network waiting for sign-in or a work proxy blocking the Windows check can show the '
                  'same warning, so see whether two unrelated websites actually fail.</p>\n'
                  '\n'
                  '<h3 id="quick-triage-reference">Quick triage reference</h3>\n'
                  '<div class="table-wrap" tabindex="0" role="region" aria-label="Connection checks and next '
                  'steps" style="overflow-x:auto">\n'
                  '<table>\n'
                  '  <thead><tr><th scope="col">What You See</th><th scope="col">What to Check '
                  'Next</th></tr></thead>\n'
                  '  <tbody>\n'
                  '    <tr><td>Phone works on the same Wi-Fi; PC does not.</td><td>Start with <a '
                  'href="#check-gateway">the PC’s address and gateway</a>.</td></tr>\n'
                  '    <tr><td>Phone fails on Wi-Fi but works on mobile data.</td><td><a '
                  'href="#all-devices-offline">Test Ethernet on the main router</a> before calling the '
                  'provider.</td></tr>\n'
                  '    <tr><td>Wi-Fi IPv4 starts with <code>169.254.</code> and has no IPv4 '
                  'gateway.</td><td>Start with the local address lease. Changing DNS won’t give the PC a '
                  'route.</td></tr>\n'
                  '    <tr><td>A numeric IP accepts TCP on port 443, but DNS queries time out.</td><td><a '
                  'href="#check-dns">Compare DNS resolvers</a> before touching Windows network reset.</td></tr>\n'
                  '    <tr><td>Two websites work despite the warning icon.</td><td><a href="#status-only">Check '
                  'for a captive portal or a blocked Windows probe</a>.</td></tr>\n'
                  '  </tbody>\n'
                  '</table>\n'
                  '</div>\n'
                  '\n'
                  '<h2 id="check-gateway">1. Check whether the PC can reach its router</h2>\n'
                  '<p>Open <strong>Windows Terminal</strong> and choose a <strong>PowerShell</strong> tab. Run '
                  '<a '
                  'href="https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig"><code>ipconfig</code></a>. '
                  'Read the section for your active Wi-Fi adapter; ignore adapter blocks marked disconnected and '
                  'don’t use the gateway from an Ethernet or VPN adapter.</p>\n'
                  '<pre><code>ipconfig</code></pre>\n'
                  '<ul>\n'
                  '  <li><strong><code>169.254.x.x</code> with no IPv4 default gateway:</strong> Windows '
                  'normally assigns itself this fallback when it can’t obtain an IPv4 lease. Rejoin the right '
                  'Wi-Fi near the main router. If the network uses automatic addressing, try <code>ipconfig '
                  '/renew "Wi-Fi"</code> (replace <code>Wi-Fi</code> with your adapter name if different). '
                  '<strong>Verify:</strong> Run <code>ipconfig</code> again. The Wi-Fi adapter should show an '
                  'IPv4 address outside <code>169.254.x.x</code> and a populated IPv4 Default Gateway. If either '
                  'is missing, stay on this step.</li>\n'
                  '  <li><strong>A local IPv4 address and a gateway:</strong> Ping the listed gateway. The '
                  'example below uses <code>192.168.1.1</code>; substitute the address Windows actually '
                  'shows.</li>\n'
                  '</ul>\n'
                  '<pre><code>ping -n 4 192.168.1.1</code></pre>\n'
                  '<p>Replies confirm that this PC can reach the router over the local network. A timeout alone '
                  'doesn’t prove your Wi-Fi is broken; a router can ignore pings. Try the usual local management '
                  'page on a router you own. If that also fails, see whether another device can reach it from '
                  'the same Wi-Fi.</p>\n'
                  '<p>If reconnecting doesn’t help and only this PC is affected, save the Wi-Fi password, then '
                  'open <strong>Settings → Network &amp; internet → Wi-Fi → Manage known networks</strong>. '
                  'Forget the network and rejoin it. <strong>Verify:</strong> Confirm Windows shows '
                  '<strong>Connected</strong> on the intended network. Rerun <code>ipconfig</code> to check the '
                  'Wi-Fi IPv4 address and Default Gateway, then retry the gateway test.</p>\n'
                  '\n'
                  '<h2 id="check-internet-route">2. Test an internet address without DNS</h2>\n'
                  '<p>Run the following <a '
                  'href="https://learn.microsoft.com/en-us/powershell/module/nettcpip/test-netconnection">PowerShell '
                  'connectivity test</a>. It opens a TCP connection to <a '
                  'href="https://developers.cloudflare.com/1.1.1.1/encryption/dns-over-https/">Cloudflare’s '
                  'public resolver on port 443</a> using its numeric address. It doesn’t perform a DNS query or '
                  'prove your browser can load a page.</p>\n'
                  '<pre><code>Test-NetConnection 1.1.1.1 -Port 443</code></pre>\n'
                  '<h3 id="verify-the-wifi-interface">Verify the test actually used Wi-Fi</h3>\n'
                  '<p>On a PC with more than one connection, list the physical adapters first. Compare the '
                  'wireless adapter’s <code>Name</code> with the TCP test’s <code>InterfaceAlias</code>. A '
                  'laptop may use a label such as <code>Wi-Fi 2</code>.</p>\n'
                  '<pre><code>Get-NetAdapter -Physical | Format-Table Name, InterfaceDescription, '
                  'Status</code></pre>\n'
                  '<p>If the result shows Ethernet or a VPN path, it doesn’t confirm Wi-Fi. On a personal '
                  'device, unplug Ethernet and temporarily disconnect a personal VPN if it’s safe to do so. '
                  'Repeat the TCP test, confirm the wireless <code>InterfaceAlias</code> and compare the '
                  'reported <code>SourceAddress</code> with the Wi-Fi IPv4 address from <code>ipconfig</code>. '
                  'Reconnect the VPN afterward. Leave managed VPN settings alone.</p>\n'
                  '<p><code>-InterfaceAlias</code> isn’t an input to this TCP test. Microsoft documents '
                  '<code>-ConstrainInterface</code> for <a '
                  'href="https://learn.microsoft.com/en-us/powershell/module/nettcpip/test-netconnection?view=windowsserver2025-ps">route '
                  'diagnostics</a>, a separate mode that can’t be combined with <code>-Port</code>.</p>\n'
                  '<ul>\n'
                  '  <li><strong><code>TcpTestSucceeded : True</code>:</strong> This PC reached at least one '
                  'internet endpoint over IPv4. Interpret that success only for the adapter shown in '
                  '<code>InterfaceAlias</code>.</li>\n'
                  '  <li><strong><code>TcpTestSucceeded : False</code>:</strong> This endpoint didn’t respond '
                  'over that path. It could be blocked on a managed or captive network, so treat a failed test '
                  'as a clue. On home Wi-Fi, compare another device or a wired connection. If only the PC fails '
                  'even on a trusted phone hotspot, focus on Windows or the adapter.</li>\n'
                  '</ul>\n'
                  '\n'
                  '<h2 id="check-dns">3. Compare DNS without changing any settings</h2>\n'
                  '<p>On your own home network, look up the same public name twice. The first <a '
                  'href="https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup"><code>nslookup</code></a> '
                  'uses the default DNS server shown in its output. The second queries Cloudflare at '
                  '<code>1.1.1.1</code> for that lookup only. Skip the second query on a managed network that '
                  'requires its own DNS.</p>\n'
                  '<pre><code>nslookup www.microsoft.com\n'
                  'nslookup www.microsoft.com 1.1.1.1</code></pre>\n'
                  '<p><strong>Example:</strong> The TCP test passes, the first lookup repeatedly reports '
                  '<code>DNS request timed out</code>, and the second returns addresses. That points to the '
                  'configured resolver or the path to it. Check the <code>Server</code> and <code>Address</code> '
                  'lines before making a change; <code>Server: Unknown</code> alone isn’t a DNS failure if the '
                  'requested name resolves.</p>\n'
                  '<p>If the PC has an old manual DNS entry and your home network normally supplies DNS '
                  'automatically, restore <strong>Automatic (DHCP)</strong> under <strong>DNS server '
                  'assignment</strong> in the Wi-Fi network’s properties. Retest the first lookup. If several '
                  'devices fail through the same router-provided resolver, check the router’s DNS settings or '
                  'ask the provider before changing every device.</p>\n'
                  '<p>If both queries resolve but only your browser fails, try another browser or app. A '
                  'browser’s Secure DNS, an extension, a proxy, or a VPN can use a different path. If the second '
                  'lookup times out, the network may block direct public DNS; that result alone doesn’t justify '
                  'changing the resolver.</p>\n'
                  '\n'
                  '<h2 id="all-devices-offline">If every device is offline, try Ethernet before calling the '
                  'ISP</h2>\n'
                  '<p>Plug a computer into a <strong>LAN</strong> port on the main router, switch Wi-Fi off on '
                  'that computer, and try two websites. If they load, the router still has an internet path. '
                  'Reconnect close to the main router and, if your router or app shows the connected mesh node, '
                  'confirm you’re testing the main unit instead of the extender that keeps dropping.</p>\n'
                  '<p>If Ethernet fails too, use mobile data to check the provider’s outage page. On your '
                  'router, look for the Internet or WAN status, and check the WAN cable if you have a separate '
                  'modem or fiber ONT. A private WAN address can be normal behind another router or on a '
                  'provider’s shared network. A WAN status of disconnected, or no WAN address on a connection '
                  'that normally has one, is stronger evidence.</p>\n'
                  '<p>Restart the equipment using the provider’s instructions. With a separate modem and router, '
                  'power on the modem first. <strong>Verify:</strong> Wait for the modem’s Online/Internet '
                  'indicator to reach its normal steady state, as described by the provider, before powering the '
                  'router back on. Once the router reports its WAN connection is up, retry the same two websites '
                  'from Ethernet and Wi-Fi. If both connections still fail, give support the outage start time, '
                  'the wired-test result, and the WAN status. Don’t factory-reset the equipment.</p>\n'
                  '\n'
                  '<h2 id="status-only">If websites work but Windows still says “No internet”</h2>\n'
                  '<p>Check for a sign-in or terms page on hotel or public Wi-Fi. Use the network name and '
                  'sign-in instructions provided by the venue. Otherwise, test another browser and a couple of '
                  'unrelated sites; if they work, the warning may reflect a failed <a '
                  'href="https://learn.microsoft.com/en-us/windows-server/networking/ncsi/ncsi-troubleshooting-guide">Windows '
                  'connectivity probe</a> instead of an outage.</p>\n'
                  '<p>On a work or school PC, send the result to IT. Don’t disable the probe or bypass security '
                  'controls to clear an icon. On a personal PC that fails on several known-good networks, use '
                  '<strong>Get Help</strong> and the Windows network troubleshooter. Save <a '
                  'href="https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows">Network '
                  'reset</a> for last; it removes and reinstalls adapters and can require reinstalling VPN '
                  'software or virtual adapters.</p>\n'
                  '\n'
                  '<p>Related guides: <a href="/find-router-ip/">Find your router’s IP address</a> · <a '
                  'href="/howto/wifi-connected-no-internet-android-iphone/">Troubleshoot Wi-Fi on Android or '
                  'iPhone</a>.</p>\n',
     'faqs': [('Why does my phone have internet when my Windows 11 PC doesn’t?',
               'If mobile data is off and your phone can load two websites on the same Wi-Fi, the router’s '
               'internet connection is working for that phone. On the PC, check its Wi-Fi address and gateway '
               'first. If those are fine, check which adapter Windows used and whether DNS resolves.'),
              ('Does a 169.254 address mean my internet provider is down?',
               'A 169.254 IPv4 address usually means the PC couldn’t get an IPv4 lease on its local network. A '
               'home router can still hand out local addresses during an internet outage. Rejoin Wi-Fi near the '
               'main router and compare the PC’s default gateway and address with another connected device.'),
              ('Will switching to 1.1.1.1 fix Wi-Fi with no internet?',
               'It can help when the PC can reach an internet IP but its configured DNS resolver fails. Compare '
               'answers from both resolvers first. A different DNS server won’t give the PC a missing gateway, '
               'restore a lost broadband connection, or complete a hotel Wi-Fi sign-in.')],
     'bottom_line': 'Verify the local gateway before testing a public IP, then compare DNS only if the public IP '
                    'test passes. If two devices fail and Ethernet fails too, check WAN status and call your '
                    'provider with the results.'},
    {
        "slug": "lpb-piso-wifi-10-0-0-1",
        "url": "/howto/lpb-piso-wifi-10-0-0-1/",
        "anchor_id": "lpb-piso-wifi-10-0-0-1",
        "featured": True,
        "badge": "Piso Wifi",
        "category": "Login & Access",
        "category_key": "login",
        "meta_title": "LPB Piso Wifi 10.0.0.1: Admin Login, Pause Time & Portal Fix",
        "meta_desc": "Open LPB Piso Wifi at 10.0.0.1 for Pause Time and Insert Coin, or log in at 10.0.0.1/admin with default credentials. Fix captive portal and MAC drops.",
        "headline": "LPB Piso Wifi 10.0.0.1: Admin Login, Pause Time & Portal Fix",
        "short_title": "LPB Piso Wifi 10.0.0.1",
        "excerpt": "Open LPB Piso Wifi at 10.0.0.1 for Insert Coin and Pause Time, or log into 10.0.0.1/admin with default credentials. Fix captive portal loading errors and randomized MAC drops.",
        "date_published": "2026-12-09",
        "date_modified": "2026-12-13",
        "read_time": "6 min read",
        "tags": ["10.0.0.1", "LPB Piso Wifi", "Pause Time", "Captive Portal"],
        "image": "/images/howto/lpb-piso-wifi-10-0-0-1-insert-coin-pause-time.webp",
        "body_html": LPB_PISO_WIFI_BODY,
        "faqs": [
            (
                "What is the default admin login and password for LPB Piso Wifi 10.0.0.1?",
                "The default operator portal lives at http://10.0.0.1/admin with username admin and password 123456789. Change that default password right after initial setup so customers connected to your hotspot can't access your rates or sales logs.",
            ),
            (
                "Why won't 10.0.0.1 open on my phone when connected to Piso Wifi?",
                "Check that you joined the correct hotspot, then open the operator’s documented portal address. A numeric IP does not need DNS; leave Private DNS enabled.",
            ),
            (
                "Why did my Pause Time button or remaining minutes disappear?",
                "Either the machine owner turned Pause Time off under Portal Settings, or your phone rotated its Randomized MAC Address. Switch Wi-Fi privacy for that Piso Wifi network to Device MAC / Phone MAC so the portal recognizes your session.",
            ),
            (
                "Is 10.0.0.1 the same for customers and vendo owners?",
                "Both use the same 10.0.0.1 gateway IP, yet they open different pages: http://10.0.0.1 opens the customer Insert Coin / Pause Time page, whereas http://10.0.0.1/admin opens the owner login panel.",
            ),
            (
                "Can I reset LPB Piso Wifi by pressing a reset pinhole on the Wi-Fi antenna?",
                "No. Pressing the reset button on an external access point (like a Comfast or TP-Link unit) only wipes the AP's bridge configuration. Resetting LPB software requires SSH recovery or reflashing the LPB OS image on the Orange Pi or Raspberry Pi's MicroSD card.",
            ),
        ],
        "bottom_line": "Use http://10.0.0.1 for customer Insert Coin and Pause Time controls, and http://10.0.0.1/admin (default admin / 123456789) for machine management. If Pause Time vanishes, disable Randomized MAC on your phone; if the portal won’t load, confirm the hotspot connection and the operator’s documented address.",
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
        "meta_title": "Why Can’t I Access BT Hub Manager? — Fixes for 192.168.1.254",
        "meta_desc": "Can’t open BT Hub Manager at 192.168.1.254? Fix connection, HTTPS, VPN, browser, and admin-password issues with simple step-by-step troubleshooting.",
        "headline": "Why Can’t I Access My BT Hub Manager?",
        "short_title": "BT Hub Manager Fixes",
        "excerpt": "Can't open BT Hub Manager at 192.168.1.254 or bthomehub.home? Resolve HTTPS certificate warnings, VPN/proxy blocks, and settings card admin password errors.",
        "date_published": "2026-11-12",
        "date_modified": "2026-12-13",
        "read_time": "6 min read",
        "tags": ["192.168.1.254", "BT Hub Manager", "bthomehub.home", "HTTPS"],
        "image": "/images/howto/bt-hub-manager-192-168-1-254-access-guide.webp",
        "body_html": WHY_BT_HUB_BODY,
        "faqs": [
            (
                "What is the BT Hub Manager address?",
                "The standard address is 192.168.1.254. You can also use http://bthomehub.home.",
            ),
            (
                "Why does my browser say the BT Hub connection is not private?",
                "An unexpected browser warning means you should stop before entering credentials. Confirm the address and connection instructions for your exact BT Hub, or contact BT support.",
            ),
            (
                "What is the default BT Hub admin password?",
                "It is printed on the Hub settings card on the back of the Hub, unless you changed it. The location can vary slightly by Hub model.",
            ),
            (
                "Is the BT Hub admin password the same as the Wi-Fi password?",
                "No. The admin password opens Hub Manager settings; the Wi-Fi password connects devices to the wireless network.",
            ),
            (
                "Can I access BT Hub Manager from outside my home?",
                "No. Hub Manager is a local management interface and must be accessed from a device connected to the Hub's network.",
            ),
            (
                "Should I reset my BT Hub if 192.168.1.254 does not work?",
                "Not immediately. First check the connection, try the alternative address, disable VPN or proxy settings, test another browser, and restart the Hub.",
            ),
        ],
        "bottom_line": "Connect to your BT Hub, open <code>192.168.1.254</code> or <code>http://bthomehub.home</code>, and accept the expected HTTPS warning if it appears. Use the Hub admin password&mdash;not the Wi-Fi password&mdash;to make changes. If the page will not open, disconnect VPN or proxy settings and restart the Hub before considering a reset.",
    },
    {
        "slug": "change-tenda-wifi-password-without-previous-password",
        "url": "/howto/change-tenda-wifi-password-without-previous-password/",
        "anchor_id": "tenda-wifi-password-reset",
        "featured": False,
        "badge": "Tenda Recovery",
        "category": "Wi-Fi & Mesh",
        "category_key": "wifi",
        "meta_title": "Change a Tenda Wi-Fi Password Without the Old One",
        "meta_desc": "Find a saved Tenda Wi-Fi password or set a new one with router admin access. If you forgot the admin password, check your model’s steps before a reset.",
        "headline": "Change a Tenda Wi-Fi Password Without the Old One",
        "short_title": "Change Tenda WiFi Password",
        "excerpt": "Find a saved Wi-Fi password, change it with router admin access, or check your exact Tenda model’s recovery options before resetting.",
        "date_published": "2026-11-12",
        "date_modified": "2026-12-15",
        "read_time": "4 min read",
        "tags": ["Tenda", "Wi-Fi Password", "192.168.0.1", "Factory Reset"],
        "image": "/og-image.png",
        "body_html": TENDA_WIFI_PASSWORD_BODY,
        "faqs": [
            (
                "Can I change my Tenda Wi-Fi password without the old password?",
                "Yes. If you can sign in to the router as administrator, you can set a new Wi-Fi password without entering the old Wi-Fi password.",
            ),
            (
                "Does resetting a Tenda router delete the Wi-Fi password?",
                "Yes. A factory reset restores default settings, so your previous custom Wi-Fi name and password are removed. You will need to set up the router again.",
            ),
            (
                "What is the default Tenda router login?",
                "Check your exact model’s label or manual for first-time setup. If an administrator password was set during setup, use that password.",
            ),
            (
                "What is the Tenda router management address?",
                "Use the address and protocol in your model’s manual, or check your device’s active gateway if the address was changed.",
            ),
            (
                "Will changing the Wi-Fi password disconnect my devices?",
                "Yes. Devices connected to the old Wi-Fi password will disconnect and must reconnect using the new password.",
            ),
            (
                "Can I recover the administrator password through the Tenda WiFi app?",
                "It depends on your model. The BE12 Pro app’s Management Password screen asks for the current management password. Look up the forgotten-password instructions for your model instead.",
            ),
        ],
        "bottom_line": "If you only need to join your Wi-Fi, check a device that already saved the password. To change the password, sign in as administrator. If you are locked out, check your exact model’s recovery instructions before resetting.",
    },
    {
        "slug": "change-wifi-password",
        "url": "/howto/change-wifi-password/",
        "anchor_id": "change-wifi",
        "featured": False,
        "badge": "Wi-Fi Security",
        "category": "Wi-Fi & Mesh",
        "category_key": "wifi",
        "meta_title": "How to Change Your Wi-Fi Name & Password (2026)",
        "meta_desc": "Step-by-step guide to changing your wireless SSID and WPA2/WPA3 Wi-Fi password from your router dashboard without locking yourself out.",
        "headline": "How to Change Your Wi-Fi Name (SSID) & Password",
        "short_title": "Change Wi-Fi Password",
        "excerpt": "Update your wireless SSID and switch encryption cleanly to WPA2-PSK (AES) or WPA3-Personal from your router web interface.",
        "date_published": "2026-02-15",
        "date_modified": "2026-11-11",
        "read_time": "4 min read",
        "tags": ["SSID", "WPA3-Personal", "Wi-Fi Password"],
        "body_html": """
      <p style="font-size: 1.075rem; color: var(--text-secondary); line-height: 1.75;">
        Updating your wireless network credentials prevents unauthorized access, kicks stale devices off your LAN, and strengthens encryption to modern WPA2/WPA3 standards. Before editing wireless keys, make sure you know your router&rsquo;s <a href="/howto/access-my-router-settings-page/">management address and admin login</a>.
      </p>
      <h2>Step-by-Step SSID &amp; Passphrase Update</h2>
      <ol>
        <li><strong>Access your router dashboard:</strong> Connect to your Wi-Fi or wired LAN port, open a browser, and visit your gateway (such as <a href="/ip/192-168-1-1/"><code>192.168.1.1</code></a> or <a href="/ip/192-168-0-1/"><code>192.168.0.1</code></a>).</li>
        <li><strong>Log in:</strong> Enter your administrator username and password from our <a href="/">Master Directory</a> or your router&rsquo;s physical label.</li>
        <li><strong>Locate Wireless Settings:</strong> Open menus labeled <strong>Wireless</strong>, <strong>Wi-Fi</strong>, or <strong>WLAN Settings</strong>.</li>
        <li><strong>Update SSID:</strong> Enter your desired wireless network name in the <strong>Network Name (SSID)</strong> field.</li>
        <li><strong>Select Encryption:</strong> Choose <strong>WPA2-PSK (AES)</strong> or <strong>WPA3-Personal</strong>. Avoid legacy WEP or WPA-TKIP modes, which throttle Wi-Fi 6/7 speeds and expose security flaws.</li>
        <li><strong>Enter New Password:</strong> Choose a passphrase of at least 12&ndash;16 random characters using our local <a href="/tools/router-password-generator/">Router Password Generator</a>.</li>
        <li><strong>Save and Reconnect:</strong> Click <strong>Save</strong> or <strong>Apply</strong>. Wireless devices will drop off briefly; reconnect each device with the new passphrase, or print a scan card with the <a href="/tools/wifi-qr-code/">Wi-Fi QR Code Generator</a>.</li>
      </ol>
      <h2>Before &amp; After Changing Credentials</h2>
      <ul>
        <li><strong>Smart Home &amp; IoT Devices:</strong> Cameras, smart plugs, and wireless printers store old Wi-Fi credentials and will require re-pairing unless you retain the previous SSID name and password pattern.</li>
        <li><strong>Dual-Band vs. Smart Connect:</strong> If your router broadcasts separate 2.4 GHz and 5 GHz SSIDs, update passwords on both radio tabs or enable Smart Connect band steering.</li>
        <li><strong>Admin Password vs. Wi-Fi Password:</strong> Changing your wireless key does <em>not</em> update the router&rsquo;s admin dashboard password&mdash;keep those two secrets distinct under <strong>Administration &rsaquo; System</strong>.</li>
      </ul>
""",
        "faqs": [
            (
                "Will changing my Wi-Fi password disconnect all devices?",
                "Yes. As soon as the router applies the updated passphrase, currently connected wireless phones, laptops, and smart TVs must forget or re-enter the new Wi-Fi password.",
            ),
            (
                "Does changing the Wi-Fi password change the router login password?",
                "No. The wireless passphrase protects Wi-Fi connections, while the administrator password protects the router settings page.",
            ),
        ],
        "bottom_line": "Sign in via your local gateway IP (or wired Ethernet if you want zero interruption while applying changes), select WPA2-AES or WPA3-Personal, save a 12+ character passphrase, and generate a QR code for guests.",
    },
    {
        "slug": "30-second-hard-factory-reset",
        "url": "/howto/30-second-hard-factory-reset/",
        "anchor_id": "hard-reset",
        "featured": False,
        "badge": "Recovery",
        "category": "Resets & Recovery",
        "category_key": "recovery",
        "meta_title": "How to Factory Reset Your Router Safely",
        "meta_desc": "Try recovery before a router factory reset. Find your model’s reset instructions, save any settings you’ll need, and get your network back online.",
        "headline": "How to Factory Reset Your Router Safely",
        "short_title": "Router Factory Reset",
        "excerpt": "Try recovery first. If a factory reset is necessary, follow your exact model’s instructions and check what you’ll need to reconnect.",
        "date_published": "2026-02-15",
        "date_modified": "2026-12-15",
        "read_time": "4 min read",
        "tags": ["Factory Reset", "Lost Password", "Pinhole Reset"],
        "body_html": """
<p style="font-size: 1.075rem; color: var(--text-secondary); line-height: 1.75;">A restart keeps your settings. A factory reset erases custom settings and can leave you offline until you set the router up again. If you’re only trying to reconnect a phone or recover a password, check the options below before pressing Reset.</p>
<h2>Checklist Before Pressing Reset</h2>
<ul>
<li><strong>The internet stopped working:</strong> Try a normal restart first. If your provider reports an outage, resetting your router won't fix it.</li>
<li><strong>You forgot the Wi-Fi password:</strong> Check a device that already saved your own network. If you can sign in to the router, change the Wi-Fi password in settings instead.</li>
<li><strong>You can’t sign in:</strong> <a href="/find-router-ip/">Check the router’s current address</a> and make sure you’re using its administrator password, not the Wi-Fi password. Look up the recovery options for your model.</li>
<li><strong>Your provider supplied the gateway:</strong> Ask the provider what you’ll need to reconnect before resetting. A reset can erase settings such as Wi-Fi names, bridge mode and internet connection details. If you can sign in, save the settings you’ll need to restore.</li>
</ul>
<h2>Step-by-Step Reset Procedure</h2>
<ol>
<li>Find the model number and hardware revision on the label. Open the manufacturer’s instructions for that exact version.</li>
<li>Check which button or menu the manual specifies, whether the router should be powered on, and what its completion indicator looks like. Some devices share a WPS and Reset button. Don’t use timings or light colors from another router.</li>
<li>If recovery didn’t work and you have what you need to reconnect, follow that procedure. Let the router finish as described by the manual before trying to sign in.</li>
</ol>
<p><a href="https://www.tp-link.com/us/blog/2944/" target="_blank" rel="nofollow noopener">TP-Link’s reset guide</a> explains why button behavior varies. <a href="https://www.asus.com/support/faq/1039074/" target="_blank" rel="nofollow noopener">ASUS’s model list</a> distinguishes a standard factory reset from alternate methods it documents for specific models.</p>
<h2>What Happens After Reboot?</h2>
<p>Follow the first-time setup for your model. Some routers use details on the label; others ask you to create an administrator password or finish setup in an app. Restore any provider settings you need, set your Wi-Fi name and password, then check that one device gets online before reconnecting the rest.</p>
""",
        "faqs": [
            (
                "How long should I hold the router reset button?",
                "There is no standard hold time. Check the official instructions for your model and hardware revision. The button and completion indicator can also vary.",
            ),
            (
                "Will a factory reset disconnect my internet service?",
                "It can take your network offline and erase settings you need to reconnect. Ask your provider before resetting a supplied gateway, and have any required setup details ready.",
            ),
        ],
        "bottom_line": "Try the recovery option for your exact model first. If you still need a factory reset, use that model’s instructions and make sure you can reconnect afterward.",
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
        "meta_title": "How to Configure Router Port Forwarding (2026 Guide)",
        "meta_desc": "Open TCP/UDP ports cleanly for Minecraft, Plex, PlayStation, and VPN servers using DHCP IP reservations and Virtual Server NAT rules.",
        "headline": "How to Configure Port Forwarding for Gaming & Servers",
        "short_title": "Port Forwarding Guide",
        "excerpt": "Reserve a static local IP via DHCP, map external TCP/UDP port ranges safely, and verify whether CGNAT blocks inbound connections.",
        "date_published": "2026-02-15",
        "date_modified": "2026-11-11",
        "read_time": "5 min read",
        "tags": ["Port Forwarding", "DHCP Reservation", "Gaming NAT"],
        "body_html": """
      <p style="font-size: 1.075rem; color: var(--text-secondary); line-height: 1.75;">
        Port forwarding instructs your router&rsquo;s NAT firewall to route unsolicited inbound connections on specific TCP or UDP ports directly to a local PC, game server, NAS, or camera on your LAN. Without forwarding (or UPnP), friends cannot join self-hosted game lobbies or external remote streams.
      </p>
      <h2>Step-by-Step Port Forwarding Setup</h2>
      <ol>
        <li><strong>Bind a Static LAN IP via DHCP Reservation:</strong> First sign in to your router settings and open <strong>LAN &rsaquo; DHCP Server / Address Reservation</strong>. Pin your server or console&rsquo;s MAC address to a fixed internal IP (for example, <code>192.168.1.150</code>) so the target IP never drifts after a reboot.</li>
        <li><strong>Open the NAT / Virtual Server Menu:</strong> Navigate to <strong>Advanced &rsaquo; NAT Forwarding &rsaquo; Port Forwarding</strong> (labeled <em>Virtual Servers</em> or <em>Apps &amp; Gaming</em> on some brands).</li>
        <li><strong>Add the Rule Parameters:</strong>
          <ul>
            <li><strong>Service Name:</strong> Descriptive label (e.g., <em>Minecraft Java</em> or <em>Plex Remote</em>).</li>
            <li><strong>External / Start&ndash;End Port:</strong> Exact port requested by the application (lookup defaults in our <a href="/tools/port-checker/">Port Directory Tool</a>).</li>
            <li><strong>Internal Port:</strong> Usually matches External Port (e.g., <code>25565</code> or <code>32400</code>).</li>
            <li><strong>Internal / Device IP:</strong> Enter the reserved IP (<code>192.168.1.150</code>).</li>
            <li><strong>Protocol:</strong> Select <strong>TCP</strong>, <strong>UDP</strong>, or <strong>TCP/UDP (Both)</strong> as required.</li>
          </ul>
        </li>
        <li><strong>Save &amp; Allow Host Firewall Traffic:</strong> Save rules inside the router, then verify Windows Defender Firewall or Linux <code>ufw</code> permits inbound connections on that same port.</li>
      </ol>
      <h2>Why Port Forwarding Fails Even With Correct Rules</h2>
      <ul>
        <li><strong>Double NAT Behind an ISP Modem:</strong> If your personal router sits behind an ISP combo gateway, forward ports on <em>both</em> boxes or put the ISP gateway into Bridge / IP Passthrough mode.</li>
        <li><strong>Carrier-Grade NAT (CGNAT):</strong> Cellular 5G ISPs (T-Mobile, Starlink, Starlink/rural fiber) share one public IPv4 across many homes using <code>100.64.0.0/10</code> WAN IPs. Standard IPv4 port forwarding cannot traverse CGNAT without a VPN tunnel (Tailscale/WireGuard) or a static public IP plan. Inspect your WAN IP via our <a href="/tools/ip-address-checker/">IP Checker</a>.</li>
      </ul>
""",
        "faqs": [
            (
                "Should I assign a static IP before forwarding a port?",
                "Yes. If your PC gets a different DHCP IP after restarting, the router will forward traffic to an empty address. Use DHCP Address Reservation inside the router so the local IP stays permanent.",
            ),
            (
                "Why won't my forwarded port work on T-Mobile 5G or Starlink?",
                "Mobile and satellite ISPs commonly use Carrier-Grade NAT (CGNAT), meaning your router does not receive an exclusive public IPv4 address for unsolicited inbound connections.",
            ),
        ],
        "bottom_line": "Reserve a permanent LAN IP via DHCP first, create the matching TCP/UDP Virtual Server rule, allow the port in your computer firewall, and confirm your ISP has not placed your line behind Double NAT or CGNAT.",
    },
    {
        "slug": "change-router-dns",
        "url": "/howto/change-router-dns/",
        "anchor_id": "change-dns",
        "featured": False,
        "badge": "DNS & Privacy",
        "category": "Security & DNS",
        "category_key": "security",
        "meta_title": "How to Change Router DNS Settings (1.1.1.1 / Quad9)",
        "meta_desc": "Switch your router from slow ISP DNS servers to Cloudflare 1.1.1.1, Google 8.8.8.8, Quad9 malware blocking, or AdGuard network-wide filtering.",
        "headline": "How to Change Router DNS for Faster Browsing & Privacy",
        "short_title": "Change Router DNS",
        "excerpt": "Configure Cloudflare 1.1.1.1, Quad9, or AdGuard DNS once at the router WAN/LAN level to accelerate lookups and filter ads across every home device.",
        "date_published": "2026-02-15",
        "date_modified": "2026-11-11",
        "read_time": "4 min read",
        "tags": ["1.1.1.1", "Quad9", "AdGuard DNS", "Privacy"],
        "body_html": """
      <p style="font-size: 1.075rem; color: var(--text-secondary); line-height: 1.75;">
        Default ISP DNS resolvers are often slow under peak load, lack malware filtering, and log queried hostnames. Configuring custom DNS directly on your router pushes faster, cleaner name resolution automatically to every phone, smart TV, and console on your Wi-Fi network.
      </p>
      <h2>Recommended Public DNS Resolvers</h2>
      <div class="table-responsive">
        <table class="data-table">
          <thead>
            <tr>
              <th>DNS Provider</th>
              <th>Primary IPv4</th>
              <th>Secondary IPv4</th>
              <th>Key Benefit</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td class="cell-brand">Cloudflare</td>
              <td><code>1.1.1.1</code></td>
              <td><code>1.0.0.1</code></td>
              <td>Lowest anycast latency, 24h privacy purge</td>
            </tr>
            <tr>
              <td class="cell-brand">Google Public DNS</td>
              <td><code>8.8.8.8</code></td>
              <td><code>8.8.4.4</code></td>
              <td>Global stability and DNSSEC validation</td>
            </tr>
            <tr>
              <td class="cell-brand">Quad9</td>
              <td><code>9.9.9.9</code></td>
              <td><code>149.112.112.112</code></td>
              <td>Automatic malicious domain &amp; phishing blocking</td>
            </tr>
            <tr>
              <td class="cell-brand">AdGuard DNS</td>
              <td><code>94.140.14.14</code></td>
              <td><code>94.140.15.15</code></td>
              <td>Network-wide ad &amp; tracker domain blocking</td>
            </tr>
          </tbody>
        </table>
      </div>
      <h2>How to Apply Custom DNS on Your Router</h2>
      <ol>
        <li>Open your router settings page and navigate to <strong>Internet</strong>, <strong>WAN</strong>, or <strong>Advanced &rsaquo; Network &rsaquo; DNS</strong>. (Some ISP gateways restrict WAN DNS; check <strong>LAN &rsaquo; DHCP Server</strong> primary DNS instead.)</li>
        <li>Switch DNS selection from <em>Get Automatically from ISP</em> to <strong>Use These DNS Servers</strong> (or <em>Manual</em>).</li>
        <li>Type your chosen Primary DNS (such as <code>1.1.1.1</code>) and Secondary DNS (<code>1.0.0.1</code>). If your router supports <strong>DNS-over-HTTPS (DoH)</strong> or <strong>DNS-over-TLS (DoT)</strong>, enable it to encrypt queries from ISP snooping.</li>
        <li>Save settings and flush OS DNS caches (<code>ipconfig /flushdns</code> on Windows or <code>sudo dscacheutil -flushcache</code> on macOS), or test live record responses using our <a href="/tools/dns-propagation/">DNS Propagation Checker</a>.</li>
      </ol>
""",
        "faqs": [
            (
                "Does changing router DNS affect local devices like 192.168.1.1?",
                "No. Local gateway IPs do not rely on external DNS, though if your router firmware uses custom local hostnames like routerlogin.net or tplinkwifi.net, configure custom DNS under the WAN/Internet tab rather than overriding LAN DHCP DNS if local domain interception occurs.",
            ),
            (
                "Why does my ISP router grey out the DNS settings?",
                "Some carrier-supplied gateways (Xfinity xFi, AT&T BGW320) lock WAN DNS fields; in that case configure DNS inside individual devices or attach your own personal router in Bridge/Passthrough mode.",
            ),
        ],
        "bottom_line": "Set Primary and Secondary DNS under your router's WAN or DHCP Server settings to <code>1.1.1.1</code>/<code>1.0.0.1</code> for speed or <code>9.9.9.9</code> for malware filtering, then flush client caches.",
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
        "meta_title": "Wi-Fi 7 (802.11be) & 6 GHz 320 MHz Setup Guide (2026)",
        "meta_desc": "Configure 320 MHz channels, Multi-Link Operation (MLO), and mandatory WPA3 security on Wi-Fi 7 and Wi-Fi 6E routers for maximum multi-gig speeds.",
        "headline": "Wi-Fi 7 (802.11be) & Wi-Fi 6E 6 GHz Configuration Guide",
        "short_title": "Wi-Fi 7 & 6 GHz Setup",
        "excerpt": "Unlock 320 MHz ultra-wide channels, Multi-Link Operation (MLO), and uncongested 6 GHz spectrum while avoiding WPA2 client incompatibility traps.",
        "date_published": "2026-03-01",
        "date_modified": "2026-11-11",
        "read_time": "5 min read",
        "tags": ["Wi-Fi 7", "6 GHz", "320 MHz", "MLO"],
        "body_html": """
      <p style="font-size: 1.075rem; color: var(--text-secondary); line-height: 1.75;">
        Next-generation Wi-Fi 7 (802.11be) and Wi-Fi 6E routers unlock the uncongested <strong>6 GHz radio band</strong>, ultra-wide <strong>320 MHz channel bandwidth</strong>, and <strong>Multi-Link Operation (MLO)</strong> to deliver multi-gigabit wireless throughput and sub-5ms gaming latency.
      </p>

      <div style="background: var(--bg-card); border: 1px solid var(--border-color); border-radius: var(--radius-lg); padding: 1.25rem; margin: 1.5rem 0; box-shadow: var(--shadow);">
        <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 0.75rem; border-bottom: 1px solid var(--border-color); padding-bottom: 0.5rem;">
          <span style="font-weight: 700; font-size: 0.9rem; color: var(--text-accent);">GUI Reference: Wi-Fi 7 / 6 GHz Professional Settings</span>
          <span style="font-size: 0.75rem; color: var(--text-muted); font-family: var(--font-mono);">802.11be / 802.11ax</span>
        </div>
        <svg viewBox="0 0 700 240" width="100%" height="auto" role="img" aria-label="Wi-Fi 7 320 MHz and MLO configuration layout diagram" style="border-radius: var(--radius-md); background: var(--bg-primary); border: 1px solid var(--border-color);">
          <rect x="0" y="0" width="700" height="36" fill="var(--bg-secondary)"/>
          <circle cx="20" cy="18" r="5" fill="#ef4444"/>
          <circle cx="36" cy="18" r="5" fill="#f59e0b"/>
          <circle cx="52" cy="18" r="5" fill="#10b981"/>
          <text x="75" y="22" fill="var(--text-secondary)" font-size="12" font-family="sans-serif">Wireless &gt; Professional Settings (6 GHz Band)</text>
          <rect x="25" y="55" width="200" height="35" rx="4" fill="var(--bg-card)" stroke="var(--border-color)"/>
          <text x="35" y="77" fill="var(--text-muted)" font-size="12" font-family="sans-serif">Channel Bandwidth:</text>
          <rect x="240" y="55" width="430" height="35" rx="4" fill="var(--bg-card)" stroke="#0284c7"/>
          <text x="255" y="77" fill="var(--text-primary)" font-size="12" font-weight="bold" font-family="monospace">160/320 MHz (Ultra-Wide Channel Active)</text>
          <rect x="25" y="105" width="200" height="35" rx="4" fill="var(--bg-card)" stroke="var(--border-color)"/>
          <text x="35" y="127" fill="var(--text-muted)" font-size="12" font-family="sans-serif">Multi-Link Operation (MLO):</text>
          <rect x="240" y="105" width="180" height="35" rx="4" fill="#064e3b" stroke="#059669"/>
          <text x="255" y="127" fill="#34d399" font-size="12" font-weight="bold" font-family="sans-serif">Enabled (2.4G + 5G + 6G)</text>
          <rect x="25" y="155" width="200" height="35" rx="4" fill="var(--bg-card)" stroke="var(--border-color)"/>
          <text x="35" y="177" fill="var(--text-muted)" font-size="12" font-family="sans-serif">Authentication Method:</text>
          <rect x="240" y="155" width="430" height="35" rx="4" fill="var(--bg-card)" stroke="var(--border-color)"/>
          <text x="255" y="177" fill="var(--text-primary)" font-size="12" font-family="monospace">WPA3-Personal (Mandatory for 6 GHz)</text>
          <text x="25" y="220" fill="var(--text-accent)" font-size="11" font-family="sans-serif">Tip: Wi-Fi 6E/7 enforces WPA3 encryption. Legacy devices supporting only WPA2 cannot join the 6 GHz SSID.</text>
        </svg>
      </div>

      <h2>Essential Wi-Fi 7 Configuration Steps</h2>
      <ol>
        <li><strong>Choose Separate SSID vs. Unified MLO Network:</strong> Wi-Fi 7 MLO aggregates throughput across 5 GHz and 6 GHz simultaneously using a single unified SSID. If older WPA2-only printers or smart bulbs refuse to authenticate under WPA3-Mixed mode, enable MLO only on a modern network or keep a dedicated 2.4 GHz IoT SSID.</li>
        <li><strong>Enable 320 MHz Channel Width:</strong> Inside <em>Wireless &rsaquo; 6 GHz &rsaquo; Channel Bandwidth</em>, select <strong>320 MHz</strong> (doubles peak lane capacity vs. Wi-Fi 6&rsquo;s 160 MHz ceiling).</li>
        <li><strong>Avoid 5 GHz DFS Stalls:</strong> Unlike 5 GHz DFS channels that pause broadcasting when nearby weather radar scans, 6 GHz delivers clean non-overlapping channels without radar interruption.</li>
        <li><strong>Pair With Multi-Gig WAN/LAN:</strong> Connect fiber ONTs or gaming PCs to 2.5G or 10G Ethernet ports so wired uplinks do not bottleneck 6 GHz wireless links.</li>
      </ol>
      <h2>6 GHz Range, Wall Attenuation &amp; AFC Notes</h2>
      <p style="color: var(--text-secondary); line-height: 1.7;">
        Because higher-frequency 6 GHz radio waves attenuate faster through drywall, brick, and concrete floors than 2.4 GHz or 5 GHz bands, peak 320 MHz speeds require clear line-of-sight or adjacent-room placement. In supported regions (such as US/Canada FCC Standard Power mode), enabling <strong>Automated Frequency Coordination (AFC)</strong> allows compliant Wi-Fi 7 routers to boost 6 GHz transmit power safely without interfering with licensed microwave links. Check supported router models in our <a href="/routers/">Hardware Model Directory</a>.
      </p>
""",
        "faqs": [
            (
                "Why won't my older laptop see the 6 GHz Wi-Fi SSID?",
                "6 GHz hardware requires a Wi-Fi 6E or Wi-Fi 7 network adapter and mandatory WPA3 security; older Wi-Fi 5/6 devices only see 2.4 GHz and 5 GHz radios.",
            ),
            (
                "Does Multi-Link Operation (MLO) require WPA3?",
                "Yes. Under the 802.11be specification, MLO requires WPA3-Personal (SAE) authentication across participating bands.",
            ),
        ],
        "bottom_line": "Turn on WPA3-Personal authentication, select 320 MHz channel bandwidth on the 6 GHz band, enable MLO for Wi-Fi 7 flagship phones/laptops, and leave older WPA2 smart gadgets on a separate 2.4 GHz SSID.",
    },
    {
        "slug": "mesh-wifi-backhaul-optimization",
        "url": "/howto/mesh-wifi-backhaul-optimization/",
        "anchor_id": "mesh-optimization",
        "featured": False,
        "badge": "Mesh Networking",
        "category": "Wi-Fi & Mesh",
        "category_key": "wifi",
        "meta_title": "Mesh Wi-Fi Backhaul & Node Placement Guide (2026)",
        "meta_desc": "Eliminate mesh Wi-Fi dead zones on TP-Link Deco, Netgear Orbi, and Amazon Eero using wired Ethernet/MoCA backhaul and optimal 30-foot satellite spacing.",
        "headline": "Mesh Wi-Fi Backhaul & Node Placement Optimization",
        "short_title": "Mesh Backhaul Guide",
        "excerpt": "Maximize real-world mesh throughput on Eero, Orbi, Deco, and Velop systems using Cat6/MoCA wired backhaul, mid-point spacing, and 802.11k/v/r fast roaming.",
        "date_published": "2026-03-01",
        "date_modified": "2026-11-11",
        "read_time": "4 min read",
        "tags": ["Mesh Wi-Fi", "Wired Backhaul", "Orbi / Deco / Eero"],
        "body_html": """
      <p style="font-size: 1.075rem; color: var(--text-secondary); line-height: 1.75;">
        Whole-home mesh systems (TP-Link Deco, Netgear Orbi, Amazon Eero, Linksys Velop) drop speeds dramatically when satellite nodes sit too far from the main unit over congested wireless hops. Tuning node placement and backhaul resolves most dead zones and random video-call drops.
      </p>
      <div style="background: var(--bg-card); border: 1px solid var(--border-color); border-radius: var(--radius-lg); padding: 1.25rem; margin: 1.5rem 0;">
        <h2 style="font-size: 1.15rem; margin-top: 0; color: var(--text-primary);">Wired Ethernet Backhaul vs. Dedicated Wireless Backhaul</h2>
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1rem; margin-top: 1rem;">
          <div style="background: var(--bg-primary); border: 1px solid var(--border-color); border-radius: var(--radius-md); padding: 1rem;">
            <div style="font-weight: 700; color: var(--success-text); margin-bottom: 0.35rem;">Ethernet / MoCA Wired Backhaul</div>
            <p style="font-size: 0.875rem; color: var(--text-secondary); margin: 0; line-height: 1.55;">
              Links satellite nodes back to the primary mesh gateway over Cat6 Ethernet or coaxial MoCA adapters. Frees 100% of wireless radio airtime for your phones and laptops with sub-1ms hop latency.
            </p>
          </div>
          <div style="background: var(--bg-primary); border: 1px solid var(--border-color); border-radius: var(--radius-md); padding: 1rem;">
            <div style="font-weight: 700; color: var(--text-accent); margin-bottom: 0.35rem;">Tri-Band Wireless Backhaul</div>
            <p style="font-size: 0.875rem; color: var(--text-secondary); margin: 0; line-height: 1.55;">
              Tri-band units (Orbi RBK852, Deco XE75) reserve a dedicated 5 GHz or 6 GHz radio solely for node-to-node transport. Always place satellites halfway to the dead zone rather than inside it.
            </p>
          </div>
        </div>
      </div>
      <h2>Three Mesh Placement &amp; Tuning Rules</h2>
      <ol>
        <li><strong>Follow the Halfway Rule:</strong> Place wireless satellites 25&ndash;40 feet (at most 1&ndash;2 drywall partitions) from the primary gateway node so the backhaul link stays strong. Putting a satellite inside a bedroom with one bar only repeats a slow, jittery connection.</li>
        <li><strong>Enable Fast Roaming (802.11k/v/r):</strong> Turn on Fast Roaming and Beamforming inside your Deco/Eero/Orbi app so moving devices hand off cleanly between rooms without sticking to a distant weak node.</li>
        <li><strong>Shut Off ISP Modem Wi-Fi:</strong> When running mesh behind an AT&amp;T, Xfinity, or Verizon ISP box, disable the ISP gateway&rsquo;s built-in Wi-Fi and switch either the modem to Bridge/Passthrough or the mesh system to AP Mode to prevent co-channel interference.</li>
      </ol>
""",
        "faqs": [
            (
                "Where should I place a wireless mesh satellite?",
                "Position each satellite roughly halfway between your primary router and the room needing coverage, where the node still receives a strong green or blue signal from the main unit.",
            ),
            (
                "Can I wire just one mesh node with Ethernet and leave another wireless?",
                "Yes. Most Eero, Deco, and ASUS AiMesh systems support mixed wired and wireless backhaul simultaneously.",
            ),
        ],
        "bottom_line": "Wire mesh satellites with Ethernet or MoCA whenever cables exist; for wireless mesh, place satellites halfway to dead zones, enable 802.11k/v/r roaming, and turn off any leftover ISP router Wi-Fi radios.",
    },
    {
        "slug": "fiber-ont-bridge-mode-setup",
        "url": "/howto/fiber-ont-bridge-mode-setup/",
        "anchor_id": "ont-bridging",
        "featured": False,
        "badge": "ISP & Fiber",
        "category": "Resets & ISP Bridge",
        "category_key": "recovery",
        "meta_title": "Fiber ONT Bridge Mode & IP Passthrough Guide (2026)",
        "meta_desc": "Configure IP Passthrough or Transparent Bridge Mode on AT&T BGW320, Verizon Fios, Xfinity, and CenturyLink Quantum fiber ONTs to eliminate Double NAT.",
        "headline": "Fiber ONT Setup & ISP Gateway Bridge / IP Passthrough Guide",
        "short_title": "Fiber ONT Bridging",
        "excerpt": "Bypass ISP combo gateways cleanly on AT&T Fiber, Verizon Fios, Xfinity, and CenturyLink using IP Passthrough, direct Ethernet ONT handoff, or VLAN 201 tagging.",
        "date_published": "2026-03-01",
        "date_modified": "2026-11-11",
        "read_time": "5 min read",
        "tags": ["IP Passthrough", "Bridge Mode", "Fiber ONT", "Double NAT"],
        "body_html": """
      <p style="font-size: 1.075rem; color: var(--text-secondary); line-height: 1.75;">
        Optical fiber connections (AT&amp;T Fiber, Verizon Fios, Google Fiber, CenturyLink Quantum) terminate at an <strong>Optical Network Terminal (ONT)</strong> or combo gateway. Using your own ASUS, Netgear, Ubiquiti, or TP-Link router behind a carrier box requires enabling IP Passthrough or Bridge Mode so your personal router gets the public IP directly.
      </p>
      <div class="table-responsive">
        <table class="data-table">
          <thead>
            <tr>
              <th>Fiber / ISP Provider</th>
              <th>Common Hardware</th>
              <th>Console IP</th>
              <th>Recommended Bypass Method</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td class="cell-brand"><a href="/isp/att-fiber-gateway-login-admin-access/">AT&amp;T Fiber</a></td>
              <td>BGW320-500 / BGW210</td>
              <td><a href="/ip/192-168-1-254/"><code>192.168.1.254</code></a></td>
              <td><strong>IP Passthrough (DHCPS-fixed):</strong> Passes public IPv4 cleanly to your router&rsquo;s WAN MAC address.</td>
            </tr>
            <tr>
              <td class="cell-brand"><a href="/isp/verizon-fios-gateway-login-admin-access/">Verizon Fios</a></td>
              <td>CR1000A / G3100</td>
              <td><a href="/ip/192-168-1-1/"><code>192.168.1.1</code></a></td>
              <td><strong>Direct ONT Ethernet:</strong> Internet-only plans can plug Ethernet straight from the Nokia/Calix ONT into your own router.</td>
            </tr>
            <tr>
              <td class="cell-brand"><a href="/isp/centurylink-modem-login-admin-access/">CenturyLink / Quantum</a></td>
              <td>C4000XG / C5500XK</td>
              <td><a href="/ip/192-168-0-1/"><code>192.168.0.1</code></a></td>
              <td><strong>Transparent Bridging + VLAN 201:</strong> Requires setting 802.1Q VLAN ID <code>201</code> on your personal router&rsquo;s WAN interface.</td>
            </tr>
            <tr>
              <td class="cell-brand"><a href="/isp/xfinity-gateway-login-admin-access/">Xfinity xFi</a></td>
              <td>XB6 / XB7 / XB8</td>
              <td><a href="/ip/10-0-0-1/"><code>10.0.0.1</code></a></td>
              <td><strong>Gateway Bridge Mode:</strong> Toggle under <em>Gateway &rsaquo; At a Glance &rsaquo; Bridge Mode</em> (after enabling Admin Tool in Xfinity App).</td>
            </tr>
          </tbody>
        </table>
      </div>
      <h2>How to Configure AT&amp;T Fiber BGW320 IP Passthrough</h2>
      <ol>
        <li>Open <a href="/ip/192-168-1-254/"><code>http://192.168.1.254</code></a> and navigate to <strong>Firewall &rsaquo; IP Passthrough</strong>.</li>
        <li>Enter the Device Access Code printed on the rear/side label of the BGW320.</li>
        <li>Set <em>Allocation Mode</em> to <strong>Passthrough</strong> and <em>Passthrough Mode</em> to <strong>DHCPS-fixed</strong>.</li>
        <li>Choose your personal router&rsquo;s MAC address from the Passthrough Fixed MAC Address dropdown and click <strong>Save</strong>.</li>
        <li>Navigate to <strong>Home Network &rsaquo; Wi-Fi</strong> and turn off the BGW320 2.4 GHz and 5 GHz radios so they do not compete with your personal router.</li>
        <li>Reboot your personal router; its WAN port should now lease your live public IPv4 address directly.</li>
      </ol>
""",
        "faqs": [
            (
                "What happens if I don't enable Bridge Mode when plugging in my own router?",
                "Both routers perform Network Address Translation (Double NAT), which commonly breaks console multiplayer, self-hosted VPNs, and remote access while causing Wi-Fi channel interference if the ISP Wi-Fi stays enabled.",
            ),
            (
                "Should I turn off Wi-Fi on the ISP gateway after enabling IP Passthrough?",
                "Yes. Disabling the ISP box's built-in 2.4 GHz and 5 GHz radios prevents overlapping wireless interference and ensures devices only connect through your personal router.",
            ),
        ],
        "bottom_line": "To use your own router cleanly behind ISP fiber or cable hardware, enable IP Passthrough or Bridge Mode inside the carrier gateway console and turn off the carrier box's Wi-Fi radios.",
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
        "meta_title": "How to Flush DNS Cache on Windows, Mac & Chrome",
        "meta_desc": "Flush DNS cache on Windows 11/10, macOS, and Chrome using ipconfig /flushdns, terminal commands, and host cache reset to fix DNS_PROBE_FINISHED_NXDOMAIN.",
        "headline": "How to Flush DNS Cache on Windows, Mac, and Chrome",
        "short_title": "Flush DNS Cache",
        "excerpt": "Purge outdated or corrupted DNS records across Windows 11/10, macOS, and Google Chrome using ipconfig /flushdns, terminal commands, and internal host cache reset.",
        "date_published": "2026-11-13",
        "date_modified": "2026-11-13",
        "read_time": "5 min read",
        "tags": ["Flush DNS", "Windows 11", "macOS", "Chrome", "DNS Troubleshooting"],
        "image": "/images/howto/how-to-flush-dns-cache-windows-mac-chrome.webp",
        "faqs": [
            (
                "What does flushing the DNS cache actually do?",
                "Flushing the DNS cache erases your operating system and web browser's local database of recently resolved domain-to-IP address translations. This forces your device to perform a fresh DNS lookup from configured resolvers (e.g. Cloudflare 1.1.1.1, Google 8.8.8.8, or your ISP gateway)."
            ),
            (
                "When should I flush my DNS cache?",
                "You should flush your DNS cache whenever a website fails to load with errors like DNS_PROBE_FINISHED_NXDOMAIN or ERR_NAME_NOT_RESOLVED, after changing your router or computer DNS servers, or when a recently migrated domain still displays its old server content."
            ),
            (
                "Does flushing DNS delete my browsing history or saved passwords?",
                "No. Flushing the DNS cache only deletes IP resolution records in the operating system resolver and browser host cache. It does not affect cookies, browsing history, form autofill data, or saved login credentials."
            ),
            (
                "What does 'Successfully flushed the DNS Resolver Cache' mean?",
                "This confirmation message means that Windows has wiped all cached A, AAAA, and CNAME records from memory. Your next web request will immediately query your active DNS server for current routing information."
            ),
            (
                "Why do I need to clear Chrome's DNS cache separately from Windows or Mac?",
                "Google Chrome maintains an internal, independent socket pool and host resolver cache designed to speed up browsing. Even if you clear your OS cache, Chrome may continue serving stale IP mappings until you clear chrome://net-internals/#dns and restart the browser."
            ),
            (
                "What if flushing DNS does not fix my connection error?",
                "If flushing DNS fails to restore access, power cycle your router to clear its internal DNS forwarding proxy, switch your router DNS to Cloudflare (1.1.1.1) or Google (8.8.8.8), disable any active VPN or proxy software, and test the website on another device connected to the same network."
            )
        ],
        "bottom_line": "Use <code>ipconfig /flushdns</code> on Windows, the Terminal command on Mac, and <strong>Clear host cache</strong> in Chrome. These steps remove stored DNS records and force your device or browser to request fresh information.<br><br><strong>Fastest fix:</strong> Flush DNS on your operating system first, then clear Chrome&rsquo;s host cache if the website still fails to load.",
        "body_html": """
      <p style="font-size: 1.15rem; color: var(--text-secondary); line-height: 1.7; margin-bottom: 1.75rem;">
        Flushing the DNS cache removes outdated or incorrect website-address records stored on your device or browser. Use it when a website will not load, shows the wrong server, or you recently changed DNS settings.
      </p>

      <div class="answer-box">
        <div class="answer-box-label">Quick Answer: How to Flush DNS Cache Across Operating Systems</div>
        <div class="answer-box-main">
          Windows: <code>ipconfig /flushdns</code> &bull; Mac: <code>sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder</code> &bull; Chrome: <code>chrome://net-internals/#dns</code> &rarr; Clear host cache
        </div>
        <div class="answer-box-sub">
          Flushing the DNS cache purges cached domain-to-IP address translations stored locally by your operating system and web browser. This forces your system to retrieve fresh records from your DNS servers, instantly fixing <code>DNS_PROBE_FINISHED_NXDOMAIN</code> and server mismatch errors.
        </div>
      </div>

      <div style="overflow-x: auto; margin: 2rem 0;">
        <table class="table" style="font-size: 0.95rem;">
          <thead>
            <tr>
              <th>Operating System / Browser</th>
              <th>Tool to Open</th>
              <th>Command or Navigation Path</th>
              <th>Expected Output</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Windows 11 &amp; 10</strong></td>
              <td>Command Prompt (Admin)</td>
              <td><code>ipconfig /flushdns</code></td>
              <td><em>Successfully flushed the DNS Resolver Cache.</em></td>
            </tr>
            <tr>
              <td><strong>Windows 8 &amp; 7</strong></td>
              <td>Command Prompt (Admin)</td>
              <td><code>ipconfig /flushdns</code></td>
              <td><em>Successfully flushed the DNS Resolver Cache.</em></td>
            </tr>
            <tr>
              <td><strong>macOS (Modern)</strong></td>
              <td>Terminal</td>
              <td><code>sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder</code></td>
              <td>Password prompt &rarr; Silent clean exit</td>
            </tr>
            <tr>
              <td><strong>macOS (Legacy)</strong></td>
              <td>Terminal</td>
              <td><code>sudo killall -HUP mDNSResponder</code></td>
              <td>Silent daemon reload</td>
            </tr>
            <tr>
              <td><strong>Google Chrome DNS</strong></td>
              <td>Chrome Omnibox</td>
              <td><code>chrome://net-internals/#dns</code></td>
              <td>Click <strong>Clear host cache</strong></td>
            </tr>
            <tr>
              <td><strong>Google Chrome Sockets</strong></td>
              <td>Chrome Omnibox</td>
              <td><code>chrome://net-internals/#sockets</code></td>
              <td>Click <strong>Flush socket pools</strong></td>
            </tr>
          </tbody>
        </table>
      </div>

      <figure class="guide-figure">
        <img src="/images/howto/how-to-flush-dns-cache-windows-mac-chrome.webp" width="1200" height="675" fetchpriority="high" alt="Technical diagram showing how to flush DNS cache on Windows via Command Prompt, macOS via Terminal, and Google Chrome via net-internals">
        <figcaption>Overview: How to purge the local DNS resolver cache on Windows, macOS, and Google Chrome to resolve host unreachable and DNS timeout errors.</figcaption>
      </figure>

      <h2 id="windows-dns-flush">Windows</h2>

      <h3>Windows 11 and Windows 10</h3>
      <ol style="margin-left: 1.5rem; line-height: 1.8; color: var(--text-secondary); margin-bottom: 1.5rem;">
        <li>Press <strong>Windows + R</strong> on your keyboard to open the Run dialog.</li>
        <li>Type <code>cmd</code> and press <strong>Ctrl + Shift + Enter</strong> to open Command Prompt with administrator privileges.</li>
        <li>Type the command below and press <strong>Enter</strong>:
          <pre style="margin: 0.75rem 0; background: var(--bg-secondary); padding: 0.85rem 1.25rem; border-radius: var(--radius-md); border: 1px solid var(--border-color); font-family: var(--font-mono); font-size: 0.95rem;"><code>ipconfig /flushdns</code></pre>
        </li>
        <li>Wait for the confirmation message:
          <pre style="margin: 0.75rem 0; background: var(--bg-secondary); padding: 0.85rem 1.25rem; border-radius: var(--radius-md); border: 1px solid var(--border-color); font-family: var(--font-mono); font-size: 0.95rem; color: #10b981;"><code>Successfully flushed the DNS Resolver Cache.</code></pre>
        </li>
        <li>Close Command Prompt and reopen the website in your browser.</li>
      </ol>

      <figure class="guide-figure">
        <img src="/images/howto/windows-flush-dns-command-prompt.webp" width="1200" height="675" loading="lazy" alt="Windows 11 Command Prompt running ipconfig /flushdns with successful resolver cache flush confirmation">
        <figcaption>Figure 1: Executing ipconfig /flushdns with elevated administrator privileges in Windows 11.</figcaption>
      </figure>

      <h3>Windows 8 and Windows 7</h3>
      <ol style="margin-left: 1.5rem; line-height: 1.8; color: var(--text-secondary); margin-bottom: 2rem;">
        <li>Click <strong>Start</strong>.</li>
        <li>Type <code>cmd</code> in the search box.</li>
        <li>Right-click <strong>Command Prompt</strong> and choose <strong>Run as administrator</strong>.</li>
        <li>Enter:
          <pre style="margin: 0.75rem 0; background: var(--bg-secondary); padding: 0.85rem 1.25rem; border-radius: var(--radius-md); border: 1px solid var(--border-color); font-family: var(--font-mono); font-size: 0.95rem;"><code>ipconfig /flushdns</code></pre>
        </li>
        <li>Press <strong>Enter</strong>.</li>
      </ol>

      <h2 id="mac-dns-flush">Mac</h2>

      <h3>macOS Ventura, Monterey, Big Sur, Catalina</h3>
      <ol style="margin-left: 1.5rem; line-height: 1.8; color: var(--text-secondary); margin-bottom: 1.5rem;">
        <li>Open <strong>Terminal</strong> from <strong>Applications &gt; Utilities</strong> or via Spotlight (Cmd + Space).</li>
        <li>Enter this command:
          <pre style="margin: 0.75rem 0; background: var(--bg-secondary); padding: 0.85rem 1.25rem; border-radius: var(--radius-md); border: 1px solid var(--border-color); font-family: var(--font-mono); font-size: 0.95rem;"><code>sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder</code></pre>
        </li>
        <li>Press <strong>Enter</strong>.</li>
        <li>Enter your Mac login password when prompted (characters will not show on screen for security).</li>
        <li>Press <strong>Enter</strong> again.</li>
      </ol>
      <p style="color: var(--text-secondary); line-height: 1.7; margin-bottom: 1.5rem;">
        The command does not always display a confirmation message. Once it completes and returns to the prompt, the DNS cache has been cleared.
      </p>

      <h3>Older macOS Versions</h3>
      <p style="color: var(--text-secondary); line-height: 1.7; margin-bottom: 0.75rem;">
        For older macOS versions (macOS Sierra, El Capitan, Yosemite), use:
      </p>
      <pre style="margin: 0.75rem 0; background: var(--bg-secondary); padding: 0.85rem 1.25rem; border-radius: var(--radius-md); border: 1px solid var(--border-color); font-family: var(--font-mono); font-size: 0.95rem;"><code>sudo killall -HUP mDNSResponder</code></pre>
      <p style="color: var(--text-secondary); line-height: 1.7; margin-top: 1rem; margin-bottom: 0.75rem;">
        If that does not work (OS X Yosemite 10.10.0&ndash;10.10.3), try:
      </p>
      <pre style="margin: 0.75rem 0 2rem 0; background: var(--bg-secondary); padding: 0.85rem 1.25rem; border-radius: var(--radius-md); border: 1px solid var(--border-color); font-family: var(--font-mono); font-size: 0.95rem;"><code>sudo discoveryutil mdnsflushcache</code></pre>

      <h2 id="google-chrome-dns-flush">Google Chrome</h2>
      <p style="color: var(--text-secondary); line-height: 1.7; margin-bottom: 1.25rem;">
        Chrome keeps its own internal DNS cache, separate from Windows or macOS.
      </p>
      <ol style="margin-left: 1.5rem; line-height: 1.8; color: var(--text-secondary); margin-bottom: 1.5rem;">
        <li>Open Chrome.</li>
        <li>Type this into the address bar:
          <pre style="margin: 0.5rem 0; background: var(--bg-secondary); padding: 0.65rem 1rem; border-radius: var(--radius-md); border: 1px solid var(--border-color); font-family: var(--font-mono); font-size: 0.95rem;"><code>chrome://net-internals/#dns</code></pre>
        </li>
        <li>Press <strong>Enter</strong>.</li>
        <li>Click <strong>Clear host cache</strong>.</li>
        <li>Open a new tab and test the website again.</li>
      </ol>

      <figure class="guide-figure">
        <img src="/images/howto/chrome-net-internals-clear-host-cache.webp" width="1200" height="675" loading="lazy" alt="Google Chrome net-internals DNS settings page showing Clear host cache and Flush socket pools buttons">
        <figcaption>Figure 2: Clearing Chrome's internal host resolver cache and flushing socket pools in chrome://net-internals.</figcaption>
      </figure>

      <p style="color: var(--text-secondary); line-height: 1.7; margin-top: 1.5rem; margin-bottom: 0.75rem;">
        Chrome may also store open socket connections to previous IP addresses. To clear those as well:
      </p>
      <ol style="margin-left: 1.5rem; line-height: 1.8; color: var(--text-secondary); margin-bottom: 2.25rem;">
        <li>Type this in the address bar:
          <pre style="margin: 0.5rem 0; background: var(--bg-secondary); padding: 0.65rem 1rem; border-radius: var(--radius-md); border: 1px solid var(--border-color); font-family: var(--font-mono); font-size: 0.95rem;"><code>chrome://net-internals/#sockets</code></pre>
        </li>
        <li>Click <strong>Flush socket pools</strong>.</li>
        <li>Restart Chrome.</li>
      </ol>

      <h2 id="when-to-flush-dns">When to Flush DNS</h2>
      <p style="color: var(--text-secondary); line-height: 1.7; margin-bottom: 1rem;">
        Flush your DNS cache if:
      </p>
      <ul style="margin-left: 1.5rem; line-height: 1.8; color: var(--text-secondary); margin-bottom: 1.75rem;">
        <li>A website will not load even though it works on another device.</li>
        <li>You changed DNS servers, such as moving to Google DNS or Cloudflare DNS.</li>
        <li>A website recently changed servers but still opens the old version.</li>
        <li>You see DNS-related errors such as <code>DNS_PROBE_FINISHED_NXDOMAIN</code>.</li>
        <li>You changed hosting, domain settings, or website DNS records.</li>
      </ul>

      <div style="overflow-x: auto; margin: 1.75rem 0 2.5rem 0;">
        <table class="table" style="font-size: 0.95rem;">
          <thead>
            <tr>
              <th>Browser Error Code</th>
              <th>Root Cause</th>
              <th>Recommended Fix</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><code>DNS_PROBE_FINISHED_NXDOMAIN</code></td>
              <td>Negative DNS cache or unpropagated A-record</td>
              <td>Run <code>ipconfig /flushdns</code> &amp; test in Chrome Incognito</td>
            </tr>
            <tr>
              <td><code>ERR_NAME_NOT_RESOLVED</code></td>
              <td>Operating system resolver cannot resolve host</td>
              <td>Flush DNS &amp; reboot your home router</td>
            </tr>
            <tr>
              <td><code>DNS_PROBE_STARTED</code></td>
              <td>DNS lookup request is timing out</td>
              <td>Disconnect VPN/proxy &amp; switch to Cloudflare (1.1.1.1)</td>
            </tr>
            <tr>
              <td><code>DNS_PROBE_FINISHED_BAD_CONFIG</code></td>
              <td>Invalid DNS IP entered in network adapter</td>
              <td>Set DNS to Automatic (DHCP) or Google (8.8.8.8)</td>
            </tr>
          </tbody>
        </table>
      </div>

      <h2 id="if-the-problem-continues">If the Problem Continues</h2>
      <p style="color: var(--text-secondary); line-height: 1.7; margin-bottom: 1rem;">
        If flushing DNS does not fix the issue:
      </p>
      <ol style="margin-left: 1.5rem; line-height: 1.8; color: var(--text-secondary); margin-bottom: 2rem;">
        <li><strong>Restart your router:</strong> Power cycle your router by disconnecting its power adapter for 30 seconds. Routers maintain an internal DNS proxy cache that can serve stale translations to all connected home devices (see our <a href="/howto/30-second-hard-factory-reset/">30-Second Hard Reset Guide</a>).</li>
        <li><strong>Restart your computer or phone:</strong> Reboots system-level networking services and cleans temporary socket bindings.</li>
        <li><strong>Change your DNS servers to Cloudflare DNS or Google DNS:</strong> Switch from your ISP's default resolver to Cloudflare (<code>1.1.1.1</code> and <code>1.0.0.1</code>) or Google (<code>8.8.8.8</code> and <code>8.8.4.4</code>) using our complete <a href="/howto/change-router-dns/">How to Change Router DNS Guide</a>.</li>
        <li><strong>Disable VPN, proxy, or browser extensions temporarily:</strong> VPN clients (such as NordVPN or ExpressVPN) and proxy extensions reroute DNS traffic through encrypted virtual network interfaces, bypassing your local DNS resolver cache.</li>
        <li><strong>Test the website in another browser:</strong> Open the target URL in Firefox, Microsoft Edge, or Safari to determine if the issue is restricted to Chrome's local profile.</li>
        <li><strong>Check whether the website works on another device:</strong> Connect your smartphone to cellular data or verify with our <a href="/tools/dns-propagation/">DNS Propagation Checker</a> to confirm whether the issue is local or server-side.</li>
      </ol>
"""
    },

    {
        "slug": "which-port-plug-router-att-gateway",
        "url": "/howto/which-port-plug-router-att-gateway/",
        "anchor_id": "att-gateway-router-port",
        "featured": False,
        "badge": "AT&T Fiber Setup & Bridging",
        "category": "Resets & ISP Bridge",
        "category_key": "recovery",
        "meta_title": "Which Port to Plug Router Into on AT&T Gateway",
        "meta_desc": "Connect your router to an AT&T gateway LAN port, use the BGW320 blue 5Gb port for multi-gig fiber, and configure IP Passthrough to eliminate Double NAT.",
        "headline": "Which Port Do I Plug My Router Into on an AT&T Gateway?",
        "short_title": "AT&T Gateway Router Ports",
        "excerpt": "Step-by-step wiring guide for connecting a third-party router to an AT&T BGW320 or BGW210 gateway, choosing 5Gb vs 1Gb ports, and enabling IP Passthrough.",
        "date_published": "2026-11-13",
        "date_modified": "2026-11-13",
        "read_time": "5 min read",
        "tags": ["AT&T Gateway", "BGW320", "Router Setup", "IP Passthrough", "Double NAT"],
        "image": "/images/howto/att-gateway-router-port-connection.webp",
        "faqs": [
            (
                "Which port do I plug into on an AT&T BGW320 gateway?",
                "Plug your Ethernet cable into one of the BGW320's LAN ports. For 2 Gig or 5 Gig fiber plans, plug into the Blue 5Gb Ethernet Port (Port 1). For plans up to 1 Gig, you can plug into any of the Yellow 1Gb LAN ports (Ports 2, 3, or 4). Connect the other end directly to your router's WAN or Internet port."
            ),
            (
                "Can I plug my router into the green or fiber port on an AT&T gateway?",
                "No. The green jack is an RJ11 telephone port for landline VoIP service, and the bottom SFP bay is the optical fiber transceiver that connects to AT&T's network. Connecting an Ethernet cable to either will not provide internet and can damage the physical connectors."
            ),
            (
                "What is the blue Ethernet port on the AT&T BGW320?",
                "The blue port on the BGW320 is a 5Gbps multi-gigabit Ethernet LAN port (Port 1). It allows connections exceeding 1,000 Mbps without bottlenecking, making it essential for AT&T 2 Gig and 5 Gig fiber subscribers connecting multi-gig third-party routers."
            ),
            (
                "Why is my internet limited to 1 Gbps on an AT&T 2 Gig or 5 Gig plan?",
                "If your speed is capped at approximately 940 Mbps on a 2 Gig or 5 Gig plan, your router is likely plugged into one of the yellow 1Gb LAN ports on the AT&T gateway, your router's WAN port only supports 1Gbps, or you are using an older Cat 5/5e Ethernet cable."
            ),
            (
                "Why do I need to enable IP Passthrough on my AT&T gateway?",
                "Connecting a third-party router without IP Passthrough creates Double NAT, where two firewalls and two DHCP routers manage the network simultaneously. This breaks port forwarding, causes Strict NAT in online gaming, disrupts VPNs, and disconnects smart home hubs."
            ),
            (
                "Will IP Passthrough turn off Wi-Fi on my AT&T gateway?",
                "No. IP Passthrough only delegates the public IP address to your router; it does not automatically disable the gateway's Wi-Fi radios. You should manually navigate to Home Network > Wi-Fi > Advanced Options on the gateway and turn both 2.4GHz and 5GHz Wi-Fi to Off to prevent radio interference."
            )
        ],
        "bottom_line": "Use <strong>AT&amp;T gateway LAN port &rarr; your router WAN/Internet port</strong>. For a BGW320 with a 2 Gig or 5 Gig plan, use the <strong>blue 5Gb port</strong>; otherwise, use a yellow 1Gb LAN port.<br><br><strong>Fastest fix:</strong> Connect the cable from an AT&amp;T LAN port to your router&rsquo;s WAN port, restart both devices, and enable IP Passthrough if you need advanced network control.",
        "body_html": """
      <p style="font-size: 1.15rem; color: var(--text-secondary); line-height: 1.7; margin-bottom: 1.75rem;">
        Plug your router&rsquo;s <strong>WAN/Internet port</strong> into one of the AT&amp;T gateway&rsquo;s <strong>Ethernet LAN ports</strong>. Do not use the fiber/ONT port, phone port, or power port.
      </p>

      <div class="answer-box">
        <div class="answer-box-label">Quick Answer: AT&amp;T Gateway to Third-Party Router Port Mapping</div>
        <div class="answer-box-main">
          AT&amp;T Gateway Ethernet LAN Port &rarr; Ethernet Cable &rarr; Third-Party Router WAN/Internet Port
        </div>
        <div class="answer-box-sub">
          On an <strong>AT&amp;T BGW320</strong>, connect to the <strong>Blue 5Gb LAN Port</strong> for 2 Gig or 5 Gig fiber plans, or any <strong>Yellow 1Gb LAN Port</strong> for plans up to 1 Gig. Connect the opposite end to the port labeled <strong>WAN</strong> or <strong>Internet</strong> (globe icon) on your personal router. Never connect to a router LAN port.
        </div>
      </div>

      <figure class="guide-figure">
        <img src="/images/howto/att-gateway-router-port-connection.webp" width="1200" height="675" fetchpriority="high" alt="Connection diagram showing Ethernet cable running from AT&amp;T BGW320 gateway LAN port to third-party router WAN port">
        <figcaption>Overview: Connecting an AT&amp;T BGW320 Fiber Gateway Ethernet LAN port to a third-party Wi-Fi router WAN/Internet port.</figcaption>
      </figure>

      <h2 id="correct-connection">Correct Connection</h2>
      <p>
        Establishing the physical link between an AT&amp;T gateway (such as the BGW320, BGW210, or NVG599) and your standalone Wi-Fi 6/7 router or mesh system requires connecting two specific network interfaces:
      </p>

      <div class="callout" style="background: var(--bg-secondary); border-left: 4px solid var(--border-accent); padding: 1.25rem; border-radius: var(--radius-sm); margin: 1.5rem 0;">
        <pre style="margin: 0; background: transparent; border: none; padding: 0; font-family: var(--font-mono); font-size: 0.95rem; color: var(--text-primary); line-height: 1.6;"><code>AT&amp;T gateway Ethernet LAN port ── Ethernet cable ──&gt; Your router WAN/Internet port</code></pre>
      </div>

      <ul>
        <li>On the <strong>AT&amp;T gateway</strong>, use a regular Ethernet/LAN port.</li>
        <li>On the <strong>AT&amp;T BGW320</strong>, use the <strong>blue 5Gb Ethernet port</strong> if you subscribe to a 2 Gig or 5 Gig plan.</li>
        <li>Use one of the <strong>yellow 1Gb LAN ports</strong> for fiber or broadband plans up to 1 Gig.</li>
        <li>On <strong>your router</strong>, use the port labeled <strong>WAN</strong>, <strong>Internet</strong>, or marked with a globe icon.</li>
        <li>Do <strong>not</strong> plug the cable into one of your router&rsquo;s LAN ports. That will prevent your router from obtaining a public IP address and will not deliver an internet connection.</li>
      </ul>

      <h2 id="which-att-port-to-use">Which AT&amp;T Port to Use</h2>
      <p>
        The port you choose on your AT&amp;T gateway determines your network throughput ceiling. The table below outlines the recommended port configuration based on your internet service tier:
      </p>

      <div style="overflow-x: auto; margin: 2rem 0;">
        <table class="table" style="font-size: 0.95rem;">
          <thead>
            <tr>
              <th>AT&amp;T Plan Tier</th>
              <th>Recommended Gateway Port</th>
              <th>Your Router Port</th>
              <th>Maximum Supported Bandwidth</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Up to 1 Gig (300M, 500M, 1000M)</strong></td>
              <td>Any yellow 1Gb Ethernet LAN port (Ports 2, 3, or 4)</td>
              <td>WAN / Internet port</td>
              <td>1,000 Mbps (1 Gbps) Full Duplex</td>
            </tr>
            <tr>
              <td><strong>2 Gig or 5 Gig Hyper-Gigabit</strong></td>
              <td>Blue 5Gb Ethernet LAN port (Port 1)</td>
              <td>Multi-Gig (2.5G / 5G / 10G) WAN port</td>
              <td>Up to 5,000 Mbps (5 Gbps) Full Duplex</td>
            </tr>
          </tbody>
        </table>
      </div>

      <figure class="guide-figure">
        <img src="/images/howto/att-bgw320-ports-ethernet-lan-wan.webp" width="1200" height="675" loading="lazy" alt="AT&amp;T BGW320 gateway rear panel port diagram highlighting blue 5Gb Ethernet port and yellow 1Gb LAN ports">
        <figcaption>Figure 1: AT&amp;T BGW320 rear panel port layout highlighting the multi-gig blue 5Gb port, 1Gb yellow ports, and optical SFP ONT bay.</figcaption>
      </figure>

      <p>
        On the <strong>AT&amp;T BGW320</strong>, the <strong>blue port</strong> is the dedicated 5Gbps multi-gigabit Ethernet port. Use it if you have a high-speed AT&amp;T Fiber plan and your third-party router supports 2.5Gbps, 5Gbps, or 10Gbps on its WAN interface.
      </p>
      <p>
        The <strong>yellow ports</strong> support standard Gigabit Ethernet (up to 1,000 Mbps). If you plug a 2 Gig or 5 Gig fiber connection into a yellow port, your entire home network will be throttled to approximately 940 Mbps due to Gigabit hardware overhead.
      </p>

      <div class="verdict-box" style="margin: 2rem 0;">
        <div class="verdict-tag" style="background: #dc2626; color: #fff;">Hardware Warning: Ports to Avoid</div>
        <h3 style="font-size: 1.15rem; font-weight: 700; color: var(--text-primary); margin-bottom: 0.5rem;">
          Do Not Plug Your Router Into These Sockets
        </h3>
        <ul style="margin: 0; padding-left: 1.25rem; color: var(--text-secondary); line-height: 1.75;">
          <li><strong>Optical SFP / Fiber ONT Port (Bottom):</strong> This is the incoming fiber-optic transceiver port that connects to AT&amp;T&rsquo;s central office optical network. Connecting an Ethernet cable here will damage the connector and disconnect your fiber service.</li>
          <li><strong>Green Phone / VoIP Jack:</strong> This RJ11 jack carries analogue voice telephone service for AT&amp;T Voice, not internet data.</li>
          <li><strong>Red ONT Port (BGW210 / older models):</strong> On gateways using an external Nokia/Alcatel ONT, the red Ethernet jack is the incoming WAN uplink from the fiber box. Your personal router cannot be plugged in here.</li>
          <li><strong>USB Ports:</strong> Reserved for diagnostic utilities and low-power charging; does not support local area networking.</li>
        </ul>
      </div>

      <h2 id="how-to-connect-your-router">How to Connect Your Router (Step-by-Step)</h2>
      <p>
        To ensure clean DHCP lease negotiation and prevent IP assignment conflicts, connect and boot your networking hardware in this precise sequence:
      </p>

      <div class="steps-grid" style="grid-template-columns: 1fr; gap: 1.25rem;">
        <div class="step-card">
          <div class="step-number">1</div>
          <h3>Power Down Both Devices</h3>
          <p>Unplug the power adapters from both the AT&amp;T gateway and your personal third-party router. Wait 30 seconds to allow the volatile memory buffers and active DHCP sessions to discharge completely.</p>
        </div>

        <div class="step-card">
          <div class="step-number">2</div>
          <h3>Connect Ethernet Cable to AT&amp;T Gateway LAN</h3>
          <p>Plug one end of a high-grade Cat 6 or Cat 6a Ethernet cable into an available LAN port on the AT&amp;T gateway. For 2 Gig/5 Gig plans on a BGW320, use the <strong>Blue 5Gb Port</strong>; for 300M to 1 Gig plans, use any <strong>Yellow 1Gb Port</strong>.</p>
        </div>

        <div class="step-card">
          <div class="step-number">3</div>
          <h3>Connect Opposite End to Router WAN/Internet Port</h3>
          <p>Insert the other end of the Ethernet cable into the port clearly labeled <strong>WAN</strong>, <strong>Internet</strong>, or marked with a globe icon on your third-party router. Do not plug it into any of the numbered LAN ports (1&ndash;4).</p>
        </div>

        <div class="step-card">
          <div class="step-number">4</div>
          <h3>Power On the AT&amp;T Gateway First</h3>
          <p>Reconnect power to the AT&amp;T gateway. Allow 3 to 5 minutes for it to establish fiber synchronization, authenticate with AT&amp;T 802.1x network certificates, and display a solid green (or solid white on BGW320) status light.</p>
        </div>

        <div class="step-card">
          <div class="step-number">5</div>
          <h3>Power On Your Third-Party Router</h3>
          <p>Plug your personal router into power. Once booted, its WAN interface will broadcast a DHCP request to the AT&amp;T gateway and receive an IP assignment.</p>
        </div>

        <div class="step-card">
          <div class="step-number">6</div>
          <h3>Connect Your Device and Test Access</h3>
          <p>Connect your computer or phone to your own router&rsquo;s Wi-Fi network or plug directly into one of its LAN ports. Open a browser and verify that websites load promptly.</p>
        </div>
      </div>

      <h2 id="avoid-double-nat">Avoid Double NAT: Why IP Passthrough Is Critical</h2>
      <p>
        When you connect a third-party router behind an AT&amp;T gateway out of the box, both devices operate as active routers performing <strong>Network Address Translation (NAT)</strong>. This condition is called <a href="/howto/two-routers-access-point-mode/">Double NAT</a>.
      </p>
      <p>
        In a Double NAT topology, the AT&amp;T gateway assigns a private local IP (typically <code>192.168.1.64</code>&ndash;<code>192.168.1.253</code>) to your router&rsquo;s WAN port, while your router translates that into a secondary private subnet (such as <code>192.168.0.1</code> or <code>10.0.0.1</code>). Data traversing two firewalls and two NAT layers suffers severe connectivity degradation:
      </p>

      <ul>
        <li><strong>Port Forwarding Breaks:</strong> Inbound traffic cannot reach local servers or services because the outer AT&amp;T firewall blocks unsolicited packets before they ever reach your inner router.</li>
        <li><strong>Online Gaming NAT Type:</strong> Consoles (PlayStation 5, Xbox Series X/S, Nintendo Switch) will report <em>Strict NAT</em> or <em>Type 3</em>, preventing multiplayer peer-to-peer matchmaking and voice chat.</li>
        <li><strong>VPN Tunnels:</strong> Enterprise IPsec, WireGuard, and OpenVPN client-to-site tunnels fail during phase 1 handshake negotiation due to nested IP header encapsulation.</li>
        <li><strong>Smart Home Devices &amp; Security Cameras:</strong> Apple HomeKit hubs, Matter bridges, and security cameras lose cloud synchronization or display offline statuses.</li>
        <li><strong>Remote Access to NAS:</strong> Direct domain access to Synology, QNAP, or Plex media servers is blocked without hairpin NAT translation.</li>
      </ul>

      <p>
        To permanently eliminate Double NAT, configure the AT&amp;T gateway in <strong>IP Passthrough mode</strong>. IP Passthrough disables NAT on the gateway and transparently bridges AT&amp;T&rsquo;s public WAN IP address directly to your own router&rsquo;s WAN interface.
      </p>

      <figure class="guide-figure">
        <img src="/images/howto/att-gateway-ip-passthrough-settings.webp" width="1200" height="675" loading="lazy" alt="AT&amp;T gateway 192.168.1.254 web interface configuring IP Passthrough to prevent Double NAT on third-party router">
        <figcaption>Figure 2: Configuring IP Passthrough in the AT&amp;T BGW320 web management portal at 192.168.1.254.</figcaption>
      </figure>

      <h2 id="enable-ip-passthrough">How to Enable IP Passthrough on an AT&amp;T Gateway</h2>
      <p>
        Follow these step-by-step instructions to configure IP Passthrough on an <a href="/isp/att-fiber-gateway-login-admin-access/">AT&amp;T BGW320</a>, BGW210, or NVG599 gateway using its internal web manager at <a href="/ip/192-168-1-254/">192.168.1.254</a>:
      </p>

      <div class="steps-grid" style="grid-template-columns: 1fr; gap: 1.25rem;">
        <div class="step-card">
          <div class="step-number">1</div>
          <h3>Connect to the AT&amp;T Gateway</h3>
          <p>Connect a computer directly to one of the AT&amp;T gateway&rsquo;s LAN ports using an Ethernet cable, or connect to the AT&amp;T factory Wi-Fi SSID shown on the gateway label.</p>
        </div>

        <div class="step-card">
          <div class="step-number">2</div>
          <h3>Open the Gateway Management Page</h3>
          <p>Launch your web browser and navigate to <code>http://192.168.1.254</code>. The AT&amp;T Gateway status overview dashboard will open.</p>
        </div>

        <div class="step-card">
          <div class="step-number">3</div>
          <h3>Navigate to Firewall Settings</h3>
          <p>Click the <strong>Firewall</strong> tab in the top navigation bar, then select <strong>IP Passthrough</strong> from the sub-menu.</p>
        </div>

        <div class="step-card">
          <div class="step-number">4</div>
          <h3>Authenticate with Device Access Code</h3>
          <p>When prompted, enter the <strong>Device Access Code</strong> printed on the gateway sticker (located on the back or underside of the unit) and click <strong>Submit</strong>.</p>
        </div>

        <div class="step-card">
          <div class="step-number">5</div>
          <h3>Configure Passthrough Parameters</h3>
          <p>Update the configuration fields as follows:</p>
          <ul style="margin: 0.5rem 0 0 1.25rem; font-size: 0.9rem; line-height: 1.6;">
            <li><strong>Allocation Mode:</strong> Select <code>Passthrough</code> from the dropdown.</li>
            <li><strong>Passthrough Mode:</strong> Select <code>DHCPS-fixed</code>.</li>
            <li><strong>Passthrough Fixed MAC Address:</strong> Click the dropdown list of detected devices and select your third-party router&rsquo;s WAN MAC address. If not listed, type the router&rsquo;s MAC address manually.</li>
          </ul>
        </div>

        <div class="step-card">
          <div class="step-number">6</div>
          <h3>Disable AT&amp;T Gateway Wi-Fi Radios</h3>
          <p>Go to <strong>Home Network &rarr; Wi-Fi &rarr; Advanced Options</strong>. Turn both <strong>2.4 GHz Wi-Fi Operation</strong> and <strong>5 GHz Wi-Fi Operation</strong> to <code>Off</code>. This eliminates 2.4 GHz and 5 GHz wireless interference with your new router.</p>
        </div>

        <div class="step-card">
          <div class="step-number">7</div>
          <h3>Save Settings and Reboot Both Units</h3>
          <p>Click <strong>Save</strong> at the bottom of the page. Restart the AT&amp;T gateway, wait for the connection lights to turn solid, and then restart your third-party router.</p>
        </div>
      </div>

      <p>
        Once rebooted, log into your personal router&rsquo;s administrative dashboard. Check its WAN/Internet status: it should now display a public IPv4 address (e.g. <code>104.x.x.x</code> or <code>108.x.x.x</code>) rather than a private <code>192.168.1.x</code> address, verifying that IP Passthrough is working flawlessly.
      </p>

      <h2 id="common-mistakes">Common Mistakes to Avoid</h2>
      <p>
        When adding a separate router to an AT&amp;T gateway, avoid these frequent installation errors:
      </p>
      <ul>
        <li><strong>Plugging into Router LAN Instead of WAN:</strong> If you connect the gateway cable to a router LAN port (1&ndash;4), your router acts as an unmanaged switch with competing DHCP servers, creating IP conflicts and blocking internet access.</li>
        <li><strong>Subnet IP Collisions:</strong> The AT&amp;T gateway defaults to <code>192.168.1.254</code> on the <code>192.168.1.0/24</code> subnet. If your third-party router also defaults to <code>192.168.1.1</code>, their subnets will collide. Change your router&rsquo;s LAN subnet to <code>192.168.2.1</code> or <code>10.0.0.1</code>.</li>
        <li><strong>Leaving AT&amp;T Wi-Fi Enabled:</strong> Leaving the gateway&rsquo;s internal Wi-Fi broadcast active causes severe 2.4 GHz and 5 GHz RF channel congestion, increasing latency and jitter for your router.</li>
        <li><strong>Using a Damaged or Sub-Spec Cable:</strong> Using a Cat 5 cable (limited to 100 Mbps) or a damaged Cat 5e cable will cap your multi-gig fiber connection at 100 Mbps. Always deploy certified Cat 6 or Cat 6a cables.</li>
        <li><strong>Connecting Devices to Both Gateways:</strong> Once IP Passthrough is active, connect all client devices (PCs, phones, TVs, consoles) exclusively to your personal router, not the AT&amp;T gateway LAN ports.</li>
      </ul>

      <h2 id="troubleshooting">Troubleshooting Connection Issues</h2>

      <div class="faq-item">
        <button class="faq-question" type="button" aria-expanded="false">
          <span>No Internet After Connecting the Router</span>
          <svg class="dropdown-chevron" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </button>
        <div class="faq-answer">
          <p><strong>Cause:</strong> The Ethernet cable is plugged into a router LAN port rather than the WAN port, or the router has not renewed its DHCP lease.</p>
          <p><strong>Fix:</strong> Confirm that the cable runs from an AT&amp;T gateway LAN port to your router&rsquo;s dedicated WAN/Internet port. Power off both devices, wait 30 seconds, boot the AT&amp;T gateway fully until its broadband light is solid green/white, and then power on your router.</p>
        </div>
      </div>

      <div class="faq-item">
        <button class="faq-question" type="button" aria-expanded="false">
          <span>Internet Speed Is Limited to 1 Gbps on a Multi-Gig Plan</span>
          <svg class="dropdown-chevron" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </button>
        <div class="faq-answer">
          <p><strong>Cause:</strong> The Ethernet cable is plugged into one of the yellow 1Gb ports on the AT&amp;T BGW320 instead of the blue 5Gb port, or your router&rsquo;s WAN port only supports 1 Gbps.</p>
          <p><strong>Fix:</strong> Move the Ethernet cable to the <strong>Blue 5Gb Ethernet Port (Port 1)</strong> on the AT&amp;T BGW320. Ensure your third-party router features a 2.5G or 10G multi-gig WAN port and that you are using a certified Cat 6 or Cat 6a Ethernet patch cord.</p>
        </div>
      </div>

      <div class="faq-item">
        <button class="faq-question" type="button" aria-expanded="false">
          <span>Port Forwarding Does Not Work</span>
          <svg class="dropdown-chevron" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </button>
        <div class="faq-answer">
          <p><strong>Cause:</strong> Double NAT is active because IP Passthrough has not been configured on the AT&amp;T gateway.</p>
          <p><strong>Fix:</strong> Open <code>192.168.1.254</code>, navigate to <strong>Firewall &rarr; IP Passthrough</strong>, select <code>Passthrough</code> and <code>DHCPS-fixed</code>, and choose your router&rsquo;s WAN MAC address. Once saved and rebooted, configure your <a href="/howto/port-forwarding-gaming-servers/">port forwarding rules</a> strictly inside your own router&rsquo;s management GUI.</p>
        </div>
      </div>

      <div class="faq-item">
        <button class="faq-question" type="button" aria-expanded="false">
          <span>Router Gets No IP Address from AT&amp;T Gateway</span>
          <svg class="dropdown-chevron" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </button>
        <div class="faq-answer">
          <p><strong>Cause:</strong> The MAC address entered in IP Passthrough does not match your router&rsquo;s physical WAN MAC address, or an 802.1Q VLAN tag is enabled.</p>
          <p><strong>Fix:</strong> Verify your router&rsquo;s WAN MAC address on its underside sticker or in its status page (note that WAN MAC is often 1 digit different from LAN MAC). In your router&rsquo;s Internet setup, ensure WAN connection type is set to <strong>Automatic IP / Dynamic DHCP</strong> with VLAN tagging disabled.</p>
        </div>
      </div>
"""
    },

    {
        "slug": "how-to-enable-upnp-router-gaming-consoles",
        "url": "/howto/how-to-enable-upnp-router-gaming-consoles/",
        "anchor_id": "enable-upnp-gaming",
        "featured": False,
        "badge": "Gaming & NAT",
        "category": "Security & DNS",
        "category_key": "security",
        "meta_title": "How to Enable UPnP on Router for Gaming Consoles",
        "meta_desc": "Enable UPnP on your router to fix Strict NAT, voice chat, and multiplayer matchmaking on PlayStation 5, Xbox Series X|S, and Nintendo Switch consoles.",
        "headline": "How Do I Enable UPnP on My Router for Gaming Consoles?",
        "short_title": "Enable UPnP for Gaming",
        "excerpt": "Step-by-step instructions to turn on UPnP in TP-Link, Netgear, ASUS, Linksys, and Spectrum routers to achieve Open NAT on PS5, Xbox Series X, and Switch.",
        "date_published": "2026-11-14",
        "date_modified": "2026-11-14",
        "read_time": "5 min read",
        "tags": ["UPnP", "Gaming NAT", "PS5", "Xbox Series X", "Nintendo Switch"],
        "image": "/images/howto/how-to-enable-upnp-router-gaming-consoles.webp",
        "faqs": [
            (
                "What is UPnP on a router and why is it important for gaming?",
                "UPnP (Universal Plug and Play) is a networking protocol that allows gaming consoles and applications to automatically open the incoming network ports they need on your router. It eliminates the need for manual port forwarding, enabling seamless multiplayer matchmaking, party voice chat, and lobby hosting."
            ),
            (
                "Does enabling UPnP give my console an Open NAT type?",
                "Yes. In most home network environments, enabling UPnP resolves Strict or Moderate NAT restrictions, resulting in NAT Type 2 (Moderate/Open) on PlayStation 5, Open NAT on Xbox Series X|S, and NAT Type A or B on Nintendo Switch."
            ),
            (
                "Is UPnP safe to enable on a home router?",
                "For typical residential home networks, UPnP is generally safe for gaming consoles. However, because UPnP automatically allows local devices to open external ports, it should only be enabled on trusted private networks. Keep your router firmware updated and isolate untrusted IoT devices on a guest Wi-Fi network."
            ),
            (
                "Should I use UPnP or manual port forwarding for console gaming?",
                "UPnP is the recommended choice for console gaming, especially if you have multiple gaming consoles on the same home network. Unlike manual port forwarding (which can only assign a specific port to one IP address), UPnP dynamically assigns and negotiates ports across multiple devices."
            ),
            (
                "What should I do if my router does not have a UPnP setting?",
                "Some ISP-provided gateways (such as certain Spectrum or Xfinity units) disable or hide UPnP. In these cases, check the provider's smartphone app. If still unavailable, assign a static IP address to your gaming console and manually configure port forwarding rules in the router dashboard."
            ),
            (
                "Why is my NAT type still Strict even with UPnP enabled?",
                "If UPnP is enabled but your NAT type remains Strict, your network is likely suffering from Double NAT (having both an ISP modem/gateway and a third-party router routing traffic) or your ISP uses Carrier-Grade NAT (CGNAT). Putting the ISP gateway into Bridge Mode or requesting a public IP from your ISP will resolve this."
            )
        ],
        "bottom_line": "Enable <strong>UPnP</strong> in your router settings to let your gaming console automatically open the ports it needs for online play. It is the simplest way to improve NAT type, voice chat, multiplayer matchmaking, and game hosting.<br><br><strong>Fastest fix:</strong> Log in to your router, find <strong>UPnP</strong>, turn it on, save the settings, and restart both the router and console.",
        "body_html": """
      <p style="font-size: 1.15rem; color: var(--text-secondary); line-height: 1.7; margin-bottom: 1.75rem;">
        Enable <strong>UPnP</strong> in your router&rsquo;s admin settings if your gaming console has trouble joining multiplayer games, hosting lobbies, using voice chat, or connecting to certain online services. UPnP lets the console automatically open the network ports it needs without manual port forwarding.
      </p>

      <div class="answer-box">
        <div class="answer-box-label">Quick Answer: How to Enable UPnP for Gaming Consoles</div>
        <div class="answer-box-main">
          Router Admin Page &rarr; Advanced / NAT / Gaming Settings &rarr; UPnP &rarr; Toggle ON / Enable &rarr; Save &amp; Reboot
        </div>
        <div class="answer-box-sub">
          Log into your router gateway at <code>192.168.1.1</code> or <code>192.168.0.1</code>, locate <strong>UPnP</strong> under <strong>Advanced &rarr; NAT Forwarding</strong> (or <strong>WAN / Gaming</strong>), toggle it to <strong>Enabled</strong>, and restart both your router and your PlayStation 5, Xbox Series X|S, or Nintendo Switch console.
        </div>
      </div>

      <figure class="guide-figure">
        <img src="/images/howto/how-to-enable-upnp-router-gaming-consoles.webp" width="1200" height="675" fetchpriority="high" alt="Infographic showing how UPnP enables dynamic port forwarding between gaming consoles and a home Wi-Fi router for Open NAT">
        <figcaption>Overview: How UPnP dynamically opens inbound gaming ports between consoles and multiplayer game servers to eliminate Strict NAT.</figcaption>
      </figure>

      <h2 id="what-upnp-does">What UPnP Does</h2>
      <p>
        UPnP stands for <strong>Universal Plug and Play</strong>. It is a standardized set of network communication protocols that allows networked hardware—such as gaming consoles, smart TVs, and media servers—to automatically discover one another and dynamically negotiate firewall port leases with your home router.
      </p>
      <p>
        Think of UPnP as an automated door opener for your console. Under traditional router security, your firewall blocks all unsolicited inbound network connections to protect devices on your local area network (LAN). However, multiplayer video games require incoming connections from host servers and peer players to synchronize game states and stream real-time voice chat. Instead of requiring you to manually look up and configure port numbers, UPnP allows your console to request temporary port openings on demand.
      </p>

      <p>UPnP is essential for:</p>
      <ul>
        <li><strong>Joining Multiplayer Matches:</strong> Connecting cleanly to peer-to-peer (P2P) hosts and dedicated regional game servers without dropped connections.</li>
        <li><strong>Hosting Game Lobbies:</strong> Allowing friends and matchmaking pools to connect directly to your session in games like <em>Call of Duty</em>, <em>FIFA</em>, or <em>Destiny 2</em>.</li>
        <li><strong>Voice and Party Chat:</strong> Preventing one-way audio, muted microphones, and connection drops in PlayStation Network (PSN) and Xbox Live party chats.</li>
        <li><strong>Game Downloads &amp; Cloud Sync:</strong> Facilitating high-speed background patch downloads and uninterrupted cloud save synchronizations.</li>
        <li><strong>Eliminating NAT Type Errors:</strong> Upgrading your console&rsquo;s network status from <em>Strict / Type 3</em> to <em>Open / Type 2</em>.</li>
      </ul>

      <h2 id="when-to-enable-upnp">When to Enable UPnP</h2>
      <p>
        You should verify and enable UPnP on your router whenever your console exhibits one or more of these common connectivity symptoms:
      </p>

      <ul>
        <li>Your console diagnostics report a <strong>Strict NAT</strong> (PlayStation Type 3, Xbox Strict, or Switch NAT Type D/F).</li>
        <li>You receive a <strong>Moderate NAT</strong> status and experience long matchmaking queues or frequent lobby disconnects.</li>
        <li>You cannot hear friends in party voice chat or you receive &ldquo;cannot connect to host&rdquo; error codes.</li>
        <li>You cannot host custom multiplayer lobbies or invite friends to your game.</li>
        <li>Your NAT type randomly fluctuates or degrades after router firmware reboots.</li>
        <li>Online gaming features work properly when tethered to a mobile phone hotspot but fail when connected to your home Wi-Fi or Ethernet.</li>
      </ul>

      <p>
        UPnP is the recommended first-line solution for console gamers because it automates dynamic port leases without requiring you to assign static IP addresses or maintain complex <a href="/howto/port-forwarding-gaming-servers/">manual port forwarding rules</a>.
      </p>

      <h2 id="how-to-enable-upnp">How to Enable UPnP on a Standard Router</h2>
      <p>
        To enable UPnP across standard third-party wireless routers, follow this universal configuration sequence:
      </p>

      <div class="steps-grid" style="grid-template-columns: 1fr; gap: 1.25rem;">
        <div class="step-card">
          <div class="step-number">1</div>
          <h3>Connect to Your Local Network</h3>
          <p>Ensure your computer, tablet, or phone is connected to your router&rsquo;s Wi-Fi network or linked directly using an Ethernet cable.</p>
        </div>

        <div class="step-card">
          <div class="step-number">2</div>
          <h3>Open Your Router Management Portal</h3>
          <p>Launch a web browser and enter your router&rsquo;s default gateway IP address into the address bar. Common router IPs include:</p>
          <ul style="margin: 0.5rem 0 0 1.25rem; font-size: 0.9rem; line-height: 1.6;">
            <li><code>http://192.168.1.1</code> (Netgear, ASUS, Linksys)</li>
            <li><code>http://192.168.0.1</code> (TP-Link, D-Link)</li>
            <li><code>http://192.168.1.254</code> (AT&amp;T, BT Smart Hub)</li>
            <li><code>http://10.0.0.1</code> (Xfinity, Comcast gateways)</li>
          </ul>
          <p style="margin-top: 0.5rem; font-size: 0.85rem; color: var(--text-muted);">Not sure of your address? Use our interactive <a href="/find-router-ip/">Find Router IP guide</a> to check your default gateway instantly.</p>
        </div>

        <div class="step-card">
          <div class="step-number">3</div>
          <h3>Sign In with Admin Credentials</h3>
          <p>Enter your administrator username and password. If you haven&rsquo;t customized them, look at the factory sticker on the base or rear of your router.</p>
        </div>

        <div class="step-card">
          <div class="step-number">4</div>
          <h3>Navigate to the UPnP Menu</h3>
          <p>Depending on your router brand, look for the <strong>UPnP</strong> setting located in one of the following menus:</p>
          <ul style="margin: 0.5rem 0 0 1.25rem; font-size: 0.9rem; line-height: 1.6;">
            <li><strong>Advanced &rarr; NAT Forwarding &rarr; UPnP</strong> (TP-Link)</li>
            <li><strong>Advanced &rarr; Advanced Setup &rarr; UPnP</strong> (Netgear)</li>
            <li><strong>WAN &rarr; Virtual Server / Port Forwarding &rarr; UPnP</strong> (ASUS)</li>
            <li><strong>Administration &rarr; Management &rarr; UPnP</strong> (Linksys)</li>
            <li><strong>Firewall &rarr; Applications &amp; Gaming</strong> (Generic)</li>
          </ul>
        </div>

        <div class="step-card">
          <div class="step-number">5</div>
          <h3>Turn UPnP On and Save</h3>
          <p>Select <strong>Enable</strong> or toggle the switch to <strong>On</strong>. Click <strong>Apply</strong>, <strong>Save</strong>, or <strong>OK</strong> to commit the configuration change to router NVRAM.</p>
        </div>

        <div class="step-card">
          <div class="step-number">6</div>
          <h3>Reboot the Router and Gaming Console</h3>
          <p>Reboot your router first. Once the internet connection status lights turn solid, power on your console to force it to broadcast a fresh UPnP port lease negotiation.</p>
        </div>
      </div>

      <figure class="guide-figure">
        <img src="/images/howto/router-admin-enable-upnp-settings.webp" width="1200" height="675" loading="lazy" alt="Router web admin interface showing UPnP enabled with active dynamic gaming port leases for PlayStation and Xbox">
        <figcaption>Figure 1: Router administrative dashboard at 192.168.1.1 showing UPnP enabled with active dynamic port leases for gaming consoles.</figcaption>
      </figure>

      <h2 id="popular-routers">Enable UPnP on Popular Router Brands</h2>

      <h3>TP-Link Routers (Archer &amp; Deco)</h3>
      <ol style="color: var(--text-secondary); line-height: 1.8; margin-bottom: 1.5rem;">
        <li>Log into <code>http://tplinkwifi.net</code> or <code>http://192.168.0.1</code>.</li>
        <li>Click the <strong>Advanced</strong> tab at the top of the interface.</li>
        <li>In the left sidebar, expand <strong>NAT Forwarding</strong> and click <strong>UPnP</strong>.</li>
        <li>Toggle the <strong>UPnP</strong> switch to <strong>ON</strong>.</li>
        <li>Click <strong>Save</strong> at the top right.</li>
      </ol>

      <h3>Netgear Routers (Nighthawk &amp; Orbi)</h3>
      <ol style="color: var(--text-secondary); line-height: 1.8; margin-bottom: 1.5rem;">
        <li>Log into <code>http://routerlogin.net</code> or <code>http://192.168.1.1</code>.</li>
        <li>Select the <strong>ADVANCED</strong> tab.</li>
        <li>In the left navigation menu, expand <strong>Advanced Setup</strong>.</li>
        <li>Click <strong>UPnP</strong>.</li>
        <li>Check the box for <strong>Turn UPnP On</strong>.</li>
        <li>Set the <em>Advertisement Period</em> to <code>30</code> minutes and <em>Time to Live</em> to <code>4</code> hops (defaults).</li>
        <li>Click <strong>Apply</strong>.</li>
      </ol>

      <h3>ASUS Routers (RT-Series &amp; ROG Rapture)</h3>
      <ol style="color: var(--text-secondary); line-height: 1.8; margin-bottom: 1.5rem;">
        <li>Log into <code>http://router.asus.com</code> or <code>http://192.168.50.1</code>.</li>
        <li>Under the <strong>Advanced Settings</strong> menu, select <strong>WAN</strong>.</li>
        <li>Open the <strong>Virtual Server / Port Forwarding</strong> or <strong>Internet Connection</strong> tab.</li>
        <li>Locate <strong>Enable UPnP</strong> and select <strong>Yes</strong>.</li>
        <li>Scroll down and click <strong>Apply</strong>.</li>
      </ol>

      <h3>Linksys Routers (Velop &amp; Hydra)</h3>
      <ol style="color: var(--text-secondary); line-height: 1.8; margin-bottom: 1.5rem;">
        <li>Log into <code>http://myrouter.local</code> or <code>http://192.168.1.1</code>.</li>
        <li>Click on <strong>Administration</strong> in the left menu.</li>
        <li>Select the <strong>Management</strong> tab.</li>
        <li>Under the UPnP section, toggle <strong>UPnP</strong> to <strong>Enabled</strong>.</li>
        <li>Ensure <em>Allow Users to Configure</em> is set to <strong>Enabled</strong> so the console can request leases.</li>
        <li>Click <strong>Save Settings</strong>.</li>
      </ol>

      <h3>Spectrum Wi-Fi 6 Routers (SAC2V1K &amp; SAX1V1K)</h3>
      <ol style="color: var(--text-secondary); line-height: 1.8; margin-bottom: 1.5rem;">
        <li>Open the <strong>My Spectrum app</strong> on your mobile smartphone.</li>
        <li>Sign in with your Spectrum primary username and password.</li>
        <li>Tap the <strong>Services</strong> icon, then select <strong>Internet</strong>.</li>
        <li>Tap your active Spectrum router under equipment.</li>
        <li>Select <strong>Advanced Settings</strong>.</li>
        <li>Locate <strong>UPnP</strong> and toggle it to <strong>Enabled</strong>.</li>
      </ol>
      <p style="font-size: 0.9rem; color: var(--text-muted); margin-bottom: 2rem;">
        <em>Note:</em> Some ISP-managed Spectrum gateways lock down advanced gaming protocols. If UPnP is not visible in your My Spectrum app, see our dedicated <a href="/isp/spectrum-router-login-admin-access/">Spectrum Wi-Fi 6 Router Guide</a> for port forwarding workarounds.
      </p>

      <figure class="guide-figure">
        <img src="/images/howto/gaming-console-nat-types-upnp-comparison.webp" width="1200" height="675" loading="lazy" alt="Comparison of gaming console NAT types on PlayStation 5, Xbox Series X, and Nintendo Switch before and after enabling UPnP">
        <figcaption>Figure 2: Console network diagnostics comparing Strict NAT (blocked matchmaking) with Open / Moderate NAT achieved via UPnP.</figcaption>
      </figure>

      <h2 id="console-setup">How to Verify NAT Type on Gaming Consoles</h2>

      <h3>PlayStation 5 (PS5)</h3>
      <ol style="color: var(--text-secondary); line-height: 1.8; margin-bottom: 1.5rem;">
        <li>From the home screen, select <strong>Settings</strong> (gear icon).</li>
        <li>Navigate to <strong>Network &rarr; Connection Status</strong>.</li>
        <li>Select <strong>Test Internet Connection</strong>.</li>
        <li>Review your <strong>NAT Type</strong> result:
          <ul style="margin: 0.35rem 0 0 1.25rem;">
            <li><strong>NAT Type 1 (Open):</strong> Connected directly to the internet (no router firewall).</li>
            <li><strong>NAT Type 2 (Moderate):</strong> Connected through a router with UPnP or port forwarding active. This is the <strong>ideal target for PS5 gaming</strong>.</li>
            <li><strong>NAT Type 3 (Strict):</strong> Firewall restrictions are active; voice chat and multiplayer lobbies will fail.</li>
          </ul>
        </li>
      </ol>

      <h3>Xbox Series X|S &amp; Xbox One</h3>
      <ol style="color: var(--text-secondary); line-height: 1.8; margin-bottom: 1.5rem;">
        <li>Press the <strong>Xbox button</strong> on your wireless controller.</li>
        <li>Select <strong>Profile &amp; system &rarr; Settings &rarr; General &rarr; Network settings</strong>.</li>
        <li>Under <em>Current Network Status</em>, review your <strong>NAT Type</strong>.</li>
        <li>Select <strong>Test NAT type</strong> to force the console to negotiate with UPnP.</li>
        <li>Verify that the console reports: <strong>&ldquo;NAT Type: Open&rdquo;</strong> and <strong>&ldquo;All services are available&rdquo;</strong>.</li>
      </ol>

      <h3>Nintendo Switch</h3>
      <ol style="color: var(--text-secondary); line-height: 1.8; margin-bottom: 1.5rem;">
        <li>From the home menu, open <strong>System Settings</strong>.</li>
        <li>Scroll down to <strong>Internet</strong> and select <strong>Test Connection</strong>.</li>
        <li>Review your letter-grade <strong>NAT Type</strong>:
          <ul style="margin: 0.35rem 0 0 1.25rem;">
            <li><strong>NAT Type A:</strong> Completely open (best for hosting).</li>
            <li><strong>NAT Type B:</strong> Moderate / UPnP active (standard for 95% of home routers).</li>
            <li><strong>NAT Type C, D, or F:</strong> Strict restrictions; peer-to-peer matchmaking will drop.</li>
          </ul>
        </li>
      </ol>

      <h2 id="upnp-vs-port-forwarding">UPnP vs. Manual Port Forwarding: Which Should You Use?</h2>
      <p>
        Both UPnP and port forwarding solve NAT type restrictions, but they operate through different networking mechanisms:
      </p>

      <div style="overflow-x: auto; margin: 2rem 0;">
        <table class="table" style="font-size: 0.95rem;">
          <thead>
            <tr>
              <th>Feature / Metric</th>
              <th>UPnP (Universal Plug and Play)</th>
              <th>Manual Port Forwarding</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Setup Complexity</strong></td>
              <td>Zero configuration; 1-click enable on router</td>
              <td>Requires static IP, MAC reservation &amp; port ranges</td>
            </tr>
            <tr>
              <td><strong>Port Opening Mechanism</strong></td>
              <td>Dynamic (opens on demand, closes on quit)</td>
              <td>Static (ports remain permanently open)</td>
            </tr>
            <tr>
              <td><strong>Multi-Console Support</strong></td>
              <td>Handles multiple consoles on the same network</td>
              <td>Cannot forward the same port to two separate IPs</td>
            </tr>
            <tr>
              <td><strong>Security Posture</strong></td>
              <td>Automated; potential risk if malware is on LAN</td>
              <td>Granular administrator control</td>
            </tr>
            <tr>
              <td><strong>Best Used For</strong></td>
              <td>Consoles (PS5, Xbox, Switch), voice chat &amp; general gaming</td>
              <td>Dedicated PC gaming servers (Minecraft, ARK, Rust)</td>
            </tr>
            <tr>
              <td><strong>NAT Improvement</strong></td>
              <td>Immediately fixes Strict NAT to Type 2 / Open</td>
              <td>Provides pinpoint control for specific game ports</td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="verdict-box" style="margin: 2rem 0;">
        <div class="verdict-tag">Network Engineer Recommendation</div>
        <h3 style="font-size: 1.15rem; font-weight: 700; color: var(--text-primary); margin-bottom: 0.5rem;">
          Start with UPnP First
        </h3>
        <p style="color: var(--text-secondary); line-height: 1.65; margin: 0;">
          For console gaming, always enable UPnP first. If you have two consoles (e.g. two Xboxes or a PS5 and Xbox) playing games simultaneously, UPnP can dynamically lease alternate ports (such as UDP 3075 or 3076). Manual port forwarding cannot bind a single port (like UDP 3074) to more than one console at a time. Only switch to manual port forwarding if your ISP gateway locks UPnP out.
        </p>
      </div>

      <h2 id="troubleshooting">Troubleshooting UPnP &amp; NAT Issues</h2>

      <div class="faq-item">
        <button class="faq-question" type="button" aria-expanded="false">
          <span>UPnP Is Enabled but NAT Type Remains Strict</span>
          <svg class="dropdown-chevron" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </button>
        <div class="faq-answer">
          <p><strong>Cause:</strong> You are likely operating under <strong>Double NAT</strong> because your third-party router is plugged into an active ISP modem/gateway, or your ISP uses Carrier-Grade NAT (CGNAT).</p>
          <p><strong>Fix:</strong> Log into your primary ISP gateway and place it into <a href="/howto/two-routers-access-point-mode/">Bridge Mode</a> or configure <a href="/howto/which-port-plug-router-att-gateway/">IP Passthrough</a> (e.g. on AT&amp;T BGW320 gateways). If your WAN IP address in the router starts with <code>100.64.x.x</code>&ndash;<code>100.127.x.x</code>, your provider uses CGNAT; you must contact your ISP and request a public static IPv4 address.</p>
        </div>
      </div>

      <div class="faq-item">
        <button class="faq-question" type="button" aria-expanded="false">
          <span>UPnP Option Is Completely Missing from Router Settings</span>
          <svg class="dropdown-chevron" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </button>
        <div class="faq-answer">
          <p><strong>Cause:</strong> Certain telecom-supplied gateway modems (such as some Xfinity, Spectrum, or corporate enterprise routers) disable UPnP in firmware to prevent client-side port leases.</p>
          <p><strong>Fix:</strong> Check the provider&rsquo;s official smartphone companion app (e.g. Xfinity xFi or My Spectrum app). If UPnP is omitted entirely, you must configure a static DHCP IP reservation for your console and set up <a href="/howto/port-forwarding-gaming-servers/">manual port forwarding rules</a>.</p>
        </div>
      </div>

      <div class="faq-item">
        <button class="faq-question" type="button" aria-expanded="false">
          <span>UPnP Does Not Work After Turning It On</span>
          <svg class="dropdown-chevron" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </button>
        <div class="faq-answer">
          <p><strong>Cause:</strong> The gaming console cached an outdated DHCP lease or stale firewall session table.</p>
          <p><strong>Fix:</strong> Turn off UPnP in the router, click Save, turn UPnP back ON, and click Save. Next, fully shut down your console (do not use rest mode/sleep mode), unplug the power cable for 60 seconds, reconnect power, and rerun the network test.</p>
        </div>
      </div>

      <div class="faq-item">
        <button class="faq-question" type="button" aria-expanded="false">
          <span>Security Best Practices When Using UPnP</span>
          <svg class="dropdown-chevron" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </button>
        <div class="faq-answer">
          <p>UPnP automatically trusts software on your internal network to open external ports. To keep your network secure:</p>
          <ul style="margin: 0.5rem 0 0 1.25rem; font-size: 0.9rem; line-height: 1.6;">
            <li>Never enable UPnP on public or shared enterprise Wi-Fi networks.</li>
            <li>Keep your router&rsquo;s firmware updated to patch any known IGD (Internet Gateway Device) protocol vulnerabilities.</li>
            <li>Place untrusted IoT smart devices on a separate, isolated Guest Wi-Fi network that cannot communicate with your UPnP-enabled LAN.</li>
            <li>Maintain strong, unique administrator passwords on your router gateway.</li>
          </ul>
        </div>
      </div>
"""
    },    {
        "slug": "wifi-connected-no-internet-android-iphone",
        "url": "/howto/wifi-connected-no-internet-android-iphone/",
        "anchor_id": "wifi-connected-no-internet-android-iphone",
        "featured": False,
        "badge": "Mobile & Wi-Fi Troubleshooting",
        "category": "Wi-Fi & Mesh",
        "category_key": "wifi",
        "meta_title": "Fix Wi-Fi Connected but No Internet on Android & iPhone",
        "meta_desc": "Fix Wi-Fi connected but no internet on Android and iPhone with quick DNS fixes, network resets, router troubleshooting, and forget-network steps.",
        "headline": "How to Fix Wi-Fi Connected but No Internet Access on Android / iPhone",
        "short_title": "Fix Wi-Fi Connected but No Internet",
        "excerpt": "Troubleshoot and fix Wi-Fi connected but no internet on Android and iPhone devices with quick DNS fixes, network resets, router troubleshooting, and forget-network steps.",
        "date_published": "2026-03-28",
        "date_modified": "2026-12-13",
        "read_time": "8 min read",
        "tags": ["Wi-Fi", "Android", "iPhone", "DNS", "Troubleshooting"],
        "image": "/images/howto/wifi-connected-no-internet-troubleshooting.webp",
        "image_alt": "A hand holds a smartphone with a blank screen beside a home Wi-Fi router.",
        "faqs": [
            (
                "Why does my phone say Connected without internet or No internet connection?",
                "This status message appears when your Android or iPhone successfully associates with your local Wi-Fi router via DHCP, but fails the operating system's automatic HTTP/HTTPS connectivity check. The phone cannot ping captive portal servers or resolve domain names via DNS, usually due to upstream ISP modem outages, stale DHCP leases, DNS server timeouts, or corrupt saved network profiles."
            ),
            (
                "Will resetting network settings delete my photos, messages, or apps?",
                "No. Resetting network settings on Android or iPhone only clears saved Wi-Fi networks and passwords, paired Bluetooth peripherals, VPN profiles, and cellular network preferences. It does not erase your personal files, photos, contacts, downloaded apps, or device accounts."
            ),
            (
                "Why does Wi-Fi work on my laptop or TV but not on my phone?",
                "When other devices connect normally, your home router and ISP gateway are functioning properly. The phone failure is typically isolated to a corrupted local Wi-Fi profile, an invalid static IP assignment, a malfunctioning VPN or Private DNS configuration, or an aggressive randomized MAC address conflict in the router's DHCP table."
            ),
            (
                "How do I know if the Wi-Fi problem is my phone or my router?",
                "Check the Wi-Fi icon and internet access on a second device (laptop, tablet, or another phone). If multiple devices lack internet access or the router's WAN/Internet LED is red or flashing amber, the issue lies in your router, modem, or ISP line. If all other devices load web pages seamlessly, the issue is isolated to your phone."
            ),
            (
                "Why do apps like WhatsApp work on Wi-Fi but web browsers will not open pages?",
                "Messaging apps like WhatsApp often communicate directly using cached IP addresses or proprietary sockets that bypass standard domain lookups. If web browsers fail to load websites while chat notifications come through, your local DNS server is malfunctioning or timing out. Switching to Cloudflare (1.1.1.1) or Google DNS (8.8.8.8) resolves this immediately."
            ),
            (
                "What is the difference between Android Private DNS and iPhone Manual DNS?",
                "Android uses Private DNS (DNS-over-TLS / DoT) at the system level using an encrypted hostname like one.one.one.one or dns.google across all Wi-Fi and mobile networks. iOS configures DNS per individual Wi-Fi SSID under network settings using standard IPv4 addresses (such as 1.1.1.1 and 8.8.8.8) or via installed Encrypted DNS configuration profiles."
            )
        ],
        "bottom_line": "If Wi-Fi is connected but there is no internet access, start with a phone and router restart. Then forget the Wi-Fi network, reconnect, and change DNS if websites still will not load.<br><br><strong>Fastest fix:</strong> Restart your phone and router, forget the Wi-Fi network, reconnect with the correct password, and test the connection again.",
        "body_html": """
      <p style="font-size: 1.15rem; color: var(--text-secondary); line-height: 1.7; margin-bottom: 1.75rem;">
        If your Android or iPhone says it is connected to Wi-Fi but websites and apps will not load, the issue is usually a temporary network glitch, router problem, DNS error, or saved Wi-Fi configuration. Start by restarting your phone and router, then forget and reconnect to the Wi-Fi network.
      </p>

      <div class="answer-box">
        <div class="answer-box-label">Quick Answer: How to Fix Wi-Fi Connected but No Internet</div>
        <div class="answer-box-main">
          <ol style="margin: 0.5rem 0 0.75rem 1.25rem; line-height: 1.75; font-size: 0.95rem;">
            <li><strong>Turn Wi-Fi off and back on:</strong> Toggle Wi-Fi in your phone&rsquo;s quick settings to trigger an instant handshake reset.</li>
            <li><strong>Restart your Android or iPhone:</strong> Power cycling purges transient network stack caches and renews local IP addressing.</li>
            <li><strong>Restart your router:</strong> Unplug the router power adapter for 30 seconds to clear congested NAT tables and restore ISP WAN links.</li>
            <li><strong>Forget the Wi-Fi network and reconnect:</strong> Wipe corrupted Wi-Fi credentials and renegotiate a fresh WPA3/WPA2 security profile.</li>
            <li><strong>Reset network settings if the problem continues:</strong> Revert mobile network configurations, routing tables, and DNS bindings to clean factory defaults.</li>
            <li><strong>Check whether other devices can use the same Wi-Fi:</strong> Isolate whether the outage is localized to your smartphone or affects the entire home network.</li>
          </ol>
          <p style="margin: 0.75rem 0 0; font-size: 0.92rem; color: var(--text-secondary);">
            <strong>Fastest fix:</strong> Restart your phone and router first. If that does not work, forget the Wi-Fi network and reconnect using the correct password.
          </p>
        </div>
      </div>

      <figure class="guide-figure">
        <img src="/images/howto/wifi-connected-no-internet-troubleshooting.webp" width="1200" height="675" fetchpriority="high" alt="A hand holds a smartphone with a blank screen beside a home Wi-Fi router.">
        <figcaption>Test another device on the same Wi-Fi before changing router settings.</figcaption>
      </figure>

      <h2>Quick Diagnostic Table</h2>
      <p>
        Use this triage matrix to identify your specific connectivity failure mode and execute the exact remedy without wasting time:
      </p>

      <div class="table-wrap">
        <table class="content-table">
          <thead>
            <tr>
              <th scope="col">Symptom</th>
              <th scope="col">Likely Cause</th>
              <th scope="col">Quick Fix</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Wi-Fi connects but no internet on one phone</strong></td>
              <td>Temporary phone network glitch or stale DHCP lease</td>
              <td>Turn Wi-Fi off and on, then restart the phone</td>
            </tr>
            <tr>
              <td><strong>No internet on all devices</strong></td>
              <td>Router, modem, or internet provider outage</td>
              <td>Restart the router and check with your internet provider</td>
            </tr>
            <tr>
              <td><strong>Websites fail but apps work</strong></td>
              <td>DNS resolution failure or timed-out ISP nameservers</td>
              <td>Change DNS to Cloudflare (<code>1.1.1.1</code>) or Google (<code>8.8.8.8</code>)</td>
            </tr>
            <tr>
              <td><strong>Wi-Fi connects after entering password but no internet</strong></td>
              <td>Saved network configuration or security handshake corrupted</td>
              <td>Forget the network and reconnect with the password</td>
            </tr>
            <tr>
              <td><strong>Internet works on another Wi-Fi network</strong></td>
              <td>Issue with your home router gateway or ISP upstream connection</td>
              <td>Restart the router or inspect your ISP status page</td>
            </tr>
            <tr>
              <td><strong>Internet works on Ethernet but not Wi-Fi</strong></td>
              <td>Router Wi-Fi wireless radio lockup or severe RF interference</td>
              <td>Restart the router and check 2.4 GHz / 5 GHz wireless band settings</td>
            </tr>
            <tr>
              <td><strong>No internet after changing router settings</strong></td>
              <td>Incorrect DNS, static IP subnet mask, or DHCP pool allocation</td>
              <td>Reset phone network settings or restore router defaults via <a href="/ip/192-168-1-1/">192.168.1.1</a></td>
            </tr>
          </tbody>
        </table>
      </div>

      <h2>First Steps</h2>

      <h3>Turn Wi-Fi Off and On</h3>
      <p>
        Toggling the wireless radio forces the smartphone operating system to terminate its current 802.11 association and establish a clean physical link.
      </p>

      <div class="grid-2col" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1rem; margin: 1.25rem 0;">
        <div class="tip-card" style="margin: 0;">
          <div class="tip-card-title">On Android</div>
          <ol style="margin: 0.5rem 0 0 1.2rem; line-height: 1.6; font-size: 0.9rem;">
            <li>Open <strong>Settings</strong>.</li>
            <li>Tap <strong>Network &amp; internet</strong> or <strong>Connections</strong>.</li>
            <li>Tap <strong>Internet</strong> or <strong>Wi-Fi</strong>.</li>
            <li>Turn Wi-Fi off.</li>
            <li>Wait 10 seconds.</li>
            <li>Turn Wi-Fi back on.</li>
            <li>Reconnect to your network.</li>
          </ol>
        </div>

        <div class="tip-card" style="margin: 0;">
          <div class="tip-card-title">On iPhone (iOS)</div>
          <ol style="margin: 0.5rem 0 0 1.2rem; line-height: 1.6; font-size: 0.9rem;">
            <li>Open <strong>Settings</strong>.</li>
            <li>Tap <strong>Wi-Fi</strong> (do not merely disconnect in Control Center).</li>
            <li>Toggle the main Wi-Fi switch off.</li>
            <li>Wait 10 seconds.</li>
            <li>Turn Wi-Fi back on.</li>
            <li>Tap your network and reconnect.</li>
          </ol>
        </div>
      </div>

      <h3>Restart Your Phone</h3>
      <p>
        Restarting clears temporary network errors, flushes corrupted socket memory, and refreshes the low-level connection handshake between your phone and router.
      </p>
      <ul>
        <li><strong>Android:</strong> Press and hold the <strong>Power</strong> button (or Power + Volume Down on modern Samsung / Pixel devices), then tap <strong>Restart</strong>.</li>
        <li><strong>iPhone:</strong> Press and hold the <strong>Side button</strong> and either <strong>Volume button</strong> until the slider appears, then slide to power off. Wait 30 seconds, then hold the Side button until the Apple logo appears.</li>
      </ul>

      <h2>Restart the Router</h2>
      <p>
        If no device on your premises can access the internet, or if multiple phones encounter the same &ldquo;Connected without internet&rdquo; warning, the issue is almost always within the router, modem, or upstream ISP fiber/cable circuit.
      </p>
      <ol style="line-height: 1.75; margin-left: 1.25rem;">
        <li>Unplug the power cable from the back of your router and modem.</li>
        <li>Wait a full <strong>30 seconds</strong> to allow the onboard capacitors to discharge completely and clear the volatile routing cache.</li>
        <li>Plug the power cable back in.</li>
        <li>Wait <strong>2 to 5 minutes</strong> for the router to complete its self-test and establish WAN synchronization.</li>
        <li>Verify that the Internet / WAN LED indicator turns solid green or white (never blinking red or amber).</li>
        <li>Reconnect your phone to Wi-Fi and open a fresh web browser tab to test the connection.</li>
      </ol>
      <div class="callout callout-info">
        <strong>Separate Modem and Router Setup:</strong> If your internet provider supplies a standalone modem or ONT (Optical Network Terminal) paired with a separate Wi-Fi router (such as an <a href="/isp/att-fiber-gateway-login-admin-access/">AT&amp;T gateway</a> or <a href="/isp/spectrum-router-login-admin-access/">Spectrum router</a>), always power on the modem/ONT first. Wait for its WAN connection light to turn solid, and only then power on your Wi-Fi router.
      </div>

      <h2>Forget and Reconnect to Wi-Fi</h2>
      <p>
        Over time, saved Wi-Fi profiles can retain outdated IP leasing parameters, expired gateway security certificates, or conflicting BSSID references. Forgetting the network purges this profile and prompts a clean DHCP negotiation.
      </p>

      <div class="grid-2col" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1rem; margin: 1.25rem 0;">
        <div class="step-card">
          <div class="step-num">Android</div>
          <div class="step-body">
            <h4 style="margin: 0 0 0.5rem 0;">Forget Network on Android</h4>
            <ol style="margin: 0; padding-left: 1.2rem; font-size: 0.9rem; line-height: 1.6;">
              <li>Open <strong>Settings</strong> &rarr; <strong>Network &amp; internet</strong> or <strong>Connections</strong>.</li>
              <li>Tap <strong>Internet</strong> or <strong>Wi-Fi</strong>.</li>
              <li>Locate your active network name.</li>
              <li>Tap the <strong>gear icon</strong> or long-press the network name.</li>
              <li>Tap <strong>Forget</strong> or <strong>Forget network</strong>.</li>
              <li>Select the network name from the available list, enter your Wi-Fi password carefully, and tap <strong>Connect</strong>.</li>
            </ol>
          </div>
        </div>

        <div class="step-card">
          <div class="step-num">iPhone</div>
          <div class="step-body">
            <h4 style="margin: 0 0 0.5rem 0;">Forget Network on iPhone</h4>
            <ol style="margin: 0; padding-left: 1.2rem; font-size: 0.9rem; line-height: 1.6;">
              <li>Open <strong>Settings</strong> &rarr; <strong>Wi-Fi</strong>.</li>
              <li>Tap the blue <strong>info icon (i)</strong> next to your connected Wi-Fi network.</li>
              <li>Tap <strong>Forget This Network</strong> at the top of the screen.</li>
              <li>Confirm by tapping <strong>Forget</strong> in the prompt.</li>
              <li>Return to the Wi-Fi list, tap your network, enter the Wi-Fi password, and tap <strong>Join</strong>.</li>
            </ol>
          </div>
        </div>
      </div>

      <h2>Check Other Devices</h2>
      <p>
        Testing network behavior across multiple hardware clients immediately isolates whether the root issue is local to your smartphone hardware or an environmental network failure:
      </p>

      <figure class="guide-figure">
        <img src="/images/howto/wifi-connected-no-internet-diagnostic-flowchart.webp" width="1200" height="675" loading="lazy" alt="Technical diagnostic decision tree troubleshooting flowchart for isolating smartphone Wi-Fi network issues versus router ISP outages">
        <figcaption>Diagnostic Flowchart: Follow this decision logic to isolate device-specific network errors from router gateway faults or ISP circuit dropouts.</figcaption>
      </figure>

      <div class="table-wrap">
        <table class="content-table">
          <thead>
            <tr>
              <th scope="col">Diagnostic Result</th>
              <th scope="col">What It Means</th>
              <th scope="col">Immediate Next Step</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Other devices have normal internet</strong></td>
              <td>The issue is strictly isolated to your smartphone network stack</td>
              <td>Proceed to DNS configuration and network settings reset below</td>
            </tr>
            <tr>
              <td><strong>No device has internet access</strong></td>
              <td>Upstream ISP service failure, line cutoff, or router hardware lockup</td>
              <td>Power cycle modem/router or inspect provider service outage status</td>
            </tr>
            <tr>
              <td><strong>Ethernet works, but Wi-Fi fails on all devices</strong></td>
              <td>Router wireless radio crash, band steering bug, or severe channel interference</td>
              <td>Access router admin at <a href="/ip/192-168-1-1/">192.168.1.1</a> or <a href="/ip/192-168-0-1/">192.168.0.1</a> and update Wi-Fi channel</td>
            </tr>
            <tr>
              <td><strong>Phone works on cellular data, fails only on Wi-Fi</strong></td>
              <td>The issue is restricted to the Wi-Fi handshake or gateway DNS routing</td>
              <td>Check Private DNS, disable third-party VPNs, and renew local IP lease</td>
            </tr>
          </tbody>
        </table>
      </div>

      <h2>Fix DNS Settings</h2>
      <p>
        The Domain Name System (DNS) translates human-readable web addresses (such as <code>routeriphub.com</code>) into numerical IP addresses. When your internet provider&rsquo;s default DNS servers experience downtime or return NXDOMAIN errors, your phone remains securely connected to Wi-Fi but cannot load websites or external server endpoints. You can also review our guide on <a href="/howto/how-to-flush-dns-cache/">how to flush DNS cache</a> for complete platform steps.
      </p>

      <figure class="guide-figure">
        <img src="/images/howto/configure-dns-android-iphone-settings.webp" width="1200" height="675" loading="lazy" alt="Side-by-side comparison of Android Private DNS setup using Cloudflare and iOS Manual DNS server configuration">
        <figcaption>DNS Setup: Android Private DNS hostname configuration using one.one.one.one (left) compared with iOS manual DNS server IP entry (right).</figcaption>
      </figure>

      <h3>Change DNS on Android</h3>
      <p>
        Android utilizes system-wide <strong>Private DNS</strong> (DNS-over-TLS), which encrypts DNS lookups and bypasses buggy ISP recursive resolvers:
      </p>
      <ol style="line-height: 1.7; margin-left: 1.25rem;">
        <li>Open <strong>Settings</strong> &rarr; <strong>Network &amp; internet</strong> (or <strong>More connection settings</strong> on Samsung One UI).</li>
        <li>Tap <strong>Private DNS</strong>.</li>
        <li>Select <strong>Private DNS provider hostname</strong>.</li>
        <li>Enter either:
          <ul>
            <li><code>one.one.one.one</code> (Cloudflare Privacy-first DNS)</li>
            <li><code>dns.google</code> (Google Public DNS)</li>
          </ul>
        </li>
        <li>Tap <strong>Save</strong> and toggle Wi-Fi off and back on.</li>
      </ol>

      <h3>Change DNS on iPhone</h3>
      <p>
        iOS allows granular DNS configuration per individual Wi-Fi connection:
      </p>
      <ol style="line-height: 1.7; margin-left: 1.25rem;">
        <li>Open <strong>Settings</strong> &rarr; <strong>Wi-Fi</strong>.</li>
        <li>Tap the blue <strong>info icon (i)</strong> beside your connected network.</li>
        <li>Scroll down and tap <strong>Configure DNS</strong>.</li>
        <li>Switch from <strong>Automatic</strong> to <strong>Manual</strong>.</li>
        <li>Under <strong>DNS Servers</strong>, tap the red minus icon to remove existing ISP servers.</li>
        <li>Tap <strong>Add Server</strong> and input:
          <ul>
            <li>Cloudflare: <code>1.1.1.1</code> (Primary) and <code>1.0.0.1</code> (Secondary)</li>
            <li>Google DNS: <code>8.8.8.8</code> (Primary) and <code>8.8.4.4</code> (Secondary)</li>
          </ul>
        </li>
        <li>Tap <strong>Save</strong> in the upper right corner to activate changes immediately.</li>
      </ol>
      <p>
        <em>Tip:</em> To protect your entire home network at the source, learn <a href="/howto/change-router-dns/">how to change router DNS</a> inside your main gateway dashboard.
      </p>

      <h2>Reset Network Settings</h2>
      <p>
        If reconnecting and swapping DNS does not restore web connectivity, underlying cellular-to-Wi-Fi routing tables or IP sockets may be corrupted. Resetting network settings rebuilds the phone&rsquo;s entire networking stack from scratch.
      </p>

      <div class="grid-2col" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1rem; margin: 1.25rem 0;">
        <div class="tip-card" style="margin: 0;">
          <div class="tip-card-title">Reset Network Settings on Android</div>
          <ol style="margin: 0.5rem 0 0 1.2rem; line-height: 1.6; font-size: 0.9rem;">
            <li>Open <strong>Settings</strong>.</li>
            <li>Scroll down and select <strong>System</strong> (or <strong>General management</strong> on Samsung).</li>
            <li>Tap <strong>Reset</strong> or <strong>Reset options</strong>.</li>
            <li>Tap <strong>Reset Wi-Fi, mobile &amp; Bluetooth</strong> (or <strong>Reset network settings</strong>).</li>
            <li>Tap <strong>Reset settings</strong> and confirm with your device PIN or pattern.</li>
            <li>Once rebooted, select your Wi-Fi network and input the password.</li>
          </ol>
        </div>

        <div class="tip-card" style="margin: 0;">
          <div class="tip-card-title">Reset Network Settings on iPhone</div>
          <ol style="margin: 0.5rem 0 0 1.2rem; line-height: 1.6; font-size: 0.9rem;">
            <li>Open <strong>Settings</strong> &rarr; <strong>General</strong>.</li>
            <li>Scroll to the bottom and tap <strong>Transfer or Reset iPhone</strong>.</li>
            <li>Tap <strong>Reset</strong> at the bottom of the screen.</li>
            <li>Select <strong>Reset Network Settings</strong>.</li>
            <li>Enter your iPhone lock screen passcode when prompted.</li>
            <li>Confirm by tapping <strong>Reset Network Settings</strong>.</li>
            <li>Allow the iPhone to reboot automatically, then reconnect to Wi-Fi.</li>
          </ol>
        </div>
      </div>

      <div class="callout callout-warning">
        <strong>What Network Reset Erases:</strong> Resetting network settings deletes saved Wi-Fi networks and passwords, paired Bluetooth accessories, VPN profile configurations, and cellular roaming preferences. <strong>It does not touch your personal data</strong>, photos, apps, contacts, or stored files.
      </div>

      <h2>Check Router Settings</h2>
      <p>
        When multiple client devices report &ldquo;No Internet Access&rdquo; despite showing full Wi-Fi signal bars, the router&rsquo;s internal services or security rules may be blocking outgoing traffic. Use our <a href="/find-router-ip/">default router IP discovery guide</a> to log in to your administrative dashboard:
      </p>
      <ul style="line-height: 1.8; margin-left: 1.25rem;">
        <li><strong>Verify Power and WAN LEDs:</strong> Check that the router power light and Internet/Globe LED show continuous green or white illumination.</li>
        <li><strong>Inspect Physical Cabling:</strong> Ensure the Ethernet patch cord connecting your modem to the router&rsquo;s WAN/Internet port is firmly seated (listen for an audible click).</li>
        <li><strong>Verify Active Service Plan:</strong> Log in to your ISP customer portal to rule out account suspensions or regional billing holds.</li>
        <li><strong>Check for Regional ISP Outages:</strong> Check Downdetector or your provider&rsquo;s outage page (<a href="https://www.spectrum.net/support/internet/troubleshooting-your-spectrum-services-after-outage">Spectrum</a>, <a href="https://www.att.com/outages/">AT&amp;T outage status</a>, or <a href="https://www.verizon.com/support/residential/service-outage">Verizon outage status</a>).</li>
        <li><strong>Disable Parental Controls &amp; MAC Filtering:</strong> Inspect whether access scheduling, bedtime pauses, or MAC address access control lists are mistakenly blocking your smartphone.</li>
        <li><strong>Update Router Firmware:</strong> Outdated router software can crash under high concurrent Wi-Fi 6 / 6E traffic. Update firmware via the manufacturer&rsquo;s support site for your exact model and hardware revision.</li>
        <li><strong>Verify DHCP Scope Exhaustion:</strong> Ensure your router&rsquo;s DHCP server has spare available IP addresses in its allocation pool (e.g., <code>192.168.1.100</code> to <code>192.168.1.250</code>).</li>
      </ul>

      <h2>Check VPN and DNS separately</h2>
      <p>
        A VPN can affect network routing; Private DNS resolves website names. If only domain names fail, check whether a recently added DNS provider hostname is reachable. If a verified local numeric IP also fails, look at Wi-Fi and routing instead.
      </p>

      <h3>On Android</h3>
      <ol style="line-height: 1.7; margin-left: 1.25rem;">
        <li>Open <strong>Settings</strong> &rarr; <strong>Network &amp; internet</strong> &rarr; <strong>VPN</strong>.</li>
        <li>Check whether the VPN can reach your local network. Keep managed VPN settings in place and ask your administrator if needed.</li>
        <li>If the problem began after setting a custom Private DNS hostname, try <strong>Automatic</strong> and restore your original setting after the test. A local numeric IP does not rely on DNS.</li>
      </ol>

      <h3>On iPhone</h3>
      <ol style="line-height: 1.7; margin-left: 1.25rem;">
        <li>Open <strong>Settings</strong> &rarr; <strong>General</strong> &rarr; <strong>VPN &amp; Device Management</strong>.</li>
        <li>Under <strong>VPN</strong>, verify that the status toggle is set to <strong>Not Connected</strong>.</li>
        <li>If the problem is limited to one VPN app, check its connection status and local-network settings. Do not delete a work or school profile.</li>
        <li>Reconnect to your local Wi-Fi and test website loading in Safari.</li>
      </ol>

      <h2>Update Your Phone</h2>
      <p>
        Operating system updates frequently patch Wi-Fi driver regressions, WPA3 enterprise handshake incompatibilities, and power-saving sleep bugs that disconnect devices from the internet.
      </p>
      <ul>
        <li><strong>Android:</strong> Open <strong>Settings</strong> &rarr; <strong>System</strong> &rarr; <strong>System update</strong> (or <strong>Software update</strong> on Samsung), tap <strong>Check for updates</strong>, and install any pending release.</li>
        <li><strong>iPhone:</strong> Open <strong>Settings</strong> &rarr; <strong>General</strong> &rarr; <strong>Software Update</strong>, download and install available iOS updates, then restart your device.</li>
      </ul>

      <h2>When to Contact Your Internet Provider</h2>
      <p>
        If you have completed phone restarts, network forgetting, router power cycles, and DNS adjustments without success, the breakdown is external to your premises. Contact your ISP customer support when:
      </p>
      <ul style="line-height: 1.75; margin-left: 1.25rem;">
        <li>All connected smartphones, laptops, and smart TVs report no internet access simultaneously.</li>
        <li>The router or optical fiber gateway&rsquo;s Internet/PON indicator LED remains solid red or flashes amber continuously.</li>
        <li>The outage persists across power cycles of both the modem and router.</li>
        <li>Your ISP subscriber account portal confirms a scheduled area maintenance outage or optical fiber node failure.</li>
        <li>You recently replaced hardware, altered external coaxial/fiber wiring, or modified account subscription speed tiers.</li>
      </ul>

      <h2>Frequently Asked Questions</h2>
      <div class="faq-item">
        <button class="faq-question" type="button" aria-expanded="false">
          <span>Why does my phone say Connected without internet or No internet connection?</span>
          <svg class="dropdown-chevron" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </button>
        <div class="faq-answer">
          <p>This status message appears when your Android or iPhone successfully associates with your local Wi-Fi router via DHCP, but fails the operating system's automatic HTTP/HTTPS connectivity check. The phone cannot ping captive portal servers or resolve domain names via DNS, usually due to upstream ISP modem outages, stale DHCP leases, DNS server timeouts, or corrupt saved network profiles.</p>
        </div>
      </div>

      <div class="faq-item">
        <button class="faq-question" type="button" aria-expanded="false">
          <span>Will resetting network settings delete my photos, messages, or apps?</span>
          <svg class="dropdown-chevron" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </button>
        <div class="faq-answer">
          <p>No. Resetting network settings on Android or iPhone only clears saved Wi-Fi networks and passwords, paired Bluetooth peripherals, VPN profiles, and cellular network preferences. It does not erase your personal files, photos, contacts, downloaded apps, or device accounts.</p>
        </div>
      </div>

      <div class="faq-item">
        <button class="faq-question" type="button" aria-expanded="false">
          <span>Why does Wi-Fi work on my laptop or TV but not on my phone?</span>
          <svg class="dropdown-chevron" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </button>
        <div class="faq-answer">
          <p>When other devices connect normally, your home router and ISP gateway are functioning properly. The phone failure is typically isolated to a corrupted local Wi-Fi profile, an invalid static IP assignment, a malfunctioning VPN or Private DNS configuration, or an aggressive randomized MAC address conflict in the router's DHCP table.</p>
        </div>
      </div>

      <div class="faq-item">
        <button class="faq-question" type="button" aria-expanded="false">
          <span>How do I know if the Wi-Fi problem is my phone or my router?</span>
          <svg class="dropdown-chevron" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </button>
        <div class="faq-answer">
          <p>Check the Wi-Fi icon and internet access on a second device (laptop, tablet, or another phone). If multiple devices lack internet access or the router's WAN/Internet LED is red or flashing amber, the issue lies in your router, modem, or ISP line. If all other devices load web pages seamlessly, the issue is isolated to your phone.</p>
        </div>
      </div>

      <div class="faq-item">
        <button class="faq-question" type="button" aria-expanded="false">
          <span>Why do apps like WhatsApp work on Wi-Fi but web browsers will not open pages?</span>
          <svg class="dropdown-chevron" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </button>
        <div class="faq-answer">
          <p>Messaging apps like WhatsApp often communicate directly using cached IP addresses or proprietary sockets that bypass standard domain lookups. If web browsers fail to load websites while chat notifications come through, your local DNS server is malfunctioning or timing out. Switching to Cloudflare (1.1.1.1) or Google DNS (8.8.8.8) resolves this immediately.</p>
        </div>
      </div>

      <div class="faq-item">
        <button class="faq-question" type="button" aria-expanded="false">
          <span>What is the difference between Android Private DNS and iPhone Manual DNS?</span>
          <svg class="dropdown-chevron" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </button>
        <div class="faq-answer">
          <p>Android uses Private DNS (DNS-over-TLS / DoT) at the system level using an encrypted hostname like one.one.one.one or dns.google across all Wi-Fi and mobile networks. iOS configures DNS per individual Wi-Fi SSID under network settings using standard IPv4 addresses (such as 1.1.1.1 and 8.8.8.8) or via installed Encrypted DNS configuration profiles.</p>
        </div>
      </div>
"""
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
