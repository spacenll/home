/* SpaceNLL interactive home — vanilla JS, no external dependencies. */
(() => {
  'use strict';

  const $ = (selector, root = document) => root.querySelector(selector);
  const $$ = (selector, root = document) => Array.from(root.querySelectorAll(selector));
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const hoverPointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  const esc = value => String(value ?? '').replace(/[&<>"']/g, ch => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
  })[ch]);
  const asset = path => {
    if (!path) return '';
    return path.startsWith('/') || /^https?:\/\//i.test(path) ? path : `/${path}`;
  };

  const header = $('#site-header');
  const nav = $('#main-nav');
  const navToggle = $('.nav-toggle');
  const backTop = $('.back-top');
  const railFill = $('#scroll-rail-fill');
  const railDot = $('#scroll-rail-dot');

  /* Header and compact mobile navigation. */
  const setMenu = open => {
    if (!nav || !navToggle) return;
    nav.classList.toggle('is-open', open);
    navToggle.setAttribute('aria-expanded', String(open));
    navToggle.setAttribute('aria-label', open ? 'إغلاق القائمة' : 'فتح القائمة');
  };
  navToggle?.addEventListener('click', () => setMenu(navToggle.getAttribute('aria-expanded') !== 'true'));
  nav?.addEventListener('click', event => {
    if (event.target.closest('a')) setMenu(false);
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && nav?.classList.contains('is-open')) {
      setMenu(false);
      navToggle?.focus();
    }
  });
  window.matchMedia('(min-width: 801px)').addEventListener?.('change', () => setMenu(false));

  /* Scroll rail: the line fills gradually as the visitor travels through the page. */
  let scrollQueued = false;
  const updateScrollUI = () => {
    const maxScroll = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
    const progress = Math.min(1, Math.max(0, window.scrollY / maxScroll));
    if (railFill) railFill.style.height = `${progress * 100}%`;
    if (railDot) railDot.style.top = `${progress * 100}%`;
    header?.classList.toggle('is-scrolled', window.scrollY > 24);
    backTop?.classList.toggle('is-visible', window.scrollY > 600);
    scrollQueued = false;
  };
  window.addEventListener('scroll', () => {
    if (!scrollQueued) {
      scrollQueued = true;
      window.requestAnimationFrame(updateScrollUI);
    }
  }, { passive: true });
  window.addEventListener('resize', updateScrollUI, { passive: true });
  updateScrollUI();

  /* Kinetic typography: stagger individual words while preserving semantic text. */
  const wrapKineticWords = element => {
    if (!element || element.dataset.kineticReady === 'true') return;
    const accessibleText = element.textContent.replace(/\s+/g, ' ').trim();
    if (!accessibleText) return;
    element.dataset.kinetic = 'true';
    element.setAttribute('aria-label', accessibleText);
    const walker = document.createTreeWalker(element, NodeFilter.SHOW_TEXT);
    const textNodes = [];
    while (walker.nextNode()) {
      if (walker.currentNode.nodeValue.trim()) textNodes.push(walker.currentNode);
    }
    let wordIndex = 0;
    textNodes.forEach(textNode => {
      const parts = textNode.nodeValue.split(/(\s+)/);
      const fragment = document.createDocumentFragment();
      parts.forEach(part => {
        if (!part) return;
        if (/^\s+$/.test(part)) {
          fragment.appendChild(document.createTextNode(part));
          return;
        }
        const word = document.createElement('span');
        word.className = 'kinetic-word';
        word.style.setProperty('--word-order', wordIndex++);
        word.setAttribute('aria-hidden', 'true');
        word.textContent = part;
        fragment.appendChild(word);
      });
      textNode.parentNode.replaceChild(fragment, textNode);
    });
    element.dataset.kineticReady = 'true';
  };
  $$('.hero-copy h1,.section-heading h2,.contact-inner h2,.service-card h3,.journey-step h3').forEach(wrapKineticWords);

  /* Reveal presets make each content type enter with its own depth and direction. */
  const prepareRevealNodes = (root = document) => {
    const nodes = $$('[data-reveal]', root);
    nodes.forEach((node, index) => {
      node.style.setProperty('--reveal-delay', `${Math.min(index % 6, 5) * 82}ms`);
      if (node.dataset.motion) return;
      let motion = 'rise';
      if (node.classList.contains('hero-copy')) motion = 'from-right';
      else if (node.classList.contains('hero-visual')) motion = 'zoom';
      else if (node.classList.contains('section-heading') || node.classList.contains('contact-inner')) motion = 'soft';
      else if (node.classList.contains('service-card')) motion = 'depth';
      else if (node.classList.contains('project-card')) motion = 'zoom';
      else if (node.classList.contains('journey-step')) motion = 'step';
      else if (node.classList.contains('work-toolbar')) motion = 'from-left';
      node.dataset.motion = motion;
    });
    return nodes;
  };
  const revealNodes = prepareRevealNodes();
  if (!reduceMotion && 'IntersectionObserver' in window) {
    document.body.classList.add('motion-ready');
    const revealObserver = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-in');
          revealObserver.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -35px 0px' });
    revealNodes.forEach(node => revealObserver.observe(node));
  } else {
    revealNodes.forEach(node => node.classList.add('is-in'));
  }

  /* Subtle pointer-based 3D tilt. Disabled on touch devices and reduced motion. */
  const bindTilt = root => {
    if (!hoverPointer || reduceMotion) return;
    $$('[data-tilt]', root).forEach(card => {
      if (card.dataset.tiltBound === 'true') return;
      card.dataset.tiltBound = 'true';
      card.addEventListener('pointermove', event => {
        const rect = card.getBoundingClientRect();
        const x = (event.clientX - rect.left) / Math.max(1, rect.width);
        const y = (event.clientY - rect.top) / Math.max(1, rect.height);
        const rotateY = (x - 0.5) * 7;
        const rotateX = (0.5 - y) * 6;
        card.style.setProperty('--tilt-x', `${rotateX.toFixed(2)}deg`);
        card.style.setProperty('--tilt-y', `${rotateY.toFixed(2)}deg`);
        card.style.setProperty('--pointer-x', `${(x * 100).toFixed(1)}%`);
        card.style.setProperty('--pointer-y', `${(y * 100).toFixed(1)}%`);
      }, { passive: true });
      card.addEventListener('pointerleave', () => {
        card.style.setProperty('--tilt-x', '0deg');
        card.style.setProperty('--tilt-y', '0deg');
      });
    });
  };
  bindTilt(document);

  /* Active section in the navigation. */
  const navLinks = $$('.main-nav a[href^="#"]');
  if ('IntersectionObserver' in window && navLinks.length) {
    const linkById = new Map(navLinks.map(link => [link.getAttribute('href').slice(1), link]));
    const routeObserver = new IntersectionObserver(entries => {
      const visible = entries.filter(entry => entry.isIntersecting).sort((a, b) => b.intersectionRatio - a.intersectionRatio)[0];
      if (!visible) return;
      navLinks.forEach(link => link.removeAttribute('aria-current'));
      const activeLink = linkById.get(visible.target.id);
      activeLink?.setAttribute('aria-current', 'page');
      $$('[data-route]').forEach(section => section.classList.toggle('route-active', section === visible.target));
    }, { rootMargin: '-35% 0px -55% 0px', threshold: [0, 0.12, 0.25, 0.5] });
    $$('[data-route]').forEach(section => routeObserver.observe(section));
  }

  /* Portfolio: reads the original 68-piece catalogue and keeps its 10 categories. */
  const workGrid = $('#work-grid');
  const workTabs = $('.work-tabs');
  let workData = null;
  let activeCategory = 'websites';

  const imageCard = (work, index) => {
    const title = esc(work.alt || 'مشروع من المعرض');
    const thumb = esc(asset(work.thumb || work.full));
    const full = esc(asset(work.full || work.thumb));
    const link = work.link ? `<a href="${esc(work.link)}" target="_blank" rel="noopener noreferrer">زيارة المشروع ↗</a>` : '';
    return `<article class="project-card" data-reveal data-tilt style="--reveal-delay:${(index % 4) * 60}ms">
      <button class="project-open" type="button" data-full="${full}" data-alt="${title}" aria-label="تكبير: ${title}">
        <img src="${thumb}" alt="${title}" loading="lazy" decoding="async" width="${Number(work.w) || 720}" height="${Number(work.h) || 900}">
        <span class="open-project">معاينة <b>↗</b></span>
      </button>
      <div class="project-meta"><span>${title}</span>${link}</div>
    </article>`;
  };

  const videoCard = (work, index) => {
    const title = esc(work.alt || 'فيديو من المعرض');
    const source = esc(asset(work.src));
    const poster = work.poster ? ` poster="${esc(asset(work.poster))}"` : '';
    return `<article class="project-card" data-reveal style="--reveal-delay:${(index % 4) * 60}ms">
      <video class="project-video" controls preload="none" playsinline${poster} aria-label="${title}"><source src="${source}" type="video/mp4">متصفحك لا يدعم تشغيل الفيديو.</video>
      <div class="project-meta"><span>${title}</span><span>فيديو</span></div>
    </article>`;
  };

  const renderCategory = category => {
    if (!workData || !workGrid) return;
    activeCategory = category;
    const items = workData.works.filter(work => work.cat === category);
    workGrid.innerHTML = items.length
      ? items.map((work, index) => work.type === 'video' ? videoCard(work, index) : imageCard(work, index)).join('')
      : '<div class="project-empty">لا توجد أعمال في هذا القسم حالياً.</div>';
    workGrid.setAttribute('aria-labelledby', `tab-${category}`);
    workTabs?.querySelectorAll('[role="tab"]').forEach(tab => {
      const selected = tab.dataset.cat === category;
      tab.classList.toggle('is-active', selected);
      tab.setAttribute('aria-selected', String(selected));
      tab.tabIndex = selected ? 0 : -1;
    });
    const freshReveal = prepareRevealNodes(workGrid);
    workGrid.classList.remove('category-arrive');
    if (!reduceMotion) {
      void workGrid.offsetWidth;
      workGrid.classList.add('category-arrive');
    }
    if (!reduceMotion && 'IntersectionObserver' in window && document.body.classList.contains('motion-ready')) {
      const observer = new IntersectionObserver(entries => {
        entries.forEach(entry => {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-in');
            observer.unobserve(entry.target);
          }
        });
      }, { threshold: 0.08 });
      freshReveal.forEach(node => observer.observe(node));
    } else freshReveal.forEach(node => node.classList.add('is-in'));
    bindTilt(workGrid);
  };

  const loadWorkData = async () => {
    if (workData) return workData;
    const response = await fetch('/assets/data/works.json', { cache: 'force-cache' });
    if (!response.ok) throw new Error(`تعذر تحميل المعرض (${response.status})`);
    workData = await response.json();
    return workData;
  };

  workTabs?.addEventListener('click', async event => {
    const tab = event.target.closest('[role="tab"][data-cat]');
    if (!tab) return;
    try {
      await loadWorkData();
      renderCategory(tab.dataset.cat);
    } catch (error) {
      console.error(error);
    }
  });
  workTabs?.addEventListener('keydown', async event => {
    const keys = ['ArrowLeft', 'ArrowRight', 'Home', 'End'];
    if (!keys.includes(event.key)) return;
    const tabs = $$('[role="tab"]', workTabs);
    const current = tabs.indexOf(document.activeElement);
    if (current < 0) return;
    event.preventDefault();
    const rtlStep = event.key === 'ArrowLeft' ? 1 : event.key === 'ArrowRight' ? -1 : 0;
    const next = event.key === 'Home' ? 0 : event.key === 'End' ? tabs.length - 1 : (current + rtlStep + tabs.length) % tabs.length;
    try {
      await loadWorkData();
      renderCategory(tabs[next].dataset.cat);
      tabs[next].focus();
    } catch (error) {
      console.error(error);
    }
  });
  loadWorkData().then(() => renderCategory(activeCategory)).catch(error => {
    console.warn('Portfolio data fallback remains visible:', error);
  });

  /* One image viewer for the floating hero previews and every portfolio image. */
  const lightbox = $('#neo-lightbox');
  const lightboxImage = $('.lightbox-stage img', lightbox || document);
  const lightboxCaption = $('.lightbox-caption', lightbox || document);
  let lightboxItems = [];
  let lightboxIndex = 0;

  const showLightboxItem = index => {
    if (!lightboxItems.length || !lightboxImage) return;
    lightboxIndex = (index + lightboxItems.length) % lightboxItems.length;
    const button = lightboxItems[lightboxIndex];
    lightboxImage.src = button.dataset.full;
    lightboxImage.alt = button.dataset.alt || '';
    if (lightboxCaption) lightboxCaption.textContent = button.dataset.alt || '';
    const hideNav = lightboxItems.length < 2;
    $('.lightbox-prev', lightbox).hidden = hideNav;
    $('.lightbox-next', lightbox).hidden = hideNav;
  };

  document.addEventListener('click', event => {
    const button = event.target.closest('[data-full]');
    if (!button || !lightbox?.showModal) return;
    event.preventDefault();
    lightboxItems = $$('[data-full]').filter(item => item.offsetParent !== null);
    const index = lightboxItems.indexOf(button);
    lightbox.showModal();
    showLightboxItem(index < 0 ? 0 : index);
  });
  $('.lightbox-close', lightbox || document)?.addEventListener('click', () => lightbox.close());
  $('.lightbox-prev', lightbox || document)?.addEventListener('click', () => showLightboxItem(lightboxIndex - 1));
  $('.lightbox-next', lightbox || document)?.addEventListener('click', () => showLightboxItem(lightboxIndex + 1));
  lightbox?.addEventListener('click', event => {
    if (event.target === lightbox) lightbox.close();
  });
  lightbox?.addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft') showLightboxItem(lightboxIndex + 1);
    if (event.key === 'ArrowRight') showLightboxItem(lightboxIndex - 1);
  });
  lightbox?.addEventListener('close', () => {
    if (lightboxImage) lightboxImage.removeAttribute('src');
    lightboxItems = [];
  });
})();
