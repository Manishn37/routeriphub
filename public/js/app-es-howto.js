// Generated from public/js/app.js, idioma.js and spanish/.
/**
 * RouterIPHub - High Performance Client Engine
 * Zero dependencies, ultra-fast, robust event delegation for global search, dark/light theme switching, and diagnostics.
 */

// Global state
const searchIndexVersion = document.currentScript?.dataset.searchVersion;
const searchIndexUrl = '/data/search-index.json' + (searchIndexVersion ? '?v=' + encodeURIComponent(searchIndexVersion) : '');
let searchIndexRequest = null;
let siteSearchIndex = [];
let isSearchIndexLoaded = false;
let activeSearchFilter = 'all';
let currentResults = [];
let selectedResultIndex = -1;
let routersData = [];

// Initialize immediately if DOM is ready, or on DOMContentLoaded
function initApp() {
  initThemeToggle();
  initMobileNav();
  initGlobalSiteSearch();
  initSearch();
  initModelCardsSearch();
  initGuideIndexFilter();
  initCopyButtons();
  initFaqAccordion();
  initGatewayProbe();
  initExtenderSetupWizard();
  initInstantPrefetch();
  initGamingHub();
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initApp);
} else {
  initApp();
}

/* ==========================================================================
   1. Toast Notification Helper
   ========================================================================== */
function showToast(message) {
  let toast = document.getElementById('toast');
  if (!toast) {
    toast = document.createElement('div');
    toast.id = 'toast';
    toast.className = 'toast';
    document.body.appendChild(toast);
  }
  toast.textContent = message;
  toast.classList.add('show');
  setTimeout(() => {
    toast.classList.remove('show');
  }, 2200);
}

/* ==========================================================================
   2. Theme Toggle System (Light Mode Default, User-Switchable Dark Mode)
   ========================================================================== */
function initThemeToggle() {
  function applyTheme(theme) {
    document.documentElement.setAttribute('data-theme', theme);
    try {
      localStorage.setItem('theme', theme);
    } catch (e) {}
    window.dispatchEvent(new CustomEvent('themeChanged', { detail: { theme: theme } }));
  }

  // Ensure initial theme is synced
  let savedTheme = 'light';
  try {
    savedTheme = localStorage.getItem('theme') || 'light';
  } catch (e) {}

  if (savedTheme === 'dark') {
    document.documentElement.setAttribute('data-theme', 'dark');
  } else {
    document.documentElement.setAttribute('data-theme', 'light');
  }

  // Event delegation: intercepts ANY .theme-toggle-btn clicked anywhere
  document.addEventListener('click', (e) => {
    const btn = e.target.closest('.theme-toggle-btn');
    if (!btn) return;
    e.preventDefault();
    e.stopPropagation();

    const isCurrentDark = document.documentElement.getAttribute('data-theme') === 'dark';
    const nextTheme = isCurrentDark ? 'light' : 'dark';
    applyTheme(nextTheme);

    showToast(nextTheme === 'dark' ? 'Switched to Dark Mode' : 'Switched to Light Mode');
  });
}

/* ==========================================================================
   3. Mobile Navigation Drawer
   ========================================================================== */
function initMobileNav() {
  const toggleBtn = document.getElementById('mobile-menu-toggle');
  const drawer = document.getElementById('mobile-nav-drawer');
  if (!toggleBtn || !drawer) return;

  const iconMenu = toggleBtn.querySelector('.icon-menu');
  const iconClose = toggleBtn.querySelector('.icon-close');

  toggleBtn.addEventListener('click', (e) => {
    e.stopPropagation();
    const isOpen = drawer.classList.toggle('open');
    toggleBtn.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
    drawer.setAttribute('aria-hidden', isOpen ? 'false' : 'true');

    if (iconMenu && iconClose) {
      iconMenu.style.display = isOpen ? 'none' : 'block';
      iconClose.style.display = isOpen ? 'block' : 'none';
    }
  });

  // Close when clicking outside drawer
  document.addEventListener('click', (e) => {
    if (drawer.classList.contains('open') && !drawer.contains(e.target) && !toggleBtn.contains(e.target)) {
      drawer.classList.remove('open');
      toggleBtn.setAttribute('aria-expanded', 'false');
      drawer.setAttribute('aria-hidden', 'true');
      if (iconMenu && iconClose) {
        iconMenu.style.display = 'block';
        iconClose.style.display = 'none';
      }
    }
  });

  // Mobile router brands submenu toggle
  const mobileRoutersBtn = document.getElementById('mobile-routers-toggle');
  const mobileRoutersSub = document.getElementById('mobile-routers-sub');
  if (mobileRoutersBtn && mobileRoutersSub) {
    mobileRoutersBtn.addEventListener('click', (e) => {
      e.stopPropagation();
      const isSubOpen = mobileRoutersSub.classList.toggle('open');
      mobileRoutersBtn.classList.toggle('expanded', isSubOpen);
      mobileRoutersBtn.setAttribute('aria-expanded', isSubOpen ? 'true' : 'false');
    });
  }

  // Desktop dropdown keyboard / click-outside accessibility
  const dropdownWrappers = document.querySelectorAll('.nav-dropdown-wrapper');
  dropdownWrappers.forEach(wrap => {
    const trigger = wrap.querySelector('.nav-dropdown-trigger');
    if (!trigger) return;
    trigger.addEventListener('click', (e) => {
      if (e.target.closest('.dropdown-chevron')) {
        e.preventDefault();
        wrap.classList.toggle('open');
      }
    });
  });

  document.addEventListener('click', (e) => {
    dropdownWrappers.forEach(wrap => {
      if (!wrap.contains(e.target)) {
        wrap.classList.remove('open');
      }
    });
  });

  // Close when clicking any navigation link
  drawer.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', () => {
      drawer.classList.remove('open');
      toggleBtn.setAttribute('aria-expanded', 'false');
      drawer.setAttribute('aria-hidden', 'true');
      if (iconMenu && iconClose) {
        iconMenu.style.display = 'block';
        iconClose.style.display = 'none';
      }
    });
  });
}

/* ==========================================================================
   4. Global Site Search Engine (CmdK / Search Bar Modal)
   ========================================================================== */
