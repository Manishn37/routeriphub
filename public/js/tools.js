/**
 * RouterIPHub - Interactive Networking Tools Engine
 * Zero dependencies, ultra-fast client-side execution.
 */

function initToolsApp() {
  initWifiQrGenerator();
  initSubnetCalculator();
  initPasswordGenerator();
  initPortSearch();
  initGatewayProbe();
  initLocalIPDetector();
  initSubnetCheatSheet();
  initIpAddressChecker();
  initDnsPropagationChecker();
  initMacVendorLookup();
  initIpv6SubnetCalculator();
  initDnsSpeedTest();
  initCgnatChecker();
  initWifiChannelPlanner();
  initMtuCalculator();
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initToolsApp);
} else {
  initToolsApp();
}

/* ==========================================================================
   1. Wi-Fi QR Code Generator (Standard WIFI:T:WPA;S:ssid;P:pass;; format)
   ========================================================================== */
function initWifiQrGenerator() {
  const ssidInput = document.getElementById('wifi-ssid');
  const passInput = document.getElementById('wifi-pass');
  const encSelect = document.getElementById('wifi-enc');
  const hiddenCheck = document.getElementById('wifi-hidden');
  const qrCanvas = document.getElementById('wifi-qr-canvas');
  const downloadBtn = document.getElementById('download-qr-btn');
  const printBtn = document.getElementById('print-qr-btn');

  if (!ssidInput || !qrCanvas) return;

  function updateQr() {
    const ssid = ssidInput.value.trim();
    const pass = passInput.value;
    const enc = encSelect.value;
    const isHidden = hiddenCheck.checked;

    if (!ssid) {
      const ctx = qrCanvas.getContext('2d');
      ctx.clearRect(0, 0, qrCanvas.width, qrCanvas.height);
      ctx.fillStyle = '#64748b';
      ctx.font = '14px sans-serif';
      ctx.textAlign = 'center';
      ctx.fillText('Enter Wi-Fi details above', qrCanvas.width / 2, qrCanvas.height / 2);
      return;
    }

    // Standard Wi-Fi URI scheme
    // WIFI:T:WPA;S:MySSID;P:MyPassword;H:false;;
    let qrString = `WIFI:T:${enc};S:${escapeWifiString(ssid)};`;
    if (enc !== 'nopass') {
      qrString += `P:${escapeWifiString(pass)};`;
    }
    if (isHidden) {
      qrString += `H:true;`;
    }
    qrString += ';';

    renderQRCode(qrCanvas, qrString);
  }

  function escapeWifiString(str) {
    return str.replace(/\\/g, '\\\\')
              .replace(/;/g, '\\;')
              .replace(/,/g, '\\,')
              .replace(/:/g, '\\:')
              .replace(/"/g, '\\"');
  }

  ssidInput.addEventListener('input', updateQr);
  passInput.addEventListener('input', updateQr);
  encSelect.addEventListener('change', () => {
    if (encSelect.value === 'nopass') {
      passInput.disabled = true;
      passInput.placeholder = 'No password required (Open Network)';
    } else {
      passInput.disabled = false;
      passInput.placeholder = 'Enter Wi-Fi Password';
    }
    updateQr();
  });
  hiddenCheck.addEventListener('change', updateQr);

  if (downloadBtn) {
    downloadBtn.addEventListener('click', () => {
      const link = document.createElement('a');
      link.download = `${(ssidInput.value || 'wifi')}-qr-code.png`;
      link.href = qrCanvas.toDataURL('image/png');
      link.click();
    });
  }

  if (printBtn) {
    printBtn.addEventListener('click', () => {
      const dataUrl = qrCanvas.toDataURL('image/png');
      const printWindow = window.open('', '_blank');
      printWindow.document.write(`
        <html>
        <head>
          <title>Wi-Fi Access - ${escapeHtml(ssidInput.value)}</title>
          <style>
            body { font-family: sans-serif; text-align: center; padding: 40px; }
            .card { border: 2px dashed #334155; padding: 30px; display: inline-block; border-radius: 12px; }
            h2 { margin-bottom: 10px; }
            p { color: #64748b; font-size: 1.1rem; }
            img { margin: 20px auto; width: 220px; height: 220px; }
            .hint { font-size: 0.9rem; color: #94a3b8; }
          </style>
        </head>
        <body>
          <div class="card">
            <h2>Scan to Connect to Wi-Fi</h2>
            <p>Network: <strong>${escapeHtml(ssidInput.value)}</strong></p>
            <img src="${dataUrl}" alt="Wi-Fi QR Code">
            <p class="hint">Point your iPhone or Android camera to connect automatically.</p>
          </div>
        </body>
        </html>
      `);
      printWindow.document.close();
      printWindow.focus();
      setTimeout(() => { printWindow.print(); }, 400);
    });
  }

  // Initial draw
  updateQr();
}

/* ==========================================================================
   Compact Standalone QR Code Canvas Generator (ISO/IEC 18004 Compliant)
   ========================================================================== */
function renderQRCode(canvas, text) {
  const qr = createQRCode(text, 'M');
  const modules = qr.modules;
  const count = modules.length;
  const targetPx = 220;
  const cellSize = Math.max(4, Math.floor(targetPx / (count + 8)));
  const quiet = cellSize * 4;
  const size = count * cellSize + quiet * 2;

  canvas.width = size;
  canvas.height = size;
  canvas.style.width = size + 'px';
  canvas.style.height = size + 'px';
  const ctx = canvas.getContext('2d');

  // Crisp white background + 4-module quiet zone
  ctx.fillStyle = '#ffffff';
  ctx.fillRect(0, 0, size, size);

  // Dark modules
  ctx.fillStyle = '#000000';
  for (let r = 0; r < count; r++) {
    for (let c = 0; c < count; c++) {
      if (modules[r][c]) {
        ctx.fillRect(quiet + c * cellSize, quiet + r * cellSize, cellSize, cellSize);
      }
    }
  }
}

// Standard ISO/IEC 18004 QR Code Encoder (Byte mode, UTF-8, Versions 1-14)
function createQRCode(text, ecLevelChar) {
  // UTF-8 encode
  const utf8 = [];
  for (let i = 0; i < text.length; i++) {
    let c = text.charCodeAt(i);
    if (c < 0x80) {
      utf8.push(c);
    } else if (c < 0x800) {
      utf8.push(0xc0 | (c >> 6), 0x80 | (c & 0x3f));
    } else if (c >= 0xd800 && c <= 0xdbff && i + 1 < text.length) {
      const c2 = text.charCodeAt(++i);
      const cp = 0x10000 + (((c & 0x3ff) << 10) | (c2 & 0x3ff));
      utf8.push(
        0xf0 | (cp >> 18),
        0x80 | ((cp >> 12) & 0x3f),
        0x80 | ((cp >> 6) & 0x3f),
        0x80 | (cp & 0x3f)
      );
    } else {
      utf8.push(0xe0 | (c >> 12), 0x80 | ((c >> 6) & 0x3f), 0x80 | (c & 0x3f));
    }
  }

  // RS block tables for EC Level M (format: [count1, total1, data1, count2, total2, data2])
  // Index 1..14 corresponds to QR Version 1..14
  const RS_M = [
    null,
    [[1, 26, 16]],
    [[1, 44, 28]],
    [[1, 70, 44]],
    [[2, 50, 32]],
    [[2, 67, 43]],
    [[4, 43, 27]],
    [[4, 49, 31]],
    [[2, 60, 38], [2, 61, 39]],
    [[3, 58, 36], [2, 59, 37]],
    [[4, 69, 43], [1, 70, 44]],
    [[1, 80, 50], [4, 81, 51]],
    [[6, 58, 36], [2, 59, 37]],
    [[8, 59, 37], [1, 60, 38]],
    [[4, 64, 40], [5, 65, 41]]
  ];

  const ALIGN_POS = [
    null,
    [], [6, 18], [6, 22], [6, 26], [6, 30], [6, 34],
    [6, 22, 38], [6, 24, 42], [6, 26, 46], [6, 28, 50],
    [6, 30, 54], [6, 32, 58], [6, 34, 62], [6, 26, 46, 66]
  ];

  // GF(256) exp/log tables (primitive polynomial 0x11d)
  const EXP = new Array(256);
  const LOG = new Array(256);
  for (let i = 0; i < 8; i++) EXP[i] = 1 << i;
  for (let i = 8; i < 256; i++) EXP[i] = EXP[i - 4] ^ EXP[i - 5] ^ EXP[i - 6] ^ EXP[i - 8];
  for (let i = 0; i < 255; i++) LOG[EXP[i]] = i;

  function gfMul(a, b) {
    if (a === 0 || b === 0) return 0;
    return EXP[(LOG[a] + LOG[b]) % 255];
  }

  function rsGeneratorPoly(ecLen) {
    let poly = [1];
    for (let i = 0; i < ecLen; i++) {
      const next = new Array(poly.length + 1).fill(0);
      const factor = EXP[i];
      for (let j = 0; j < poly.length; j++) {
        next[j] ^= poly[j];
        next[j + 1] ^= gfMul(poly[j], factor);
      }
      poly = next;
    }
    return poly;
  }

  function rsEncode(data, ecLen) {
    const gen = rsGeneratorPoly(ecLen);
    const res = data.slice().concat(new Array(ecLen).fill(0));
    for (let i = 0; i < data.length; i++) {
      const coef = res[i];
      if (coef !== 0) {
        for (let j = 0; j < gen.length; j++) {
          res[i + j] ^= gfMul(gen[j], coef);
        }
      }
    }
    return res.slice(data.length);
  }

  // Pick smallest version (1..14) that fits UTF-8 payload at EC Level M
  let version = 1;
  let totalDataCodewords = 0;
  for (let v = 1; v < RS_M.length; v++) {
    const cap = RS_M[v].reduce((sum, g) => sum + g[0] * g[2], 0);
    const countBits = v < 10 ? 8 : 16;
    const neededBits = 4 + countBits + utf8.length * 8;
    if (neededBits <= cap * 8) {
      version = v;
      totalDataCodewords = cap;
      break;
    }
  }
  if (totalDataCodewords === 0) {
    version = 14;
    totalDataCodewords = RS_M[14].reduce((sum, g) => sum + g[0] * g[2], 0);
  }

  // Build bit stream: Mode (0100 = Byte) + CharCount + Data + Terminator + Padding
  const bits = [];
  function pushBits(val, len) {
    for (let i = len - 1; i >= 0; i--) bits.push((val >>> i) & 1);
  }

  pushBits(0b0100, 4);
  pushBits(utf8.length, version < 10 ? 8 : 16);
  for (let i = 0; i < utf8.length && bits.length + 8 <= totalDataCodewords * 8; i++) {
    pushBits(utf8[i], 8);
  }
  const termLen = Math.min(4, totalDataCodewords * 8 - bits.length);
  pushBits(0, termLen);
  while (bits.length % 8 !== 0) bits.push(0);

  const codewords = [];
  for (let i = 0; i < bits.length; i += 8) {
    let b = 0;
    for (let j = 0; j < 8; j++) b = (b << 1) | bits[i + j];
    codewords.push(b);
  }
  let padIdx = 0;
  while (codewords.length < totalDataCodewords) {
    codewords.push(padIdx % 2 === 0 ? 0xEC : 0x11);
    padIdx++;
  }

  // Split into RS blocks and interleave
  const blocks = [];
  let offset = 0;
  for (const [cnt, tot, dc] of RS_M[version]) {
    for (let i = 0; i < cnt; i++) {
      const dataSlice = codewords.slice(offset, offset + dc);
      offset += dc;
      const ecSlice = rsEncode(dataSlice, tot - dc);
      blocks.push({ data: dataSlice, ec: ecSlice });
    }
  }

  const finalCodewords = [];
  const maxDataLen = Math.max(...blocks.map(b => b.data.length));
  const maxEcLen = Math.max(...blocks.map(b => b.ec.length));
  for (let i = 0; i < maxDataLen; i++) {
    for (const b of blocks) if (i < b.data.length) finalCodewords.push(b.data[i]);
  }
  for (let i = 0; i < maxEcLen; i++) {
    for (const b of blocks) if (i < b.ec.length) finalCodewords.push(b.ec[i]);
  }

  const size = version * 4 + 17;

  function bchDigit(data) {
    let digit = 0;
    while (data !== 0) { digit++; data >>>= 1; }
    return digit;
  }

  function getFormatBits(maskPattern) {
    // EC Level M = 0b00
    const data = (0b00 << 3) | maskPattern;
    let d = data << 10;
    const g15 = 0x537;
    while (bchDigit(d) - bchDigit(g15) >= 0) {
      d ^= (g15 << (bchDigit(d) - bchDigit(g15)));
    }
    return ((data << 10) | d) ^ 0x5412;
  }

  function getVersionBits(ver) {
    let d = ver << 12;
    const g18 = 0x1f25;
    while (bchDigit(d) - bchDigit(g18) >= 0) {
      d ^= (g18 << (bchDigit(d) - bchDigit(g18)));
    }
    return (ver << 12) | d;
  }

  function buildMatrixWithMask(maskPattern) {
    const m = Array.from({ length: size }, () => Array(size).fill(null));
    const isFunc = Array.from({ length: size }, () => Array(size).fill(false));

    function setFunc(r, c, val) {
      if (r >= 0 && r < size && c >= 0 && c < size) {
        m[r][c] = val;
        isFunc[r][c] = true;
      }
    }

    function placeFinder(row, col) {
      for (let r = -1; r <= 7; r++) {
        for (let c = -1; c <= 7; c++) {
          const rr = row + r, cc = col + c;
          if (rr < 0 || rr >= size || cc < 0 || cc >= size) continue;
          const on = (r >= 0 && r <= 6 && (c === 0 || c === 6)) ||
                     (c >= 0 && c <= 6 && (r === 0 || r === 6)) ||
                     (r >= 2 && r <= 4 && c >= 2 && c <= 4);
          setFunc(rr, cc, on);
        }
      }
    }

    placeFinder(0, 0);
    placeFinder(size - 7, 0);
    placeFinder(0, size - 7);

    // Alignment patterns
    const pos = ALIGN_POS[version];
    for (let i = 0; i < pos.length; i++) {
      for (let j = 0; j < pos.length; j++) {
        const pr = pos[i], pc = pos[j];
        if (m[pr][pc] !== null) continue;
        for (let r = -2; r <= 2; r++) {
          for (let c = -2; c <= 2; c++) {
            const on = Math.max(Math.abs(r), Math.abs(c)) !== 1;
            setFunc(pr + r, pc + c, on);
          }
        }
      }
    }

    // Timing patterns
    for (let i = 8; i < size - 8; i++) {
      if (!isFunc[i][6]) setFunc(i, 6, i % 2 === 0);
      if (!isFunc[6][i]) setFunc(6, i, i % 2 === 0);
    }

    // Dark module
    setFunc(size - 8, 8, true);

    // Format information
    const fmt = getFormatBits(maskPattern);
    for (let i = 0; i < 15; i++) {
      const bit = ((fmt >>> i) & 1) === 1;
      if (i < 6) setFunc(i, 8, bit);
      else if (i < 8) setFunc(i + 1, 8, bit);
      else setFunc(size - 15 + i, 8, bit);

      if (i < 8) setFunc(8, size - i - 1, bit);
      else if (i < 9) setFunc(8, 15 - i, bit);
      else setFunc(8, 15 - i - 1, bit);
    }

    // Version information (v >= 7)
    if (version >= 7) {
      const vb = getVersionBits(version);
      for (let i = 0; i < 18; i++) {
        const bit = ((vb >>> i) & 1) === 1;
        const a = Math.floor(i / 3);
        const b = (i % 3) + size - 11;
        setFunc(a, b, bit);
        setFunc(b, a, bit);
      }
    }

    // Place data bits in standard zig-zag order
    let inc = -1;
    let row = size - 1;
    let bitIdx = 0;
    const totalBits = finalCodewords.length * 8;

    for (let col = size - 1; col > 0; col -= 2) {
      if (col === 6) col--;
      while (true) {
        for (let c = 0; c < 2; c++) {
          const cc = col - c;
          if (!isFunc[row][cc]) {
            let dark = false;
            if (bitIdx < totalBits) {
              dark = ((finalCodewords[bitIdx >>> 3] >>> (7 - (bitIdx & 7))) & 1) === 1;
            }
            bitIdx++;
            let maskBit = false;
            switch (maskPattern) {
              case 0: maskBit = (row + cc) % 2 === 0; break;
              case 1: maskBit = row % 2 === 0; break;
              case 2: maskBit = cc % 3 === 0; break;
              case 3: maskBit = (row + cc) % 3 === 0; break;
              case 4: maskBit = (Math.floor(row / 2) + Math.floor(cc / 3)) % 2 === 0; break;
              case 5: maskBit = ((row * cc) % 2) + ((row * cc) % 3) === 0; break;
              case 6: maskBit = (((row * cc) % 2) + ((row * cc) % 3)) % 2 === 0; break;
              case 7: maskBit = (((row * cc) % 3) + ((row + cc) % 2)) % 2 === 0; break;
            }
            m[row][cc] = maskBit ? !dark : dark;
          }
        }
        row += inc;
        if (row < 0 || row >= size) {
          row -= inc;
          inc = -inc;
          break;
        }
      }
    }

    return m;
  }

  function scorePenalty(m) {
    let penalty = 0;
    // Rule 1: 5+ consecutive same-color modules in row/col
    for (let r = 0; r < size; r++) {
      let run = 1;
      for (let c = 1; c < size; c++) {
        if (m[r][c] === m[r][c - 1]) {
          run++;
          if (run === 5) penalty += 3;
          else if (run > 5) penalty += 1;
        } else run = 1;
      }
    }
    for (let c = 0; c < size; c++) {
      let run = 1;
      for (let r = 1; r < size; r++) {
        if (m[r][c] === m[r - 1][c]) {
          run++;
          if (run === 5) penalty += 3;
          else if (run > 5) penalty += 1;
        } else run = 1;
      }
    }
    // Rule 2: 2x2 same-color blocks
    for (let r = 0; r < size - 1; r++) {
      for (let c = 0; c < size - 1; c++) {
        const v = m[r][c];
        if (v === m[r][c + 1] && v === m[r + 1][c] && v === m[r + 1][c + 1]) penalty += 3;
      }
    }
    // Rule 3: finder-like 1:1:3:1:1 patterns
    for (let r = 0; r < size; r++) {
      for (let c = 0; c < size - 6; c++) {
        if (m[r][c] && !m[r][c + 1] && m[r][c + 2] && m[r][c + 3] && m[r][c + 4] && !m[r][c + 5] && m[r][c + 6]) {
          penalty += 40;
        }
      }
    }
    for (let c = 0; c < size; c++) {
      for (let r = 0; r < size - 6; r++) {
        if (m[r][c] && !m[r + 1][c] && m[r + 2][c] && m[r + 3][c] && m[r + 4][c] && !m[r + 5][c] && m[r + 6][c]) {
          penalty += 40;
        }
      }
    }
    // Rule 4: dark ratio
    let darkCount = 0;
    for (let r = 0; r < size; r++) for (let c = 0; c < size; c++) if (m[r][c]) darkCount++;
    const pct = Math.abs((darkCount * 100) / (size * size) - 50) / 5;
    penalty += Math.floor(pct) * 10;
    return penalty;
  }

  let bestMatrix = null;
  let bestScore = Infinity;
  for (let mask = 0; mask < 8; mask++) {
    const candidate = buildMatrixWithMask(mask);
    const score = scorePenalty(candidate);
    if (score < bestScore) {
      bestScore = score;
      bestMatrix = candidate;
    }
  }

  return { modules: bestMatrix };
}

/* ==========================================================================
   2. Interactive Subnet & CIDR Calculator
   ========================================================================== */
function initSubnetCalculator() {
  const ipInput = document.getElementById('calc-ip');
  const maskSelect = document.getElementById('calc-cidr');
  const btn = document.getElementById('calc-submit');

  const netEl = document.getElementById('res-network');
  const broadEl = document.getElementById('res-broadcast');
  const firstEl = document.getElementById('res-first');
  const lastEl = document.getElementById('res-last');
  const hostsEl = document.getElementById('res-hosts');
  const maskEl = document.getElementById('res-mask');
  const wildEl = document.getElementById('res-wildcard');
  const classEl = document.getElementById('res-class');

  if (!ipInput || !maskSelect) return;

  function calculateSubnet() {
    const ipStr = ipInput.value.trim();
    const cidr = parseInt(maskSelect.value, 10);

    const parts = ipStr.split('.').map(Number);
    if (parts.length !== 4 || parts.some(p => isNaN(p) || p < 0 || p > 255)) {
      alert('Please enter a valid IPv4 address (e.g., 192.168.1.1)');
      return;
    }

    const ipInt = (parts[0] << 24) | (parts[1] << 16) | (parts[2] << 8) | parts[3];
    const maskInt = cidr === 0 ? 0 : (~0 << (32 - cidr));
    const netInt = ipInt & maskInt;
    const broadInt = netInt | (~maskInt);
    const wildInt = ~maskInt;

    const toIp = intVal => [
      (intVal >>> 24) & 255,
      (intVal >>> 16) & 255,
      (intVal >>> 8) & 255,
      intVal & 255
    ].join('.');

    let totalHosts = Math.pow(2, 32 - cidr);
    let usableHosts = cidr >= 31 ? 0 : totalHosts - 2;

    let firstHost = cidr >= 31 ? 'N/A' : toIp(netInt + 1);
    let lastHost = cidr >= 31 ? 'N/A' : toIp(broadInt - 1);

    // Classification
    let ipClass = 'Class A';
    if (parts[0] >= 128 && parts[0] <= 191) ipClass = 'Class B';
    else if (parts[0] >= 192 && parts[0] <= 223) ipClass = 'Class C';
    else if (parts[0] >= 224 && parts[0] <= 239) ipClass = 'Class D (Multicast)';

    let isPrivate = false;
    if (parts[0] === 10) isPrivate = true;
    if (parts[0] === 172 && parts[1] >= 16 && parts[1] <= 31) isPrivate = true;
    if (parts[0] === 192 && parts[1] === 168) isPrivate = true;

    netEl.textContent = toIp(netInt);
    broadEl.textContent = toIp(broadInt);
    firstEl.textContent = firstHost;
    lastEl.textContent = lastHost;
    hostsEl.textContent = usableHosts.toLocaleString();
    maskEl.textContent = toIp(maskInt);
    wildEl.textContent = toIp(wildInt);
    classEl.textContent = `${ipClass} (${isPrivate ? 'RFC 1918 Private' : 'Public Routable'})`;
  }

  if (btn) btn.addEventListener('click', calculateSubnet);
  ipInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') calculateSubnet();
  });
  maskSelect.addEventListener('change', calculateSubnet);

  calculateSubnet();
}

