(() => {
  'use strict';
  const actions = document.querySelector('[data-rh-actions]');
  if (actions) {
    const copy = actions.querySelector('[data-rh-event="copy"]');
    if (copy) copy.hidden = false;
    const allowed = new Set(['open', 'copy', 'app', 'gateway']);
    actions.addEventListener('click', event => {
      const el = event.target.closest('[data-rh-event]');
      if (!el || !allowed.has(el.dataset.rhEvent)) return;
      // Only an attempt. Never collect a target, credentials, address or search text.
      if (window.isProdDomain === true && window.isBotOrHeadless === false && Array.isArray(window.dataLayer)) {
        window.dataLayer.push({event: 'router_' + el.dataset.rhEvent});
      }
    });
  }
  const controls = document.getElementById('deco-controls');
  if (!controls) return;
  const input = document.getElementById('deco-search');
  const status = document.getElementById('deco-results');
  const chips = Array.from(controls.querySelectorAll('[data-filter]'));
  const cards = Array.from(document.querySelectorAll('[data-topic]'));
  const clean = value => value.toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  const index = cards.map(el => clean('TP-Link Deco ' + el.textContent + ' ' + el.dataset.terms));
  let selected = 'all';
  function update() {
    const words = clean(input.value).split(/\s+/);
    let count = 0;
    cards.forEach((card, i) => {
      card.hidden = (selected !== 'all' && selected !== card.dataset.topic) ||
        !words.every(word => index[i].includes(word));
      if (!card.hidden) count++;
    });
    chips.forEach(chip => chip.setAttribute('aria-pressed', String(chip.dataset.filter === selected)));
    status.textContent = count ? count + (count === 1 ? ' guide' : ' guides') + ' shown' :
      'No matching guides. Clear the filters or try a shorter phrase.';
  }
  chips.forEach(chip => chip.addEventListener('click', () => {
    selected = chip.dataset.filter;
    update();
  }));
  input.addEventListener('input', update);
  document.getElementById('deco-clear').addEventListener('click', () => {
    selected = 'all';
    input.value = '';
    update();
    input.focus();
  });
  update();
  controls.hidden = false;
})();