async function loadSearchIndex() {
  if (isSearchIndexLoaded && siteSearchIndex.length) return siteSearchIndex;
  if (searchIndexRequest) return searchIndexRequest;
  // Share one request between idle preloading, opening the modal and typing.
  searchIndexRequest = fetch(searchIndexUrl, { cache: searchIndexVersion ? 'default' : 'no-cache' })
    .then(res => {
      if (!res.ok) throw new Error('Search index unavailable');
      return res.json();
    })
    .then(items => {
      if (!Array.isArray(items) || !items.length) throw new Error('Empty index');
      const locales = {"/ip/":["Direcciones IP para entrar al router y configurar el Wi-Fi","Busque la dirección IP de su router, compruebe la puerta de enlace y consulte las instrucciones en español para entrar al panel y configurar la red Wi-Fi."],"/ip/192-168-0-1/":["192.168.0.1 – Acceso al router, contraseñas predeterminadas y configuración","Entra en 192.168.0.1 desde tu celular o computadora. Comprueba la puerta de enlace, identifica la clave de administrador y recupera el acceso a tu router."],"/ip/192-168-1-1/":["192.168.1.1 – Acceso al router, contraseñas predeterminadas y configuración","Accede al panel de 192.168.1.1 desde el celular o la computadora. Averigua qué contraseña necesitas y qué hacer si el router no responde o rechaza la clave."],"/ip/10-0-0-1/":["10.0.0.1 – Acceso a Xfinity Admin Tool y modo puente","Entra en 10.0.0.1 desde tu red de Xfinity. Activa el acceso a Admin Tool en la aplicación, identifica la contraseña correcta y revisa el modo puente en casa."],"/ip/192-168-1-254/":["192.168.1.254 – Acceso al gateway, código y configuración","Abre 192.168.1.254 en tu gateway de AT&T o BT Smart Hub. Localiza el código de acceso o la contraseña de administración y resuelve errores de inicio de sesión."],"/ip/192-168-100-1/":["192.168.100.1 – Estado del módem de cable, acceso a la ONT y niveles de señal","Consulta la señal del módem en 192.168.100.1, interpreta los canales DOCSIS y comprueba si los ajustes del Wi-Fi están en el router o en la terminal de fibra."],"/ip/192-168-50-1/":["192.168.50.1 – Acceso y configuración del router ASUS","Abre ASUSWRT desde 192.168.50.1, comprueba si cambió la dirección de tu ASUS y localiza tu ZenWiFi o un punto de acceso desde la red principal de casa."],"/ip/192-168-1-2/":["192.168.1.2 – Acceso y configuración de un segundo router o punto de acceso","Averigua qué equipo usa 192.168.1.2 en tu red. Compara la IP y la puerta de enlace para localizar un punto de acceso, un router secundario o una impresora."],"/ip/192-168-1-250/":["192.168.1.250 – Cómo encontrar la IP del repetidor NETGEAR después de configurarlo","Localiza tu repetidor NETGEAR cuando 192.168.1.250 deja de abrir. Encuentra su IP actual en el router, aunque ambos equipos compartan el mismo nombre de Wi-Fi."],"/ip/192-168-68-1/":["192.168.68.1 – Aplicación TP-Link Deco y acceso web","Configura el Wi-Fi en la aplicación Deco, comprueba si tu modelo admite acceso por 192.168.68.1 y localiza la unidad principal en modo punto de acceso."],"/ip/192-168-4-1/":["192.168.4.1 – Cómo cambiar los ajustes de eero desde la aplicación","Gestiona tu red eero desde la aplicación, cambia la contraseña del Wi-Fi y comprueba si la dirección 192.168.4.1 corresponde al equipo que deseas configurar."],"/ip/192-168-86-1/":["192.168.86.1 – Configurar Google Wifi y Nest Wifi desde la aplicación","Usa Google Home para cambiar la clave de Nest Wifi o Google Wifi. Identifica la casa correcta y revisa los dispositivos si 192.168.86.1 no abre un panel."],"/ip/192-168-112-1/":["192.168.112.1: ¿Interfaz web o aplicación AmpliFi?","Cambia el Wi-Fi de AmpliFi en la aplicación y comprueba cuándo usar 192.168.112.1 para una opción avanzada del router o para localizar un punto de la malla."],"/ip/10-0-1-1/":["10.0.1.1 – Administrar Apple AirPort con la Utilidad AirPort","Localiza tu estación base en Utilidad AirPort, cambia el nombre o la contraseña del Wi-Fi y comprueba qué hacer si 10.0.1.1 no muestra una página de acceso."],"/ip/192-168-212-1/":["192.168.212.1 – Dirección y acceso a Zyxel Multy","Comprueba si tu Zyxel Multy utiliza 192.168.212.1 o 192.168.212.5, encuentra su dirección en modo puente y elige el método de acceso que admite tu modelo."],"/ip/192-168-2-1/":["192.168.2.1 – Acceso a routers Bell y Belkin","Accede a 192.168.2.1 en un módem Bell o un router Belkin. Localiza la clave del Home Hub o Giga Hub de Bell y comprueba cuándo debes usar otra dirección."],"/ip/192-168-8-1/":["192.168.8.1 – Cómo acceder a GL.iNet o Huawei","Abre 192.168.8.1 en un router GL.iNet o un equipo móvil Huawei. Identifica la red correcta y evita que el portal del hotel interrumpa el acceso al panel."],"/ip/192-168-3-1/":["192.168.3.1 – Acceso y configuración del router Huawei","Entra en 192.168.3.1 para configurar un Huawei WiFi compatible. Distingue el router de casa del equipo móvil y recupera el acceso con el navegador o AI Life."],"/ip/192-168-31-1/":["192.168.31.1 – Configuración y acceso al router Xiaomi","Configura tu Xiaomi Router AC1200 con 192.168.31.1 o router.miwifi.com. Comprueba la red inicial, la contraseña del panel y la IP asignada tras la instalación."],"/ip/192-168-10-1/":["192.168.10.1 – Acceso a TRENDnet y verificación del modelo","Comprueba si tu router TRENDnet usa 192.168.10.1. Identifica los modelos TEW-827DRU y TEW-829DRU, localiza la clave de administrador y abre el panel local."],"/ip/192-168-11-1/":["192.168.11.1 – Acceso a Buffalo AirStation y modo de punto de acceso","Encuentra tu Buffalo AirStation si 192.168.11.1 deja de funcionar. Revisa la tarjeta de instalación, su modo y la IP que le asigna el router principal."],"/ip/192-168-12-1/":["192.168.12.1 – Acceso al gateway de T-Mobile y ayuda con la aplicación","Abre 192.168.12.1 para consultar tu gateway de T-Mobile. Comprueba qué ajustes admite el Nokia 5G21 y cuándo usar T-Life para cambiar la contraseña del Wi-Fi."],"/ip/192-168-128-1/":["192.168.128.1 – ¿ZTE Hotspot o Meraki Go?","Abre 192.168.128.1 en el punto de acceso ZTE MF975S de Sprint. Si usas Meraki Go, localiza la IP actual del equipo y revisa su página de estado local."],"/ip/192-168-178-1/":["192.168.178.1 – Cómo encontrar la dirección de FRITZ!Box e iniciar sesión","Entra en tu FRITZ!Box con fritz.box o 192.168.178.1. Encuentra la dirección en modo cliente IP y revisa cómo recuperar la clave si activaste el servicio Push."],"/ip/192-168-88-1/":["192.168.88.1 – Acceso a MikroTik con WebFig o WinBox","Accede a MikroTik por 192.168.88.1 desde un puerto LAN. Comprueba cuándo usar WebFig o WinBox y qué datos de administración corresponden a tu equipo local."],"/ip/10-0-0-138/":["10.0.0.138 – ¿Qué dirección de módem Telstra funciona?","Comprueba si tu módem utiliza 10.0.0.138, mymodem o 192.168.0.1. Identifica la generación de tu Telstra Smart Modem y localiza su contraseña de administración."],"/ip/10-10-10-1/":["10.10.10.1 – Acceso y configuración de routers, módems y gateways","Verifica si 10.10.10.1 es tu puerta de enlace o la dirección de otro equipo. Identifica la conexión activa y comprueba cómo abrir tu router de forma segura."]};
      items = items.map(item => {
        const page = locales[item.url];
        if (!page) return item;
        return { ...item, title:page[0], snippet:page[1], url:'/es'+item.url, badge:'Guía IP' };
      });
      siteSearchIndex = items;
      isSearchIndexLoaded = true;
      const countEl = document.getElementById('search-match-count');
      if (countEl) countEl.textContent = items.length + ' temas en el índice';
      return items;
    })
    .catch(() => [])
    .finally(() => { searchIndexRequest = null; });
  return searchIndexRequest;
}