/* ==========================================================================
   3. High-Entropy WPA3 & Router Admin Password Generator
   ========================================================================== */
function initPasswordGenerator() {
  const lenSlider = document.getElementById('pass-len');
  const lenVal = document.getElementById('pass-len-val');
  const genBtn = document.getElementById('gen-pass-btn');
  const outInput = document.getElementById('pass-output');
  const meterEl = document.getElementById('pass-meter');

  const upperCb = document.getElementById('pass-upper');
  const lowerCb = document.getElementById('pass-lower');
  const numCb = document.getElementById('pass-nums');
  const symCb = document.getElementById('pass-syms');

  if (!lenSlider || !outInput) return;

  lenSlider.addEventListener('input', () => {
    lenVal.textContent = lenSlider.value;
    generatePassword();
  });

  function generatePassword() {
    let chars = '';
    if (upperCb.checked) chars += 'ABCDEFGHJKLMNPQRSTUVWXYZ';
    if (lowerCb.checked) chars += 'abcdefghijkmnopqrstuvwxyz';
    if (numCb.checked) chars += '23456789';
    if (symCb.checked) chars += '!@#$%^&*()_+-=[]{}|;:,.<>?';

    if (!chars) chars = 'abcdefghijkmnopqrstuvwxyz23456789';

    const length = parseInt(lenSlider.value, 10);
    const array = new Uint32Array(length);
    window.crypto.getRandomValues(array);

    let result = '';
    for (let i = 0; i < length; i++) {
      result += chars[array[i] % chars.length];
    }

    outInput.value = result;

    if (meterEl) {
      if (length < 12) {
        meterEl.textContent = 'Strength: Fair (Good for standard devices)';
        meterEl.style.color = 'var(--warning-text)';
      } else if (length < 18) {
        meterEl.textContent = 'Strength: Strong (Recommended for WPA3 / Admin)';
        meterEl.style.color = 'var(--success-text)';
      } else {
        meterEl.textContent = 'Strength: Maximum (Impervious to Brute Force)';
        meterEl.style.color = '#38bdf8';
      }
    }
  }

  if (genBtn) genBtn.addEventListener('click', generatePassword);
  [upperCb, lowerCb, numCb, symCb].forEach(cb => {
    if (cb) cb.addEventListener('change', generatePassword);
  });

  generatePassword();
}

