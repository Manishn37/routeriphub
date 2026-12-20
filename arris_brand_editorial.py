"""Approved editorial content for the ARRIS brand directory."""

TITLE = 'ARRIS Router Login: Find the Right IP for Your Model'
DESCRIPTION = 'Find the right ARRIS login IP for your model, tell a router login from a modem status page, and fix common access and password problems before resetting.'
CONTENT = """
  <main class="container" style="padding-top: 1.5rem; padding-bottom: 3.5rem;">
    <div class="content-container">
      <div class="silo-badge silo-badge-router">Brand Directory</div>
      <h1 style="font-size:2.15rem;font-weight:700;margin-bottom:0.75rem;letter-spacing:-0.02em">ARRIS Router Login: Find the Right IP for Your Model</h1>
      <p style="margin:0 0 0.9rem">Check the model printed on your ARRIS device before opening a login page. Many SURFboard Wi-Fi gateways use <code>192.168.0.1</code>. The SB8200 cable modem uses <code>192.168.100.1</code> for its status page instead. AT&amp;T gateways such as the NVG589 use <code>192.168.1.254</code>. If you have a separate Wi-Fi router, use that router to change Wi-Fi settings.</p>
      <h2 style="margin:1.5rem 0 0.65rem;font-size:1.35rem">Find your ARRIS login address by model</h2>
      <p style="margin:0 0 0.9rem">Look for <strong>Model</strong> on the underside or back of the unit. The Wi-Fi network name can be changed, so it’s not a reliable way to identify the hardware.</p>
      <div style="overflow-x:auto;margin:0.75rem 0 1.25rem"><table class="table"><thead><tr><th scope="col">Model on the label</th><th scope="col">Where to start</th><th scope="col">What you should see</th></tr></thead><tbody>
<tr><td>SURFboard G34, G36, G54</td><td><a href="/ip/192-168-0-1/">192.168.0.1</a></td><td>ARRIS Web Manager login or first-time setup wizard</td></tr>
<tr><td>SURFboard SBG8300, SBG10, SBG7400AC2, SBG7600AC2, SBG6900-AC</td><td><code>192.168.0.1</code></td><td>ARRIS gateway settings. The login method depends on the model and how it was set up.</td></tr>
<tr><td>SURFboard SB8200</td><td><a href="/ip/192-168-100-1/">192.168.100.1</a></td><td>Cable modem Web Manager login or connection status, depending on firmware. No Wi-Fi settings.</td></tr>
<tr><td>AT&amp;T BGW210-700 or NVG589</td><td><a href="/ip/192-168-1-254/">192.168.1.254</a></td><td>AT&amp;T gateway page. Some changes prompt for the Device Access Code.</td></tr>
</tbody></table></div>
      <p style="margin:0 0 0.9rem">These are starting addresses, not promises. If a gateway’s LAN address was changed, use the current address from your device’s network settings. If your internet provider supplied the gateway, follow its instructions for the exact model.</p>
      <h2 style="margin:1.5rem 0 0.65rem;font-size:1.35rem">Sign in to an ARRIS Wi-Fi gateway</h2>
      <ol style="padding-left:1.5rem;margin:0.75rem 0 1rem">
<li style="margin:0.4rem 0">Connect to your gateway’s main Wi-Fi network or use an Ethernet cable. Start there even if the internet is down; you’re trying to reach a device on your own network.</li>
<li style="margin:0.4rem 0">Enter the address for your model in the browser’s address bar. Confirm that the page identifies the device you expect before typing any credentials. If another brand appears, check whether you’re connected to a different router.</li>
<li style="margin:0.4rem 0">Follow the screen you actually see:</li>
</ol>
      <div style="overflow-x:auto;margin:0.75rem 0 1.25rem"><table class="table"><thead><tr><th scope="col">Screen</th><th scope="col">What to do</th></tr></thead><tbody>
<tr><td>First-time setup wizard</td><td>Follow the wizard to create an admin password. ARRIS documents this setup for the <a href="https://arris.my.salesforce-sites.com/consumers/articles/Knowledge/G34-G36-Web-Manager-First-Time-Login/" rel="nofollow noopener noreferrer" target="_blank">G34 and G36</a>.</td></tr>
<tr><td>Username and password</td><td>Use the gateway admin credentials set during installation. The password you use to join Wi-Fi may be different. If nobody knows the original settings, check the manual for that model rather than guessing.</td></tr>
<tr><td>Email and password on an SBG8300 after app setup</td><td>ARRIS documents using the email and password used in the <a href="https://arris.my.salesforce-sites.com/consumers/articles/knowledge/SBG8300-Troubleshooting-Internet-Connection" rel="nofollow noopener noreferrer" target="_blank">SBG8300 app setup</a>. Use this route if the screen asks for email.</td></tr>
<tr><td>AT&amp;T Device Access Code prompt</td><td>Use the configured access code. If it hasn’t been changed, check the label for the Device Access Code, not the Wi-Fi password.</td></tr>
</tbody></table></div>
      <p style="margin:0 0 0.9rem">Once you’re in the right gateway, follow the <a href="/howto/change-wifi-password/">Wi-Fi password change guide</a> if that’s all you came to do. Expect connected devices to need the new password.</p>
      <h2 style="margin:1.5rem 0 0.65rem;font-size:1.35rem">Check the status of an ARRIS cable modem</h2>
      <p style="margin:0 0 0.9rem">If coax goes into the SB8200 and an Ethernet cable runs from it to a separate Wi-Fi router, you have two devices with different jobs. The modem handles the cable connection; the router manages your Wi-Fi. Open <code>192.168.100.1</code> to check the modem, not to change the wireless password.</p>
      <p style="margin:0 0 0.9rem"><a href="https://arris.my.salesforce-sites.com/consumers/articles/Knowledge/SB8200-Web-Manager-Access/" rel="nofollow noopener noreferrer" target="_blank">ARRIS’s SB8200 instructions</a> distinguish firmware that opens the connection page directly from firmware that shows a sign-in prompt. A connection page without a prompt can be normal. If the address won’t open through your router, consult the SB8200 instructions before disconnecting anything; moving the Ethernet cable interrupts the connection for other users.</p>
      <h2 style="margin:1.5rem 0 0.65rem;font-size:1.35rem">ARRIS login page won’t open?</h2>
      <div style="overflow-x:auto;margin:0.75rem 0 1.25rem"><table class="table"><thead><tr><th scope="col">What happens</th><th scope="col">What to check next</th></tr></thead><tbody>
<tr><td>The address times out</td><td>Rejoin your main network. For a gateway in router mode, find the current <strong>Router</strong> or <strong>Default Gateway</strong> address using the <a href="/howto/access-my-router-settings-page/">router settings guide</a>. That address identifies the router your device uses; it won’t necessarily identify a separate cable modem.</td></tr>
<tr><td>Another router’s page opens</td><td>Look at which device your Wi-Fi connects to. If there’s an ISP gateway and an extra router or mesh system, find out which is routing and which is in <a href="/howto/two-routers-access-point-mode/">access point mode</a> before changing either.</td></tr>
<tr><td>The correct page opens but won’t accept the password</td><td>Check whether the prompt says username, email, or Device Access Code. Match it to the table above. Finding the right IP won’t recover a changed admin password.</td></tr>
<tr><td>The browser shows an unexpected security warning</td><td>Stop before entering credentials. Verify that you’re on your own network, check the address, and follow the instructions for your exact model.</td></tr>
</tbody></table></div>
      <h3 style="margin:1.5rem 0 0.65rem;font-size:1.12rem">When is a factory reset worth considering?</h3>
      <p style="margin:0 0 0.9rem">A reboot can clear a temporary connection problem, but it won’t restore a forgotten password. A factory reset can erase local settings. Before you press Reset, confirm the recovery instructions for the exact model and check with your provider if it supplied the equipment. Keep your Wi-Fi settings and any custom network configuration where you can find them.</p>
      <h2 style="margin:1.5rem 0 0.65rem;font-size:1.35rem">ARRIS model setup sheets</h2>
<div style="overflow-x:auto;margin:0.75rem 0 1.25rem"><table class="table"><thead><tr><th scope="col">Model</th><th scope="col">Starting address</th><th scope="col">Sign-in method</th></tr></thead><tbody>
<tr><td><a href="/routers/arris-surfboard-g54/">Arris SURFboard G54</a></td><td><code>192.168.0.1</code></td><td>Follow the first-time wizard or use your configured sign-in</td></tr>
<tr><td><a href="/routers/arris-surfboard-g36/">Arris SURFboard G36</a></td><td><code>192.168.0.1</code></td><td>Follow the first-time wizard or use your configured sign-in</td></tr>
<tr><td><a href="/routers/arris-surfboard-g34/">Arris SURFboard G34</a></td><td><code>192.168.0.1</code></td><td>Follow the first-time wizard or use your configured sign-in</td></tr>
<tr><td><a href="/routers/arris-surfboard-sbg8300/">Arris SURFboard SBG8300</a></td><td><code>192.168.0.1</code></td><td>Follow the first-time wizard or use your configured sign-in</td></tr>
<tr><td><a href="/routers/arris-surfboard-sbg7600ac2/">Arris SURFboard SBG7600AC2</a></td><td><code>192.168.0.1</code></td><td>Use the admin sign-in for your exact model</td></tr>
<tr><td><a href="/routers/arris-surfboard-sbg7400ac2/">Arris SURFboard SBG7400AC2</a></td><td><code>192.168.0.1</code></td><td>Use the admin sign-in for your exact model</td></tr>
<tr><td><a href="/routers/arris-surfboard-sbg6900-ac/">Arris SURFboard SBG6900-AC</a></td><td><code>192.168.0.1</code></td><td>Use the admin sign-in for your exact model</td></tr>
<tr><td><a href="/routers/arris-surfboard-sbg10/">Arris SURFboard SBG10</a></td><td><code>192.168.0.1</code></td><td>Use the admin sign-in for your exact model</td></tr>
<tr><td><a href="/routers/arris-nvg589/">Arris NVG589</a></td><td><code>192.168.1.254</code></td><td>AT&amp;T Device Access Code if prompted</td></tr>
<tr><td><a href="/routers/arris-bgw210-700/">Arris BGW210-700</a></td><td><code>192.168.1.254</code></td><td>AT&amp;T Device Access Code if prompted</td></tr>
</tbody></table></div>
      <!-- Diagnostic Console -->
      <div class="card" style="margin: 2.5rem 0; border: 1px solid var(--border-color); background: var(--bg-card); border-radius: var(--radius-lg); padding: 1.5rem;">
        <h3 style="font-size: 1.15rem; font-weight: 700; margin-bottom: 0.5rem;">
          Reachability check for 192.168.0.1
        </h3>
        <p style="font-size: 0.875rem; color: var(--text-muted); margin-bottom: 1rem;">
          Use this check if your ARRIS Wi-Fi gateway is expected at 192.168.0.1. It does not test the SB8200 status address or an AT&amp;T gateway.
        </p>
        <div style="display: flex; gap: 0.75rem; align-items: center; flex-wrap: wrap;">
          <button id="probe-btn" class="btn btn-primary" style="padding: 0.55rem 1rem; font-size: 0.875rem;">
            Test Connection to 192.168.0.1
          </button>
          <div id="probe-status" style="font-size: 0.875rem; font-weight: 600;"></div>
        </div>
      </div>


      <!-- Related Guides, Gateway IPs & Peer Brands -->
      <div style="margin-top: 3rem; padding-top: 1.75rem; border-top: 1px solid var(--border-color);">
        <div style="margin-bottom: 1.5rem;">
          <h3 style="font-size: 1.15rem; font-weight: 700; color: var(--text-primary); margin-bottom: 0.75rem;">
            Arris Setup &amp; Configuration Guides
          </h3>
          <p style="font-size: 0.875rem; color: var(--text-muted); margin-bottom: 0.75rem;">
            Complete how-to articles for accessing administration consoles, changing SSIDs, and recovering credentials:
          </p>
          <div style="display: flex; flex-wrap: wrap; gap: 0.65rem;">
            <a href="/howto/access-my-router-settings-page/" class="btn btn-secondary" style="font-size: 0.85rem;">Access Arris Settings &rarr;</a><a href="/howto/change-wifi-password/" class="btn btn-secondary" style="font-size: 0.85rem;">Change Wi-Fi Password &rarr;</a><a href="/howto/30-second-hard-factory-reset/" class="btn btn-secondary" style="font-size: 0.85rem;">Hard Reset Procedure &rarr;</a><a href="/howto/why-is-192-168-1-1-not-working/" class="btn btn-secondary" style="font-size: 0.85rem;">Why 192.168.1.1 Fails &rarr;</a><a href="/howto/change-router-dns/" class="btn btn-secondary" style="font-size: 0.85rem;">Change Router DNS &rarr;</a><a href="/howto/guest-wifi-network-setup/" class="btn btn-secondary" style="font-size: 0.85rem;">Guest Wi-Fi Setup &rarr;</a><a href="/howto/two-routers-access-point-mode/" class="btn btn-secondary" style="font-size: 0.85rem;">Two Routers / AP Mode &rarr;</a>
          </div>
        </div>

        <div style="margin-bottom: 1.5rem;">
          <h3 style="font-size: 1.15rem; font-weight: 700; color: var(--text-primary); margin-bottom: 0.75rem;">
            Default Gateway Subnets for Arris
          </h3>
          <p style="font-size: 0.875rem; color: var(--text-muted); margin-bottom: 0.75rem;">
            Explore dedicated gateway technical sheets and diagnostic consoles for Arris routers:
          </p>
          <div style="display: flex; flex-wrap: wrap; gap: 0.65rem;">
            <a href="/ip/192-168-0-1/" class="btn btn-secondary" style="font-size: 0.85rem;">192.168.0.1 Gateway Hub &rarr;</a><a href="/ip/192-168-100-1/" class="btn btn-secondary" style="font-size: 0.85rem;">192.168.100.1 Gateway Hub &rarr;</a><a href="/ip/192-168-1-1/" class="btn btn-secondary" style="font-size: 0.85rem;">192.168.1.1 Standard Hub &rarr;</a><a href="/ip/10-0-0-1/" class="btn btn-secondary" style="font-size: 0.85rem;">10.0.0.1 Standard Hub &rarr;</a><a href="/ip/" class="btn btn-secondary" style="font-size: 0.85rem;">All Gateway IPs &rarr;</a>
          </div>
        </div>

        <div>
          <h3 style="font-size: 1.15rem; font-weight: 700; color: var(--text-primary); margin-bottom: 0.75rem;">
            Other Leading Router Manufacturers
          </h3>
          <div style="display: flex; flex-wrap: wrap; gap: 0.65rem;">
            <a href="/brands/netgear/" class="btn btn-secondary" style="font-size: 0.85rem;">Netgear Routers &rarr;</a><a href="/brands/tp-link/" class="btn btn-secondary" style="font-size: 0.85rem;">TP-Link Routers &rarr;</a><a href="/brands/asus/" class="btn btn-secondary" style="font-size: 0.85rem;">ASUS Routers &rarr;</a><a href="/brands/linksys/" class="btn btn-secondary" style="font-size: 0.85rem;">Linksys Routers &rarr;</a><a href="/brands/cisco/" class="btn btn-secondary" style="font-size: 0.85rem;">Cisco Routers &rarr;</a><a href="/brands/" class="btn btn-secondary" style="font-size: 0.85rem;">All Brands Directory &rarr;</a><a href="/routers/" class="btn btn-secondary" style="font-size: 0.85rem;">All Router Models &rarr;</a>
          </div>
        </div>
      </div>

    </div>
  </main>
"""