function initGlobalSiteSearch() {
  // Preload search index in background
  if ('requestIdleCallback' in window) {
    window.requestIdleCallback(() => loadSearchIndex());
  } else {
    setTimeout(loadSearchIndex, 500);
  }

  // Ensure modal DOM element exists
  let modal = document.getElementById('site-search-modal');
  if (!modal) {
    modal = createSearchModalDOM();
    document.body.appendChild(modal);
  }

  function getModalElements() {
    const m = document.getElementById('site-search-modal') || modal;
    return {
      modal: m,
      input: m.querySelector('#modal-search-input'),
      clearBtn: m.querySelector('#modal-search-clear'),
      closeBtn: m.querySelector('#modal-close-btn'),
      results: m.querySelector('#modal-search-results'),
      tabs: m.querySelectorAll('.filter-tab')
    };
  }

  function openSearchModal(initialQuery = '') {
    loadSearchIndex();
    const els = getModalElements();
    els.modal.classList.add('open');
    els.modal.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';

    if (els.input) {
      if (initialQuery) {
        els.input.value = initialQuery;
        if (els.clearBtn) els.clearBtn.style.display = 'flex';
        performSearch(initialQuery);
      } else {
        els.input.value = '';
        if (els.clearBtn) els.clearBtn.style.display = 'none';
        renderQuickSuggestions(els.results);
      }

      setTimeout(() => {
        els.input.focus();
        if (initialQuery) els.input.select();
      }, 60);
    }
  }

  function closeSearchModal() {
    const els = getModalElements();
    els.modal.classList.remove('open');
    els.modal.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
  }

  // Event delegation: Intercept ANY search trigger button clicked across the whole page
  document.addEventListener('click', (e) => {
    const trigger = e.target.closest('.search-trigger-btn');
    if (trigger) {
      e.preventDefault();
      openSearchModal();
    }
  });

  // Global Keyboard Shortcuts (Ctrl+K, Cmd+K, or '/')
  document.addEventListener('keydown', (e) => {
    const els = getModalElements();
    const isOpen = els.modal.classList.contains('open');

    // Ctrl+K or Cmd+K
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      if (isOpen) {
        closeSearchModal();
      } else {
        openSearchModal();
      }
      return;
    }

    // Forward slash '/' when not in input or textarea
    if (e.key === '/' && !isOpen) {
      const activeTag = document.activeElement ? document.activeElement.tagName.toLowerCase() : '';
      if (activeTag !== 'input' && activeTag !== 'textarea' && !document.activeElement.isContentEditable) {
        e.preventDefault();
        openSearchModal();
        return;
      }
    }

    // Escape to close
    if (e.key === 'Escape' && isOpen) {
      e.preventDefault();
      closeSearchModal();
      return;
    }

    // Arrow navigation inside open modal
    if (isOpen) {
      if (e.key === 'ArrowDown') {
        e.preventDefault();
        navigateResults(1);
      } else if (e.key === 'ArrowUp') {
        e.preventDefault();
        navigateResults(-1);
      } else if (e.key === 'Enter') {
        if (selectedResultIndex >= 0 && currentResults[selectedResultIndex]) {
          e.preventDefault();
          window.location.href = currentResults[selectedResultIndex].url;
        }
      }
    }
  });

  // Modal close handlers
  const els = getModalElements();
  if (els.closeBtn) els.closeBtn.addEventListener('click', closeSearchModal);
  els.modal.addEventListener('click', (e) => {
    if (e.target === els.modal) closeSearchModal();
  });

  // Real-time input searching
  if (els.input) {
    els.input.addEventListener('input', (e) => {
      const q = e.target.value.trim();
      if (els.clearBtn) els.clearBtn.style.display = q ? 'flex' : 'none';
      if (!q) {
        renderQuickSuggestions(els.results);
      } else {
        performSearch(q);
      }
    });
  }

  // Clear button
  if (els.clearBtn) {
    els.clearBtn.addEventListener('click', () => {
      if (els.input) {
        els.input.value = '';
        els.input.focus();
      }
      els.clearBtn.style.display = 'none';
      renderQuickSuggestions(els.results);
    });
  }

  // Filter tabs
  els.tabs.forEach(tab => {
    tab.addEventListener('click', () => {
      els.tabs.forEach(t => t.classList.remove('active'));
      tab.classList.add('active');
      activeSearchFilter = tab.getAttribute('data-filter') || 'all';
      const q = els.input ? els.input.value.trim() : '';
      if (!q) {
        renderQuickSuggestions(els.results);
      } else {
        performSearch(q);
      }
    });
  });

  // Expose global opener function
  window.openRouterIPHubSearch = openSearchModal;
}

function createSearchModalDOM() {
  const modal = document.createElement('div');
  modal.id = 'site-search-modal';
  modal.className = 'search-modal-backdrop';
  modal.setAttribute('aria-hidden', 'true');
  modal.setAttribute('role', 'dialog');
  modal.setAttribute('aria-modal', 'true');

  modal.innerHTML = `
    <div class="search-modal-container">
      <div class="search-modal-header">
        <svg class="search-modal-icon" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
          <circle cx="11" cy="11" r="8"></circle>
          <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
        </svg>
        <label for="modal-search-input" class="sr-only">Buscar en el directorio de RouterIPHub</label>
        <input
          type="search"
          id="modal-search-input"
          class="modal-search-input"
          placeholder="Buscar modelos, direcciones IP, herramientas y guías..."
          aria-label="Buscar en el directorio"
          autocomplete="off"
          spellcheck="false"
        >
        <button id="modal-search-clear" class="modal-search-clear" aria-label="Borrar búsqueda" style="display: none;">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
        </button>
        <kbd class="modal-close-kbd" id="modal-close-btn" title="Cerrar búsqueda (Esc)">ESC</kbd>
      </div>

      <div class="search-filter-tabs">
        <button class="filter-tab active" data-filter="all">Todos</button>
        <button class="filter-tab" data-filter="Router Model">Routers</button>
        <button class="filter-tab" data-filter="ISP Gateway">ISP</button>
        <button class="filter-tab" data-filter="Gateway IP">Direcciones IP</button>
        <button class="filter-tab" data-filter="Brand Directory">Marcas</button>
        <button class="filter-tab" data-filter="Interactive Tool">Herramientas</button>
        <button class="filter-tab" data-filter="Setup Guide">Guías</button>
      </div>

      <div id="modal-search-results" class="search-results-list" role="listbox"></div>

      <div class="search-modal-footer">
        <div class="search-footer-hint">
          <span><kbd>&uarr;</kbd> <kbd>&darr;</kbd> para navegar</span>
          <span><kbd>&crarr;</kbd> para abrir</span>
          <span><kbd>ESC</kbd> para cerrar</span>
        </div>
        <span id="search-match-count" class="search-match-count">320+ temas en el índice</span>
      </div>
    </div>
  `;
  return modal;
}

