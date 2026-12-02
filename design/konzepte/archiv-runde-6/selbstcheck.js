// Selbstcheck (Runde 6): sieben Fragen in vier Etappen, danach eine Zusammenfassung in Katharinas Stimme
// und eine Empfehlung. Die passende Spalte bei den drei Wegen geht auf.
// Gleiche Logik für alle Varianten; das Aussehen steuert data-variant am Container:
//   gespraech  eine Frage pro Bildschirm
//   reise      Etappen als Weglinie über der Frage
//   spiegel    links die Frage, rechts wächst die Zusammenfassung live mit
(() => {
  const root = document.querySelector('[data-selbstcheck]');
  if (!root) return;
  const variant = root.dataset.variant;

  const STAGES = ['Einchecken', 'Schmerzpunkt', 'Ziel', 'Weg'];
  const Q = [
    { key: 'stand', stage: 0, q: 'Wo stehst du gerade?', a: [
      ['neu', 'Ich habe Ausbildungen und Leidenschaft, aber noch kein Business'],
      ['vertiefen', 'Ich coache schon und will vertiefen, was ich aufgebaut habe'],
      ['sichtbar', 'Ich bin sichtbar, aber kaum jemand bucht']] },
    { key: 'dauer', stage: 0, q: 'Wie lange beschäftigt dich dein Business schon?', a: [
      ['start', 'Ich stehe ganz am Anfang'], ['mitte', '1 bis 2 Jahre'], ['lang', '3 Jahre und mehr']] },
    { key: 'schmerz', stage: 1, q: 'Was hält dich nachts wach?', a: [
      ['zielgruppe', 'Ich weiß nicht, wen genau ich ansprechen soll'],
      ['angebot', 'Ich zweifle, ob mein Angebot das Richtige ist'],
      ['content', 'Ich poste und poste, aber es kommt nichts zurück'],
      ['pitch', 'Ich kann nicht in einem Satz sagen, was ich mache']] },
    { key: 'insta', stage: 1, q: 'Wie zeigst du dich auf Instagram?', a: [
      ['nie', 'Noch gar nicht'], ['karussell', 'Mit Karussells, aber nicht vor der Kamera'], ['kamera', 'Regelmäßig, auch vor der Kamera']] },
    { key: 'ziel', stage: 2, q: 'Welches Ziel verfolgst du mit deinem Coaching-Business?', a: [
      ['hobby', 'Ein schönes Hobby, um nebenbei Menschen zu helfen'], ['standbein', 'Ein zweites Standbein neben dem Job'], ['leben', 'Ich will komplett davon leben']] },
    { key: 'wann', stage: 2, q: 'Bis wann soll das Realität sein?', a: [
      ['6m', 'In den nächsten 6 Monaten'], ['1j', 'Innerhalb eines Jahres'], ['offen', 'Irgendwann, ohne Druck']] },
    { key: 'weg', stage: 3, q: 'Wie willst du jetzt weitergehen?', a: [
      ['selbst', 'Erst mal selbst checken, mit einer Vorlage'], ['begleitung', 'Mit fester Begleitung an meiner Seite'], ['kennen', 'Erst mal dich kennenlernen und gemeinsam draufschauen']] },
  ];

  // Sätze für die Zusammenfassung (Entwurf, in Katharinas Stimme)
  const S = {
    stand: { neu: 'Du hast Weiterbildungen und Leidenschaft, aber noch kein Business.',
             vertiefen: 'Du coachst schon und hast dir etwas aufgebaut, das du vertiefen willst.',
             sichtbar: 'Du bist sichtbar, aber es buchen zu wenige.' },
    dauer: { start: 'Du stehst noch ganz am Anfang. Gut so: Du kannst es von Beginn an richtig bauen.',
             mitte: 'Du bist seit ein, zwei Jahren dran. Lange genug, um zu wissen, dass „mehr vom Gleichen“ nicht reicht.',
             lang: 'Du bist seit drei Jahren oder länger dran. Zeit, dass es sich auszahlt.' },
    schmerz: { zielgruppe: ['deine Wunschkundin', 'Solange du alle ansprichst, fühlt sich niemand gemeint.'],
               angebot: ['dein Angebot', 'Wenn du selbst zweifelst, spürt das jede, die überlegt zu buchen.'],
               content: ['dein Content', 'Mehr posten bringt nichts, solange sich die Richtigen nicht angesprochen fühlen.'],
               pitch: ['dein Pitch', 'Wenn du nicht in einem Satz sagen kannst, was du machst, kann es deine Wunschkundin auch nicht.'] },
    insta: { nie: 'Auf Instagram zeigst du dich noch nicht. Sichtbarkeit beginnt mit dem ersten Post, nicht mit dem perfekten.',
             karussell: 'Du postest, aber nicht vor der Kamera. Gebucht wirst du, wenn man dich spürt.',
             kamera: 'Du zeigst dich schon vor der Kamera. Das ist ein starkes Fundament.' },
    ziel: { standbein: 'Du willst ein zweites Standbein neben dem Job', leben: 'Du willst komplett davon leben' },
    wann: { '6m': ', in den nächsten sechs Monaten. Sportlich und machbar, wenn du jetzt mit einem klaren Plan losgehst.',
            '1j': ', innerhalb eines Jahres. Realistisch, mit einem klaren Plan.',
            offen: ', ohne festen Termin. Mein Tipp: Gib deinem Ziel ein Datum.' },
  };
  const WAY = { guide: 0, umbau: 1, neubau: 2 };
  const NAME = { guide: 'den Free Guide', umbau: 'den Umbau', neubau: 'den Neubau' };

  const ans = {};
  let step = 0;

  const recommend = () => {
    const base = ans.stand === 'neu' ? 'neubau' : 'umbau';
    if (ans.ziel === 'hobby') return { kind: 'hobby', way: 'guide' };
    if (ans.weg === 'selbst') return { kind: 'guide', way: 'guide' };
    if (ans.weg === 'kennen') return { kind: 'call', way: base };
    return { kind: base, way: base };
  };

  // Sätze der Zusammenfassung aus allen bisherigen Antworten
  const lines = () => {
    const out = [];
    if (ans.stand) out.push(S.stand[ans.stand]);
    if (ans.dauer) out.push(S.dauer[ans.dauer]);
    if (ans.schmerz) { const [n, t] = S.schmerz[ans.schmerz]; out.push(`Dein größter Hebel ist gerade <b>${n}</b>. ${t}`); }
    if (ans.insta) out.push(S.insta[ans.insta]);
    if (ans.ziel === 'hobby') out.push('Coaching ist für dich ein schönes Hobby.');
    else if (ans.ziel) out.push(S.ziel[ans.ziel] + (ans.wann ? S.wann[ans.wann] : '.'));
    return out;
  };

  const verdict = () => {
    const r = recommend();
    const toWay = `<a class="link" href="#wege" data-sc-goto="${WAY[r.way]}">Zu deinem Weg</a>`;
    const call = '<a class="btn" href="#">Strategie-Infocall buchen</a>';
    const guide = '<a class="btn" href="#">Free Guide holen</a>';
    if (r.kind === 'hobby') return { h: 'Ganz ehrlich: Dann brauchst du mich wahrscheinlich nicht. <i>Und das ist völlig okay.</i>',
      p: 'Hol dir trotzdem unbedingt den Free Guide. Damit checkst du selbst bei dir ein, wo du stehst und was du für dich noch ausbauen möchtest.', btns: guide, way: r.way };
    if (r.kind === 'guide') return { h: 'Ich empfehle dir: <i>den Free Guide.</i>',
      p: 'Du willst erst mal selbst ran. Mit dem Guide schaust du dein Instagram mit den Augen deiner Wunschkundin an, von der Bio bis zum Angebot. Und siehst, wo es wirklich hakt.', btns: guide + toWay, way: r.way };
    if (r.kind === 'call') return { h: 'Lass uns sprechen: <i>im Strategie-Infocall.</i>',
      p: `Nach dem, was du erzählst, spricht viel für ${NAME[r.way]}. Im Infocall finden wir es gemeinsam heraus: wo du stehst, wo du hin willst und was dich abhält. Und du merkst, ob wir miteinander können.`, btns: call + toWay, way: r.way };
    return { h: `Ich empfehle dir: <i>${NAME[r.kind]}.</i>`,
      p: r.kind === 'umbau' ? 'Dein Business steht. Jetzt geht es darum, dass es klar auftritt und gebucht wird. Ob der Umbau wirklich passt, klären wir vorher im kostenlosen Strategie-Infocall.'
        : 'Du baust von Grund auf, und zwar auf deiner eigenen Geschichte. Ob der Neubau wirklich passt, klären wir vorher im kostenlosen Strategie-Infocall.',
      btns: call + toWay, way: r.way };
  };

  // ---------- Grundgerüst
  root.innerHTML = `
    <ol class="sc-stages" aria-label="Etappen">${STAGES.map((s, i) => `<li data-stage="${i}"><span>${s}</span></li>`).join('')}</ol>
    <div class="sc-body">
      <div class="sc-main" aria-live="polite"></div>
      ${variant === 'spiegel' ? '<aside class="sc-mirror" aria-label="Deine Zusammenfassung"><p class="tag">Dein Spiegel</p><ul class="sc-lines"></ul><div class="sc-mirror-end"></div></aside>' : ''}
    </div>`;
  const main = root.querySelector('.sc-main');
  const stages = [...root.querySelectorAll('.sc-stages li')];
  const mirror = root.querySelector('.sc-lines');
  const mirrorEnd = root.querySelector('.sc-mirror-end');

  const setStages = (cur, done) => stages.forEach((li, i) => {
    li.classList.toggle('is-done', done || i < cur);
    li.classList.toggle('is-current', !done && i === cur);
  });

  const paintMirror = () => {
    if (!mirror) return;
    const ls = lines();
    mirror.innerHTML = ls.length ? ls.map((l, i) => `<li style="--i:${i}">${l}</li>`).join('')
      : '<li class="sc-empty">Mit jeder Antwort entsteht hier dein Bild: wo du stehst, was dich bremst und wo du hin willst.</li>';
  };

  const render = () => {
    root.classList.remove('is-done');
    const item = Q[step];
    setStages(item.stage, false);
    main.innerHTML = `
      <div class="sc-q is-entering">
        <p class="sc-count"><span>${STAGES[item.stage]}</span><span>Frage ${step + 1} von ${Q.length}</span></p>
        <h3 class="sc-title" tabindex="-1">${item.q}</h3>
        <div class="sc-answers" role="group" aria-label="${item.q}">
          ${item.a.map(([k, t]) => `<button type="button" data-k="${k}" aria-pressed="${ans[item.key] === k}">${t}</button>`).join('')}
        </div>
        ${step > 0 ? '<button type="button" class="sc-back">Zurück</button>' : ''}
      </div>`;
    requestAnimationFrame(() => main.querySelector('.sc-q')?.classList.remove('is-entering'));
    paintMirror();
  };

  const finish = () => {
    const v = verdict();
    root.classList.add('is-done');
    setStages(0, true);
    const summary = `<ul class="sc-sum">${lines().map((l) => `<li>${l}</li>`).join('')}</ul>`;
    const end = `<h3 class="sc-verdict">${v.h}</h3><p class="sc-p">${v.p}</p><div class="actions">${v.btns}</div><button type="button" class="sc-back sc-again">Noch mal von vorne</button>`;
    if (variant === 'spiegel') {
      // links die Empfehlung, rechts bleibt der Spiegel mit allen Sätzen stehen
      main.innerHTML = `<div class="sc-q"><p class="sc-count"><span>Dein Ergebnis</span></p><h3 class="sc-verdict" tabindex="-1">${v.h}</h3><p class="sc-p">${v.p}</p><div class="actions">${v.btns}</div><button type="button" class="sc-back sc-again">Noch mal von vorne</button></div>`;
      paintMirror();
    } else {
      main.innerHTML = `<div class="sc-result"><p class="sc-count"><span>Anhand deines Selbstchecks</span></p>${summary}${end}</div>`;
    }
    main.querySelector('.sc-title, .sc-verdict')?.focus?.();
    openWay(WAY[v.way], false);
  };

  // Spalte bei den drei Wegen öffnen
  const openWay = (i, scroll) => {
    const cols = [...document.querySelectorAll('[data-way]')];
    cols.forEach((c) => c.classList.toggle('is-open', Number(c.dataset.way) === i));
    document.querySelector('.cols')?.classList.add('has-open');
    if (scroll) document.getElementById('wege')?.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  };

  root.addEventListener('click', (e) => {
    const a = e.target.closest('.sc-answers button');
    if (a) {
      ans[Q[step].key] = a.dataset.k;
      a.setAttribute('aria-pressed', 'true');
      // Hobby: Zeitfrage überspringen
      if (Q[step].key === 'ziel' && a.dataset.k === 'hobby') delete ans.wann;
      setTimeout(() => {
        step += 1;
        if (Q[step]?.key === 'wann' && ans.ziel === 'hobby') step += 1;
        if (step >= Q.length) finish(); else { render(); main.querySelector('.sc-title').focus({ preventScroll: true }); }
      }, 260);
      return;
    }
    if (e.target.closest('.sc-again')) {
      Object.keys(ans).forEach((k) => delete ans[k]); step = 0;
      if (mirrorEnd) mirrorEnd.innerHTML = '';
      document.querySelectorAll('[data-way]').forEach((c) => c.classList.remove('is-open'));
      document.querySelector('.cols')?.classList.remove('has-open');
      render(); return;
    }
    if (e.target.closest('.sc-back')) {
      step -= 1;
      if (Q[step]?.key === 'wann' && ans.ziel === 'hobby') step -= 1;
      Q.slice(step + 1).forEach((q) => delete ans[q.key]);
      render(); return;
    }
    const go = e.target.closest('[data-sc-goto]');
    if (go) { e.preventDefault(); openWay(Number(go.dataset.scGoto), true); }
  });

  render();
})();
