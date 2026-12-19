// Konzept 1: Das enge Verzeichnis scrollt in sich selbst. Es rückt den Abschnitt, der gerade gelesen
// wird, in den sichtbaren Bereich, ohne die Seite zu bewegen. Das Hervorheben selbst macht website.js.
(() => {
  const list = document.querySelector('.rt-toc-tight ol');
  if (!list) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  new MutationObserver(() => {
    const a = list.querySelector('a[aria-current="true"]');
    if (!a || list.scrollHeight <= list.clientHeight) return;
    const li = a.parentElement;
    const top = li.offsetTop;
    const bottom = top + li.offsetHeight;
    if (top < list.scrollTop + 24 || bottom > list.scrollTop + list.clientHeight - 24) {
      list.scrollTo({ top: top - list.clientHeight / 3, behavior: reduce ? 'auto' : 'smooth' });
    }
  }).observe(list, { attributes: true, subtree: true, attributeFilter: ['aria-current'] });
})();