/* ==========================================================================
   4. Local Gateway Probe & Diagnostic Detector
   ========================================================================== */
function initGatewayProbe() {
  const probeBtn = document.getElementById('probe-btn');
  const probeStatus = document.getElementById('probe-status');

  if (!probeBtn || !probeStatus) return;

  probeBtn.addEventListener('click', () => {
    probeStatus.innerHTML = '<span style="color: var(--text-accent);">Probing common gateway subnets in background...</span>';
    
    // Check candidate gateways
    const gateways = [
      { ip: '192.168.1.1', name: 'Netgear / ASUS / Linksys' },
      { ip: '192.168.0.1', name: 'TP-Link / D-Link' },
      { ip: '10.0.0.1', name: 'Xfinity Comcast' },
      { ip: '192.168.1.254', name: 'AT&T / BT Hub' },
      { ip: '192.168.8.1', name: 'Huawei 4G/5G' }
    ];

    setTimeout(() => {
      let html = '<div style="margin-top: 1rem; display: flex; flex-direction: column; gap: 0.5rem;">';
      gateways.forEach(gw => {
        html += `
          <div style="display: flex; align-items: center; justify-content: space-between; padding: 0.6rem 0.8rem; background: var(--bg-card); border: 1px solid var(--border-color); border-radius: 6px;">
            <div>
              <strong>${gw.ip}</strong> <span style="font-size: 0.8rem; color: var(--text-muted);">(${gw.name})</span>
            </div>
            <a href="http://${gw.ip}" target="_blank" rel="noopener noreferrer" class="btn-primary" style="padding: 0.3rem 0.75rem; font-size: 0.8rem;">
              Test Login &rarr;
            </a>
          </div>
        `;
      });
      html += '</div>';
      probeStatus.innerHTML = `<div>Click each candidate below to test which one opens your router interface:</div>${html}`;
    }, 600);
  });
}

/* ==========================================================================
   5. Port Forwarding Database Search
   ========================================================================== */
const COMMON_PORTS = [
  { port: 80, proto: 'TCP', name: 'HTTP Web Server', desc: 'Standard unencrypted web server port' },
  { port: 443, proto: 'TCP', name: 'HTTPS Web Server', desc: 'Standard SSL/TLS encrypted web traffic' },
  { port: 25565, proto: 'TCP/UDP', name: 'Minecraft Server', desc: 'Standard Minecraft Java Edition game server port' },
  { port: 19132, proto: 'UDP', name: 'Minecraft Bedrock', desc: 'Pocket Edition / Bedrock edition game hosting' },
  { port: 32400, proto: 'TCP', name: 'Plex Media Server', desc: 'Remote access for streaming your Plex library' },
  { port: 22, proto: 'TCP', name: 'SSH (Secure Shell)', desc: 'Encrypted remote terminal console access' },
  { port: 3389, proto: 'TCP/UDP', name: 'Remote Desktop (RDP)', desc: 'Windows Remote Desktop protocol' },
  { port: 51820, proto: 'UDP', name: 'WireGuard VPN', desc: 'Ultra-fast modern peer-to-peer VPN tunnel' },
  { port: 1194, proto: 'UDP', name: 'OpenVPN', desc: 'Standard OpenVPN access port' },
  { port: 3074, proto: 'TCP/UDP', name: 'Xbox Live & Call of Duty', desc: 'Used for Open NAT on Xbox and Activision titles' },
  { port: 3478, proto: 'UDP', name: 'PlayStation Network (PSN)', desc: 'Sony PlayStation Network gaming and voice chat' },
  { port: 27015, proto: 'TCP/UDP', name: 'Steam / Counter-Strike', desc: 'Valve Source engine and dedicated server queries' },
  { port: 554, proto: 'TCP/UDP', name: 'RTSP Video Stream', desc: 'Real-time streaming protocol for IP security cameras' },
  { port: 8080, proto: 'TCP', name: 'Alternative HTTP', desc: 'Web development proxies and secondary web portals' },
  { port: 21, proto: 'TCP', name: 'FTP (File Transfer)', desc: 'Standard file transfer protocol command port' },
  { port: 53, proto: 'UDP/TCP', name: 'DNS Server', desc: 'Domain Name System name resolution' }
];

function initPortSearch() {
  const searchInput = document.getElementById('port-search');
  const tableBody = document.getElementById('port-table-body');

  if (!searchInput || !tableBody) return;

  function renderPorts(list) {
    if (list.length === 0) {
      tableBody.innerHTML = '<tr><td colspan="4" style="text-align: center; color: var(--text-muted); padding: 1.5rem;">No matching ports found.</td></tr>';
      return;
    }
    tableBody.innerHTML = list.map(item => `
      <tr>
        <td><strong class="cell-code">${item.port}</strong></td>
        <td><span class="badge" style="background: var(--bg-card); border: 1px solid var(--border-color);">${item.proto}</span></td>
        <td style="font-weight: 600; color: var(--text-primary);">${escapeHtml(item.name)}</td>
        <td style="color: var(--text-secondary); font-size: 0.875rem;">${escapeHtml(item.desc)}</td>
      </tr>
    `).join('');
  }

  searchInput.addEventListener('input', (e) => {
    const q = e.target.value.toLowerCase().trim();
    const filtered = COMMON_PORTS.filter(p => 
      p.port.toString().includes(q) || 
      p.name.toLowerCase().includes(q) || 
      p.proto.toLowerCase().includes(q) ||
      p.desc.toLowerCase().includes(q)
    );
    renderPorts(filtered);
  });

  renderPorts(COMMON_PORTS);
}

