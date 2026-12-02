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