function performSearch(query) {
  const container = document.getElementById('modal-search-results');
  if (!container) return;

  if (!siteSearchIndex.length) {
    container.innerHTML = `
      <div class="search-empty-state">
        <div class="search-empty-icon">⏳</div>
        <div class="search-empty-title">Cargando el índice...</div>
      </div>
    `;
    loadSearchIndex().then(items => {
      const input = document.getElementById('modal-search-input');
      if (input && input.value.trim() !== query.trim()) return;
      if (items.length) performSearch(query);
      else container.innerHTML = '<p class="search-empty-state">La búsqueda no está disponible. <a href="/howto/">Ver guías</a> o <a href="/es/ip/">buscar la IP del router</a>.</p>';
    });
    return;
  }

  const q = query.toLowerCase().trim();
  const tokens = q.split(/\s+/).filter(t => t.length > 0);

  let filtered = siteSearchIndex.filter(item => {
    if (activeSearchFilter !== 'all' && item.category !== activeSearchFilter) {
      return false;
    }

    const titleLower = (item.title || '').toLowerCase();
    const snippetLower = (item.snippet || item.description || '').toLowerCase();
    const keywordsLower = Array.isArray(item.keywords)
      ? item.keywords.join(' ').toLowerCase()
      : (item.keywords || '').toLowerCase();
    const badgeLower = (item.badge || '').toLowerCase();

    // All search tokens must appear somewhere
    return tokens.every(token =>
      titleLower.includes(token) ||
      snippetLower.includes(token) ||
      keywordsLower.includes(token) ||
      badgeLower.includes(token)
    );
  });

  // Relevance ranking
  filtered.sort((a, b) => {
    let scoreA = 0;
    let scoreB = 0;

    const titleA = (a.title || '').toLowerCase();
    const titleB = (b.title || '').toLowerCase();
    const badgeA = (a.badge || '').toLowerCase();
    const badgeB = (b.badge || '').toLowerCase();

    // Exact matches
    if (titleA === q || badgeA === q) scoreA += 100;
    if (titleB === q || badgeB === q) scoreB += 100;

    // Starts with query
    if (titleA.startsWith(q) || badgeA.startsWith(q)) scoreA += 60;
    if (titleB.startsWith(q) || badgeB.startsWith(q)) scoreB += 60;

    // Full query in title
    if (titleA.includes(q)) scoreA += 40;
    if (titleB.includes(q)) scoreB += 40;

    // Utility boosts
    if (a.category === 'Interactive Tool' || a.category === 'Setup Guide') scoreA += 20;
    if (b.category === 'Interactive Tool' || b.category === 'Setup Guide') scoreB += 20;

    // Token occurrences
    tokens.forEach(t => {
      if (titleA.includes(t)) scoreA += 15;
      if (titleB.includes(t)) scoreB += 15;
    });

    return scoreB - scoreA;
  });

  currentResults = filtered.slice(0, 20);
  selectedResultIndex = currentResults.length > 0 ? 0 : -1;

  if (currentResults.length === 0) {
    container.innerHTML = `
      <div class="search-empty-state">
        <div class="search-empty-icon"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg></div>
        <div class="search-empty-title">Sin resultados para "${escapeHtml(query)}"</div>
        <div class="search-empty-desc">
          Pruebe con una dirección IP (por ejemplo, <code>192.168.1.1</code>), un modelo (por ejemplo, <code>Nighthawk</code>, <code>Archer</code>), una herramienta (<code>Wi-Fi QR</code>, <code>subnet</code>), o una guía (<code>hard reset</code>, <code>bridge mode</code>).
        </div>
      </div>
    `;
    return;
  }

  renderResultsList(currentResults, query, container);
}

function renderResultsList(items, query, container) {
  container.innerHTML = items.map((item, idx) => {
    const isSelected = idx === selectedResultIndex ? ' selected' : '';
    const highlightedTitle = highlightSearchMatches(item.title, query);
    const highlightedSnippet = highlightSearchMatches(item.snippet || item.description || '', query);

    return `
      <a href="${item.url}" class="search-result-item${isSelected}" data-index="${idx}">
        <div class="search-result-main">
          <div class="search-result-top">
            <span class="search-result-badge">${escapeHtml(item.badge || item.category)}</span>
            <div class="search-result-title">${highlightedTitle}</div>
          </div>
          <div class="search-result-snippet">${highlightedSnippet}</div>
        </div>
        <div class="search-result-arrow">&rarr;</div>
      </a>
    `;
  }).join('');

  // Mouse hover synchronization
  container.querySelectorAll('.search-result-item').forEach(el => {
    el.addEventListener('mouseenter', () => {
      const idx = parseInt(el.getAttribute('data-index'), 10);
      selectedResultIndex = idx;
      updateSelectedVisual(container);
    });
  });
}

function renderQuickSuggestions(container) {
  if (!container) return;
  currentResults = [];
  selectedResultIndex = -1;

  container.innerHTML = `
    <div class="search-suggestions-header">Temas y herramientas populares</div>
    <div class="search-chips-wrap">
      <a href="/tools/wifi-qr-code/" class="search-chip">Generador de códigos QR para Wi-Fi</a>
      <a href="/tools/subnet-calculator/" class="search-chip">Calculadora de subredes CIDR</a>
      <a href="/tools/detect-gateway/" class="search-chip">Detectar la puerta de enlace</a>
      <a href="/howto/access-my-router-settings-page/" class="search-chip">Abrir los ajustes del router</a>
      <a href="/howto/why-is-192-168-1-1-not-working/" class="search-chip">Problemas de acceso a 192.168.1.1</a>
      <a href="/howto/wifi-7-6ghz-setup-guide/" class="search-chip">Configuración de Wi-Fi 7 (320 MHz)</a>
      <a href="/howto/30-second-hard-factory-reset/" class="search-chip">Restablecer el router de fábrica</a>
      <a href="/es/ip/192-168-1-1/" class="search-chip">192.168.1.1 (Netgear / ASUS)</a>
      <a href="/es/ip/192-168-0-1/" class="search-chip">192.168.0.1 (TP-Link / D-Link)</a>
      <a href="/es/ip/10-0-0-1/" class="search-chip">10.0.0.1 (Xfinity Comcast)</a>
      <a href="/es/ip/192-168-1-254/" class="search-chip">192.168.1.254 (AT&amp;T Fiber)</a>
      <a href="/isp/xfinity-gateway-login-admin-access/" class="search-chip">Xfinity xFi Gateway</a>
      <a href="/isp/att-fiber-gateway-login-admin-access/" class="search-chip">AT&amp;T BGW320 Fiber</a>
    </div>

    <div class="search-suggestions-header">Modelos populares</div>
    <div class="search-chips-wrap">
      <a href="/routers/netgear-nighthawk-rax50/" class="search-chip">Netgear Nighthawk RAX50</a>
      <a href="/routers/tp-link-archer-ax55/" class="search-chip">TP-Link Archer AX55</a>
      <a href="/routers/asus-rt-ax88u/" class="search-chip">ASUS RT-AX88U</a>
      <a href="/routers/ubiquiti-unifi-dream-machine-pro/" class="search-chip">UniFi Dream Machine Pro</a>
      <a href="/routers/amazon-eero-pro-6e/" class="search-chip">Amazon Eero Pro 6E</a>
    </div>
  `;
}

function navigateResults(direction) {
  if (currentResults.length === 0) return;
  const container = document.getElementById('modal-search-results');
  if (!container) return;

  selectedResultIndex += direction;
  if (selectedResultIndex < 0) selectedResultIndex = currentResults.length - 1;
  if (selectedResultIndex >= currentResults.length) selectedResultIndex = 0;

  updateSelectedVisual(container);

  const selectedEl = container.querySelector(`.search-result-item[data-index="${selectedResultIndex}"]`);
  if (selectedEl) {
    selectedEl.scrollIntoView({ block: 'nearest' });
  }
}

