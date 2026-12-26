"""Guided local router login helper; no probing or collection of credentials."""
from pathlib import Path
URL = "/tools/router-login-troubleshooter/"
TITLE = "Router Login Troubleshooter"
DESC = "Get the right next step when your router login page won't open, opens the wrong router, rejects your password or shows a security warning."
PILL = '<a href="/tools/router-login-troubleshooter/" class="ip-btn" style="font-size: 0.85rem; padding: 0.4rem 0.85rem;">Router Login Troubleshooter</a>'
CARD = '''<section id="router-login-help" class="tool-card" style="margin-bottom: 2rem;">
        <div class="silo-badge silo-badge-tool">Guided help</div>
        <h2 style="font-size: 1.5rem; margin-bottom: 0.5rem;">Can't open your router's settings?</h2>
        <p style="color: var(--text-secondary); margin-bottom: 1rem;">Choose what you see, get a safe next step, and find the right guide. No scanning, passwords, or guesses.</p>
        <a href="/tools/router-login-troubleshooter/" class="btn btn-primary">Start router login troubleshooting &rarr;</a>
      </section>
'''
def apply_hub(public):
    p = Path(public) / "tools/index.html"
    s = p.read_text(encoding="utf-8")
    if URL not in s:
        anchor = '<a href="#ip-checker" class="ip-btn"'
        assert anchor in s
        s = s.replace(anchor, PILL + '\n        ' + anchor, 1)
    if 'id="router-login-help"' not in s:
        anchor = '<section id="wifi-qr" class="tool-card">'
        assert anchor in s
        s = s.replace(anchor, CARD + '\n      ' + anchor, 1)
    p.write_text(s, encoding="utf-8")

