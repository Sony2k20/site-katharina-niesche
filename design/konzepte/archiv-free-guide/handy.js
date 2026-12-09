// Das gezeichnete Handy der Free-Guide-Seite · Runde 3 (08.12.2026). Nur für varianten/.
// Der Abschnitt bleibt beim Scrollen stehen (Laptop und Smartphone), Moment für Moment:
// 1 Profilbild, 2 Bio, 3 Reel, 4 Kommentare, 5 zurück aufs Profil, die DMs kommen rein.
// Bei reduzierter Bewegung steht er nicht, dann wählt man die Momente in einer Liste.
// Dazu Abschnitt 04: fünf Fragen, nach jeder Antwort ein kurzer Impuls.
(() => {
  const mq = window.matchMedia('(prefers-reduced-motion: no-preference)');
  const still = window.matchMedia('(prefers-reduced-motion: reduce)');
  const head = () => parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--head')) || 84;
  const jobs = [];

  // ---------- Abschnitt 02 ----------
  document.querySelectorAll('[data-hd]').forEach((sec) => {
    const pin = sec.querySelector('.hd-pin');
    const fors = [...sec.querySelectorAll('[data-for]')];
    const gos = [...sec.querySelectorAll('[data-hd-go]')];
    const phone = sec.querySelector('.hd-art .hd-phone');
    let step = 0;

    const set = (n) => {
      if (n === step) return;
      step = n;
      sec.dataset.step = String(n);
      fors.forEach((el) => {
        const f = Number(el.dataset.for);
        el.classList.toggle('is-now', f === n);
        el.classList.toggle('is-past', f < n);
      });
      gos.forEach((b) => b.setAttribute('aria-current', String(Number(b.dataset.hdGo) === n)));
    };

    // Rahmen zeichnet sich einmal auf, sobald der Abschnitt ins Bild kommt
    const seen = () => {
      if (sec.classList.contains('is-in') || sec.getBoundingClientRect().top > window.innerHeight * 0.7) return;
      sec.classList.add('is-in');
      if (!phone) return;
      phone.querySelectorAll('.hd-frame [pathLength]').forEach((ln) => {
        if (still.matches) { ln.style.strokeDashoffset = '0'; return; }
        const d = parseFloat(ln.style.getPropertyValue('--d')) || 0;
        ln.animate([{ strokeDashoffset: 1 }, { strokeDashoffset: 0 }], { duration: 1600, delay: 100 + d * 220, easing: 'cubic-bezier(.2, .7, .2, 1)', fill: 'forwards' });
      });
    };
    set(1);

    const per = () => window.innerHeight * 0.62;
    const measure = () => {
      const on = mq.matches;
      sec.classList.toggle('is-pinned', on);
      sec.style.height = on ? `${pin.offsetHeight + 4 * per() + window.innerHeight * 0.4}px` : '';
    };
    const tick = () => {
      seen();
      if (!sec.classList.contains('is-pinned')) return;
      const t = (head() - sec.getBoundingClientRect().top) / per();
      set(Math.max(1, Math.min(5, 1 + Math.floor(t))));
    };
    gos.forEach((b) => b.addEventListener('click', () => {
      const n = Number(b.dataset.hdGo);
      if (sec.classList.contains('is-pinned')) {
        window.scrollTo({ top: window.scrollY + sec.getBoundingClientRect().top - head() + (n - 1) * per() + 4, behavior: 'smooth' });
        return;
      }
      set(n);
    }));
    jobs.push({ measure, tick });
  });

  const all = () => { jobs.forEach((j) => j.measure()); jobs.forEach((j) => j.tick()); };
  let raf = 0;
  window.addEventListener('scroll', () => { if (!raf) raf = requestAnimationFrame(() => { raf = 0; jobs.forEach((j) => j.tick()); }); }, { passive: true });
  window.addEventListener('resize', all);
  [mq, still].forEach((m) => m.addEventListener('change', all));
  window.addEventListener('load', all);
  if (document.fonts) document.fonts.ready.then(all);
  all();

  // ---------- Abschnitt 04: fünf Fragen, nach jeder Antwort ein Impuls ----------
  // Je Frage: [Antwort „Ja, genau“, Antwort „Eher nicht“], jeweils [kurz und warm, Impuls]
  const FB = [
    [['Stark, dass du dranbleibst.', 'So viel Effort ist schon die halbe Miete. Wenn trotzdem wenig zurückkommt, liegt es selten an der Menge. Oft fehlt nur ein Puzzlestück, das deine Wunschkunden sofort sehen und du nicht.'],
      ['Wie schön, bei dir kommt schon was zurück.', 'Dann lohnt sich der Blick, warum genau. Wer versteht, was funktioniert, kann es öfter machen.']],
    [['Inspiration holen ist gut.', 'Pass nur auf, dass du nicht ins Kopieren rutschst. Du siehst bei anderen nur das fertige Ergebnis. Groß geworden sind sie, weil sie ihren eigenen Weg gefunden haben.'],
      ['Richtig gut, du bleibst bei dir.', 'Genau das macht dich wiedererkennbar. Deine Wunschkunden folgen dir, weil du anders bist, nicht weil du aussiehst wie alle.']],
    [['Ehrliche Antwort.', 'Von innen sieht man das kaum. Du kennst deine ganze Geschichte, deine Wunschkunden sehen nur ein paar Kacheln und eine Bio. Genau diesen Blick holst du dir mit dem Guide.'],
      ['Du weißt, wer du bist.', 'Bleibt nur die Frage, ob deine Wunschkunden das genauso sehen. Mit dem Guide prüfst du es Station für Station.']],
    [['Total verständlich.', 'Mit dem Guide legst du direkt los, kostenlos und in deinem Tempo.'],
      ['Du willst lieber mit Begleitung starten?', 'Dann lass uns im Strategie-Infocall schauen, wo du gerade stehst und was dein nächster Schritt ist.']],
    [['Dann bist du hier richtig.', 'Der Guide nimmt dich mit auf den Weg deiner Wunschkunden, vom ersten Blick bis zum Link in deiner Bio.'],
      ['Auch okay.', 'Manchmal ist gerade nicht der Moment. Der Guide läuft dir nicht weg.']],
  ];
  const SAY = [
    ['Dann bist du wahrscheinlich <i>schon weiter.</i>', 'Wenn es trotzdem nicht bucht, liegt es oft tiefer als an deinem Profil. Lass uns im Strategie-Infocall schauen, woran es hakt.'],
    ['Der Guide gibt dir den Blick von außen, <i>der dir gerade fehlt.</i>', 'Du gehst dein Profil einmal mit den Augen deiner Wunschkunden durch und weißt danach, wo du ansetzt.'],
    ['Der Guide ist <i>genau für dich.</i>', 'Hol ihn dir und schau dir dein Profil an, wie deine Wunschkunden es sehen.'],
  ];
  const show = (out, verdict, text, { go = false, call = false } = {}) => {
    out.querySelector('.gd-verdict').innerHTML = verdict;
    out.querySelector('.gd-out-text').textContent = text;
    out.querySelector('[data-go]').hidden = !go;
    out.querySelector('[data-call]').hidden = !call;
    out.classList.remove('is-new'); void out.offsetWidth; out.classList.add('is-new');
  };
  const level = (n, max) => (n / max <= 0.25 ? 0 : n / max <= 0.65 ? 1 : 2);

  document.querySelectorAll('[data-gq]').forEach((box) => {
    const qs = [...box.querySelectorAll('.gq-q')];
    const bars = [...box.querySelectorAll('.gq-bars span')];
    const stage = box.querySelector('.gq-stage');
    const ans = box.querySelector('.gq-ans');
    const fb = box.querySelector('.gq-fb');
    const next = box.querySelector('.gq-next');
    const res = box.querySelector('.gq-result');
    const count = box.querySelector('.gq-count');
    let i = 0;
    let yes = 0;
    const draw = () => {
      qs.forEach((q, k) => q.classList.toggle('is-on', k === i));
      bars.forEach((b, k) => { b.classList.toggle('is-past', k < i); b.classList.toggle('is-now', k === i); });
      count.textContent = `Frage ${i + 1} von ${qs.length}`;
      ans.hidden = false;
      fb.hidden = true;
    };
    const finish = () => {
      bars.forEach((x) => { x.classList.add('is-past'); x.classList.remove('is-now'); });
      stage.hidden = true;
      res.hidden = false;
      // Frage 4 „Eher nicht“ heißt: lieber mit Begleitung, dann zeigen wir den Infocall mit an
      const lv = level(yes, qs.length);
      show(res.querySelector('.gd-out'), SAY[lv][0], SAY[lv][1], { go: lv >= 1, call: lv === 0 || box.dataset.withHelp === '1' });
      res.querySelector('.gd-verdict').focus?.();
    };
    ans.querySelectorAll('button').forEach((b) => b.addEventListener('click', () => {
      const a = Number(b.dataset.a);
      yes += a;
      if (i === 3) box.dataset.withHelp = a ? '0' : '1';
      const [h, t] = FB[i][a ? 0 : 1];
      fb.querySelector('.gq-fb-h').textContent = h;
      fb.querySelector('.gq-fb-t').textContent = t;
      next.textContent = i + 1 < qs.length ? 'Nächste Frage' : 'Zu deinem Ergebnis';
      ans.hidden = true;
      fb.hidden = false;
      bars[i].classList.add('is-past');
      next.focus();
    }));
    next.addEventListener('click', () => {
      i += 1;
      if (i < qs.length) { draw(); ans.querySelector('button').focus(); return; }
      finish();
    });
    box.querySelector('.gq-again').addEventListener('click', () => {
      i = 0; yes = 0; box.dataset.withHelp = '0'; stage.hidden = false; res.hidden = true; draw();
      ans.querySelector('button').focus();
    });
    draw();
  });
})();