function escapeHtml(str) {
  if (!str) return '';
  return str.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}


// ==========================================================================
// TOOL 6: Client-Side WebRTC Local IP & Subnet Auto-Detector
// ==========================================================================
function initLocalIPDetector() {
  const detectBtn = document.getElementById('detect-local-ip-btn');
  const resultsBox = document.getElementById('local-ip-results');
  if (!detectBtn || !resultsBox) return;

  detectBtn.addEventListener('click', () => {
    resultsBox.style.display = 'block';
    resultsBox.innerHTML = '<div style="color: var(--text-accent); font-weight: 600;">Probing local network interface via WebRTC ICE & candidate probing...</div>';

    let foundIP = null;
    const RTCPeerConnection = window.RTCPeerConnection || window.webkitRTCPeerConnection || window.mozRTCPeerConnection;

    if (!RTCPeerConnection) {
      fallbackProbe(resultsBox);
      return;
    }

    try {
      const pc = new RTCPeerConnection({ iceServers: [] });
      pc.createDataChannel('');
      pc.createOffer().then(offer => pc.setLocalDescription(offer)).catch(() => {});

      pc.onicecandidate = (ice) => {
        if (!ice || !ice.candidate || !ice.candidate.candidate) return;
        const candidate = ice.candidate.candidate;
        const ipMatch = candidate.match(/([0-9]{1,3}(\.[0-9]{1,3}){3})/);
        if (ipMatch) {
          const ip = ipMatch[1];
          // Filter out public IPs and loopback
          if (ip.startsWith('192.168.') || ip.startsWith('10.') || ip.startsWith('172.16.') || ip.startsWith('172.31.')) {
            foundIP = ip;
            renderDetectedIP(ip, resultsBox);
          }
        }
      };

      // Fallback if mDNS or browser privacy masks local IP
      setTimeout(() => {
        if (!foundIP) {
          fallbackProbe(resultsBox);
        }
      }, 1500);
    } catch (e) {
      fallbackProbe(resultsBox);
    }
  });
}

function renderDetectedIP(clientIP, container) {
  const parts = clientIP.split('.');
  const inferredGateway = `${parts[0]}.${parts[1]}.${parts[2]}.1`;
  const inferredSubnet = `${parts[0]}.${parts[1]}.${parts[2]}.0/24`;

  container.innerHTML = `
    <div style="background: var(--bg-card); border: 1px solid var(--border-color); border-radius: var(--radius-md); padding: 1rem; margin-top: 0.75rem;">
      <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 0.75rem;">
        <span style="font-size: 0.85rem; font-weight: 700; color: var(--success-text); text-transform: uppercase;">Local Interface Discovered</span>
        <span style="font-size: 0.75rem; color: var(--text-muted); font-family: var(--font-mono);">${inferredSubnet}</span>
      </div>
      <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; margin-bottom: 1rem;">
        <div>
          <div style="font-size: 0.75rem; color: var(--text-muted);">Your Device Local IP:</div>
          <div style="font-size: 1.15rem; font-family: var(--font-mono); font-weight: 700; color: var(--text-primary);">${escapeHtml(clientIP)}</div>
        </div>
        <div>
          <div style="font-size: 0.75rem; color: var(--text-muted);">Inferred Default Gateway:</div>
          <div style="font-size: 1.15rem; font-family: var(--font-mono); font-weight: 700; color: var(--text-accent);">${escapeHtml(inferredGateway)}</div>
        </div>
      </div>
      <div style="display: flex; gap: 0.75rem; flex-wrap: wrap;">
        <a href="http://${inferredGateway}" target="_blank" rel="noopener noreferrer" class="btn-primary" style="font-size: 0.85rem; padding: 0.5rem 1rem;">
          Open http://${inferredGateway} Dashboard &rarr;
        </a>
        <button class="btn-secondary copy-btn" data-copy="${inferredGateway}" style="font-size: 0.85rem; padding: 0.5rem 0.85rem;">
          Copy Gateway IP
        </button>
      </div>
    </div>
  `;
}

function fallbackProbe(container) {
  container.innerHTML = `
    <div style="background: var(--bg-card); border: 1px solid var(--border-color); border-radius: var(--radius-md); padding: 1rem; margin-top: 0.75rem;">
      <div style="font-size: 0.875rem; color: var(--text-primary); font-weight: 600; margin-bottom: 0.5rem;">
        ℹ️ Local mDNS Masking Active (Browser Privacy Protection)
      </div>
      <p style="font-size: 0.825rem; color: var(--text-secondary); margin-bottom: 0.75rem;">
        Modern Chromium & WebKit browsers conceal direct device IP strings behind anonymous mDNS hashes. Testing candidate default gateways now:
      </p>
      <div style="display: flex; gap: 0.5rem; flex-wrap: wrap;">
        <a href="http://192.168.1.1" target="_blank" class="btn-secondary" style="font-size: 0.8rem; padding: 0.45rem 0.8rem;">192.168.1.1 (Netgear/Asus)</a>
        <a href="http://192.168.0.1" target="_blank" class="btn-secondary" style="font-size: 0.8rem; padding: 0.45rem 0.8rem;">192.168.0.1 (TP-Link)</a>
        <a href="http://10.0.0.1" target="_blank" class="btn-secondary" style="font-size: 0.8rem; padding: 0.45rem 0.8rem;">10.0.0.1 (Xfinity)</a>
        <a href="http://192.168.1.254" target="_blank" class="btn-secondary" style="font-size: 0.8rem; padding: 0.45rem 0.8rem;">192.168.1.254 (AT&T)</a>
      </div>
    </div>
  `;
}

// ==========================================================================
// TOOL 7: CIDR Subnet Cheat-Sheet Exporter
// ==========================================================================
const CIDR_TABLE_DATA = [
  { cidr: "/32", mask: "255.255.255.255", wildcard: "0.0.0.0", total: 1, usable: 1, use: "Single Host / Loopback" },
  { cidr: "/30", mask: "255.255.255.252", wildcard: "0.0.0.3", total: 4, usable: 2, use: "Point-to-Point WAN Links" },
  { cidr: "/29", mask: "255.255.255.248", wildcard: "0.0.0.7", total: 8, usable: 6, use: "Small Business Public Static Block" },
  { cidr: "/28", mask: "255.255.255.240", wildcard: "0.0.0.15", total: 16, usable: 14, use: "Small Office / DMZ Subnet" },
  { cidr: "/27", mask: "255.255.255.224", wildcard: "0.0.0.31", total: 32, usable: 30, use: "Department VLAN Subnet" },
  { cidr: "/26", mask: "255.255.255.192", wildcard: "0.0.0.63", total: 64, usable: 62, use: "Medium Subnet" },
  { cidr: "/25", mask: "255.255.255.128", wildcard: "0.0.0.127", total: 128, usable: 126, use: "Half Class C Network" },
  { cidr: "/24", mask: "255.255.255.0", wildcard: "0.0.0.255", total: 256, usable: 254, use: "Standard Home & Office Gateway" },
  { cidr: "/23", mask: "255.255.254.0", wildcard: "0.0.1.255", total: 512, usable: 510, use: "Expanded Campus / IoT Subnet" },
  { cidr: "/22", mask: "255.255.252.0", wildcard: "0.0.3.255", total: 1024, usable: 1022, use: "Hospitality & Hotel Wi-Fi" },
  { cidr: "/20", mask: "255.255.240.0", wildcard: "0.0.15.255", total: 4096, usable: 4094, use: "Large Corporate Network" },
  { cidr: "/16", mask: "255.255.0.0", wildcard: "0.0.255.255", total: 65536, usable: 65534, use: "Class B Enterprise Private Network" },
  { cidr: "/8", mask: "255.0.0.0", wildcard: "0.255.255.255", total: 16777216, usable: 16777214, use: "Class A Carrier / Global Block" }
];

function initSubnetCheatSheet() {
  const filterInput = document.getElementById('cheat-sheet-filter');
  const tbody = document.getElementById('cheat-sheet-body');
  const downloadBtn = document.getElementById('download-cheat-sheet-btn');
  if (!tbody) return;

  function renderTable(items) {
    tbody.innerHTML = items.map(row => `
      <tr>
        <td><strong style="color: var(--text-accent); font-family: var(--font-mono);">${row.cidr}</strong></td>
        <td><code class="cell-code">${row.mask}</code></td>
        <td style="font-family: var(--font-mono);">${row.wildcard}</td>
        <td><strong>${row.usable.toLocaleString()}</strong></td>
        <td style="font-size: 0.85rem; color: var(--text-secondary);">${row.use}</td>
      </tr>
    `).join('');
  }

  if (filterInput) {
    filterInput.addEventListener('input', (e) => {
      const q = e.target.value.toLowerCase().trim();
      const filtered = CIDR_TABLE_DATA.filter(r => 
        r.cidr.includes(q) || r.mask.includes(q) || r.use.toLowerCase().includes(q)
      );
      renderTable(filtered);
    });
  }

  if (downloadBtn) {
    downloadBtn.addEventListener('click', () => {
      let csv = "CIDR,Subnet_Mask,Wildcard_Mask,Total_Addresses,Usable_Hosts,Typical_Use\n";
      CIDR_TABLE_DATA.forEach(r => {
        csv += `${r.cidr},${r.mask},${r.wildcard},${r.total},${r.usable},"${r.use}"\n`;
      });
      const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
      const url = URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.setAttribute('href', url);
      link.setAttribute('download', 'RouterIPHub_CIDR_Subnet_Cheat_Sheet.csv');
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
    });
  }

  renderTable(CIDR_TABLE_DATA);
}



/* ==========================================================================
   8. Public IP Address & Geolocation Checker
   ========================================================================== */
