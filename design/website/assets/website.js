// Gemeinsames Verhalten aller Seiten · Katharina Niesche
// Handy-Menü, sanftes Einblenden beim Scrollen (mit Staffelung), Pausenknopf für das Laufband.
// Beschreibung: DESIGN.md im Hauptordner.
document.documentElement.classList.add('js');

(() => {
  // Handy-Menü
  const header = document.querySelector('.header');
  const toggle = document.querySelector('.nav-toggle');
  if (header && toggle) {
    toggle.addEventListener('click', () => {
      const open = header.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', String(open));
    });
    header.querySelectorAll('.nav a').forEach((a) => a.addEventListener('click', () => {
      header.classList.remove('is-open');
      toggle.setAttribute('aria-expanded', 'false');
    }));
  }

  // Aufklappmenü unter „Business is Calling“: Klick oder Tastatur öffnet, Escape oder Klick daneben schließt
  document.querySelectorAll('.nav-drop').forEach((drop) => {
    const btn = drop.querySelector('.nav-drop-btn');
    const set = (open) => { drop.classList.toggle('is-open', open); btn.setAttribute('aria-expanded', String(open)); };
    btn.addEventListener('click', () => set(!drop.classList.contains('is-open')));
    document.addEventListener('click', (e) => { if (!drop.contains(e.target)) set(false); });
    drop.addEventListener('focusout', (e) => { if (!drop.contains(e.relatedTarget)) set(false); });
    drop.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && drop.classList.contains('is-open')) { set(false); btn.focus(); }
    });
  });

  // Brand-Villa: Stockwerk in der Liste und in der Zeichnung leuchten gemeinsam auf
  document.querySelectorAll('.villa').forEach((villa) => {
    const zones = villa.querySelectorAll('[data-zone]');
    const show = (z) => zones.forEach((el) => el.classList.toggle('is-active', el.dataset.zone === z));
    zones.forEach((el) => {
      el.addEventListener('mouseenter', () => show(el.dataset.zone));
      el.addEventListener('click', () => show(el.dataset.zone));
    });
    villa.addEventListener('mouseleave', () => show(null));
  });

  // Kinder von [data-stagger] erscheinen nacheinander; data-stagger="reverse" von hinten nach vorn
  document.querySelectorAll('[data-stagger]').forEach((group) => {
    const kids = [...group.children];
    const reverse = group.dataset.stagger === 'reverse';
    kids.forEach((el, i) => {
      el.classList.add('reveal');
      el.style.setProperty('--i', reverse ? kids.length - 1 - i : i);
    });
  });
  // .reveal blendet ein, [data-watch] bekommt .is-in (z. B. die Linie der Brand-Villa)
  const seen = new IntersectionObserver((entries) => entries.forEach((e) => {
    if (e.isIntersecting) { e.target.classList.add('is-in'); seen.unobserve(e.target); }
  }), { rootMargin: '0px 0px -12% 0px' });
  document.querySelectorAll('.reveal, [data-watch]').forEach((el) => seen.observe(el));

  // Laufband anhalten und weiterlaufen lassen
  document.querySelectorAll('[data-marquee-toggle]').forEach((btn) => {
    const target = document.getElementById(btn.getAttribute('aria-controls'));
    btn.addEventListener('click', () => {
      const paused = target.classList.toggle('is-paused');
      btn.setAttribute('aria-pressed', String(paused));
      btn.textContent = paused ? 'Weiter' : 'Pause';
    });
  });
})();

