(() => {
  'use strict';
  const menu = document.querySelector('[data-menu]');
  const nav = document.querySelector('[data-navigation]');
  menu?.addEventListener('click', () => {
    const expanded = menu.getAttribute('aria-expanded') !== 'true';
    menu.setAttribute('aria-expanded', String(expanded));
    nav.classList.toggle('is-open', expanded);
  });
  nav?.addEventListener('click', (event) => {
    if (event.target.closest('a')) { nav.classList.remove('is-open'); menu?.setAttribute('aria-expanded', 'false'); }
  });
  const fold = text => text.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D').toLowerCase();
  const search = document.querySelector('[data-search]');
  const cards = [...document.querySelectorAll('[data-card]')];
  const reset = document.querySelector('[data-reset]');
  const filter = () => {
    const query = fold(search.value.trim());
    let visible = 0;
    cards.forEach(card => { const match = fold(card.dataset.search).includes(query); card.hidden = !match; if (match) visible++; });
    reset.hidden = !search.value;
    document.querySelector('[data-empty]').hidden = visible !== 0;
    document.querySelector('[data-search-status]').textContent = query ? `${visible} bộ phù hợp` : 'Hiển thị 6 bộ độc lập';
  };
  if (search) {
    search.value = new URLSearchParams(location.search).get('q') || '';
    search.addEventListener('input', filter);
    reset.addEventListener('click', () => { search.value = ''; filter(); search.focus(); });
    filter();
  }
  const dialog = document.querySelector('#lightbox');
  const image = document.querySelector('#lightbox-image');
  const title = document.querySelector('#lightbox-title');
  let zoom = 1, origin = null;
  const applyZoom = () => { image.style.transform = `scale(${zoom})`; document.querySelector('[data-zoom-level]').textContent = `${Math.round(zoom * 100)}%`; };
  const open = (src, caption, trigger) => {
    if (!dialog) return;
    origin = trigger || document.activeElement;
    image.src = src; image.alt = caption || 'Sơ đồ'; title.textContent = caption || 'Xem sơ đồ';
    document.querySelector('[data-original-image]').href = src;
    zoom = 1; applyZoom(); dialog.showModal();
  };
  document.addEventListener('click', event => {
    const trigger = event.target.closest('[data-image]');
    if (trigger) open(trigger.dataset.image, trigger.dataset.caption, trigger);
  });
  document.querySelector('[data-close]')?.addEventListener('click', () => dialog.close());
  dialog?.addEventListener('click', event => { if (event.target === dialog) dialog.close(); });
  dialog?.addEventListener('close', () => { image.removeAttribute('src'); origin?.focus(); });
  document.querySelector('[data-zoom-in]')?.addEventListener('click', () => { zoom = Math.min(zoom + .25, 3); applyZoom(); });
  document.querySelector('[data-zoom-out]')?.addEventListener('click', () => { zoom = Math.max(zoom - .25, .5); applyZoom(); });
  document.querySelector('[data-zoom-reset]')?.addEventListener('click', () => { zoom = 1; applyZoom(); });
  async function copyText(text, button) {
    const status = document.querySelector('[data-copy-status]');
    try {
      if (!navigator.clipboard?.writeText) throw new Error('Clipboard unavailable');
      await navigator.clipboard.writeText(text);
      const previous = button?.textContent;
      if (button) button.textContent = 'Đã sao chép';
      if (status) status.textContent = 'Đã sao chép câu lệnh.';
      setTimeout(() => { if (button) button.textContent = previous; }, 1800);
    } catch {
      if (status) status.textContent = 'Không thể sao chép tự động. Bạn có thể chọn và sao chép đoạn mã.';
    }
  }
  document.addEventListener('click', event => {
    const button = event.target.closest('[data-copy]');
    if (button) { const code = document.getElementById(button.dataset.copy); if (code) copyText(code.textContent, button); }
  });
  // Compatibility for the preserved BPMN reference material.
  window.openZoom = (src, caption) => open(src, caption, document.activeElement);
  window.copyPrompt = id => { const el = document.getElementById(id); if (el) copyText(el.innerText); };
  window.filterRules = () => {
    const query = fold(document.getElementById('ruleSearch')?.value || '');
    document.querySelectorAll('.rule-row').forEach(row => row.hidden = !fold(row.textContent).includes(query));
  };
  const legacy = ['triet-ly','cai-dat','cli','quy-tac-omg','chan-doan-bo-cuc','he-mau','thu-vien-vi-du','su-co'];
  if (document.body.dataset.page === 'home' && legacy.includes(location.hash.slice(1))) location.replace(`bpmn/handbook/${location.hash}`);
})();