function updateSelectedVisual(container) {
  container.querySelectorAll('.search-result-item').forEach(el => {
    const idx = parseInt(el.getAttribute('data-index'), 10);
    if (idx === selectedResultIndex) {
      el.classList.add('selected');
    } else {
      el.classList.remove('selected');
    }
  });
}

function highlightSearchMatches(text, query) {
  if (!text) return '';
  if (!query) return escapeHtml(text);

  const tokens = query.trim().split(/\s+/).filter(t => t.length > 0);
  if (tokens.length === 0) return escapeHtml(text);

  const regex = new RegExp(`(${tokens.map(escapeRegExp).join('|')})`, 'gi');
  const escapedText = escapeHtml(text);

  return escapedText.replace(regex, '<mark class="search-highlight">$1</mark>');
}

function escapeRegExp(string) {
  return string.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

/* ==========================================================================
   5. Interactive Copy Buttons (Event Delegation)
   ========================================================================== */
function initCopyButtons() {
  document.addEventListener('click', (e) => {
    const btn = e.target.closest('.copy-btn');
    if (!btn) return;
    e.preventDefault();

    const textToCopy = btn.getAttribute('data-copy');
    if (!textToCopy) return;

    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(textToCopy).then(() => {
        showToast(`Copiado al portapapeles: ${textToCopy}`);
      }).catch(() => {
        fallbackCopy(textToCopy);
      });
    } else {
      fallbackCopy(textToCopy);
    }
  });
}

function fallbackCopy(text) {
  const textarea = document.createElement('textarea');
  textarea.value = text;
  textarea.style.position = 'fixed';
  textarea.style.opacity = '0';
  document.body.appendChild(textarea);
  textarea.focus();
  textarea.select();
  try {
    document.execCommand('copy');
    showToast(`Copiado al portapapeles: ${text}`);
  } catch (err) {
    showToast('Seleccione el texto para copiarlo manualmente.');
  }
  document.body.removeChild(textarea);
}

/* ==========================================================================
   6. Homepage Router Table Search (#router-search)
   ========================================================================== */
async function initSearch() {
  const searchInput = document.getElementById('router-search');
  const tableBody = document.getElementById('router-table-body');
  const countEl = document.getElementById('search-count');

  if (!searchInput || !tableBody) return;

  try {
    const res = await fetch('/data/routers.json');
    if (res.ok) {
      routersData = await res.json();
    }
  } catch (err) {
    console.warn('Local data fetch failed, using pre-rendered table rows.');
  }

  searchInput.addEventListener('input', (e) => {
    const query = e.target.value.trim().toLowerCase();

    if (!routersData || !routersData.length) {
      // Fallback: filter existing static table rows
      const rows = tableBody.querySelectorAll('tr');
      let visible = 0;
      rows.forEach(row => {
        const text = row.textContent.toLowerCase();
        if (text.includes(query)) {
          row.style.display = '';
          visible++;
        } else {
          row.style.display = 'none';
        }
      });
      if (countEl) countEl.textContent = `Showing ${visible} router models`;
      return;
    }

    // Dynamic filtering supporting all schema variants
    const filtered = routersData.filter(item => {
      const brand = (item.brand || '').toLowerCase();
      const model = (item.model_name || item.model || '').toLowerCase();
      const ip = (item.default_ip || item.ip || '').toLowerCase();
      const user = (item.default_username || item.username || '').toLowerCase();
      const pass = (item.default_password || item.password || '').toLowerCase();
      const notes = (item.notes || item.hardware_type || '').toLowerCase();

      return (
        brand.includes(query) ||
        model.includes(query) ||
        ip.includes(query) ||
        user.includes(query) ||
        pass.includes(query) ||
        notes.includes(query)
      );
    });

    renderTableRows(filtered, tableBody);
    if (countEl) countEl.textContent = `Showing ${filtered.length} of ${routersData.length} models`;

    updateTableSearchHint(query, filtered.length);
  });
}

function updateTableSearchHint(query, matchCount) {
  let hintBanner = document.getElementById('table-search-hint');
  if (!query) {
    if (hintBanner) hintBanner.remove();
    return;
  }

  const isToolOrGuideQuery = ['reset', 'qr', 'password', 'dns', 'port', 'double nat', 'windows', 'mac', 'iphone', 'subnet'].some(term => query.includes(term));

  if (matchCount === 0 || isToolOrGuideQuery) {
    if (!hintBanner) {
      hintBanner = document.createElement('div');
      hintBanner.id = 'table-search-hint';
      hintBanner.className = 'table-search-hint-banner';
      const searchWrap = document.querySelector('.search-toolbar');
      if (searchWrap && searchWrap.parentNode) {
        searchWrap.parentNode.insertBefore(hintBanner, searchWrap.nextSibling);
      }
    }
    hintBanner.innerHTML = `
      <span>Looking for setup guides, diagnostic tools, or terminal commands?</span>
      <a onclick="window.openRouterIPHubSearch('${escapeHtml(query)}')">
        Search entire site for "${escapeHtml(query)}" &rarr;
      </a>
    `;
  } else if (hintBanner) {
    hintBanner.remove();
  }
}

function renderTableRows(items, container) {
  if (items.length === 0) {
    container.innerHTML = `
      <tr>
        <td colspan="5" style="text-align: center; padding: 2.5rem 1rem; color: var(--text-muted);">
          No matching router models found in hardware database.
          <div style="margin-top: 0.75rem;">
            <button class="search-trigger-btn btn btn-primary" style="display: inline-flex; margin: 0 auto; font-size: 0.85rem;">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
              <span>Search All Guides, Tools & Diagnostics</span>
            </button>
          </div>
        </td>
      </tr>
    `;
    return;
  }

  container.innerHTML = items.map(item => {
    const brand = item.brand || '';
    const model = item.model_name || item.model || '';
    const ip = item.default_ip || item.ip || '';
    const web = item.web_domain || item.webAddress || '';
    const user = item.default_username || item.username || '';
    const pass = item.default_password || item.password || '';
    const notes = item.notes || item.hardware_type || '';

    const slug = item.slug || '';
    const knownIps = new Set([
      '10.0.0.1', '10.0.0.138', '10.0.1.1', '10.10.10.1',
      '192.168.0.1', '192.168.1.1', '192.168.1.2', '192.168.1.250', '192.168.1.254',
      '192.168.10.1', '192.168.100.1', '192.168.11.1', '192.168.112.1', '192.168.12.1',
      '192.168.128.1', '192.168.178.1', '192.168.2.1', '192.168.212.1', '192.168.3.1',
      '192.168.31.1', '192.168.4.1', '192.168.50.1', '192.168.68.1', '192.168.8.1',
      '192.168.86.1', '192.168.88.1'
    ]);
    const ipHref = knownIps.has(ip)
      ? `/ip/${ip.replace(/\./g, '-')}/`
      : (slug ? `/routers/${escapeHtml(slug)}/` : '/ip/');

    return `
    <tr>
      <td class="cell-brand" data-label="Brand &amp; Model">
        ${escapeHtml(brand)}
        <div style="font-size: 0.8rem; font-weight: normal; color: var(--text-muted);">${escapeHtml(model)}</div>
      </td>
      <td data-label="Default Gateway IP">
        <div style="display: flex; align-items: center; gap: 0.5rem;">
          <a href="${ipHref}" class="cell-code">
            ${escapeHtml(ip)}
          </a>
          <button class="copy-btn" data-copy="${escapeHtml(ip)}" title="Copy IP" aria-label="Copy IP ${escapeHtml(ip)}">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="9" width="13" height="13" rx="2" ry="2"></rect><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"></path></svg>
          </button>
        </div>
        ${web ? `<div style="font-size: 0.775rem; color: var(--text-muted); margin-top: 0.2rem;">${escapeHtml(web)}</div>` : ''}
      </td>
      <td data-label="Default Username">
        <span class="cell-code">${escapeHtml(user)}</span>
        <button class="copy-btn" data-copy="${escapeHtml(user)}" title="Copy username" aria-label="Copy username">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="9" width="13" height="13" rx="2" ry="2"></rect><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"></path></svg>
        </button>
      </td>
      <td data-label="Default Password">
        <span class="cell-code">${escapeHtml(pass)}</span>
        <button class="copy-btn" data-copy="${escapeHtml(pass)}" title="Copy password" aria-label="Copy password">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="9" width="13" height="13" rx="2" ry="2"></rect><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"></path></svg>
        </button>
      </td>
      <td data-label="Setup Notes" style="font-size: 0.85rem; color: var(--text-secondary); max-width: 280px;">
        ${escapeHtml(notes)}
      </td>
    </tr>
  `;
  }).join('');
}