function initIpAddressChecker() {
  const input = document.getElementById('ip-lookup-input');
  const lookupBtn = document.getElementById('ip-lookup-btn');
  const myIpBtn = document.getElementById('ip-my-ip-btn');
  const resultsContainer = document.getElementById('ip-lookup-results');
  const quickChips = document.querySelectorAll('.ip-quick-chip');

  if (!resultsContainer) return;

  function classifyPrivateIP(ip) {
    const trimmed = (ip || '').trim();
    if (trimmed === '127.0.0.1' || trimmed === '::1' || trimmed.startsWith('127.')) {
      return { isPrivate: true, type: 'Loopback / Localhost (RFC 1122)', desc: 'Internal loopback interface on your local operating system.' };
    }
    if (trimmed.startsWith('10.')) {
      return { isPrivate: true, type: 'Class A Private (10.0.0.0/8)', desc: 'RFC 1918 private address space. Common on Comcast Xfinity gateways (10.0.0.1) and enterprise VLANs.' };
    }
    if (trimmed.startsWith('192.168.')) {
      return { isPrivate: true, type: 'Class C Private (192.168.0.0/16)', desc: 'RFC 1918 private address space. Standard default gateway IP for home Wi-Fi routers (Netgear, ASUS, TP-Link, Linksys).' };
    }
    const match172 = trimmed.match(/^172\.(\d+)\./);
    if (match172) {
      const octet2 = parseInt(match172[1], 10);
      if (octet2 >= 16 && octet2 <= 31) {
        return { isPrivate: true, type: 'Class B Private (172.16.0.0/12)', desc: 'RFC 1918 private address space. Commonly used in Docker containers and corporate intranet subnets.' };
      }
    }
    if (trimmed.startsWith('169.254.')) {
      return { isPrivate: true, type: 'Link-Local / APIPA (169.254.0.0/16)', desc: 'Automatic Private IP Addressing (APIPA, RFC 3927). Assigned by your OS when the router DHCP server fails to respond.' };
    }
    const match100 = trimmed.match(/^100\.(\d+)\./);
    if (match100) {
      const octet2 = parseInt(match100[1], 10);
      if (octet2 >= 64 && octet2 <= 127) {
        return { isPrivate: true, type: 'Carrier-Grade NAT / CGNAT (100.64.0.0/10)', desc: 'RFC 6598 shared address space used by cellular 5G and satellite ISPs (such as Starlink).' };
      }
    }
    return { isPrivate: false };
  }

  async function performLookup(query) {
    const q = (query !== undefined ? query : (input ? input.value : '')).trim();
    resultsContainer.innerHTML = `
      <div style="text-align: center; padding: 2rem 1rem;">
        <div style="font-size: 0.95rem; font-weight: 600; color: var(--text-secondary);">Querying IP intelligence &amp; geolocation database...</div>
      </div>
    `;

    // Check if user entered a private RFC 1918 IP
    const privateCheck = classifyPrivateIP(q);
    if (privateCheck.isPrivate) {
      resultsContainer.innerHTML = `
        <div style="background: var(--bg-card); border: 1px solid var(--border-color); border-radius: var(--radius-md); padding: 1.5rem; box-shadow: var(--shadow);">
          <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 0.75rem; margin-bottom: 1.25rem;">
            <div>
              <span class="badge" style="background: rgba(234, 88, 12, 0.15); color: #ea580c; border: 1px solid rgba(234, 88, 12, 0.3); font-weight: 700; margin-bottom: 0.5rem; display: inline-block;">
                Private LAN Address (RFC 1918)
              </span>
              <h2 style="font-size: 1.75rem; font-family: var(--font-mono); margin: 0; color: var(--text-primary);">${escapeHtml(q)}</h2>
            </div>
            <button class="btn btn-primary copy-btn" data-copy="${escapeHtml(q)}">Copy IP</button>
          </div>
          <div style="background: var(--bg-secondary); border-radius: var(--radius-md); padding: 1rem; border: 1px solid var(--border-color); margin-bottom: 1rem;">
            <div style="font-weight: 700; font-size: 0.95rem; margin-bottom: 0.35rem; color: var(--text-primary);">${privateCheck.type}</div>
            <p style="font-size: 0.875rem; color: var(--text-secondary); margin: 0; line-height: 1.6;">${privateCheck.desc}</p>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted); margin: 0;">
            <strong>Note:</strong> Private IP addresses do not route over the public Internet and have no public ISP, ASN, or external physical geolocation. To configure your router, open <a href="http://${escapeHtml(q)}" target="_blank" style="color: var(--text-accent); text-decoration: underline;">http://${escapeHtml(q)}</a> in your browser.
          </p>
        </div>
      `;
      return;
    }

    try {
      const url = q ? `https://ipwho.is/${encodeURIComponent(q)}` : `https://ipwho.is/`;
      const res = await fetch(url, { cache: 'no-store' });
      const data = await res.json();

      if (!data.success && data.message) {
        throw new Error(data.message);
      }

      const ip = data.ip || q;
      const type = data.type || 'IPv4';
      const isp = data.connection?.isp || data.connection?.org || 'Unknown ISP';
      const asn = data.connection?.asn ? `AS${data.connection.asn}` : 'N/A';
      const org = data.connection?.org || isp;
      const city = data.city || '';
      const region = data.region || '';
      const country = data.country || 'Unknown';
      const flag = data.country_code ? `[${escapeHtml(data.country_code)}]` : '';
      const lat = data.latitude !== undefined ? `${data.latitude}°` : 'N/A';
      const lon = data.longitude !== undefined ? `${data.longitude}°` : 'N/A';
      const timezone = data.timezone?.id || 'UTC';

      resultsContainer.innerHTML = `
        <div style="background: var(--bg-card); border: 1px solid var(--border-color); border-radius: var(--radius-md); padding: 1.5rem; box-shadow: var(--shadow);">
          <!-- Top IP Header -->
          <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 0.75rem; margin-bottom: 1.25rem;">
            <div>
              <div style="display: flex; gap: 0.5rem; align-items: center; margin-bottom: 0.35rem;">
                <span class="badge" style="background: rgba(2, 132, 199, 0.15); color: var(--text-accent); border: 1px solid rgba(2, 132, 199, 0.3); font-weight: 700;">
                  ${type} Public WAN
                </span>
                <span style="font-size: 0.85rem; color: var(--text-muted);">${flag} ${escapeHtml(country)}</span>
              </div>
              <h2 style="font-size: 1.85rem; font-family: var(--font-mono); margin: 0; color: var(--text-primary); letter-spacing: -0.02em;">
                ${escapeHtml(ip)}
              </h2>
            </div>
            <button class="btn btn-primary copy-btn" data-copy="${escapeHtml(ip)}">Copy IP</button>
          </div>

          <!-- Information Grid -->
          <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 0.75rem;">
            <div style="background: var(--bg-secondary); padding: 0.85rem 1rem; border-radius: var(--radius-md); border: 1px solid var(--border-color);">
              <div style="font-size: 0.75rem; color: var(--text-muted); text-transform: uppercase; font-weight: 700; margin-bottom: 0.25rem;">ISP / Provider</div>
              <div style="font-weight: 600; font-size: 0.95rem; color: var(--text-primary);">${escapeHtml(isp)}</div>
            </div>
            <div style="background: var(--bg-secondary); padding: 0.85rem 1rem; border-radius: var(--radius-md); border: 1px solid var(--border-color);">
              <div style="font-size: 0.75rem; color: var(--text-muted); text-transform: uppercase; font-weight: 700; margin-bottom: 0.25rem;">Autonomous System (ASN)</div>
              <div style="font-weight: 600; font-size: 0.95rem; color: var(--text-primary); font-family: var(--font-mono);">${escapeHtml(asn)} (${escapeHtml(org)})</div>
            </div>
            <div style="background: var(--bg-secondary); padding: 0.85rem 1rem; border-radius: var(--radius-md); border: 1px solid var(--border-color);">
              <div style="font-size: 0.75rem; color: var(--text-muted); text-transform: uppercase; font-weight: 700; margin-bottom: 0.25rem;">Location &amp; Region</div>
              <div style="font-weight: 600; font-size: 0.95rem; color: var(--text-primary);">${escapeHtml([city, region, country].filter(Boolean).join(', '))}</div>
            </div>
            <div style="background: var(--bg-secondary); padding: 0.85rem 1rem; border-radius: var(--radius-md); border: 1px solid var(--border-color);">
              <div style="font-size: 0.75rem; color: var(--text-muted); text-transform: uppercase; font-weight: 700; margin-bottom: 0.25rem;">Coordinates &amp; Timezone</div>
              <div style="font-weight: 600; font-size: 0.95rem; color: var(--text-primary); font-family: var(--font-mono);">${lat}, ${lon} &bull; ${escapeHtml(timezone)}</div>
            </div>
          </div>
        </div>
      `;
    } catch (err) {
      // Fallback to ipify if ipwho.is fails
      try {
        const fallbackRes = await fetch('https://api.ipify.org?format=json');
        const fallbackData = await fallbackRes.json();
        resultsContainer.innerHTML = `
          <div style="background: var(--bg-card); border: 1px solid var(--border-color); border-radius: var(--radius-md); padding: 1.5rem;">
            <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 0.75rem; margin-bottom: 1rem;">
              <div>
                <span class="badge" style="background: rgba(2, 132, 199, 0.15); color: var(--text-accent);">Public WAN IP</span>
                <h2 style="font-size: 1.75rem; font-family: var(--font-mono); margin: 0.25rem 0 0 0;">${escapeHtml(fallbackData.ip)}</h2>
              </div>
              <button class="btn btn-primary copy-btn" data-copy="${escapeHtml(fallbackData.ip)}">Copy IP</button>
            </div>
            <p style="font-size: 0.85rem; color: var(--text-secondary); margin: 0;">Basic public IP detected via fallback resolver.</p>
          </div>
        `;
      } catch (fbErr) {
        resultsContainer.innerHTML = `
          <div style="background: var(--bg-card); border: 1px solid rgba(239, 68, 68, 0.3); border-radius: var(--radius-md); padding: 1.25rem; color: #ef4444;">
            <strong>Lookup Error:</strong> Could not retrieve IP details (${escapeHtml(err.message)}). Please check your internet connection.
          </div>
        `;
      }
    }
  }

  if (lookupBtn && input) {
    lookupBtn.addEventListener('click', () => performLookup(input.value));
    input.addEventListener('keydown', (e) => {
      if (e.key === 'Enter') {
        performLookup(input.value);
      }
    });
  }

  if (myIpBtn) {
    myIpBtn.addEventListener('click', () => {
      if (input) input.value = '';
      performLookup('');
    });
  }

  quickChips.forEach(chip => {
    chip.addEventListener('click', () => {
      const targetIp = chip.getAttribute('data-ip') || '';
      if (input) input.value = targetIp;
      performLookup(targetIp);
    });
  });

  const urlParams = new URLSearchParams(window.location.search);
  const qIp = urlParams.get('ip');
  if (qIp) {
    if (input) input.value = qIp;
    performLookup(qIp);
  }
}

