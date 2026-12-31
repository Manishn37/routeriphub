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
  if (document.documentElement.lang !== 'es') return;
  const theme = document.querySelector('.es-theme');
  theme.hidden = false;
  theme.addEventListener('click', () => {
    const el = document.documentElement;
    const value = el.dataset.theme === 'dark' ? 'light' : 'dark';
    el.dataset.theme = value;
    try { localStorage.setItem('theme', value); } catch {}
  });
  const copy = document.querySelector('[data-copy]');
  if (copy) {
    copy.hidden = false;
    copy.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(copy.dataset.copy);
        copy.textContent = 'IP copiada';
        setTimeout(() => { copy.textContent = 'Copiar IP'; }, 1800);
      } catch { window.prompt('Copia esta dirección IP', copy.dataset.copy); }
    });
  }
  const input = document.querySelector('#buscar-ip');
  if (!input) return;
  input.closest('label').hidden = false;
  const normalize = value => value.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim();
  const groups = Array.from(document.querySelectorAll('[data-grupo]'));
  const status = document.querySelector('#coincidencias');
  input.addEventListener('input', () => {
    const query = normalize(input.value);
    let count = 0;
    for (const group of groups) {
      const before = count;
      for (const item of group.querySelectorAll('li')) {
        item.hidden = !normalize(item.innerText || item.textContent).includes(query);
        if (!item.hidden) count++;
      }
      group.hidden = count === before;
    }
    status.textContent = count ? (count === 1 ? '1 guía' : count + ' guías') :
      'No encontramos esa dirección. Revisa la puerta de enlace o busca por marca.';
  });
})();