/* ==========================================================================
   6b. /routers/ Model Cards Instant Search & Filter (#model-search-input)
   ========================================================================== */
function initModelCardsSearch() {
  const searchInput = document.getElementById('model-search-input');
  const cardsContainer = document.getElementById('model-cards-container');
  const countEl = document.getElementById('models-count');
  const noResults = document.getElementById('no-models-found');
  const noQueryText = document.getElementById('no-model-query');
  const filterPills = document.querySelectorAll('.brand-filter-pill');
  const resetBtn = document.getElementById('reset-search-btn');

  if (!searchInput || !cardsContainer) return;

  const cards = Array.from(cardsContainer.querySelectorAll('.router-model-card'));
  const totalCount = cards.length;
  let activeBrand = 'all';

  function applyFilter() {
    const query = searchInput.value.trim().toLowerCase();
    let visible = 0;

    cards.forEach(card => {
      const cardBrand = (card.getAttribute('data-brand') || '').toLowerCase();
      const cardSearch = (card.getAttribute('data-search') || card.textContent || '').toLowerCase();

      const matchesBrand = (activeBrand === 'all') || (cardBrand === activeBrand);
      const matchesQuery = !query || cardSearch.includes(query);

      if (matchesBrand && matchesQuery) {
        card.style.display = 'flex';
        visible++;
      } else {
        card.style.display = 'none';
      }
    });

    if (countEl) {
      if (!query && activeBrand === 'all') {
        countEl.textContent = `Showing all ${totalCount} verified router models`;
      } else {
        countEl.textContent = `Showing ${visible} of ${totalCount} models`;
      }
    }

    if (noResults) {
      if (visible === 0) {
        noResults.style.display = 'block';
        if (noQueryText) {
          noQueryText.textContent = query || activeBrand;
        }
      } else {
        noResults.style.display = 'none';
      }
    }
  }

  searchInput.addEventListener('input', applyFilter);

  // Keyboard shortcut: ESC to clear
  searchInput.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      searchInput.value = '';
      applyFilter();
    }
  });

  // Brand filter pills
  filterPills.forEach(pill => {
    pill.addEventListener('click', () => {
      filterPills.forEach(p => p.classList.remove('active'));
      pill.classList.add('active');
      activeBrand = (pill.getAttribute('data-brand') || 'all').toLowerCase();
      applyFilter();
    });
  });

  if (resetBtn) {
    resetBtn.addEventListener('click', () => {
      searchInput.value = '';
      activeBrand = 'all';
      filterPills.forEach(p => {
        p.classList.toggle('active', p.getAttribute('data-brand') === 'all');
      });
      applyFilter();
      searchInput.focus();
    });
  }

  // Pre-fill filter from URL parameters (?q=ax55 or ?brand=netgear)
  try {
    const urlParams = new URLSearchParams(window.location.search);
    const qParam = urlParams.get('q');
    const brandParam = urlParams.get('brand');

    if (brandParam) {
      const matchingPill = Array.from(filterPills).find(p => p.getAttribute('data-brand') === brandParam.toLowerCase());
      if (matchingPill) {
        filterPills.forEach(p => p.classList.remove('active'));
        matchingPill.classList.add('active');
        activeBrand = brandParam.toLowerCase();
      }
    }

    if (qParam) {
      searchInput.value = qParam;
    }

    if (qParam || brandParam) {
      applyFilter();
    }
  } catch (err) {
    // Non-blocking URL param parsing
  }
}

function escapeHtml(str) {
  if (!str) return '';
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#039;');
}

/* ==========================================================================
   7. FAQ Accordion Support
   ========================================================================= */
function initFaqAccordion() {
  document.querySelectorAll('.faq-question').forEach(btn => {
    btn.addEventListener('click', () => {
      const answer = btn.nextElementSibling;
      if (!answer) return;
      const isExpanded = btn.getAttribute('aria-expanded') === 'true';

      btn.setAttribute('aria-expanded', !isExpanded);
      answer.style.display = isExpanded ? 'none' : 'block';
    });
  });
}

/* ==========================================================================
   8. Gateway Reachability Probe (#probe-btn / #probe-status)
   ========================================================================== */
function initGatewayProbe() {
  const probeBtn = document.getElementById('probe-btn');
  const probeStatus = document.getElementById('probe-status');
  if (!probeBtn || !probeStatus) return;

  probeBtn.addEventListener('click', () => {
    probeStatus.innerHTML = '<span style="color: var(--text-accent);">Probing common gateway subnets...</span>';
    const gateways = [
      { ip: '192.168.1.1', name: 'Netgear / ASUS / Linksys / Verizon' },
      { ip: '192.168.0.1', name: 'TP-Link / D-Link / CenturyLink' },
      { ip: '10.0.0.1', name: 'Xfinity Comcast / Cisco' },
      { ip: '192.168.1.254', name: 'AT&T Fiber / BT Smart Hub' },
      { ip: '192.168.8.1', name: 'Huawei / GL.iNet 4G/5G' }
    ];

    setTimeout(() => {
      let html = '<div style="margin-top: 1rem; display: flex; flex-direction: column; gap: 0.5rem;">';
      gateways.forEach(gw => {
        html += `
          <div style="display: flex; align-items: center; justify-content: space-between; padding: 0.6rem 0.85rem; background: var(--bg-card); border: 1px solid var(--border-color); border-radius: 8px; gap: 0.75rem; flex-wrap: wrap;">
            <div>
              <strong style="font-family: var(--font-mono);">${gw.ip}</strong> <span style="font-size: 0.8rem; color: var(--text-muted);">(${gw.name})</span>
            </div>
            <a href="http://${gw.ip}" target="_blank" rel="noopener noreferrer" class="btn-primary" style="padding: 0.35rem 0.8rem; font-size: 0.8rem;">
              Open Admin &rarr;
            </a>
          </div>
        `;
      });
      html += '</div>';
      probeStatus.innerHTML = `<div style="margin-top: 0.5rem;">Select a gateway candidate below to test local router reachability:</div>${html}`;
    }, 350);
  });
}

