/* Free Guide · Bild im Hero · Konzepte (Runde 1 und 2). Startet jedes Konzept, sobald es zu sehen ist:
   Geräte zeichnen sich (CSS), Bildschirm ploppt auf (CSS), dann klickt der Zeiger ins Feld, Lenas Antworten tippen sich ein,
   Teile schalten zur richtigen Zeit an (data-on-at) und der Stift fährt zu seinen Stellen (data-pen). */
(() => {
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;

  function pencilTo(sec, x, y, speed) {
    const pen = sec.querySelector('.mk-pencil');
    if (!pen) return;
    const st = sec.querySelector('.mk-stage').getBoundingClientRect();
    const w = pen.offsetWidth, h = pen.offsetHeight;
    pen.classList.toggle('is-moving', speed === 'slow');
    pen.classList.toggle('is-mid', speed === 'mid');
    pen.style.transform = `translate(${x - st.left - w * 6 / 120}px, ${y - st.top - h * 154 / 160}px)`;
  }
  function caret(el) {
    const r = document.createRange();
    r.selectNodeContents(el);
    const rs = r.getClientRects();
    if (rs.length) { const l = rs[rs.length - 1]; return [l.right, l.bottom - l.height * .2]; }
    const b = el.getBoundingClientRect();
    return [b.left + b.width * .012, b.top + b.height * .7];
  }
  function restPencil(sec, speed) {
    const pen = sec.querySelector('.mk-pencil');
    if (!pen) return;
    const [fx, fy] = (pen.dataset.rest || '.86,.8').split(',').map(Number);
    const st = sec.querySelector('.mk-stage').getBoundingClientRect();
    pencilTo(sec, st.left + st.width * fx, st.top + st.height * fy, speed);
  }
  function pointerHome(ptr) {
    const s = ptr.parentElement;
    ptr.style.setProperty('--px', `${s.clientWidth * .78}px`);
    ptr.style.setProperty('--py', `${s.clientHeight * .82}px`);
  }
  function pointerTo(ptr, field) {
    const s = ptr.parentElement.getBoundingClientRect(), f = field.getBoundingClientRect();
    const k = ptr.parentElement.clientWidth / s.width || 1;
    ptr.style.setProperty('--px', `${(f.left - s.left + f.width * .05) * k}px`);
    ptr.style.setProperty('--py', `${(f.top - s.top + f.height * .45) * k}px`);
  }

  function reset(sec) {
    (sec._timers || []).forEach(clearTimeout);
    sec._timers = [];
    sec.classList.add('is-reset');
    sec.classList.remove('is-play');
    sec.querySelectorAll('[data-type]').forEach((el) => { el.textContent = ''; el.classList.remove('is-typing', 'is-focus'); });
    sec.querySelectorAll('.is-on, .is-on2').forEach((el) => el.classList.remove('is-on', 'is-on2'));
    sec.querySelectorAll('.mk-pointer').forEach((p) => { p.classList.remove('is-show', 'is-click'); pointerHome(p); });
    restPencil(sec);
    void sec.offsetWidth;
    sec.classList.remove('is-reset');
  }

  function play(sec) {
    reset(sec);
    const later = (ms, fn) => sec._timers.push(setTimeout(fn, still ? 0 : ms));
    sec.classList.add('is-play');
    sec.querySelectorAll('[data-on-at]').forEach((el) => later(+el.dataset.onAt, () => el.classList.add('is-on')));
    sec.querySelectorAll('[data-on2-at]').forEach((el) => later(+el.dataset.on2At, () => el.classList.add('is-on2')));
    // Zeiger fährt zum Feld und klickt hinein
    sec.querySelectorAll('[data-point]').forEach((f) => {
      const t = +f.dataset.point, ptr = f.closest('.mk-scr')?.querySelector('.mk-pointer');
      if (!ptr || still) return;
      later(t - 900, () => ptr.classList.add('is-show'));
      later(t - 750, () => pointerTo(ptr, f));
      later(t - 60, () => { ptr.classList.add('is-click'); f.classList.add('is-focus'); });
      later(t + 90, () => ptr.classList.remove('is-click'));
      later(t + 700, () => ptr.classList.remove('is-show'));
    });
    // Stift fährt zu seinen Stellen (Haken auf dem Blatt)
    sec.querySelectorAll('[data-pen]').forEach((el) => later(+el.dataset.pen, () => {
      const r = el.getBoundingClientRect();
      pencilTo(sec, r.left + r.width * .1, r.top + r.height * .55, 'mid');
    }));
    const pen = sec.querySelector('.mk-pencil[data-rest-at]');
    if (pen) later(+pen.dataset.restAt, () => restPencil(sec, 'slow'));
    // Lenas Antworten tippen sich ein. Nur im Tablet (Runde 1, Konzept 02) schreibt der Stift mit.
    const fields = [...sec.querySelectorAll('[data-type]')];
    fields.forEach((el, i) => {
      const text = el.dataset.type, at = +el.dataset.at, cps = +(el.dataset.cps || 34);
      const follow = !!el.closest('.mk-tablet') && !!sec.querySelector('.mk-pencil');
      if (still) { el.textContent = text; return; }
      if (follow) later(at - 700, () => { const [x, y] = caret(el); pencilTo(sec, x, y, 'slow'); });
      later(at, () => el.classList.add('is-typing'));
      for (let n = 1; n <= text.length; n++) {
        later(at + n * cps, () => {
          el.textContent = text.slice(0, n);
          if (follow) { const [x, y] = caret(el); pencilTo(sec, x, y); }
          if (n === text.length) {
            el.classList.remove('is-typing', 'is-focus');
            if (follow && i === fields.length - 1) later(1400, () => restPencil(sec, 'slow'));
          }
        });
      }
    });
  }

  const secs = [...document.querySelectorAll('[data-mk]')];
  secs.forEach((sec) => {
    sec._timers = [];
    requestAnimationFrame(() => { restPencil(sec); sec.querySelectorAll('.mk-pointer').forEach(pointerHome); });
    sec.querySelector('.mk-replay').addEventListener('click', () => play(sec));
  });
  const io = new IntersectionObserver((es) => es.forEach((e) => {
    const sec = e.target.closest('[data-mk]');
    if (e.isIntersecting && !sec._played) { sec._played = true; play(sec); }
  }), { threshold: .45 });
  secs.forEach((s) => io.observe(s.querySelector('.mk-hero')));
  addEventListener('resize', () => secs.forEach((s) => { if (!s.querySelector('.is-typing')) restPencil(s); }));
})();