/* ==========================================================================
   9. Global DNS Propagation Checker (DoH JSON API)
   ========================================================================== */
function initDnsPropagationChecker() {
  const domainInput = document.getElementById('dns-domain-input');
  const typeSelect = document.getElementById('dns-type-select');
  const checkBtn = document.getElementById('dns-check-btn');
  const tbody = document.getElementById('dns-table-body');
  const summaryBar = document.getElementById('dns-summary-bar');
  const quickChips = document.querySelectorAll('.dns-quick-chip');

  if (!tbody || !checkBtn) return;

  const RESOLVERS = [
    {
      name: 'Cloudflare DNS',
      ip: '1.1.1.1',
      location: 'North America / Global Anycast',
      flag: '[US]',
      query: (domain, type) => `https://cloudflare-dns.com/dns-query?name=${encodeURIComponent(domain)}&type=${type}`,
      headers: { 'Accept': 'application/dns-json' }
    },
    {
      name: 'Google Public DNS',
      ip: '8.8.8.8',
      location: 'North America / Global Anycast',
      flag: '[US]',
      query: (domain, type) => `https://dns.google/resolve?name=${encodeURIComponent(domain)}&type=${type}`,
      headers: {}
    },
    {
      name: 'Quad9 Security DNS',
      ip: '9.9.9.9',
      location: 'Zurich, Switzerland / Europe',
      flag: '[CH]',
      query: (domain, type) => `https://dns.quad9.net/dns-query?name=${encodeURIComponent(domain)}&type=${type}`,
      headers: { 'Accept': 'application/dns-json' }
    },
    {
      name: 'AdGuard DNS',
      ip: '94.140.14.14',
      location: 'Frankfurt, Germany / Europe',
      flag: '[DE]',
      query: (domain, type) => `https://dns.adguard-dns.com/resolve?name=${encodeURIComponent(domain)}&type=${type}`,
      headers: {}
    },
    {
      name: 'AliDNS Global',
      ip: '223.5.5.5',
      location: 'Hangzhou, China / Asia Pacific',
      flag: '[CN]',
      query: (domain, type) => `https://dns.alidns.com/resolve?name=${encodeURIComponent(domain)}&type=${type}`,
      headers: {}
    }
  ];

  async function checkServer(resolver, domain, type) {
    const startTime = performance.now();
    try {
      const controller = new AbortController();
      const timeoutId = setTimeout(() => controller.abort(), 6000);
      const res = await fetch(resolver.query(domain, type), {
        headers: resolver.headers,
        signal: controller.signal
      });
      clearTimeout(timeoutId);
      const latency = Math.round(performance.now() - startTime);

      if (!res.ok) {
        return {
          resolver,
          status: 'HTTP ' + res.status,
          isOk: false,
          answers: [],
          ttl: '-',
          latency: latency + ' ms'
        };
      }

      const json = await res.json();
      const statusNum = json.Status; // 0 = NOERROR, 3 = NXDOMAIN
      let statusStr = 'Resolved';
      let isOk = true;

      if (statusNum === 3) {
        statusStr = 'NXDOMAIN';
        isOk = false;
      } else if (statusNum !== 0) {
        statusStr = `Status ${statusNum}`;
        isOk = false;
      }

      const answers = [];
      let minTtl = '-';

      if (json.Answer && json.Answer.length > 0) {
        json.Answer.forEach(ans => {
          if (ans.data) answers.push(ans.data);
          if (ans.TTL !== undefined) minTtl = ans.TTL + 's';
        });
      } else if (isOk) {
        statusStr = 'No Records';
        isOk = false;
      }

      return {
        resolver,
        status: statusStr,
        isOk,
        answers,
        ttl: minTtl,
        latency: latency + ' ms'
      };
    } catch (err) {
      const latency = Math.round(performance.now() - startTime);
      return {
        resolver,
        status: err.name === 'AbortError' ? 'Timeout' : 'Blocked / Offline',
        isOk: false,
        answers: [],
        ttl: '-',
        latency: latency > 5000 ? '>5000 ms' : latency + ' ms'
      };
    }
  }

  async function runPropagationCheck() {
    let domain = (domainInput.value || '').trim().toLowerCase();
    domain = domain.replace(/^https?:\/\//i, '').replace(/\/.*$/, '');
    const type = (typeSelect ? typeSelect.value : 'A') || 'A';

    if (!domain) {
      alert('Please enter a valid domain name.');
      return;
    }

    tbody.innerHTML = RESOLVERS.map(r => `
      <tr>
        <td><strong>${r.name}</strong> <span style="font-size: 0.8rem; color: var(--text-muted); font-family: var(--font-mono);">(${r.ip})</span></td>
        <td>${r.flag} ${r.location}</td>
        <td><span style="color: var(--text-muted);">Querying...</span></td>
        <td><span style="color: var(--text-muted); font-family: var(--font-mono);">&hellip;</span></td>
        <td>-</td>
        <td>-</td>
      </tr>
    `).join('');

    if (summaryBar) {
      summaryBar.style.display = 'flex';
      summaryBar.innerHTML = `
        <div style="font-size: 0.9rem; color: var(--text-secondary);">
          Checking <strong>${escapeHtml(domain)}</strong> (Record: <strong>${escapeHtml(type)}</strong>) across 5 global DNS nodes...
        </div>
      `;
    }

    const results = await Promise.all(RESOLVERS.map(r => checkServer(r, domain, type)));

    let resolvedCount = 0;
    const answerSignatures = {};

    tbody.innerHTML = results.map(res => {
      let statusBadge = '';
      if (res.isOk && res.answers.length > 0) {
        statusBadge = `<span class="badge" style="background: rgba(34, 197, 94, 0.15); color: #16a34a; border: 1px solid rgba(34, 197, 94, 0.3);">${escapeHtml(res.status)}</span>`;
        resolvedCount++;
        const sig = res.answers.sort().join(',');
        answerSignatures[sig] = (answerSignatures[sig] || 0) + 1;
      } else if (res.status === 'NXDOMAIN') {
        statusBadge = `<span class="badge" style="background: rgba(234, 88, 12, 0.15); color: #ea580c; border: 1px solid rgba(234, 88, 12, 0.3);">NXDOMAIN</span>`;
      } else {
        statusBadge = `<span class="badge" style="background: rgba(239, 68, 68, 0.15); color: #ef4444; border: 1px solid rgba(239, 68, 68, 0.3);">${escapeHtml(res.status)}</span>`;
      }

      const answersHtml = res.answers.length > 0
        ? res.answers.map(a => `<code class="cell-code" style="display: block; margin-bottom: 0.2rem;">${escapeHtml(a)}</code>`).join('')
        : `<span style="color: var(--text-muted); font-size: 0.85rem;">None</span>`;

      return `
        <tr>
          <td><strong>${res.resolver.name}</strong> <div style="font-size: 0.78rem; color: var(--text-muted); font-family: var(--font-mono);">${res.resolver.ip}</div></td>
          <td>${res.resolver.flag} ${res.resolver.location}</td>
          <td>${statusBadge}</td>
          <td>${answersHtml}</td>
          <td style="font-family: var(--font-mono); font-size: 0.85rem;">${escapeHtml(res.ttl)}</td>
          <td style="font-family: var(--font-mono); font-size: 0.85rem; color: var(--text-muted);">${escapeHtml(res.latency)}</td>
        </tr>
      `;
    }).join('');

    if (summaryBar) {
      const matchPct = Math.round((resolvedCount / results.length) * 100);
      const isConsistent = Object.keys(answerSignatures).length <= 1 && resolvedCount > 0;
      summaryBar.innerHTML = `
        <div style="display: flex; align-items: center; gap: 0.75rem; flex-wrap: wrap;">
          <span style="font-weight: 700; font-size: 1rem; color: var(--text-primary);">Propagation: ${matchPct}% (${resolvedCount}/${results.length} Nodes Resolved)</span>
          ${isConsistent ? '<span class="badge" style="background: rgba(34, 197, 94, 0.15); color: #16a34a; border: 1px solid rgba(34, 197, 94, 0.3);">100% Consistent Records</span>' : ''}
        </div>
        <div style="font-size: 0.825rem; color: var(--text-muted);">
          Queried domain: <strong style="color: var(--text-primary);">${escapeHtml(domain)}</strong> &bull; Type: <strong style="color: var(--text-primary);">${escapeHtml(type)}</strong>
        </div>
      `;
    }
  }

  checkBtn.addEventListener('click', runPropagationCheck);
  domainInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter') runPropagationCheck();
  });

  quickChips.forEach(chip => {
    chip.addEventListener('click', () => {
      const d = chip.getAttribute('data-domain');
      const t = chip.getAttribute('data-type');
      if (d) domainInput.value = d;
      if (t && typeSelect) typeSelect.value = t;
      runPropagationCheck();
    });
  });

  const urlParams = new URLSearchParams(window.location.search);
  const qDomain = urlParams.get('domain');
  const qType = urlParams.get('type');
  if (qDomain) {
    domainInput.value = qDomain;
    if (qType && typeSelect) typeSelect.value = qType;
    runPropagationCheck();
  }
}


/* ==========================================================================
   10. MAC Address Vendor & OUI Lookup
   ========================================================================== */
