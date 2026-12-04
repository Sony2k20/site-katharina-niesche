import { links } from '../data/links';

// Selbstcheck der Startseite (aus Runde 7, Spiegel 2)
// Links die Frage mit untereinanderstehenden Antworten. Nach dem Klick steht rechts Katharinas Rückmeldung
// genau zu dieser Antwort; erst mit „Weiter“ geht es zur nächsten Frage.
// Am Ende: links eine Auswertung als zusammenhängender Text, rechts die Empfehlung mit Begründung.
// Danach geht bei den drei Wegen die empfohlene Karte auf und bekommt den Hinweis „Deine Empfehlung“.
// Alle Texte sind Entwürfe in Katharinas Sprache und warten auf ihre Freigabe.
(() => {
  const root = document.querySelector('[data-selbstcheck2]');
  if (!root) return;

  const STAGES = ['Einchecken', 'Schmerzpunkt', 'Ziel', 'Weg'];
  // [Schlüssel, Antwort, Rückmeldung]
  const Q = [
    { key: 'stand', stage: 0, q: 'Wo stehst du gerade?', a: [
      ['neu', 'Ich habe Ausbildungen und Leidenschaft, aber noch kein Business',
        'Ausbildung, Bücher, vielleicht schon ein eigener Coach: Das Fundament hast du. Was noch fehlt, ist der Plan, wie daraus ein Business wird, mit dem du Geld verdienst. Und genau das kann man lernen.'],
      ['vertiefen', 'Ich coache schon und will vertiefen, was ich aufgebaut habe',
        'Du coachst schon. Respekt, so weit kommen viele gar nicht erst. Jetzt geht es darum zu checken, was schon funktioniert und wo es noch klemmt.'],
      ['sichtbar', 'Ich bin sichtbar, aber kaum jemand bucht',
        'Sichtbar bist du schon, und das ist die halbe Miete. Wenn trotzdem kaum jemand bucht, liegt es selten an zu wenig Content. Meistens fühlen sich einfach nicht die Richtigen angesprochen.']] },
    { key: 'dauer', stage: 0, q: 'Wie lange beschäftigt dich dein Business schon?', a: [
      ['start', 'Ich stehe ganz am Anfang',
        'Perfekter Zeitpunkt. Du kannst es direkt richtig aufbauen, statt später alles wieder umbauen zu müssen.'],
      ['mitte', '1 bis 2 Jahre',
        'Ein, zwei Jahre heißt: Du hast schon einiges ausprobiert. Lange genug, um zu checken, dass mehr vom Gleichen nicht reicht.'],
      ['lang', '3 Jahre und mehr',
        'Drei Jahre und mehr, und du bist immer noch dran. Das zeigt, wie viel Bock du hast. Jetzt ist es Zeit, dass sich das auch auszahlt.']] },
    { key: 'schmerz', stage: 1, q: 'Was hält dich nachts wach?', a: [
      ['zielgruppe', 'Ich weiß nicht, wen genau ich ansprechen soll',
        'Kenn ich. Man will niemanden ausschließen und spricht dann irgendwie alle an. Das Problem: Dann fühlt sich keine gemeint. Je klarer du weißt, für wen du da bist, desto leichter wird alles andere.'],
      ['angebot', 'Ich zweifle, ob mein Angebot das Richtige ist',
        'Gut, dass du das so ehrlich sagst. Wenn du selbst nicht zu hundert Prozent hinter deinem Angebot stehst, merkt das jede, die überlegt zu buchen. Ein gutes Angebot passt zu dir und löst ein ganz konkretes Problem.'],
      ['content', 'Ich poste und poste, aber es kommt nichts zurück',
        'Viel posten und nichts kommt zurück, das ist frustrierend. Meistens liegt es nicht an der Menge, sondern daran, dass dein Content nicht die Frau anspricht, die bei dir buchen soll.'],
      ['pitch', 'Ich kann nicht in einem Satz sagen, was ich mache',
        'Wenn du nicht in einem Satz sagen kannst, was du machst, kann es auch niemand weitererzählen. Die gute Nachricht: Ein klarer Pitch ist kein Talent, sondern Handwerk.']] },
    { key: 'insta', stage: 1, q: 'Wie zeigst du dich auf Instagram?', a: [
      ['nie', 'Noch gar nicht',
        'Dann hast du sogar einen Vorteil: Du kannst von Anfang an zeigen, wer du bist, statt erst alte Posts aufzuräumen. Sichtbarkeit fängt mit dem ersten Post an, nicht mit dem perfekten.'],
      ['karussell', 'Mit Karussells, aber nicht vor der Kamera',
        'Karussells sind ein guter Start. Gebucht wirst du aber, wenn die Leute dich spüren: deine Stimme, dein Gesicht, deinen Vibe. Die Kamera ist am Anfang ungewohnt, aber genau da entsteht Vertrauen.'],
      ['kamera', 'Regelmäßig, auch vor der Kamera',
        'Stark, du zeigst dich schon vor der Kamera. Das trauen sich viele nicht. Jetzt geht es darum, dass das, was du sagst, genau deine Wunschkunden trifft.']] },
    { key: 'ziel', stage: 2, q: 'Welches Ziel verfolgst du mit deinem Coaching-Business?', a: [
      ['hobby', 'Ein schönes Hobby, um nebenbei Menschen zu helfen',
        'Völlig okay. Nicht jede will davon leben, und das muss auch nicht sein.'],
      ['standbein', 'Ein zweites Standbein neben dem Job',
        'Ein zweites Standbein ist ein klares Ziel. Dafür brauchst du ein Angebot, das sich gut verkaufen lässt, ohne dass es dich neben dem Job jede freie Minute kostet.'],
      ['leben', 'Ich will komplett davon leben',
        'Komplett davon leben heißt: kein Job mehr, der dich absichert. Dafür brauchst du regelmäßig zahlende Kunden und ein Angebot mit einem Preis, von dem du wirklich leben kannst. Ambitioniert. Und machbar.']] },
    { key: 'wann', stage: 2, q: 'Bis wann soll das Realität sein?', a: [
      ['6m', 'In den nächsten 6 Monaten', 'Sportlich. Machbar, wenn du ab jetzt mit klarem Plan arbeitest statt mit To-do-Listen.'],
      ['1j', 'Innerhalb eines Jahres', 'Realistisch. Ein Jahr reicht, wenn jeder Monat auf das Ziel einzahlt.'],
      ['offen', 'Irgendwann, ohne Druck', 'Irgendwann ist kein Datum. Ein Ziel ohne Termin bleibt ein Wunsch.']] },
    { key: 'zeit', stage: 2, q: 'Wie viel Zeit hast du pro Woche für dein Business?', a: [
      ['wenig', 'Weniger als 5 Stunden',
        'Ehrlich: Das ist zu wenig, wenn du dir ein Business aufbauen willst, von dem du irgendwann leben kannst. Selbst mit einer 1:1-Begleitung, die dir einen strategischen Fahrplan gibt und sagt, was worauf aufbaut, reichen weniger als fünf Stunden pro Woche nicht. Schau mal, wo du dir mehr Zeit freischaufeln kannst.'],
      ['basis', '5 bis 6 Stunden',
        'Das ist machbar. Vor allem, wenn du nicht allein rumprobierst, sondern mit einer 1:1-Begleitung und einem strategischen Plan arbeitest. Dann zählt jede dieser Stunden.'],
      ['optimal', '7 bis 10 Stunden',
        'Optimal. Mit so viel Zeit kommst du richtig schnell voran.'],
      ['viel', 'Mehr als 10 Stunden',
        'Da steckt richtig Bock drin. Wichtig ist nur, dass die Stunden in die richtigen Dinge fließen und nicht in noch eine Weiterbildung.']] },
    { key: 'weg', stage: 3, q: 'Wie willst du jetzt weitergehen?', a: [
      ['selbst', 'Erst mal selbst checken, mit einer Vorlage', 'Gut, dass du erst selbst hinschaust. Ehrlich zu dir zu sein, ist der erste Schritt.'],
      ['begleitung', 'Mit fester Begleitung an meiner Seite', 'Du willst es nicht mehr allein versuchen. Das ist keine Schwäche, das ist eine Entscheidung.'],
      ['kennen', 'Ich möchte in einem persönlichen Gespräch mit dir herausfinden, wo ich stehe, und dich dabei kennenlernen', 'Sehr gern. Im Gespräch schauen wir gemeinsam drauf, wo du stehst, und du lernst mich dabei direkt kennen.']] },
  ];

  // Bausteine der Auswertung: was schon gut ist, wo das meiste Potenzial liegt, wohin es gehen soll
  const SUM = {
    stand: { neu: 'Du bringst Ausbildung und Leidenschaft mit, aber noch kein Business.',
             vertiefen: 'Du coachst schon und hast dir etwas aufgebaut.',
             sichtbar: 'Du bist schon sichtbar, und das ist die halbe Miete.' },
    dauer: { start: 'Du stehst ganz am Anfang und kannst es direkt richtig aufbauen.',
             mitte: 'Seit ein, zwei Jahren bist du dran und hast schon einiges ausprobiert.',
             lang: 'Seit drei Jahren oder länger bist du dran. Das zeigt, wie viel Bock du hast.' },
    gut: { kamera: 'Stark ist, dass du dich schon vor der Kamera zeigst.',
           karussell: 'Gut ist, dass du schon postest und dranbleibst.',
           nie: 'Dass du auf Instagram noch bei null startest, ist kein Nachteil: Du kannst es von Anfang an richtig machen.' },
    hebel: { zielgruppe: 'Was dich jetzt am meisten weiterbringt: glasklare Wunschkunden. Solange du alle ansprichst, fühlt sich keiner gemeint.',
             angebot: 'Was dich jetzt am meisten weiterbringt: ein Angebot, hinter dem du zu hundert Prozent stehst und das ein konkretes Problem löst.',
             content: 'Was dich jetzt am meisten weiterbringt: Content, der genau die Frau anspricht, die bei dir buchen soll. Nicht mehr Posts, sondern die richtigen.',
             pitch: 'Was dich jetzt am meisten weiterbringt: ein Satz, mit dem du klar sagst, was du machst und für wen.' },
    noch: { karussell: 'Und trau dich vor die Kamera, denn da entsteht Vertrauen.', nie: 'Und fang an, dich zu zeigen. Der erste Post muss nicht perfekt sein.' },
    zeit: { wenig: 'Mit weniger als fünf Stunden pro Woche wird es allerdings knapp, selbst mit Begleitung. Plan mindestens fünf, sechs ein, sonst bleibt es beim Irgendwann.',
            basis: 'Mit fünf, sechs Stunden pro Woche ist das machbar, wenn du gezielt nach einem klaren Plan arbeitest.',
            optimal: 'Mit sieben bis zehn Stunden pro Woche hast du dafür optimale Voraussetzungen.',
            viel: 'Mit über zehn Stunden pro Woche hast du richtig viel Power. Jetzt muss sie nur in die richtigen Dinge fließen.' },
    ziel: { standbein: 'Dein Ziel ist ein zweites Standbein neben dem Job', leben: 'Dein Ziel ist, komplett davon zu leben' },
    wann: { '6m': ', und zwar in den nächsten sechs Monaten. Sportlich, aber machbar mit einem klaren Plan.',
            '1j': ', und zwar innerhalb eines Jahres. Das ist realistisch.',
            offen: '. Gib dem Ziel ein Datum, dann wird es ernst.' },
  };

  const WAY = { guide: 0, umbau: 1, neubau: 2 };
  const ans = {};
  let step = 0;

  const recommend = () => {
    const base = ans.stand === 'neu' ? 'neubau' : 'umbau';
    if (ans.ziel === 'hobby') return { kind: 'hobby', way: 'guide' };
    if (ans.weg === 'selbst') return { kind: 'guide', way: 'guide' };
    if (ans.weg === 'kennen') return { kind: 'call', way: base };
    return { kind: base, way: base };
  };

  const summary = () => {
    if (ans.ziel === 'hobby') return [SUM.stand[ans.stand], 'Coaching ist für dich ein schönes Hobby, und das darf es auch bleiben.'].join(' ');
    return [SUM.stand[ans.stand], SUM.dauer[ans.dauer], SUM.gut[ans.insta], SUM.hebel[ans.schmerz], SUM.noch[ans.insta] || '',
      SUM.ziel[ans.ziel] + SUM.wann[ans.wann], SUM.zeit[ans.zeit]].filter(Boolean).join(' ');
  };

  const verdict = () => {
    const r = recommend();
    const toWay = `<a class="link" href="#wege" data-sc-goto="${WAY[r.way]}">Zu deinem Weg</a>`;
    const call = `<a class="btn" href="${links.infocall}">Strategie-Infocall buchen</a>`;
    const guide = `<a class="btn" href="${links.guide}">Free Guide holen</a>`;
    const check = 'Ob das wirklich passt, checken wir vorher gemeinsam im kostenlosen Strategie-Infocall.';
    const V = {
      hobby: ['Ganz ehrlich: Dann brauchst du mich wahrscheinlich nicht. <i>Und das ist völlig okay.</i>',
        'Hol dir trotzdem unbedingt den Free Guide. Damit checkst du selbst, wo du stehst und was du für dich noch ausbauen möchtest.', guide],
      guide: ['Meine Empfehlung: <i>der Free Guide.</i>',
        'Du willst erst mal selbst ran. Mit dem Guide schaust du dein Instagram mit den Augen deiner Wunschkunden an und siehst schwarz auf weiß, wo es hakt.', guide + toWay],
      call: ['Lass uns sprechen: <i>im Strategie-Infocall.</i>',
        `Nach deinen Antworten spricht viel für ${r.way === 'neubau' ? 'den Neubau' : 'den Umbau'}. In 45 Minuten 1:1 schauen wir gemeinsam drauf, wo du stehst, wo du hin willst und was dich gerade abhält. Und du lernst mich dabei direkt kennen.`, call + toWay],
      umbau: ['Meine Empfehlung: <i>der Umbau.</i>',
        `Dein Business steht schon. Wir bauen es nicht neu, sondern machen es klar: wer deine Wunschkunden sind, was du anbietest, wie du auftrittst und wie du im Gespräch verkaufst. Vier Monate, 1:1. ${check}`, call + toWay],
      neubau: ['Meine Empfehlung: <i>der Neubau.</i>',
        `Du baust von Grund auf, und zwar auf deiner eigenen Geschichte: Zielgruppe, Angebot, Sichtbarkeit und Verkauf. Sechs Monate, 1:1. ${check}`, call + toWay],
    }[r.kind];
    return { h: V[0], p: V[1], btns: V[2], way: WAY[r.way] };
  };

  root.innerHTML = `
    <ol class="sc-stages" aria-label="Etappen">${STAGES.map((s, i) => `<li><span>${s}</span></li>`).join('')}</ol>
    <div class="sc2-body">
      <div class="sc2-main"></div>
      <aside class="sc2-side" aria-live="polite"></aside>
    </div>`;
  const main = root.querySelector('.sc2-main');
  const side = root.querySelector('.sc2-side');
  const stages = [...root.querySelectorAll('.sc-stages li')];
  const setStages = (cur, done) => stages.forEach((li, i) => {
    li.classList.toggle('is-done', done || i < cur);
    li.classList.toggle('is-current', !done && i === cur);
  });

  // Bei „Hobby“ fallen die Fragen nach dem Zeitpunkt und der Zeit pro Woche weg
  const skip = (i) => ans.ziel === 'hobby' && ['wann', 'zeit'].includes(Q[i]?.key);
  const nextIndex = (i) => { let n = i + 1; while (skip(n)) n += 1; return n; };
  const prevIndex = (i) => { let n = i - 1; while (skip(n)) n -= 1; return n; };
  const isLast = () => nextIndex(step) >= Q.length;

  const showFeedback = (animate) => {
    const item = Q[step];
    const picked = item.a.find(([k]) => k === ans[item.key]);
    if (!picked) {
      side.innerHTML = `<p class="tag">Meine Rückmeldung</p><p class="sc2-hint">Klick die Antwort an, die am ehesten passt. Hier bekommst du direkt meine ehrliche Rückmeldung dazu.</p>`;
      return;
    }
    side.innerHTML = `<div class="sc2-fb${animate ? ' is-new' : ''}"><p class="tag">Meine Rückmeldung</p><p class="sc2-echo">${picked[1]}</p><p class="sc2-text">${picked[2]}</p></div>`;
  };

  const render = () => {
    root.classList.remove('is-done');
    const item = Q[step];
    setStages(item.stage, false);
    const has = Boolean(ans[item.key]);
    main.innerHTML = `
      <div class="sc-q">
        <p class="sc-count"><span>${STAGES[item.stage]}</span><span>Frage ${Q.indexOf(item) + 1} von ${Q.length}</span></p>
        <h3 class="sc-title" tabindex="-1">${item.q}</h3>
        <div class="sc-answers" role="radiogroup" aria-label="${item.q}">
          ${item.a.map(([k, t]) => `<button type="button" role="radio" data-k="${k}" aria-checked="${ans[item.key] === k}" aria-pressed="${ans[item.key] === k}">${t}</button>`).join('')}
        </div>
        <div class="sc2-nav">
          <button type="button" class="btn sc2-next"${has ? '' : ' disabled'}>${isLast() ? 'Zur Auswertung' : 'Weiter'}</button>
          ${step > 0 ? '<button type="button" class="sc-back">Zurück</button>' : ''}
        </div>
      </div>`;
    showFeedback(false);
  };

  const openWay = (i, scroll) => {
    document.querySelectorAll('[data-way]').forEach((c) => {
      const on = Number(c.dataset.way) === i;
      c.classList.toggle('is-open', on);
      c.classList.toggle('is-rec', on);
    });
    document.querySelector('.wege2')?.classList.add('has-open');
    if (scroll) document.getElementById('wege')?.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  };

  const finish = () => {
    const v = verdict();
    root.classList.add('is-done');
    setStages(0, true);
    main.innerHTML = `<div class="sc-q"><p class="sc-count"><span>Deine Auswertung</span></p><h3 class="sc-title" tabindex="-1">Das sagt <i>dein Selbstcheck.</i></h3><p class="sc2-sum">${summary()}</p><button type="button" class="sc-back sc-again">Noch mal von vorne</button></div>`;
    side.innerHTML = `<div class="sc2-fb is-new"><p class="tag">Meine Empfehlung</p><h3 class="sc-verdict">${v.h}</h3><p class="sc-p">${v.p}</p><div class="actions">${v.btns}</div></div>`;
    main.querySelector('.sc-title').focus({ preventScroll: true });
    openWay(v.way, false);
  };

  root.addEventListener('click', (e) => {
    const a = e.target.closest('.sc-answers button');
    if (a) {
      const item = Q[step];
      ans[item.key] = a.dataset.k;
      if (item.key === 'ziel' && a.dataset.k === 'hobby') { delete ans.wann; delete ans.zeit; }
      main.querySelectorAll('.sc-answers button').forEach((b) => { const on = b === a; b.setAttribute('aria-pressed', on); b.setAttribute('aria-checked', on); });
      const next = main.querySelector('.sc2-next');
      next.disabled = false;
      next.textContent = isLast() ? 'Zur Auswertung' : 'Weiter';
      showFeedback(true);
      return;
    }
    if (e.target.closest('.sc2-next')) {
      if (isLast()) finish();
      else { step = nextIndex(step); render(); main.querySelector('.sc-title').focus({ preventScroll: true }); }
      // auf dem Handy wieder zur Frage hochspringen, falls sie aus dem Bild gerutscht ist
      const t = main.querySelector('.sc-count');
      if (t && t.getBoundingClientRect().top < 80) t.scrollIntoView({ block: 'start' });
      return;
    }
    if (e.target.closest('.sc-again')) {
      Object.keys(ans).forEach((k) => delete ans[k]); step = 0;
      document.querySelectorAll('[data-way]').forEach((c) => c.classList.remove('is-open', 'is-rec'));
      document.querySelector('.wege2')?.classList.remove('has-open');
      render(); main.querySelector('.sc-title').focus({ preventScroll: true }); return;
    }
    if (e.target.closest('.sc-back')) {
      step = prevIndex(step);
      render(); return;
    }
    const go = e.target.closest('[data-sc-goto]');
    if (go) { e.preventDefault(); openWay(Number(go.dataset.scGoto), true); }
  });

  render();
})();
