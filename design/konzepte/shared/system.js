// Gemeinsames Verhalten der Konzepte aus Runde 4:
// Handy-Menü, sanftes Einblenden (mit Staffelung), Lesefortschritt in der Kopfzeile,
// Reiter (Tabs) und Pausenknopf für das Laufband.
document.documentElement.classList.add('js');

(() => {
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

  // Kinder von [data-stagger] erscheinen nacheinander; data-stagger="reverse" von hinten nach vorn
  document.querySelectorAll('[data-stagger]').forEach((group) => {
    const kids = [...group.children];
    const reverse = group.dataset.stagger === 'reverse';
    kids.forEach((el, i) => {
      el.classList.add('reveal');
      el.style.setProperty('--i', reverse ? kids.length - 1 - i : i);
    });
  });
  const seen = new IntersectionObserver((entries) => entries.forEach((e) => {
    if (e.isIntersecting) { e.target.classList.add('is-in'); seen.unobserve(e.target); }
  }), { rootMargin: '0px 0px -12% 0px' });
  document.querySelectorAll('.reveal, [data-watch]').forEach((el) => seen.observe(el));

  // Lesefortschritt als feine Linie unter der Kopfzeile
  const bar = document.querySelector('.progress');
  if (bar) {
    const update = () => {
      const max = document.documentElement.scrollHeight - innerHeight;
      bar.style.setProperty('--p', max > 0 ? (scrollY / max).toFixed(4) : 0);
    };
    addEventListener('scroll', update, { passive: true });
    update();
  }

  // Reiter: role="tablist" mit Buttons, die über aria-controls ihr Panel zeigen
  document.querySelectorAll('[role="tablist"]').forEach((list) => {
    const tabs = [...list.querySelectorAll('[role="tab"]')];
    const select = (tab) => tabs.forEach((t) => {
      const on = t === tab;
      t.setAttribute('aria-selected', String(on));
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
    });
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => select(t));
      t.addEventListener('keydown', (e) => {
        if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
        const next = tabs[(i + (e.key === 'ArrowRight' ? 1 : tabs.length - 1)) % tabs.length];
        select(next); next.focus();
      });
    });
  });

  // Laufband anhalten und weiterlaufen lassen
  document.querySelectorAll('[data-marquee-toggle]').forEach((btn) => {
    const target = document.getElementById(btn.getAttribute('aria-controls'));
    btn.addEventListener('click', () => {
      const paused = target.classList.toggle('is-paused');
      btn.setAttribute('aria-pressed', String(paused));
      btn.textContent = paused ? 'Weiter' : 'Pause';
    });
  });

  // Waagerechte Leiste mit Pfeilen
  document.querySelectorAll('[data-rail]').forEach((wrap) => {
    const rail = wrap.querySelector('.rail');
    wrap.querySelectorAll('[data-dir]').forEach((b) => b.addEventListener('click', () => {
      rail.scrollBy({ left: Number(b.dataset.dir) * rail.clientWidth * .8, behavior: 'smooth' });
    }));
  });
})();

// ---------------------------------------------------------------- Runde 5
(() => {
  // Text, der beim Scrollen Wort für Wort hell wird
  const blocks = [...document.querySelectorAll('[data-highlight]')];
  blocks.forEach((el) => {
    el.innerHTML = el.textContent.trim().split(/\s+/).map((w) => `<span class="w">${w}</span>`).join(' ');
  });
  if (blocks.length) {
    const paint = () => blocks.forEach((el) => {
      const r = el.getBoundingClientRect();
      const ratio = Math.min(1, Math.max(0, (innerHeight * .82 - r.top) / (r.height + innerHeight * .35)));
      const words = el.querySelectorAll('.w');
      const lit = Math.round(ratio * words.length);
      words.forEach((w, i) => w.classList.toggle('on', i < lit));
    });
    addEventListener('scroll', paint, { passive: true });
    addEventListener('resize', paint);
    paint();
  }

  // Roter Faden: feine Linie am linken Rand füllt sich mit dem Lesefortschritt
  const thread = document.querySelector('.thread');
  if (thread) {
    const fill = thread.querySelector('.thread-fill');
    const marks = [...document.querySelectorAll('[data-mark]')];
    thread.querySelector('.thread-dots').innerHTML = marks.map((m) => `<li><a href="#${m.id}" aria-label="${m.dataset.mark}"><span>${m.dataset.mark}</span></a></li>`).join('');
    const links = [...thread.querySelectorAll('a')];
    const update = () => {
      const max = document.documentElement.scrollHeight - innerHeight;
      fill.style.transform = `scaleY(${max > 0 ? scrollY / max : 0})`;
      let current = 0;
      marks.forEach((m, i) => { if (m.getBoundingClientRect().top < innerHeight * .5) current = i; });
      links.forEach((a, i) => { a.classList.toggle('is-past', i <= current); a.classList.toggle('is-active', i === current); });
    };
    addEventListener('scroll', update, { passive: true });
    update();
  }
})();