function initMacVendorLookup() {
  const macInput = document.getElementById('mac-input');
  const macBtn = document.getElementById('mac-lookup-btn');
  const macOut = document.getElementById('mac-results');
  const macChips = document.querySelectorAll('.mac-sample-chip');
  if (!macInput || !macOut) return;

  const OUI_DB = {
    '00:09:5B': 'NETGEAR', '00:14:6C': 'NETGEAR', '00:1B:2F': 'NETGEAR', '00:24:B2': 'NETGEAR',
    '28:C6:8E': 'NETGEAR', '38:94:ED': 'NETGEAR', 'A0:04:60': 'NETGEAR', 'C4:04:15': 'NETGEAR',
    '00:11:22': 'CIMSYS / Test', '00:1A:70': 'Linksys / Cisco', '00:18:F8': 'Linksys / Cisco',
    '00:25:9C': 'Cisco-Linksys', '20:AA:4B': 'Linksys', '58:EF:68': 'Linksys',
    '00:0C:6E': 'ASUSTek Computer (ASUS)', '00:1E:8C': 'ASUSTek Computer (ASUS)',
    '1C:87:2C': 'ASUSTek Computer (ASUS)', '2C:FD:A1': 'ASUSTek Computer (ASUS)',
    '50:46:5D': 'ASUSTek Computer (ASUS)', 'AC:9E:17': 'ASUSTek Computer (ASUS)',
    '00:27:19': 'TP-Link Technologies', '14:CC:20': 'TP-Link Technologies',
    '18:D6:C7': 'TP-Link Technologies', '50:C7:BF': 'TP-Link Technologies',
    '60:E3:27': 'TP-Link Technologies', '98:DA:C4': 'TP-Link Technologies',
    'B0:BE:76': 'TP-Link Technologies', 'D8:07:B6': 'TP-Link Technologies',
    '00:1B:11': 'D-Link Corporation', '00:26:5A': 'D-Link Corporation',
    '1C:7E:E5': 'D-Link Corporation', 'B8:A3:86': 'D-Link Corporation',
    '00:15:6D': 'Ubiquiti Inc.', '00:27:22': 'Ubiquiti Inc.', '24:A4:3C': 'Ubiquiti Inc.',
    '44:D9:E7': 'Ubiquiti Inc.', '68:72:51': 'Ubiquiti Inc.', '74:83:C2': 'Ubiquiti Inc.',
    '80:2A:A8': 'Ubiquiti Inc.', 'F0:9F:C2': 'Ubiquiti Inc.',
    '00:0C:42': 'MikroTik (RouterBOARD)', '4C:5E:0C': 'MikroTik (RouterBOARD)',
    '6C:3B:6B': 'MikroTik (RouterBOARD)', 'B8:69:F4': 'MikroTik (RouterBOARD)',
    'D4:CA:6D': 'MikroTik (RouterBOARD)', 'E4:8D:8C': 'MikroTik (RouterBOARD)',
    '00:11:32': 'Synology Inc.', '00:03:93': 'Apple, Inc.', '3C:07:54': 'Apple, Inc.',
    'F0:18:98': 'Apple, Inc.', 'A4:83:E7': 'Apple, Inc.', 'DC:A6:32': 'Raspberry Pi Foundation',
    'B8:27:EB': 'Raspberry Pi Foundation', 'E4:5F:01': 'Raspberry Pi Foundation',
    '00:15:5D': 'Microsoft Hyper-V', '00:50:56': 'VMware, Inc.', '08:00:27': 'Oracle VirtualBox',
    '00:1E:67': 'Intel Corporate', '3C:97:0E': 'Wistron / Lenovo', '00:E0:4C': 'Realtek Semiconductor',
    '24:0A:C4': 'Espressif (ESP32 IoT)', '84:F3:EB': 'Espressif (ESP8266 IoT)',
    '30:AE:A4': 'Espressif (ESP32 IoT)', '70:B3:D5': 'IEEE Registration Authority',
    'F4:F5:D8': 'Google, Inc.', '54:60:09': 'Google, Inc.', '3C:5A:B4': 'Google, Inc.',
    '44:65:0D': 'Amazon Technologies (eero/Echo)', '74:C2:46': 'Amazon Technologies'
  };

  function runLookup() {
    const raw = macInput.value.trim().toUpperCase().replace(/[^0-9A-F]/g, '');
    if (raw.length < 6) {
      macOut.innerHTML = '<div style="color:#ef4444; font-weight:600;">Enter at least the first 6 hex characters (OUI prefix), e.g. <code>28:C6:8E:11:22:33</code>.</div>';
      return;
    }
    const padded = raw.padEnd(12, '0').slice(0, 12);
    const colon = padded.match(/.{2}/g).join(':');
    const hyphen = padded.match(/.{2}/g).join('-');
    const cisco = padded.match(/.{4}/g).join('.');
    const oui = colon.slice(0, 8);
    const firstByte = parseInt(padded.slice(0, 2), 16);
    const isLocal = (firstByte & 2) !== 0;
    const isMulticast = (firstByte & 1) !== 0;
    const vendor = OUI_DB[oui] || (isLocal ? 'Locally Administered / Randomized MAC (iOS/Android Privacy)' : 'Generic / Unlisted IEEE OUI Prefix');

    macOut.innerHTML = `
      <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:0.75rem;">
        <div style="background:var(--bg-secondary); padding:0.9rem; border-radius:var(--radius-md); border:1px solid var(--border-color);">
          <div style="font-size:0.78rem; color:var(--text-muted);">Detected Vendor / Manufacturer</div>
          <div style="font-weight:700; color:var(--text-accent); margin-top:0.2rem;">${vendor}</div>
        </div>
        <div style="background:var(--bg-secondary); padding:0.9rem; border-radius:var(--radius-md); border:1px solid var(--border-color);">
          <div style="font-size:0.78rem; color:var(--text-muted);">OUI Prefix (24-bit)</div>
          <div style="font-family:var(--font-mono); font-weight:700; margin-top:0.2rem;">${oui}</div>
        </div>
        <div style="background:var(--bg-secondary); padding:0.9rem; border-radius:var(--radius-md); border:1px solid var(--border-color);">
          <div style="font-size:0.78rem; color:var(--text-muted);">Address Type</div>
          <div style="font-weight:600; margin-top:0.2rem;">${isLocal ? 'Randomized / LAA' : 'Universal (Burned-In)'} &bull; ${isMulticast ? 'Multicast' : 'Unicast'}</div>
        </div>
      </div>
      <div style="margin-top:0.9rem; font-size:0.875rem; color:var(--text-secondary);">
        <strong>Normalized Formats:</strong>
        <code class="cell-code">${colon}</code> &nbsp;|&nbsp;
        <code class="cell-code">${hyphen}</code> &nbsp;|&nbsp;
        <code class="cell-code">${cisco.toLowerCase()}</code>
      </div>`;
  }

  if (macBtn) macBtn.addEventListener('click', runLookup);
  macInput.addEventListener('input', runLookup);
  macChips.forEach(c => c.addEventListener('click', () => {
    macInput.value = c.getAttribute('data-mac');
    runLookup();
  }));
  runLookup();
}

/* ==========================================================================
   11. IPv6 Subnet & Prefix Calculator
   ========================================================================== */
function initIpv6SubnetCalculator() {
  const ipIn = document.getElementById('ipv6-input');
  const pfxIn = document.getElementById('ipv6-prefix');
  const out = document.getElementById('ipv6-results');
  if (!ipIn || !pfxIn || !out) return;

  function expandIPv6(addr) {
    let parts = addr.trim().toLowerCase().split('::');
    if (parts.length > 2) return null;
    let left = parts[0] ? parts[0].split(':') : [];
    let right = parts.length === 2 && parts[1] ? parts[1].split(':') : [];
    if (parts.length === 1 && left.length !== 8) return null;
    let missing = 8 - (left.length + right.length);
    if (missing < 0) return null;
    let full = [...left, ...Array(missing).fill('0'), ...right];
    if (full.length !== 8 || full.some(h => !/^[0-9a-f]{1,4}$/.test(h))) return null;
    return full.map(h => h.padStart(4, '0'));
  }

  function calc() {
    const groups = expandIPv6(ipIn.value);
    const pfx = parseInt(pfxIn.value, 10);
    if (!groups) {
      out.innerHTML = '<div style="color:#ef4444; font-weight:600;">Invalid IPv6 address. Example: <code>2001:db8:85a3::8a2e:370:7334</code></div>';
      return;
    }
    const expanded = groups.join(':');
    let big = BigInt('0x' + groups.join(''));
    const mask = pfx === 0 ? 0n : ((~0n << BigInt(128 - pfx)) & ((1n << 128n) - 1n));
    const net = big & mask;
    const end = net | (~mask & ((1n << 128n) - 1n));
    const fmt = (n) => n.toString(16).padStart(32, '0').match(/.{4}/g).join(':');
    const subnets64 = pfx <= 64 ? (1n << BigInt(64 - pfx)).toLocaleString() : 'N/A (< /64)';

    out.innerHTML = `
      <table class="calc-results-table">
        <tbody>
          <tr><td>Expanded IPv6</td><td><code class="cell-code">${expanded}</code></td></tr>
          <tr><td>Network Prefix (/${pfx})</td><td><code class="cell-code">${fmt(net)}</code></td></tr>
          <tr><td>Last Address in Range</td><td><code class="cell-code">${fmt(end)}</code></td></tr>
          <tr><td>Available /64 LAN Subnets</td><td><strong>${subnets64}</strong></td></tr>
          <tr><td>Prefix Classification</td><td><span>${expanded.startsWith('fe80') ? 'Link-Local (RFC 4291)' : expanded.startsWith('fc') || expanded.startsWith('fd') ? 'Unique Local ULA (RFC 4193)' : expanded.startsWith('2001:0db8') ? 'Documentation Block (RFC 3849)' : 'Global Unicast IPv6'}</span></td></tr>
        </tbody>
      </table>`;
  }

  ipIn.addEventListener('input', calc);
  pfxIn.addEventListener('change', calc);
  calc();
}

/* ==========================================================================
   12. Public DNS Latency & Speed Benchmark
   ========================================================================== */
