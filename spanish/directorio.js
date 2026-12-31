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
