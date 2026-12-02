/* Coastal Agentics site v2 prototype. Vanilla JS, progressive enhancement. */
(() => {
  if (/[?&]capture\b/.test(location.search)) { document.documentElement.classList.add('capture'); document.querySelectorAll('img[loading=lazy]').forEach(i => { i.loading = 'eager'; }); }
  const RM = matchMedia('(prefers-reduced-motion: reduce)');
  const saveData = navigator.connection && navigator.connection.saveData;
  const reduced = () => RM.matches || document.documentElement.classList.contains('capture');
  const phone = () => matchMedia('(max-width: 820px)').matches;

  /* Header: solid after scroll; phone menu sheet */
  const hdr = document.querySelector('.hdr');
  const onHdr = () => hdr && hdr.classList.toggle('solid', scrollY > 24);
  addEventListener('scroll', onHdr, { passive: true }); onHdr();
  const sheet = document.querySelector('.sheet');
  const openBtn = document.querySelector('.menu-btn');
  const closeBtn = document.querySelector('.sheet .menu-btn');
  const setSheet = (open) => {
    if (!sheet) return;
    sheet.classList.toggle('open', open);
    openBtn && openBtn.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';
    if (open) (sheet.querySelector('nav a') || sheet).focus();
  };
  openBtn && openBtn.addEventListener('click', () => setSheet(true));
  closeBtn && closeBtn.addEventListener('click', () => { setSheet(false); openBtn.focus(); });
  sheet && sheet.querySelectorAll('nav a').forEach(a => a.addEventListener('click', () => setSheet(false)));
  addEventListener('keydown', e => { if (e.key === 'Escape' && sheet && sheet.classList.contains('open')) setSheet(false); });

  /* Reveal on scroll */
  const rv = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window && !reduced()) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    rv.forEach(el => io.observe(el));
  } else rv.forEach(el => el.classList.add('in'));

  /* Videos: lazy-attach sources near the viewport; autoplay muted loops only while visible.
     Reduced motion or Save-Data: never autoplay; a Play button is shown instead. */
  const vids = [...document.querySelectorAll('video[data-auto]')];
  const attach = (v) => {
    if (v.dataset.ready) return;
    const small = phone() && v.dataset.srcPhone;
    v.querySelectorAll('source[data-src]').forEach(s => {
      if (small && s.type === 'video/webm') { s.remove(); return; }
      s.src = (small && s.type === 'video/mp4') ? v.dataset.srcPhone : s.dataset.src;
    });
    v.load(); v.dataset.ready = '1';
  };
  const btnFor = (v) => v.closest('.film') && v.closest('.film').querySelector('.vbtn');
  const label = (v) => { const b = btnFor(v); if (b) { b.querySelector('span').textContent = v.paused ? 'Play' : 'Pause'; b.setAttribute('aria-label', (v.paused ? 'Play ' : 'Pause ') + (v.dataset.title || 'video')); } };
  const tryPlay = (v) => { attach(v); const p = v.play(); if (p && p.catch) p.catch(() => {}); };
  const auto = !reduced() && !saveData;
  vids.forEach(v => {
    v.muted = true; v.playsInline = true;
    v.addEventListener('play', () => label(v)); v.addEventListener('pause', () => label(v));
    const b = btnFor(v);
    if (b) { if (!auto) b.classList.add('show'); b.addEventListener('click', () => { v.dataset.user = v.paused ? 'play' : 'pause'; v.paused ? tryPlay(v) : v.pause(); }); }
  });
  if ('IntersectionObserver' in window) {
    const near = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { if (auto) attach(e.target); near.unobserve(e.target); } }), { rootMargin: '300px 0px' });
    const vis = new IntersectionObserver(es => es.forEach(e => {
      const v = e.target; if (v.closest('.ch-stack')) return; // chapter stage handles its own
      if (e.isIntersecting && auto && v.dataset.user !== 'pause') tryPlay(v);
      else if (!e.isIntersecting && !v.paused) v.pause();
    }), { threshold: 0.35 });
    vids.forEach(v => { near.observe(v); vis.observe(v); });
  }
  document.addEventListener('visibilitychange', () => { if (document.hidden) vids.forEach(v => v.pause()); });

  /* Hero: the film widens to full bleed as you scroll (desktop only) */
  const stage = document.querySelector('.hero-stage');
  const film = document.querySelector('.hero-film');
  if (stage && film) {
    let ticking = false;
    const upd = () => {
      ticking = false;
      if (phone() || reduced()) { film.style.removeProperty('--w'); film.style.setProperty('--w', 1); film.style.setProperty('--rr', 14); return; }
      const r = stage.getBoundingClientRect();
      const span = Math.max(1, r.height - innerHeight * 0.6);
      const p = Math.min(1, Math.max(0, (-r.top + innerHeight * 0.25) / span));
      const max = Math.min(1, document.documentElement.clientWidth / film.parentElement.clientWidth);
      film.style.setProperty('--w', (0.78 + (max - 0.78) * p).toFixed(4));
      film.style.setProperty('--rr', (14 * (1 - p)).toFixed(1));
    };
    addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(upd); } }, { passive: true });
    addEventListener('resize', upd); upd();
  }

  /* Statement: words light up with scroll progress */
  const big = document.querySelector('.statement .big');
  if (big && !reduced()) {
    const words = big.textContent.trim().split(/\s+/);
    big.setAttribute('aria-label', big.textContent.trim());
    big.innerHTML = words.map(w => `<span class="w" aria-hidden="true">${w}</span>`).join(' ');
    const ws = big.querySelectorAll('.w');
    const upd = () => {
      const r = big.getBoundingClientRect();
      const p = Math.min(1, Math.max(0, (innerHeight * 0.85 - r.top) / (r.height + innerHeight * 0.45)));
      const n = Math.round(p * ws.length);
      ws.forEach((w, i) => w.classList.toggle('lit', i < n));
    };
    addEventListener('scroll', () => requestAnimationFrame(upd), { passive: true }); upd();
  }

  /* Chapters: sticky stage crossfades to the clip for the step in view */
  const steps = [...document.querySelectorAll('.ch-step')];
  const films = [...document.querySelectorAll('.ch-stack .film')];
  const bars = [...document.querySelectorAll('.ch-progress i')];
  if (steps.length && films.length) {
    let inView = false;
    const setStep = (i) => {
      steps.forEach((s, k) => s.classList.toggle('on', k === i));
      bars.forEach((b, k) => b.classList.toggle('done', k <= i));
      films.forEach((f, k) => {
        const v = f.querySelector('video'); f.classList.toggle('on', k === i);
        if (!v) return;
        if (k === i && auto && inView && !phone()) tryPlay(v); else v.pause();
      });
    };
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { cur = steps.indexOf(e.target); setStep(cur); } }), { rootMargin: '-45% 0px -45% 0px' });
    let cur = 0;
    const io2 = new IntersectionObserver(es => es.forEach(e => { inView = e.isIntersecting; setStep(cur); }), { threshold: 0.05 });
    const chs = document.querySelector('.chapters'); chs && io2.observe(chs);
    steps.forEach(s => io.observe(s)); setStep(0);
  }

  /* Count-up numbers */
  const nums = document.querySelectorAll('[data-count]');
  if (nums.length && 'IntersectionObserver' in window && !reduced()) {
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return; io.unobserve(e.target);
      const el = e.target, to = +el.dataset.count, suf = el.dataset.suffix || '', t0 = performance.now();
      const step = (t) => { const k = Math.min(1, (t - t0) / 1100); el.textContent = Math.round(to * (1 - Math.pow(1 - k, 3))) + suf; if (k < 1) requestAnimationFrame(step); };
      requestAnimationFrame(step);
    }), { threshold: .6 });
    nums.forEach(n => io.observe(n));
  }

  /* Reel with sound in a dialog */
  const dlg = document.querySelector('dialog.reel');
  if (dlg) {
    const rv = dlg.querySelector('video');
    document.querySelectorAll('[data-reel]').forEach(a => a.addEventListener('click', e => {
      if (!dlg.showModal) return; e.preventDefault();
      if (!rv.src) rv.src = rv.dataset.src;
      dlg.showModal(); rv.currentTime = 0; rv.muted = false; rv.play().catch(() => {});
    }));
    const shut = () => { rv.pause(); dlg.close(); };
    dlg.querySelector('.close').addEventListener('click', shut);
    dlg.addEventListener('click', e => { if (e.target === dlg) shut(); });
    dlg.addEventListener('close', () => rv.pause());
  }
})();
