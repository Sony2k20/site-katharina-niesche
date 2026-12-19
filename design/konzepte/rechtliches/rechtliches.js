// Konzept 3: Inhaltsverzeichnis neben dem Text.
(() => {
  const toc = document.querySelector('.rt-toc');
  if (!toc) return;

  // Höhe des Verzeichnisses an die Spalte geben. Damit hört es auf mitzulaufen,
  // sobald das Textende unten am Bildschirm ankommt (siehe .rt-toc-col in rechtliches.css).
  const col = toc.parentElement;
  const setHeight = () => col.style.setProperty('--toc-h', `${toc.offsetHeight}px`);
  setHeight();
  new ResizeObserver(setHeight).observe(toc);

  // Der Abschnitt, der gerade gelesen wird, ist im Verzeichnis hervorgehoben (aria-current).
  const links = [...toc.querySelectorAll('a')];
  const byId = new Map(links.map((a) => [a.hash.slice(1), a]));
  const mark = (id) => links.forEach((a) => a.setAttribute('aria-current', String(a === byId.get(id))));
  const seen = new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) mark(e.target.id); });
  }, { rootMargin: '-30% 0px -60% 0px' });
  byId.forEach((_, id) => { const el = document.getElementById(id); if (el) seen.observe(el); });
})();
