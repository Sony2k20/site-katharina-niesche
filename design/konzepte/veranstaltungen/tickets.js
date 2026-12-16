/* Ticket-Labor (Runde 4, 16.12.2026)
   Zeichnet jede Ticket-Hälfte als eigene SVG-Form: runde Ecken außen, Kerben an der Perforation,
   die Kante an der Perforation glatt, gezackt oder gestanzt (halbe Löcher). Beide Hälften teilen
   dieselben Punkte, darum passen sie zusammen und bleiben auch abgerissen vollständige Formen. */
(() => {
  const NS = 'http://www.w3.org/2000/svg';
  const R = 18;      // runde Ecke außen
  const N = 16;      // Kerbe an der Perforation
  const STEP = { zig: 9, scallop: 15 };
  const AMP = 3;     // Zackenhöhe
  const HOLE = 3.5;  // Radius der Stanzlöcher

  function seamPoints(len, edge) {
    const s = N, e = len - N, span = e - s;
    if (edge === 'zig') {
      const m = Math.max(2, Math.round(span / STEP.zig));
      return Array.from({ length: m + 1 }, (_, k) => ({ t: s + (k * span) / m, o: k === 0 || k === m ? 0 : (k % 2 ? AMP : -AMP) }));
    }
    const n = Math.max(1, Math.floor(span / STEP.scallop));
    const pad = (span - (n - 1) * STEP.scallop) / 2;
    return Array.from({ length: n }, (_, j) => ({ t: s + pad + j * STEP.scallop }));
  }

  // Kante entlang der Perforation. vertical: Naht senkrecht (x fest), sonst waagerecht (y fest).
  function seamEdge(edge, vertical, fixed, len, ascending) {
    const P = (t, o = 0) => (vertical ? `${fixed + o} ${t}` : `${t} ${fixed + o}`);
    let pts = seamPoints(len, edge);
    if (!ascending) pts = pts.slice().reverse();
    if (edge === 'zig') return pts.map((p) => `L ${P(p.t, p.o)}`).join(' ');
    return pts.map((p) => {
      const a = ascending ? p.t - HOLE : p.t + HOLE;
      const b = ascending ? p.t + HOLE : p.t - HOLE;
      return `L ${P(a)} A ${HOLE} ${HOLE} 0 0 0 ${P(b)}`;
    }).join(' ');
  }

  // Form im Uhrzeigersinn. seam: Seite mit Perforation ('right' | 'left' | 'top' | 'bottom').
  function shape(w, h, seam, edge) {
    const notch = {
      tl: seam === 'left' || seam === 'top', tr: seam === 'right' || seam === 'top',
      br: seam === 'right' || seam === 'bottom', bl: seam === 'left' || seam === 'bottom',
    };
    const c = (k) => (notch[k] ? N : R);
    const arc = (k, x, y) => `A ${c(k)} ${c(k)} 0 0 ${notch[k] ? 0 : 1} ${x} ${y}`;
    const side = (name, x, y, vertical, fixed, len, asc) =>
      seam === name && edge !== 'straight' ? seamEdge(edge, vertical, fixed, len, asc) + ` L ${x} ${y}` : `L ${x} ${y}`;
    return [
      `M ${c('tl')} 0`,
      side('top', w - c('tr'), 0, false, 0, w, true),
      arc('tr', w, c('tr')),
      side('right', w, h - c('br'), true, w, h, true),
      arc('br', w - c('br'), h),
      side('bottom', c('bl'), h, false, h, w, false),
      arc('bl', 0, h - c('bl')),
      side('left', 0, c('tl'), true, 0, h, false),
      arc('tl', c('tl'), 0),
      'Z',
    ].join(' ');
  }

  function svgFor(piece) {
    let svg = piece.querySelector(':scope > .tx-svg');
    if (!svg) {
      svg = document.createElementNS(NS, 'svg');
      svg.setAttribute('class', 'tx-svg');
      svg.setAttribute('aria-hidden', 'true');
      for (const cls of ['tx-echo', 'tx-shape']) {
        const p = document.createElementNS(NS, 'path');
        p.setAttribute('class', cls);
        p.setAttribute('pathLength', '1');
        svg.append(p);
      }
      piece.prepend(svg);
    }
    return svg;
  }

  function draw(tx) {
    const main = tx.querySelector('.tx-main');
    const stub = tx.querySelector('.tx-stub');
    const edge = tx.dataset.edge || 'straight';
    const m = main.getBoundingClientRect();
    const s = stub.getBoundingClientRect();
    const stacked = stub.offsetTop >= main.offsetTop + main.offsetHeight - 2;
    tx.classList.toggle('is-stacked', stacked);
    for (const [piece, w, h, seam] of [
      [main, main.offsetWidth, main.offsetHeight, stacked ? 'bottom' : 'right'],
      [stub, stub.offsetWidth, stub.offsetHeight, stacked ? 'top' : 'left'],
    ]) {
      const svg = svgFor(piece);
      svg.setAttribute('viewBox', `0 0 ${w} ${h}`);
      const d = shape(w, h, seam, edge);
      svg.querySelectorAll('path').forEach((p) => p.setAttribute('d', d));
    }
    // Perforation als eigene Linie (nur bei glatter Kante)
    let perf = tx.querySelector(':scope > .tx-perf');
    if (edge === 'straight') {
      if (!perf) {
        perf = document.createElementNS(NS, 'svg');
        perf.setAttribute('class', 'tx-perf');
        perf.setAttribute('aria-hidden', 'true');
        perf.append(document.createElementNS(NS, 'line'));
        tx.append(perf);
      }
      const W = tx.offsetWidth, H = tx.offsetHeight;
      perf.setAttribute('viewBox', `0 0 ${W} ${H}`);
      const l = perf.firstChild;
      const pos = stacked ? stub.offsetTop : stub.offsetLeft;
      const a = stacked ? [N, pos, main.offsetWidth - N, pos] : [pos, N, pos, main.offsetHeight - N];
      ['x1', 'y1', 'x2', 'y2'].forEach((k, i) => l.setAttribute(k, a[i]));
    }
    void m; void s;
  }

  const ro = new ResizeObserver((entries) => entries.forEach((e) => draw(e.target)));
  document.querySelectorAll('.tx').forEach((tx) => { draw(tx); ro.observe(tx); });
  document.fonts && document.fonts.ready.then(() => document.querySelectorAll('.tx').forEach(draw));

  // Animation nochmal abspielen
  document.querySelectorAll('[data-replay]').forEach((btn) => btn.addEventListener('click', () => {
    const scope = btn.closest('section');
    scope.querySelectorAll('.tx').forEach((tx) => {
      tx.classList.remove('is-in');
      void tx.offsetWidth;
      requestAnimationFrame(() => tx.classList.add('is-in'));
    });
  }));
})();