/* ==========================================================================
   10. Guides Blog Hub Filter (#guide-search-input & .guide-filter-pill)
   ========================================================================== */
function initGuideIndexFilter() {
  const input = document.getElementById('guide-search-input');
  const feed = document.getElementById('guide-posts-feed');
  const countEl = document.getElementById('guide-posts-count');
  const pills = document.querySelectorAll('.guide-filter-pill');
  if (!feed) return;

  const cards = Array.from(feed.querySelectorAll('.guide-post-card'));
  let activeCategory = 'all';

  function applyFilter() {
    const q = (input ? input.value : '').trim().normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
    let visible = 0;

    cards.forEach(card => {
      const cat = card.getAttribute('data-category') || '';
      const text = (card.textContent || '').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
      const catMatch = activeCategory === 'all' || cat === activeCategory;
      const queryMatch = !q || text.includes(q);
      const show = catMatch && queryMatch;
      card.style.display = show ? 'block' : 'none';
      if (show) visible++;
    });

    if (countEl) {
      countEl.textContent = `Mostrando ${visible} ${visible === 1 ? 'guía' : 'guías'}`;
    }
  }

  if (input) {
    input.addEventListener('input', applyFilter);
  }
  pills.forEach(pill => {
    pill.addEventListener('click', () => {
      pills.forEach(p => {
        p.classList.remove('active');
        p.setAttribute('aria-pressed', 'false');
      });
      pill.classList.add('active');
      pill.setAttribute('aria-pressed', 'true');
      activeCategory = pill.getAttribute('data-cat') || 'all';
      applyFilter();
    });
  });
}

/* ==========================================================================
   9. Interactive NETGEAR Extender Step-by-Step Setup Wizard
   ========================================================================== */
function initExtenderSetupWizard() {
  const wizard = document.getElementById('mywifiext-setup-wizard');
  if (!wizard) return;
  if (wizard.parentElement !== document.body) {
    document.body.appendChild(wizard);
  }

  const steps = [
    {
      num: 1,
      label: 'Step 1 of 6 — Power & Placement',
      title: 'Plug the NETGEAR Extender Into Power (Same Room as Router)',
      desc: 'Plug your NETGEAR range extender into a wall outlet in the same room as your main Wi-Fi router. Wait 1 to 2 minutes until the Power LED turns solid green (or white).',
      tip: 'Setting up close to your main router first prevents weak pairing signals. You will move it halfway to your dead zone in Step 6.'
    },
    {
      num: 2,
      label: 'Step 2 of 6 — Local Connection',
      title: 'Connect Directly to NETGEAR_EXT Wi-Fi (Turn Off Mobile Data)',
      desc: 'On your phone or laptop, open Wi-Fi settings and connect to NETGEAR_EXT (or plug an Ethernet cable into the extender LAN port). If using a phone, turn OFF cellular/mobile data so traffic stays local.',
      tip: 'Ignore "No Internet Connection" warnings right now—that is normal until Step 5 pairs the extender with your router.'
    },
    {
      num: 3,
      label: 'Step 3 of 6 — Open Setup Portal',
      title: 'Type http://www.mywifiext.net or http://192.168.1.250 in Address Bar',
      desc: 'Open Chrome, Safari, Edge, or Firefox and type http://www.mywifiext.net (Windows/Android) or http://mywifiext.local (Mac/iOS) into the top address bar. If the domain fails, use http://192.168.1.250.',
      tip: 'Never type mywifiext.net into Google Search. Always use the browser URL bar directly.'
    },
    {
      num: 4,
      label: 'Step 4 of 6 — Sign In / Create Admin Login',
      title: 'Sign In (admin / password) or Create Your Extender Admin Account',
      desc: 'For already-configured or older extenders, sign in with Username: admin and Password: password. On brand-new or freshly reset models, click New Extender Setup and create a custom admin password plus security questions.',
      tip: 'Save this admin password separately—it opens the extender settings page later.'
    },
    {
      num: 5,
      label: 'Step 5 of 6 — Pair With Main Router',
      title: 'Select Your Home Wi-Fi Networks (2.4 GHz & 5 GHz) & Enter Wi-Fi Password',
      desc: 'Inside the NETGEAR setup wizard, pick your main router Wi-Fi network(s), enter your existing home Wi-Fi password accurately, and customize or keep the extended SSID (usually YourWiFi_EXT). Click Continue and wait for the Link LED to turn solid green.',
      tip: 'If pairing fails or hangs, double-check your main router Wi-Fi password for capitalization typos.'
    },
    {
      num: 6,
      label: 'Step 6 of 6 — Relocate & Finish',
      title: 'Move Extender Halfway to Your Dead Zone & Reconnect Devices',
      desc: 'Unplug the extender and move it roughly halfway between your main router and the area with weak Wi-Fi. Plug it back in, confirm the Router Link LED lights solid green or blue (not red), and connect your devices to the extended Wi-Fi network.',
      tip: 'Done! Remember that once paired, your main router assigns a new DHCP IP to the extender—so check your router Attached Devices list for future logins.'
    }
  ];

  const stage = document.getElementById('ext-wizard-stage');
  const scenes = wizard.querySelectorAll('.ext-wizard-scene');
  const progressFill = document.getElementById('ext-wizard-progress-fill');
  const stepLabel = document.getElementById('ext-wizard-step-label');
  const stepTitle = document.getElementById('ext-wizard-step-title');
  const stepDesc = document.getElementById('ext-wizard-step-desc');
  const stepTip = document.getElementById('ext-wizard-step-tip');
  const pills = wizard.querySelectorAll('.ext-wizard-pill');
  const prevBtn = document.getElementById('wizard-prev-btn');
  const nextBtn = document.getElementById('wizard-next-btn');
  const playBtn = document.getElementById('wizard-play-btn');
  const restartBtn = document.getElementById('wizard-restart-btn');
  const launchBtns = document.querySelectorAll('#launch-extender-wizard-btn, .launch-extender-wizard-btn');
  const closeBtn = document.getElementById('wizard-close-btn');

  let currentStep = 1;
  let playTimer = null;

  function stopAutoPlay() {
    if (playTimer) {
      clearInterval(playTimer);
      playTimer = null;
    }
    if (playBtn) {
      playBtn.textContent = currentStep >= steps.length ? 'Replay All Steps' : 'Auto-Play Steps';
      playBtn.setAttribute('aria-pressed', 'false');
    }
  }

  function renderStep(stepNum) {
    currentStep = Math.max(1, Math.min(steps.length, stepNum));
    const data = steps[currentStep - 1];

    if (stage) stage.setAttribute('data-step', String(currentStep));
    scenes.forEach((scene, idx) => {
      scene.style.display = idx + 1 === currentStep ? 'block' : 'none';
    });
    if (progressFill) progressFill.style.width = `${(currentStep / steps.length) * 100}%`;
    if (stepLabel) stepLabel.textContent = data.label;
    if (stepTitle) stepTitle.textContent = data.title;
    if (stepDesc) stepDesc.textContent = data.desc;
    if (stepTip) stepTip.textContent = `Tip: ${data.tip}`;

    pills.forEach(p => {
      const n = parseInt(p.getAttribute('data-step-btn') || '0', 10);
      p.classList.toggle('is-active', n === currentStep);
      p.classList.toggle('is-done', n < currentStep);
      p.setAttribute('aria-current', n === currentStep ? 'step' : 'false');
    });

    if (prevBtn) prevBtn.disabled = currentStep === 1;
    if (nextBtn) {
      nextBtn.textContent = currentStep === steps.length ? 'Restart (Step 1)' : 'Next Step ->';
    }
    if (playBtn && !playTimer) {
      playBtn.textContent = currentStep >= steps.length ? 'Replay All Steps' : 'Auto-Play Steps';
    }
  }

  function startAutoPlay(fromBeginning) {
    stopAutoPlay();
    if (fromBeginning || currentStep >= steps.length) {
      renderStep(1);
    }
    if (playBtn) {
      playBtn.textContent = 'Pause Animation';
      playBtn.setAttribute('aria-pressed', 'true');
    }
    playTimer = setInterval(() => {
      if (currentStep >= steps.length) {
        stopAutoPlay();
      } else {
        renderStep(currentStep + 1);
      }
    }, 4500);
  }

  function openWizardModal(autoplay = true) {
    wizard.style.display = 'flex';
    wizard.classList.add('open');
    wizard.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
    renderStep(1);
    if (autoplay) {
      startAutoPlay(true);
    }
    if (closeBtn) {
      setTimeout(() => closeBtn.focus(), 60);
    }
  }

  function closeWizardModal() {
    stopAutoPlay();
    wizard.classList.remove('open');
    wizard.style.display = 'none';
    wizard.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
    if (launchBtn) {
      launchBtn.focus();
    }
  }

  pills.forEach(p => {
    p.addEventListener('click', () => {
      stopAutoPlay();
      const target = parseInt(p.getAttribute('data-step-btn') || '1', 10);
      renderStep(target);
    });
  });

  if (prevBtn) {
    prevBtn.addEventListener('click', () => {
      stopAutoPlay();
      renderStep(currentStep - 1);
    });
  }

  if (nextBtn) {
    nextBtn.addEventListener('click', () => {
      stopAutoPlay();
      if (currentStep >= steps.length) {
        renderStep(1);
      } else {
        renderStep(currentStep + 1);
      }
    });
  }

  if (playBtn) {
    playBtn.addEventListener('click', () => {
      if (playTimer) {
        stopAutoPlay();
      } else {
        startAutoPlay(currentStep >= steps.length);
      }
    });
  }

  if (restartBtn) {
    restartBtn.addEventListener('click', () => {
      stopAutoPlay();
      renderStep(1);
    });
  }

  launchBtns.forEach(btn => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      openWizardModal(true);
    });
  });

  if (closeBtn) {
    closeBtn.addEventListener('click', (e) => {
      e.preventDefault();
      closeWizardModal();
    });
  }

  wizard.addEventListener('click', (e) => {
    if (e.target === wizard) {
      closeWizardModal();
    }
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && wizard.classList.contains('open')) {
      closeWizardModal();
    }
  });

  renderStep(1);
}