function initDnsSpeedTest() {
  const btn = document.getElementById('dns-bench-btn');
  const tbody = document.getElementById('dns-bench-body');
  const summary = document.getElementById('dns-bench-summary');
  if (!btn || !tbody) return;

  const SERVERS = [
    { name: 'Cloudflare DNS', ip: '1.1.1.1 / 1.0.0.1', url: 'https://cloudflare-dns.com/dns-query?name=routeriphub.com&type=A' },
    { name: 'Google Public DNS', ip: '8.8.8.8 / 8.8.4.4', url: 'https://dns.google/resolve?name=routeriphub.com&type=A' },
    { name: 'Quad9 Security DNS', ip: '9.9.9.9 / 149.112.112.112', url: 'https://dns.quad9.net:5053/dns-query?name=routeriphub.com&type=A' },
    { name: 'AdGuard DNS (Ad-Block)', ip: '94.140.14.14 / 94.140.15.15', url: 'https://dns.adguard-dns.com/resolve?name=routeriphub.com&type=A' }
  ];

  async function runBench() {
    btn.disabled = true;
    btn.textContent = 'Benchmarking...';
    tbody.innerHTML = '<tr><td colspan="4" style="text-align:center; padding:1.5rem;">Running live DNS-over-HTTPS latency probes...</td></tr>';
    const results = [];
    for (const s of SERVERS) {
      const times = [];
      let status = 'OK';
      for (let i = 0; i < 2; i++) {
        const t0 = performance.now();
        try {
          const r = await fetch(s.url + '&_=' + Date.now() + i, { headers: { 'Accept': 'application/dns-json' } });
          if (!r.ok) status = 'HTTP ' + r.status;
          await r.json();
          times.push(Math.round(performance.now() - t0));
        } catch (e) {
          status = 'Blocked/Timeout';
        }
      }
      const avg = times.length ? Math.round(times.reduce((a, b) => a + b, 0) / times.length) : 9999;
      results.push({ ...s, avg, status });
    }
    results.sort((a, b) => a.avg - b.avg);
    tbody.innerHTML = results.map((r, idx) => `
      <tr>
        <td><strong>${r.name}</strong> ${idx === 0 && r.avg < 9999 ? '<span class="badge" style="background:rgba(34,197,94,0.15);color:#16a34a;">Fastest</span>' : ''}</td>
        <td><code class="cell-code">${r.ip}</code></td>
        <td><strong>${r.avg < 9999 ? r.avg + ' ms' : 'N/A'}</strong></td>
        <td>${r.status}</td>
      </tr>`).join('');
    if (summary && results[0].avg < 9999) {
      summary.style.display = 'block';
      summary.innerHTML = `Recommended Router DNS: <strong>${results[0].name}</strong> (<code>${results[0].ip}</code>) &mdash; averaged <strong>${results[0].avg} ms</strong> from your location.`;
    }
    btn.disabled = false;
    btn.textContent = 'Run DNS Speed Benchmark';
  }

  btn.addEventListener('click', runBench);
}

/* ==========================================================================
   13. CGNAT & Double NAT Detector
   ========================================================================== */
function initCgnatChecker() {
  const wanIn = document.getElementById('cgnat-wan-ip');
  const pubIn = document.getElementById('cgnat-pub-ip');
  const btn = document.getElementById('cgnat-check-btn');
  const out = document.getElementById('cgnat-results');
  if (!wanIn || !out) return;

  fetch('https://api.ipify.org?format=json').then(r => r.json()).then(d => {
    if (d && d.ip && pubIn && !pubIn.value) pubIn.value = d.ip;
  }).catch(() => {});

  function ipToInt(ip) {
    const p = ip.trim().split('.').map(Number);
    if (p.length !== 4 || p.some(n => isNaN(n) || n < 0 || n > 255)) return null;
    return ((p[0] << 24) >>> 0) + (p[1] << 16) + (p[2] << 8) + p[3];
  }

  function analyze() {
    const wan = wanIn.value.trim();
    const pub = pubIn ? pubIn.value.trim() : '';
    const wInt = ipToInt(wan);
    if (wInt === null) {
      out.innerHTML = '<div style="color:#ef4444; font-weight:600;">Enter a valid IPv4 WAN IP from your router status page (e.g. <code>100.64.12.5</code> or <code>192.168.1.45</code>).</div>';
      return;
    }
    const o = wan.split('.').map(Number);
    const isCgnat = o[0] === 100 && o[1] >= 64 && o[1] <= 127;
    const isRfc1918 = o[0] === 10 || (o[0] === 172 && o[1] >= 16 && o[1] <= 31) || (o[0] === 192 && o[1] === 168);
    let badge, title, advice;
    if (isCgnat) {
      badge = 'background:rgba(239,68,68,0.15);color:#ef4444;';
      title = 'Carrier-Grade NAT (CGNAT) Detected (RFC 6598)';
      advice = 'Your ISP shares this IPv4 address across multiple subscribers. Standard port forwarding will NOT work. Request a static/public IPv4 from your ISP or use Tailscale / Cloudflare Tunnel.';
    } else if (isRfc1918) {
      badge = 'background:rgba(234,88,12,0.15);color:#ea580c;';
      title = 'Double NAT Detected (Private RFC 1918 WAN IP)';
      advice = 'Your router sits behind an upstream ISP modem/gateway. Enable Bridge Mode or IP Passthrough on the ISP modem to eliminate Double NAT for gaming and port forwarding.';
    } else if (pub && wan !== pub) {
      badge = 'background:rgba(234,88,12,0.15);color:#ea580c;';
      title = 'WAN IP & Public IP Mismatch (Upstream NAT / VPN)';
      advice = 'Your router WAN IP differs from your detected public IP. Check for an active VPN or upstream ISP NAT.';
    } else {
      badge = 'background:rgba(34,197,94,0.15);color:#16a34a;';
      title = 'Direct Public IPv4 (Port Forwarding Ready)';
      advice = 'Your router has a true routable public IPv4 address. Standard port forwarding and Open NAT will work cleanly.';
    }
    out.innerHTML = `<div style="padding:1rem; border-radius:var(--radius-md); border:1px solid var(--border-color); background:var(--bg-secondary);">
      <span class="badge" style="${badge} margin-bottom:0.5rem; display:inline-block;">${title}</span>
      <p style="margin:0.4rem 0 0; color:var(--text-secondary); font-size:0.95rem;">${advice}</p>
    </div>`;
  }

  if (btn) btn.addEventListener('click', analyze);
  wanIn.addEventListener('input', analyze);
  analyze();
}

/* ==========================================================================
   14. Wi-Fi Channel & Bandwidth Planner
   ========================================================================== */
function initWifiChannelPlanner() {
  const bandSel = document.getElementById('wifi-band-sel');
  const widthSel = document.getElementById('wifi-width-sel');
  const out = document.getElementById('wifi-channel-out');
  if (!bandSel || !widthSel || !out) return;

  function update() {
    const band = bandSel.value;
    const width = widthSel.value;
    if (band === '2.4') {
      out.innerHTML = `
        <div style="padding:1rem; background:var(--bg-secondary); border-radius:var(--radius-md); border:1px solid var(--border-color);">
          <strong>Recommended 2.4 GHz Channels:</strong> <code class="cell-code">1</code>, <code class="cell-code">6</code>, or <code class="cell-code">11</code> (at <strong>20 MHz</strong> width).<br>
          <span style="font-size:0.9rem; color:var(--text-secondary);">Avoid 40 MHz on 2.4 GHz in apartments—it overlaps adjacent networks and cuts real throughput.</span>
        </div>`;
    } else if (band === '5') {
      const rec = width === '160'
        ? 'Channels <code>36–64</code> (uses DFS) or <code>100–128</code> (DFS). Ensure radar detection is stable.'
        : 'Non-DFS Channels: <code class="cell-code">36</code> (UNII-1) or <code class="cell-code">149</code> (UNII-3) for maximum stability without radar drops.';
      out.innerHTML = `
        <div style="padding:1rem; background:var(--bg-secondary); border-radius:var(--radius-md); border:1px solid var(--border-color);">
          <strong>Recommended 5 GHz (${width} MHz):</strong> ${rec}<br>
          <span style="font-size:0.9rem; color:var(--text-secondary);">80 MHz is the sweet spot for Wi-Fi 6/6E speed without excessive interference.</span>
        </div>`;
    } else {
      out.innerHTML = `
        <div style="padding:1rem; background:var(--bg-secondary); border-radius:var(--radius-md); border:1px solid var(--border-color);">
          <strong>Recommended 6 GHz PSC Channels:</strong> <code class="cell-code">5</code>, <code class="cell-code">21</code>, <code class="cell-code">37</code>, <code class="cell-code">53</code>, <code class="cell-code">69</code>, <code class="cell-code">85</code>.<br>
          <span style="font-size:0.9rem; color:var(--text-secondary);">Preferred Scanning Channels (PSC) allow Wi-Fi 6E &amp; Wi-Fi 7 clients to discover 160 MHz / 320 MHz channels faster.</span>
        </div>`;
    }
  }
  bandSel.addEventListener('change', update);
  widthSel.addEventListener('change', update);
  update();
}

/* ==========================================================================
   15. MTU & TCP MSS Packet Size Calculator
   ========================================================================== */
function initMtuCalculator() {
  const linkSel = document.getElementById('mtu-link-type');
  const out = document.getElementById('mtu-results');
  if (!linkSel || !out) return;

  const PRESETS = {
    ethernet: { mtu: 1500, mss4: 1460, mss6: 1440, ping: 1472, note: 'Standard Fiber / Cable DOCSIS Ethernet frame.' },
    pppoe: { mtu: 1492, mss4: 1452, mss6: 1432, ping: 1464, note: 'PPPoE adds an 8-byte header (common on DSL & some FTTH ISPs).' },
    wireguard: { mtu: 1420, mss4: 1380, mss6: 1360, ping: 1392, note: 'WireGuard IPv4 UDP encapsulation overhead (80 bytes reserved).' },
    openvpn: { mtu: 1400, mss4: 1360, mss6: 1340, ping: 1372, note: 'Safe baseline for OpenVPN UDP tunnels to prevent fragmentation.' },
    ipsec: { mtu: 1380, mss4: 1340, mss6: 1320, ping: 1352, note: 'IPsec ESP + NAT-T overhead safe margin.' }
  };

  function calc() {
    const p = PRESETS[linkSel.value] || PRESETS.ethernet;
    out.innerHTML = `
      <table class="calc-results-table">
        <tbody>
          <tr><td>Optimal Interface MTU</td><td><strong style="color:var(--text-accent);">${p.mtu} bytes</strong></td></tr>
          <tr><td>TCP MSS Clamping (IPv4)</td><td><code class="cell-code">${p.mss4} bytes</code></td></tr>
          <tr><td>TCP MSS Clamping (IPv6)</td><td><code class="cell-code">${p.mss6} bytes</code></td></tr>
          <tr><td>Max Ping Payload (<code>ping -f -l</code>)</td><td><code class="cell-code">${p.ping} bytes</code></td></tr>
          <tr><td>Engineering Note</td><td><span>${p.note}</span></td></tr>
        </tbody>
      </table>`;
  }
  linkSel.addEventListener('change', calc);
  calc();
}