// Bausteine der Angebotsseiten (Neubau, später Umbau). Jeder Teil läuft nur, wenn die Seite den Baustein hat.
// Nichts davon speichert oder verschickt etwas. Beschreibung: DESIGN.md im Hauptordner.
(() => {
  const wide = window.matchMedia('(min-width: 900px)');
  const still = window.matchMedia('(prefers-reduced-motion: reduce)');
  // Scroll-Bühnen nur am Laptop und ohne reduzierte Bewegung
  const mq = window.matchMedia('(min-width: 900px) and (prefers-reduced-motion: no-preference)');
  const head = () => parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--head')) || 84;
  const clamp01 = (v) => Math.max(0, Math.min(1, v));
  const smooth = (x) => x * x * (3 - 2 * x);
  // Überschriften Buchstabe für Buchstabe löschen und tippen, die Hervorhebung <i> bleibt erhalten
  const segs = (h) => [...h.childNodes].map((nd) => [nd.textContent, nd.nodeType === 1]);
  const len = (sg) => sg.reduce((a, [x]) => a + x.length, 0);
  const typed = (sg, n) => {
    let out = '';
    let left = n;
    for (const [x, acc] of sg) {
      if (left <= 0) break;
      const part = x.slice(0, left);
      left -= x.length;
      out += acc ? `<i>${part}</i>` : part;
    }
    return out;
  };
  const jobs = [];

  // Villa-Übergang [data-vx]: Brand-Villa → Die Zusammenarbeit auf einer stehenden Bühne (Laptop).
  // Die Überschrift von 03 löscht sich, die von 04 wird getippt, die Fläche wird Aubergine, der Inhalt rechts blendet über.
  // Danach läuft 04 so weit, bis der letzte Link unten auf einer Linie mit dem Fundament der Villa steht.
  const BUR = [94, 19, 40]; // Burgundy #5E1328
  const AUB = [45, 19, 48]; // Aubergine #2D1330
  const mix = (t) => `rgb(${BUR.map((b, i) => Math.round(b + (AUB[i] - b) * t)).join(' ')})`;
  document.querySelectorAll('[data-vx]').forEach((sec) => {
    const pin = sec.querySelector('.vx-pin');
    const bg = sec.querySelector('.vx-bg');
    const old = [sec.querySelector('.vx-h1'), sec.querySelector('.vx-b1')];
    const neu = [sec.querySelector('.vx-h2'), sec.querySelector('.vx-b2')];
    const win = sec.querySelector('.vx-window');
    const track = sec.querySelector('.vx-track');
    const tl = sec.querySelector('[data-tl]');
    const steps = [...tl.querySelectorAll('.tl-step')];
    const svg = sec.querySelector('.vx-art svg');
    const zones = [...svg.querySelectorAll('[data-zone]')];
    // Die Kreise mit den Ziffern im Haus sind mit der Fläche gefüllt und färben sich mit
    const marks = [...svg.querySelectorAll('.mark circle')];
    const h2old = old[0].querySelector('.h2');
    const kick = [...old[0].querySelectorAll('.kicker > span')];
    const KICK_OLD = kick.map((k) => k.textContent);
    const KICK_NEW = [...neu[0].querySelectorAll('.kicker > span')].map((k) => k.textContent);
    const HTML_OLD = h2old.innerHTML;
    const SEG_OLD = segs(h2old);
    const SEG_NEW = segs(neu[0].querySelector('.h2'));
    let hold1 = 0;
    let trans = 1;
    let hold2 = 0;
    let dist = 0;
    let uNow = 0;
    let zone = null;
    let later = null;
    let drawn = false;
    let typedKey = '';

    const paint = () => zones.forEach((z) => z.classList.toggle('is-active', z.dataset.zone === zone));
    const clear = () => {
      [...old, ...neu, bg, track, ...marks].forEach((el) => el && el.removeAttribute('style'));
      [...old, ...neu].forEach((el) => { el.inert = false; });
      sec.classList.remove('is-later');
      later = null;
      if (h2old.innerHTML !== HTML_OLD) h2old.innerHTML = HTML_OLD;
      kick.forEach((k, i) => { k.textContent = KICK_OLD[i]; });
      typedKey = '';
    };

    const write = (t) => {
      let html;
      if (t < 0.42) html = typed(SEG_OLD, Math.round(len(SEG_OLD) * (1 - t / 0.42)));
      else if (t < 0.5) html = '';
      else html = typed(SEG_NEW, Math.round(len(SEG_NEW) * clamp01((t - 0.5) / 0.42)));
      const caret = t > 0.01 && t < 0.93;
      const key = `${html}|${caret}`;
      if (key !== typedKey) {
        typedKey = key;
        h2old.innerHTML = (html || '&#8203;') + (caret ? '<span class="vx-caret" aria-hidden="true"></span>' : '');
      }
      const k = t < 0.46 ? KICK_OLD : KICK_NEW;
      kick.forEach((el, i) => { if (el.textContent !== k[i]) el.textContent = k[i]; });
      neu[0].style.opacity = '0';
      const b = smooth(clamp01((t - 0.3) / 0.4));
      bg.style.opacity = b.toFixed(3);
      const outB = smooth(clamp01(t / 0.35));
      const inB = smooth(clamp01((t - 0.55) / 0.4));
      old[1].style.opacity = (1 - outB).toFixed(3);
      old[1].style.transform = `translate3d(0, ${(-outB * 40).toFixed(1)}px, 0)`;
      neu[1].style.opacity = inB.toFixed(3);
      neu[1].style.transform = `translate3d(0, ${((1 - inB) * 40).toFixed(1)}px, 0)`;
      const c = mix(b);
      marks.forEach((mk) => { mk.style.fill = c; });
    };

    const measure = () => {
      const on = wide.matches;
      sec.classList.toggle('is-pinned', on);
      if (!on) { sec.style.height = ''; clear(); return; }
      const vh = window.innerHeight;
      hold1 = vh * 0.3;
      trans = vh * 1.4;
      hold2 = vh * 0.15;
      const last = steps[steps.length - 1];
      const endEl = last.querySelector('.link') || last;
      const tr = track.getBoundingClientRect();
      const endRel = endEl.getBoundingClientRect().bottom - tr.top;
      const fund = svg.querySelector('[data-zone="fundament"]') || svg;
      const p = pin.getBoundingClientRect();
      const floor = fund.getBoundingClientRect().bottom - p.top;
      const winTop = win.getBoundingClientRect().top - p.top;
      dist = Math.max(0, endRel - (floor - winTop));
      sec.style.height = `${pin.offsetHeight + hold1 + trans + hold2 + dist}px`;
    };

    // Linie, Punkte und Stockwerk: alles, was über der Marke liegt, ist dran
    const timeline = (line) => {
      const r = tl.getBoundingClientRect();
      tl.style.setProperty('--p', clamp01((line - r.top) / r.height).toFixed(4));
      let z = null;
      steps.forEach((st) => {
        const on = st.getBoundingClientRect().top < line;
        st.classList.toggle('is-on', on);
        if (on && st.dataset.zone) z = st.dataset.zone;
      });
      return z;
    };

    // Das Haus zeichnet sich erst, wenn es ganz zu sehen ist, vom Fundament bis zum Dach
    const draw = () => {
      if (drawn) return;
      const r = svg.getBoundingClientRect();
      if (r.height > 0 && r.top >= head() - 2 && r.bottom <= window.innerHeight + 2) {
        drawn = true;
        if (!still.matches) svg.querySelectorAll('[pathLength]').forEach((ln) => {
          const d = parseFloat(getComputedStyle(ln).getPropertyValue('--d')) || 0;
          ln.style.transition = 'stroke .4s';
          ln.style.strokeDashoffset = '1';
          ln.animate([{ strokeDashoffset: 1 }, { strokeDashoffset: 0 }], { duration: 1600, delay: 250 + d * 300, easing: 'cubic-bezier(.2, .7, .2, 1)', fill: 'forwards' })
            .finished.then(() => { ln.style.strokeDashoffset = '0'; }).catch(() => {});
        });
        setTimeout(() => pin.classList.add('is-in'), 250);
      }
    };

    const apply = (t) => {
      write(t);
      const isLater = t >= 0.5;
      const flipped = isLater !== later;
      if (flipped) {
        later = isLater;
        old.forEach((el) => { el.inert = isLater; });
        neu.forEach((el) => { el.inert = !isLater; });
        sec.classList.toggle('is-later', isLater);
      }
      const w = win.getBoundingClientRect();
      // Zum Schluss wandert die Marke mit nach unten, damit auch der letzte Punkt sich füllt
      const base = w.top + w.height * 0.42;
      const lastDot = steps[steps.length - 1].getBoundingClientRect().top + 14;
      const endPhase = smooth(clamp01((uNow - 0.75) / 0.25));
      let z = timeline(base + Math.max(0, lastDot - base) * endPhase);
      if (!isLater) z = null;
      if (z !== zone || flipped) { zone = z; paint(); }
    };

    const tick = () => {
      draw();
      if (!sec.classList.contains('is-pinned')) { timeline(window.innerHeight * 0.6); return; }
      const y = head() - sec.getBoundingClientRect().top;
      let t = clamp01((y - hold1) / trans);
      if (still.matches) t = t < 0.5 ? 0 : 1;
      const u = clamp01((y - hold1 - trans - hold2) / Math.max(1, dist));
      track.style.transform = `translate3d(0, ${(-u * dist).toFixed(1)}px, 0)`;
      uNow = u;
      win.style.setProperty('--vx-fade', `${(16 - 12 * smooth(clamp01((u - 0.75) / 0.25))).toFixed(2)}%`);
      apply(t);
    };

    pin.addEventListener('mouseleave', () => setTimeout(paint));
    jobs.push({ measure, tick });
  });

  // Karteikasten [data-steps]: der Abschnitt bleibt stehen, beim Scrollen wird eine Karte nach der anderen herausgezogen.
  // Die erste kommt, sobald der Abschnitt ganz angekommen ist, danach alle 50 % Bildschirmhöhe die nächste.
  document.querySelectorAll('[data-steps]').forEach((sec) => {
    const pin = sec.querySelector('.z-pin');
    const items = [...sec.querySelectorAll('[data-step]')];
    let cur = -2;
    const show = (i) => {
      if (i === cur) return;
      cur = i;
      items.forEach((el, j) => el.classList.toggle('is-out', j <= i));
    };
    const measure = () => {
      if (!mq.matches) { sec.style.height = ''; show(items.length - 1); return; }
      sec.style.height = `${pin.offsetHeight + items.length * window.innerHeight * 0.5}px`;
    };
    const tick = () => {
      if (!mq.matches) return;
      const vh = window.innerHeight;
      const t = head() - sec.getBoundingClientRect().top + vh * 0.05;
      show(Math.min(items.length - 1, Math.floor(t / (vh * 0.5)) - (t < 0 ? 1 : 0)));
    };
    jobs.push({ measure, tick });
  });

  // Darüberschieben [data-ff]: zwei Abschnitte auf einer Bühne. Sie bleibt kurz stehen,
  // dann schiebt sich der zweite von unten über den ersten, der leicht zurücktritt.
  document.querySelectorAll('[data-ff]').forEach((sec) => {
    const pin = sec.querySelector('.ff-pin');
    const A = sec.querySelector('.ff-a');
    const B = sec.querySelector('.ff-b');
    const a = A.querySelector(':scope > .wrap');
    let hold1 = 0;
    let trans = 1;
    let later = null;
    const clear = () => {
      [a, B].forEach((el) => el.removeAttribute('style'));
      A.inert = false; B.inert = false; later = null;
      sec.classList.remove('is-later');
    };
    const measure = () => {
      const on = mq.matches;
      sec.classList.toggle('is-pinned', on);
      if (!on) { sec.style.height = ''; clear(); return; }
      const vh = window.innerHeight;
      hold1 = vh * 0.45; trans = vh * 0.9;
      sec.style.height = `${pin.offsetHeight + hold1 + trans + vh * 0.7}px`;
    };
    const tick = () => {
      if (!sec.classList.contains('is-pinned')) return;
      const t = clamp01((head() - sec.getBoundingClientRect().top - hold1) / trans);
      const e = smooth(t);
      const r = (28 * (1 - e)).toFixed(1);
      B.style.transform = `translate3d(0, ${((1 - e) * pin.clientHeight).toFixed(1)}px, 0)`;
      B.style.borderRadius = `${r}px ${r}px 0 0`;
      a.style.opacity = (1 - e * 0.65).toFixed(3);
      a.style.transform = `translate3d(0, ${(-e * 30).toFixed(1)}px, 0) scale(${(1 - e * 0.06).toFixed(4)})`;
      const isLater = t >= 0.5;
      if (isLater !== later) {
        later = isLater;
        A.inert = isLater; B.inert = !isLater;
        sec.classList.toggle('is-later', isLater);
      }
    };
    jobs.push({ measure, tick });
  });

  // Fragen [data-faq]: immer nur eine Antwort offen. Die angeklickte Frage bleibt genau unter der Maus,
  // die Antwort öffnet sich nach unten. Die Lage wird einmal zugeklappt gemessen, danach bleibt alles stehen.
  // Läuft nach den Bühnen, weil es in der stehenden Bühne misst.
  const faqJobs = [];
  document.querySelectorAll('[data-faq]').forEach((list) => {
    const sec = list.closest('.fit') || list.parentElement;
    const wrap = sec.querySelector('.wrap');
    const col = sec.querySelector('.fq-col');
    const items = [...list.querySelectorAll('details')];
    const shiftEl = col || list;
    let off = 0;
    const setOff = (v) => { off = v; shiftEl.style.position = 'relative'; shiftEl.style.top = `${off.toFixed(1)}px`; };
    const pinned = () => !!sec.closest('.is-pinned');
    items.forEach((d) => {
      const sum = d.querySelector('summary');
      sum.addEventListener('click', (e) => {
        e.preventDefault();
        const y0 = sum.getBoundingClientRect().top;
        const opening = !d.open;
        const onStage = pinned();
        if (onStage) { shiftEl.style.transition = 'none'; setOff(off); }
        items.forEach((o) => { if (o !== d) o.open = false; });
        d.open = opening;
        const y1 = sum.getBoundingClientRect().top;
        if (!onStage) { if (Math.abs(y1 - y0) > 0.5) window.scrollBy(0, y1 - y0); return; }
        // Auf der Bühne kann man nicht scrollen, also rückt die Liste selbst nach.
        // Nur wenn eine lange Antwort sonst unten abgeschnitten wäre, gleitet sie sanft ein Stück hoch.
        const st = sec.getBoundingClientRect();
        const r = shiftEl.getBoundingClientRect();
        let next = off + (y0 - y1);
        const d1 = next - off;
        if (r.bottom + d1 > st.bottom - 16) next -= r.bottom + d1 - (st.bottom - 16);
        if (r.top + (next - off) < st.top + 16) next += st.top + 16 - (r.top + (next - off));
        setOff(off + (y0 - y1));
        void shiftEl.offsetHeight;
        shiftEl.style.transition = 'top .6s cubic-bezier(.2, .7, .2, 1)';
        setOff(next);
      });
    });
    const measure = () => {
      if (items.some((d) => d.open)) return;
      setOff(0);
      sec.style.removeProperty('--faq-top');
      const closed = wrap.offsetHeight;
      // auch die längste Antwort muss offen noch auf den Schirm passen
      let open = closed;
      const colClosed = col ? col.offsetHeight : 0;
      let colOpen = colClosed;
      items.forEach((d) => { d.open = true; open = Math.max(open, wrap.offsetHeight); if (col) colOpen = Math.max(colOpen, col.offsetHeight); d.open = false; });
      const free = sec.clientHeight - closed;
      const room = sec.clientHeight - open - 28;
      sec.style.setProperty('--faq-top', `${Math.max(24, Math.min(free / 2, room))}px`);
      // Spalte mit Foto: Fragen zugeklappt mittig, aber nur so hoch, dass jede Antwort darunter Platz hat
      if (col) {
        const h = col.parentElement.clientHeight;
        col.style.setProperty('--fq-base', `${Math.max(0, Math.min((h - colClosed) / 2, h - colOpen)).toFixed(1)}px`);
      }
    };
    faqJobs.push({ measure, tick: () => {} });
  });
  jobs.push(...faqJobs);

  const measureAll = () => { jobs.forEach((j) => j.measure()); jobs.forEach((j) => j.tick()); };
  let raf = 0;
  window.addEventListener('scroll', () => { if (!raf) raf = requestAnimationFrame(() => { raf = 0; jobs.forEach((j) => j.tick()); }); }, { passive: true });
  window.addEventListener('resize', measureAll);
  [mq, wide, still].forEach((m) => m.addEventListener('change', measureAll));
  window.addEventListener('load', measureAll);
  if (document.fonts) document.fonts.ready.then(measureAll);
  measureAll();

  // Telefon [data-tel]: zeichnet sich Teil für Teil (--d), sobald es zu großen Teilen zu sehen ist, danach klingelt es
  document.querySelectorAll('[data-tel]').forEach((box) => {
    const svg = box.querySelector('svg');
    const start = () => {
      if (still.matches) { box.classList.add('is-drawn'); return; }
      let last = 0;
      svg.querySelectorAll('[pathLength]').forEach((ln) => {
        const d = parseFloat(ln.closest('[style*="--d"]')?.style.getPropertyValue('--d')) || 0;
        last = Math.max(last, d);
        ln.animate([{ strokeDashoffset: 1 }, { strokeDashoffset: 0 }], { duration: 1600, delay: 150 + d * 320, easing: 'cubic-bezier(.2, .7, .2, 1)', fill: 'forwards' });
      });
      const end = 150 + last * 320 + 1600;
      setTimeout(() => box.classList.add('is-drawn'), end - 400);
      setTimeout(() => box.classList.add('is-ringing'), end + 300);
    };
    const io = new IntersectionObserver((entries) => {
      if (entries.some((e) => e.isIntersecting)) { io.disconnect(); start(); }
    }, { threshold: 0.6 });
    io.observe(svg);
  });

  // [data-jump]: Link gleitet sanft und langsam (gut anderthalb Sekunden) zum Ziel
  document.querySelectorAll('[data-jump]').forEach((a) => a.addEventListener('click', (e) => {
    const to = document.querySelector(a.getAttribute('href'));
    if (!to) return;
    e.preventDefault();
    const goal = to.getBoundingClientRect().top + window.scrollY - head();
    if (still.matches) { window.scrollTo(0, goal); return; }
    const from = window.scrollY;
    const t0 = performance.now();
    const ease = (x) => (x < 0.5 ? 4 * x * x * x : 1 - (-2 * x + 2) ** 3 / 2);
    const step = (now) => {
      const k = Math.min(1, (now - t0) / 1600);
      window.scrollTo(0, from + (goal - from) * ease(k));
      if (k < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }));

  // Passt das zu dir? [data-check]: die Waage kippt mit jedem Haken. Die Haken bleiben nur auf der Seite.
  const NS = 'http://www.w3.org/2000/svg';
  document.querySelectorAll('[data-check]').forEach((ck) => {
    const yes = [...ck.querySelectorAll('[data-ck="yes"]')];
    const no = [...ck.querySelectorAll('[data-ck="no"]')];
    // data-ck-name: das Angebot dieser Seite. data-ck-other: das andere Angebot, auf das ein [data-ck-switch]-Haken verweist.
    const name = ck.dataset.ckName || 'Neubau';
    const other = ck.dataset.ckOther || 'Umbau';
    const switcher = ck.querySelector('[data-ck-switch]');
    const out = ck.querySelector('.ck-out');
    const verdict = ck.querySelector('[data-ck-verdict]');
    const text = ck.querySelector('[data-ck-text]');
    const switchLink = ck.querySelector('[data-ck-switch-link]');
    const beam = ck.querySelector('.sc-beam');
    const panL = ck.querySelector('.sc-pan[data-pan="l"]');
    const panR = ck.querySelector('.sc-pan[data-pan="r"]');
    const on = (b) => b.getAttribute('aria-pressed') === 'true';

    const dots = (pan, n) => {
      const g = pan.querySelector('.sc-dots');
      g.replaceChildren();
      for (let i = 0; i < n; i += 1) {
        const c = document.createElementNS(NS, 'circle');
        const row = Math.floor(i / 4);
        const col = i % 4;
        const inRow = Math.min(4, n - row * 4);
        c.setAttribute('cx', String((col - (inRow - 1) / 2) * 16));
        c.setAttribute('cy', String(70 - row * 15));
        c.setAttribute('r', '6');
        g.append(c);
      }
    };

    const update = (animate) => {
      const y = yes.filter(on).length;
      const n = no.filter(on).length;
      const s = y - 1.5 * n;
      const a = -Math.max(-16, Math.min(16, s * 3));
      const r = (a * Math.PI) / 180;
      beam.style.transform = `rotate(${a}deg)`;
      panL.style.transform = `translate(${200 - 140 * Math.cos(r)}px, ${64 - 140 * Math.sin(r)}px)`;
      panR.style.transform = `translate(${200 + 140 * Math.cos(r)}px, ${64 + 140 * Math.sin(r)}px)`;
      dots(panL, y);
      dots(panR, n);

      let v = ''; let t = ''; let toOther = false;
      if (y === 0 && n === 0) t = 'Die Waage zeigt dir, wohin es kippt.';
      else if (switcher && on(switcher)) { v = `Dann ist der ${other} dein Weg.`; toOther = true; }
      else if (s <= -1.5) v = 'Die Tendenz geht gerade dagegen.';
      else if (s < 1) v = 'Noch ist es ausgeglichen.';
      else if (s < 3) v = `Die Tendenz geht Richtung ${name}.`;
      else if (s < 5) v = `Die Tendenz geht klar Richtung ${name}.`;
      else v = `Das klingt ganz nach ${name}.`;
      verdict.textContent = v;
      text.textContent = t;
      if (switchLink) switchLink.hidden = !toOther;
      if (animate) { out.classList.remove('is-new'); void out.offsetWidth; out.classList.add('is-new'); }
    };
    [...yes, ...no].forEach((b) => b.addEventListener('click', () => {
      b.setAttribute('aria-pressed', String(!on(b)));
      update(true);
    }));
    update(false);
  });
})();

// Bausteine der Über-mich-Seite. Jeder Teil läuft nur, wenn die Seite den Baustein hat. Beschreibung: DESIGN.md im Hauptordner.
(() => {
  const still = window.matchMedia('(prefers-reduced-motion: reduce)');
  const clamp01 = (v) => Math.max(0, Math.min(1, v));

  // Roter Faden [data-faden]: die Linie füllt sich bis zur Lesehöhe, erreichte Kapitel bekommen einen leuchtenden Punkt
  const tracks = [...document.querySelectorAll('[data-faden]')].map((track) => ({
    line: track.querySelector('[data-line]'), track, chs: [...track.querySelectorAll('[data-ch]')],
  }));
  if (tracks.length) {
    let queued = false;
    const frame = () => {
      queued = false;
      const mark = window.innerHeight * 0.55;
      tracks.forEach(({ line, track, chs }) => {
        if (still.matches) { line.style.setProperty('--p', 1); chs.forEach((c) => c.classList.add('is-on')); return; }
        const r = track.getBoundingClientRect();
        line.style.setProperty('--p', clamp01((mark - r.top) / r.height).toFixed(4));
        chs.forEach((c) => c.classList.toggle('is-on', c.querySelector('[data-dot]').getBoundingClientRect().top < mark));
      });
    };
    const request = () => { if (!queued) { queued = true; requestAnimationFrame(frame); } };
    window.addEventListener('scroll', request, { passive: true });
    window.addEventListener('resize', request);
    window.addEventListener('load', request);
    still.addEventListener('change', request);
    request();
  }

  // Getippte Frage [data-type]: der ganze Satz steht von Anfang an da (der Rest unsichtbar), damit nichts springt
  document.querySelectorAll('[data-type]').forEach((el) => {
    const text = el.textContent.trim();
    if (still.matches) { el.classList.add('is-done'); return; }
    const on = document.createElement('span');
    const off = document.createElement('span');
    on.className = 'um-on';
    off.className = 'um-off';
    off.textContent = text;
    el.replaceChildren(on, off);
    const io = new IntersectionObserver((es) => {
      if (!es[0].isIntersecting) return;
      io.disconnect();
      let i = 0;
      setTimeout(function step() {
        i += 1;
        on.textContent = text.slice(0, i);
        off.textContent = text.slice(i);
        if (i < text.length) setTimeout(step, text[i - 1] === ' ' ? 120 : 70 + Math.random() * 50);
        else el.classList.add('is-done');
      }, 500);
    }, { threshold: 1, rootMargin: '0px 0px -20% 0px' });
    io.observe(el);
  });

  // Zahl zählt hoch [data-count], sobald sie ins Bild kommt
  document.querySelectorAll('[data-count]').forEach((el) => {
    const to = Number(el.dataset.count);
    if (still.matches) return;
    el.textContent = '0';
    const io = new IntersectionObserver((es) => {
      if (!es[0].isIntersecting) return;
      io.disconnect();
      const t0 = performance.now();
      const run = (t) => {
        const k = clamp01((t - t0) / 1600);
        el.textContent = Math.round(to * (1 - Math.pow(1 - k, 3)));
        if (k < 1) requestAnimationFrame(run);
      };
      requestAnimationFrame(run);
    }, { threshold: 0.6 });
    io.observe(el);
  });
})();
