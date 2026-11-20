/* م. علاء الدين خليل — سلوك الموقع (JavaScript خالص بلا مكتبات) */
(() => {
  'use strict';
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

  /* الهيدر + العودة للأعلى + فقاعة واتساب */
  const header = $('.site-header'), toTop = $('.to-top'), bubble = $('.bubble');
  let tick = false;
  const onScroll = () => {
    const y = scrollY;
    header && header.classList.toggle('is-scrolled', y > 24);
    toTop && toTop.classList.toggle('show', y > 600);
    if (bubble && y > 80) bubble.classList.remove('show');
    tick = false;
  };
  addEventListener('scroll', () => { if (!tick) { tick = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();
  bubble && setTimeout(() => scrollY < 80 && bubble.classList.add('show'), 2500);
  toTop && toTop.addEventListener('click', e => { e.preventDefault(); scrollTo({ top: 0, behavior: calm ? 'auto' : 'smooth' }); });

  /* قائمة الهاتف */
  const btn = $('.menu-btn'), nav = $('#nav');
  if (btn && nav) {
    const set = o => { btn.setAttribute('aria-expanded', o); btn.setAttribute('aria-label', o ? 'إغلاق القائمة' : 'فتح القائمة'); nav.classList.toggle('open', o); };
    btn.addEventListener('click', () => set(btn.getAttribute('aria-expanded') !== 'true'));
    nav.addEventListener('click', e => e.target.closest('a') && set(false));
    addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('open')) { set(false); btn.focus(); } });
    matchMedia('(min-width: 761px)').addEventListener('change', () => set(false));
  }

  /* ظهور العناصر عند التمرير */
  const rv = $$('.reveal');
  if ('IntersectionObserver' in window && !calm) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .12, rootMargin: '0px 0px -40px 0px' });
    rv.forEach(el => io.observe(el));
  } else rv.forEach(el => el.classList.add('in'));

  /* تمييز رابط القسم الحالي */
  const links = $$('.nav-links a[href^="#"]');
  if (links.length && 'IntersectionObserver' in window) {
    const map = new Map(links.map(a => [a.getAttribute('href').slice(1), a]));
    const spy = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return;
      links.forEach(a => a.removeAttribute('aria-current'));
      const a = map.get(e.target.id); a && a.setAttribute('aria-current', 'true');
    }), { rootMargin: '-45% 0px -50% 0px' });
    map.forEach((_, id) => { const s = document.getElementById(id); s && spy.observe(s); });
  }

  /* مؤشر مخصص خفيف: للفأرة فقط ومع احترام تقليل الحركة */
  if (!calm && matchMedia('(hover: hover) and (pointer: fine)').matches) {
    const c = $('.cursor');
    if (c) {
      document.documentElement.classList.add('has-cursor');
      let x = 0, y = 0, cx = 0, cy = 0, raf = 0;
      const loop = () => { cx += (x - cx) * .22; cy += (y - cy) * .22; c.style.transform = `translate3d(${cx}px,${cy}px,0)`; raf = Math.abs(x - cx) + Math.abs(y - cy) > .1 ? requestAnimationFrame(loop) : 0; };
      addEventListener('pointermove', e => { if (!c.classList.contains('on')) { cx = x = e.clientX; cy = y = e.clientY; c.classList.add('on'); } x = e.clientX; y = e.clientY; raf || (raf = requestAnimationFrame(loop)); }, { passive: true });
      document.addEventListener('pointerover', e => c.classList.toggle('hover', !!e.target.closest('a,button,[role="tab"]')));
    }
  }

  /* معاينة الصور (dialog أصلي: يحبس التركيز ويغلق بـ Esc تلقائيًا) */
  const lb = $('#lightbox');
  let items = [], at = 0;
  const show = i => {
    at = (i + items.length) % items.length;
    const b = items[at], img = $('img', lb);
    img.src = b.dataset.full; img.alt = b.dataset.alt || '';
    $('.lb-cap', lb).textContent = b.dataset.alt || '';
    $('.lb-prev', lb).hidden = $('.lb-next', lb).hidden = items.length < 2;
  };
  if (lb) {
    $('.lb-close', lb).onclick = () => lb.close();
    $('.lb-prev', lb).onclick = () => show(at - 1);
    $('.lb-next', lb).onclick = () => show(at + 1);
    lb.addEventListener('click', e => { if (e.target === lb || e.target.classList.contains('lb-stage')) lb.close(); });
    lb.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') show(at + 1); if (e.key === 'ArrowRight') show(at - 1); });
    lb.addEventListener('close', () => $('img', lb).removeAttribute('src'));
  }
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-full]');
    if (!b) return;
    e.preventDefault();
    if (!lb || !lb.showModal) return open(b.dataset.full, '_blank', 'noopener');
    items = $$('[data-full]', b.closest('[data-scope]') || document);
    lb.showModal(); show(items.indexOf(b));
  });

  /* معرض الأعمال بالتبويبات (الصفحة الرئيسية) */
  const app = $('#works-app');
  if (app) {
    const grid = $('#works-grid'), list = $('[role="tablist"]', app);
    let data = null;
    const card = (w, i) => {
      const st = `style="--i:${Math.min(i, 8)}"`;
      if (w.type === 'video')
        return `<figure class="work pop" ${st}><video controls preload="none" playsinline poster="/${esc(w.poster)}" width="${w.w}" height="${w.h}" aria-label="${esc(w.alt)}"><source src="/${esc(w.src)}" type="video/mp4"></video></figure>`;
      const img = `<img src="/${esc(w.thumb)}" width="${w.w}" height="${w.h}" alt="${esc(w.alt)}" loading="lazy" decoding="async">`;
      if (w.link)
        return `<figure class="work pop" ${st}><a href="${esc(w.link)}" target="_blank" rel="noopener noreferrer">${img}<span class="sr-only"> (يفتح في نافذة جديدة)</span></a><figcaption aria-hidden="true">زيارة الموقع ↗</figcaption></figure>`;
      return `<figure class="work pop" ${st}><button type="button" data-full="/${esc(w.full)}" data-alt="${esc(w.alt)}" aria-label="تكبير: ${esc(w.alt)}">${img}</button><figcaption aria-hidden="true">${esc(w.alt)}</figcaption></figure>`;
    };
    const render = cat => { grid.innerHTML = data.works.filter(w => w.cat === cat).map(card).join(''); grid.setAttribute('aria-labelledby', 'tab-' + cat); };
    const pick = (t, focus) => { $$('[role="tab"]', list).forEach(x => { const on = x === t; x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1; }); focus && t.focus(); render(t.dataset.cat); };
    const load = () => data ? Promise.resolve() : fetch('/assets/data/works.json').then(r => r.json()).then(j => { data = j; });
    list.addEventListener('click', e => { const t = e.target.closest('[role="tab"]'); t && load().then(() => pick(t)); });
    list.addEventListener('keydown', e => {
      const tabs = $$('[role="tab"]', list), i = tabs.indexOf(document.activeElement);
      const k = { ArrowLeft: 1, ArrowRight: -1, Home: -i, End: tabs.length - 1 - i }[e.key];
      if (i < 0 || k === undefined) return;
      e.preventDefault(); load().then(() => pick(tabs[(i + k + tabs.length) % tabs.length], true));
    });
    'requestIdleCallback' in window ? requestIdleCallback(load, { timeout: 4000 }) : setTimeout(load, 2500);
  }
})();
