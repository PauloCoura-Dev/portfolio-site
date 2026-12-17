(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = matchMedia('(hover: hover) and (pointer: fine)').matches;
  const $$ = (s) => document.querySelectorAll(s);

  // Revelar ao rolar
  const io = new IntersectionObserver((es) => es.forEach((e) => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: 0.08, rootMargin: '0px 0px -6% 0px' });
  $$('.rv').forEach((el) => io.observe(el));

  // Rolagem automática das telas só enquanto o projeto está visível
  const live = new IntersectionObserver((es) => es.forEach((e) =>
    e.target.classList.toggle('live', e.isIntersecting)), { threshold: 0.3 });
  $$('.proj').forEach((el) => live.observe(el));

  // Texto digitado
  const typed = document.querySelector('.typed');
  if (typed && !reduce) {
    const words = JSON.parse(typed.dataset.words);
    let w = 0, n = words[0].length, del = true;
    const tick = () => {
      n += del ? -1 : 1;
      typed.textContent = words[w].slice(0, n);
      let wait = del ? 35 : 70;
      if (!del && n === words[w].length) { del = true; wait = 1900; }
      else if (del && n === 0) { del = false; w = (w + 1) % words.length; wait = 350; }
      setTimeout(tick, wait);
    };
    setTimeout(tick, 2200);
  }

  // Barra de progresso e botão flutuante
  const bar = document.querySelector('.progress');
  const fab = document.querySelector('.fab');
  let queued = false;
  const onScroll = () => {
    if (queued) return;
    queued = true;
    requestAnimationFrame(() => {
      const h = document.documentElement;
      const max = h.scrollHeight - h.clientHeight;
      bar.style.transform = `scaleX(${max > 0 ? h.scrollTop / max : 0})`;
      fab.classList.toggle('show', h.scrollTop > 500 && h.scrollTop < max - 500);
      queued = false;
    });
  };
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Brilho que segue o ponteiro
  $$('.card, .proj').forEach((el) => el.addEventListener('pointermove', (e) => {
    const r = el.getBoundingClientRect();
    el.style.setProperty('--mx', `${e.clientX - r.left}px`);
    el.style.setProperty('--my', `${e.clientY - r.top}px`);
  }));

  // Inclinação 3D dos mockups (só com mouse)
  if (fine && !reduce) {
    $$('.proj').forEach((card) => {
      const dev = card.querySelector('.devices');
      card.addEventListener('pointermove', (e) => {
        const r = card.getBoundingClientRect();
        const x = (e.clientX - r.left) / r.width - 0.5;
        const y = (e.clientY - r.top) / r.height - 0.5;
        dev.style.transform = `perspective(1100px) rotateY(${x * 9}deg) rotateX(${-y * 7}deg)`;
      });
      card.addEventListener('pointerleave', () => { dev.style.transform = ''; });
    });
  }

  // Medição de visitas (Vercel Web Analytics): sem cookies, só no site publicado
  if (location.protocol === 'https:') {
    window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };
    const s = document.createElement('script');
    s.defer = true;
    s.src = '/_vercel/insights/script.js';
    document.head.appendChild(s);
    document.addEventListener('click', (e) => {
      const a = e.target.closest('a[href*="wa.me"]');
      if (a) window.va('event', { name: 'clique_whatsapp', data: { pagina: location.pathname, botao: a.textContent.trim().slice(0, 40) || 'flutuante' } });
    });
  }

  // Rede de partículas do topo
  const cv = document.querySelector('.hero canvas');
  if (cv && !reduce) {
    const ctx = cv.getContext('2d');
    const dpr = Math.min(devicePixelRatio || 1, 2);
    let W = 0, H = 0, pts = [], raf = 0, mx = -999, my = -999;
    const size = () => {
      const r = cv.parentElement.getBoundingClientRect();
      W = r.width; H = r.height;
      cv.width = W * dpr; cv.height = H * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const count = Math.min(70, Math.round((W * H) / 15000));
      pts = Array.from({ length: count }, () => ({
        x: Math.random() * W, y: Math.random() * H,
        vx: (Math.random() - 0.5) * 0.35, vy: (Math.random() - 0.5) * 0.35,
      }));
    };
    const link = (ax, ay, bx, by, alpha) => {
      ctx.strokeStyle = `rgba(255,176,32,${alpha})`;
      ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(bx, by); ctx.stroke();
    };
    const frame = () => {
      ctx.clearRect(0, 0, W, H);
      for (let i = 0; i < pts.length; i++) {
        const a = pts[i];
        a.x += a.vx; a.y += a.vy;
        if (a.x < 0 || a.x > W) a.vx *= -1;
        if (a.y < 0 || a.y > H) a.vy *= -1;
        for (let k = i + 1; k < pts.length; k++) {
          const b = pts[k];
          const d = Math.hypot(a.x - b.x, a.y - b.y);
          if (d < 120) link(a.x, a.y, b.x, b.y, (1 - d / 120) * 0.2);
        }
        const dm = Math.hypot(a.x - mx, a.y - my);
        if (dm < 170) link(a.x, a.y, mx, my, (1 - dm / 170) * 0.5);
        ctx.fillStyle = 'rgba(255,176,32,.65)';
        ctx.beginPath(); ctx.arc(a.x, a.y, 1.5, 0, 6.283); ctx.fill();
      }
      raf = requestAnimationFrame(frame);
    };
    size();
    new IntersectionObserver(([e]) => {
      cancelAnimationFrame(raf);
      if (e.isIntersecting && !document.hidden) raf = requestAnimationFrame(frame);
    }).observe(cv);
    document.addEventListener('visibilitychange', () => {
      cancelAnimationFrame(raf);
      if (!document.hidden && cv.getBoundingClientRect().bottom > 0) raf = requestAnimationFrame(frame);
    });
    let lastW = innerWidth;
    addEventListener('resize', () => { if (innerWidth !== lastW) { lastW = innerWidth; size(); } });
    const hero = cv.parentElement;
    hero.addEventListener('pointermove', (e) => {
      const r = hero.getBoundingClientRect();
      mx = e.clientX - r.left; my = e.clientY - r.top;
    });
    hero.addEventListener('pointerleave', () => { mx = my = -999; });
  }
})();