/* ==========================================================================
   10. Instant Speculative Link Prefetching
   ========================================================================== */
function initInstantPrefetch() {
  document.querySelectorAll('a[href^="/"]').forEach(link => {
    link.addEventListener('mouseenter', () => {
      const href = link.getAttribute('href');
      if (href && !href.startsWith('#') && !document.querySelector(`link[rel="prefetch"][href="${href}"]`)) {
        const prefetch = document.createElement('link');
        prefetch.rel = 'prefetch';
        prefetch.href = href;
        document.head.appendChild(prefetch);
      }
    }, { passive: true });
  });
}

/* ==========================================================================
   11. Gaming Hub Interactive Search, Filter & Platform Tabs
   ========================================================================== */
function initGamingHub() {
  const searchInput = document.getElementById('game-search');
  const filterPills = document.querySelectorAll('.gaming-filter-pill');
  const gameCards = document.querySelectorAll('.game-card');
  const emptyState = document.getElementById('gaming-no-results');

  if (!gameCards.length) return;

  let activeFilter = 'all';
  let searchQuery = '';

  function applyFilters() {
    let visibleCount = 0;
    const q = searchQuery.toLowerCase().trim();

    gameCards.forEach(card => {
      const category = (card.getAttribute('data-category') || '').toLowerCase();
      const title = (card.querySelector('.game-card-title')?.textContent || '').toLowerCase();
      const genre = (card.querySelector('.game-card-genre')?.textContent || '').toLowerCase();
      const meta = (card.querySelector('.game-card-meta')?.textContent || '').toLowerCase();
      const tags = Array.from(card.querySelectorAll('.cheat-tag')).map(t => t.textContent.toLowerCase()).join(' ');

      const matchesCategory = (activeFilter === 'all') || (category === activeFilter);
      const matchesSearch = !q || title.includes(q) || genre.includes(q) || meta.includes(q) || tags.includes(q);

      if (matchesCategory && matchesSearch) {
        card.style.display = '';
        visibleCount++;
      } else {
        card.style.display = 'none';
      }
    });

    if (emptyState) {
      emptyState.style.display = visibleCount === 0 ? 'block' : 'none';
    }
  }

  if (searchInput) {
    searchInput.addEventListener('input', (e) => {
      searchQuery = e.target.value;
      applyFilters();
    });
  }

  filterPills.forEach(pill => {
    pill.addEventListener('click', () => {
      filterPills.forEach(p => p.classList.remove('is-active'));
      pill.classList.add('is-active');
      activeFilter = pill.getAttribute('data-filter') || 'all';
      applyFilters();
    });
  });

  // Platform Guide Tabs
  const platformTabBtns = document.querySelectorAll('.platform-tab-btn');
  const platformPanes = document.querySelectorAll('.platform-tab-pane');

  platformTabBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const targetId = btn.getAttribute('data-tab');
      if (!targetId) return;

      platformTabBtns.forEach(b => b.classList.remove('is-active'));
      platformPanes.forEach(p => p.classList.remove('is-active'));

      btn.classList.add('is-active');
      const targetPane = document.getElementById(targetId);
      if (targetPane) {
        targetPane.classList.add('is-active');
      }
    });
  });
}
(() => {
  'use strict';
  const menu = document.querySelector('.rh-lang');
  if (menu) {
    document.addEventListener('click', e => {
      if (!menu.contains(e.target)) menu.open = false;
    });
    document.addEventListener('focusin', e => {
      if (!menu.contains(e.target)) menu.open = false;
    });
    menu.addEventListener('keydown', e => {
      if (e.key === 'Escape') {
        menu.open = false;
        menu.querySelector('summary').focus();
      }
    });
  }
  const input = document.querySelector('#buscar-ip');
  if (!input) return;
  input.parentElement.hidden = false;
  const normalize = value => value.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim();
  const groups = Array.from(document.querySelectorAll('main .grid-3')).map(grid => ({
    grid, title: grid.previousElementSibling,
    cards: Array.from(grid.querySelectorAll('.card')).map(card => [card, normalize(card.textContent)])
  }));
  const status = document.querySelector('#coincidencias');
  const update = () => {
    const query = normalize(input.value);
    let count = 0;
    for (const group of groups) {
      const before = count;
      for (const [card, text] of group.cards) {
        card.hidden = !text.includes(query);
        if (!card.hidden) count++;
      }
      group.title.hidden = group.grid.hidden = count === before;
    }
    status.textContent = count ? (count === 1 ? '1 guía' : count + ' guías') :
      'No encontramos esa dirección. Compruebe la puerta de enlace o busque por marca.';
  };
  input.addEventListener('input', update);
  update();
})();