UI = '''
      <section class="tool-card" aria-labelledby="login-helper-heading">
        <h2 id="login-helper-heading" style="font-size:1.45rem;margin:0 0 .5rem;">Find your next step</h2>
        <p style="color:var(--text-secondary);margin-bottom:1.25rem;">Use this on a network you own or have permission to manage. This helper uses only your selections. It doesn't connect to your router or ask for an address or password.</p>
        <form id="router-login-form">
          <div class="form-group">
            <label for="login-device">1. Which device are you using?</label>
            <select id="login-device" class="form-control" required>
              <option value="">Choose your device</option>
              <option value="iphone">iPhone or iPad</option>
              <option value="android">Android phone or tablet</option>
              <option value="windows">Windows computer</option>
              <option value="mac">Mac</option>
              <option value="linux">Linux computer</option>
              <option value="other">Other / unsure</option>
            </select>
          </div>
          <div class="form-group">
            <label for="login-router">2. Which network device are you trying to manage?</label>
            <select id="login-router" class="form-control" required>
              <option value="">Choose the device</option>
              <option value="main">My main home router</option>
              <option value="isp">Internet provider's gateway or modem</option>
              <option value="secondary">Second router, access point or extender</option>
              <option value="apponly">Router or mesh with documented app-only management</option>
              <option value="meshweb">Mesh with documented web access (e.g. supported Deco)</option>
              <option value="meshunknown">Mesh system — management method unsure</option>
              <option value="unknown">Not sure</option>
            </select>
          </div>
          <div class="form-group">
            <label for="login-symptom">3. What happens when you try to sign in?</label>
            <select id="login-symptom" class="form-control" required>
              <option value="">Choose the symptom</option>
              <option value="address">I don't know the current router address</option>
              <option value="timeout">The page won't load or times out</option>
              <option value="search">My browser shows web search results</option>
              <option value="wrong">The wrong router or an unfamiliar page opens</option>
              <option value="warning">The browser shows an unexpected privacy or certificate warning</option>
              <option value="password">The admin password is rejected</option>
              <option value="app">The model expects an app / the app can't find it</option>
              <option value="nointernet">Wi-Fi is connected but internet is down</option>
            </select>
          </div>
          <div style="display:flex;flex-wrap:wrap;gap:.75rem;">
            <button type="submit" class="btn btn-primary" style="min-height:44px;">Show my next step</button>
            <button type="reset" class="btn btn-secondary" style="min-height:44px;">Start over</button>
          </div>
        </form>
        <div id="login-result" hidden style="margin-top:1.25rem;border:1px solid var(--border-color);border-radius:var(--radius-md);padding:1rem;" aria-live="polite" tabindex="-1">
          <h3 id="login-result-title" style="font-size:1.25rem;margin:0 0 .65rem;"></h3>
          <p id="login-check" style="margin:0 0 .5rem;"></p>
          <ol id="login-steps" style="margin:0 0 1rem;padding-left:1.4rem;line-height:1.65;"></ol>
          <p id="login-success" style="margin:0 0 .75rem;"></p>
          <div id="login-links" style="display:flex;flex-wrap:wrap;gap:.75rem;"></div>
        </div>
        <noscript><p>JavaScript is off. Use the troubleshooting table below for the same checks.</p></noscript>
      </section>
      <script src="/js/router-login-troubleshooter.js?v=7735736b4c0a" defer></script>
'''
EDITORIAL = '''
      <section style="margin-top:2rem;">
        <h2 id="quick-reference">Router login issues: quick reference</h2>
        <p>Match your symptom. Check the exact model before changing a setting. The gateway shown on a connected device may be your main router, not a separate access point, cable modem or extender.</p>
        <div style="overflow-x:auto;margin:1rem 0;">
          <table class="table"><thead><tr><th>What you see</th><th>First useful check</th></tr></thead><tbody>
          <tr><td>Unknown address or timeout</td><td>Join the intended network. For the main router, check your <a href="/find-router-ip/">actual gateway</a>. For a separate device, verify its own assigned address or documented app.</td></tr>
          <tr><td>Browser search results</td><td>If the model supports web management, type its confirmed address into the address bar using its documented scheme. For an app-only model, use the official app instead.</td></tr>
          <tr><td>Wrong router</td><td>Do not enter your password. If you are managing a second unit, check the main router's connected-device list. See <a href="/howto/192-168-0-1-opens-wrong-router/">why another router opens</a>.</td></tr>
          <tr><td>Unexpected privacy warning</td><td>Stop. Verify the network, target address and expected management method against model documentation. Do not bypass the warning or enter credentials on an unfamiliar page.</td></tr>
          <tr><td>Password rejected</td><td>Distinguish the router administrator login from the Wi-Fi password; consult your exact model guide and saved setup credentials.</td></tr>
          <tr><td>App-only management</td><td>Use the manufacturer's official app or provider's documented management method. Check local network permissions if needed.</td></tr>
          <tr><td>Internet down</td><td>A documented local web interface may still work. An app that relies on cloud sign-in may need internet. Compare connections before considering a reset.</td></tr>
          </tbody></table>
        </div>
        <h2 id="model-and-address">Find the intended model before trying another IP</h2>
        <p>Check the printed model name or your provider's app. The <a href="/routers/">router model directory</a>, <a href="/isp/">ISP gateway directory</a> and <a href="/extenders/">extender directory</a> help identify the correct management method. Common private addresses include <a href="/ip/192-168-1-1/">192.168.1.1</a>, <a href="/ip/192-168-0-1/">192.168.0.1</a> and <a href="/ip/10-0-0-1/">10.0.0.1</a>, but none is universal.</p>
        <h2 id="mesh-management">Mesh does not always mean app-only</h2>
        <p>Some router and mesh models require an app. Others allow a web interface after app setup. For example, supported Deco models can offer limited web management after setup; firmware and model support vary. Check <a href="https://www.tp-link.com/us/support/faq/2427/" rel="nofollow noopener" target="_blank">TP-Link's Deco management guidance</a> and use the documented current address from the Deco network. A network's default gateway is not necessarily the management address of a mesh node.</p>
        <h2 id="before-reset">Before you reset a router</h2>
        <p>Record your observations and check saved administrator credentials or the manufacturer's recovery procedure. A factory reset can erase internet settings, Wi-Fi names, passwords and custom configuration; it may not fix a device-specific browser or app problem. Ask your provider about managed equipment before resetting it. Read the recovery and reset instructions for your exact model before proceeding.</p>
      </section>
'''
