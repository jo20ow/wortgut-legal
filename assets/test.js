// Wortschatz-Test. Läuft nur im Browser: kein Speicher, keine Anfragen nach außen.
(() => {
  const alle = JSON.parse(document.getElementById('aufgaben').textContent);
  const test = document.getElementById('test');
  const $ = s => test.querySelector(s);
  const teile = [...test.querySelectorAll('[data-teil]')];
  const zeige = name => { teile.forEach(t => { t.hidden = t.dataset.teil !== name; }); document.querySelector('.ueber').hidden = name === 'frage'; scrollTo(0, 0); };
  const el = (art, text, klasse) => { const e = document.createElement(art); if (text) e.textContent = text; if (klasse) e.className = klasse; return e; };

  // Dieselbe Nummer ergibt überall dieselben Fragen in derselben Reihenfolge.
  const zufall = nr => () => { nr = nr + 0x6D2B79F5 | 0; let t = Math.imul(nr ^ nr >>> 15, 1 | nr); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const mische = (liste, z) => { const a = [...liste]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(z() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const ziehe = nr => {
    const z = zufall(nr), felder = new Set(), raus = [];
    for (const stufe of [1, 2, 3]) {
      let n = 0;
      for (const a of mische(alle.filter(a => a.stufe === stufe), z)) {
        if (n === 4) break;
        if (felder.has(a.feld)) continue;
        felder.add(a.feld); n++;
        raus.push({ ...a, woerter: mische(a.woerter, z) });
      }
    }
    return raus;
  };

  const ganz = (wert, von, bis) => /^\d{1,4}$/.test(wert || '') && +wert >= von && +wert <= bis ? +wert : null;
  const adresse = new URLSearchParams(location.search);
  let nr = ganz(adresse.get('n'), 1, 9999);
  const zuSchlagen = nr === null ? null : ganz(adresse.get('p'), 0, 12);
  if (nr !== null) {
    $('.fordert').hidden = false;
    $('.fordert').textContent = zuSchlagen === null ? `Das ist Test Nummer ${nr}.` : `Test Nummer ${nr}: Hier hat schon jemand ${zuSchlagen} von 12 getroffen. Und du?`;
  }

  let fragen = [], stand = [], i = 0;
  const starte = () => { if (nr === null) nr = 1 + Math.floor(Math.random() * 9999); fragen = ziehe(nr); stand = []; i = 0; frage(); };

  function frage() {
    const a = fragen[i];
    zeige('frage');
    $('.nr').textContent = `Satz ${i + 1} von ${fragen.length}`;
    $('.balken i').style.width = `${100 * i / fragen.length}%`;
    const [vor, nach] = a.satz.split('___'), luecke = el('span', '…', 'luecke');
    $('.satz').replaceChildren(vor, luecke, nach);
    $('.antwort').replaceChildren();
    $('.weiter').hidden = true;
    $('[data-teil=frage] .wahl').replaceChildren(...a.woerter.map(w => {
      const b = el('button', w.wort); b.type = 'button'; b.onclick = () => antworte(w, luecke); return b;
    }));
    if (i) $('.nr').focus({ preventScroll: true });
  }

  function antworte(w, luecke) {
    const a = fragen[i], richtig = w.wort === a.antwort, ziel = a.woerter.find(x => x.wort === a.antwort);
    stand.push({ a, w, ziel, richtig });
    for (const b of $('[data-teil=frage] .wahl').children) {
      b.disabled = true;
      if (b.textContent === a.antwort) b.className = 'ja'; else if (b.textContent === w.wort) b.className = 'nein';
    }
    luecke.textContent = a.antwort; luecke.classList.add('voll');
    const p = el('p'); p.append(el('b', `${a.antwort}: `), ziel.regel);
    $('.antwort').replaceChildren(el('p', richtig ? 'Getroffen.' : 'Knapp daneben.', richtig ? 'treffer' : 'treffer daneben-p'), el('p', a.frage, 'leitfrage'), p);
    if (!richtig) { const q = el('p', '', 'leise'); q.append(el('b', `${w.wort}: `), w.regel); $('.antwort').append(q); }
    $('.balken i').style.width = `${100 * (i + 1) / fragen.length}%`;
    $('.weiter').textContent = i + 1 < fragen.length ? 'Weiter' : 'Ergebnis zeigen';
    $('.weiter').hidden = false; $('.weiter').focus({ preventScroll: true });
    $('.weiter').scrollIntoView({ block: 'nearest' });
  }

  const punkte = () => stand.filter(s => s.richtig).length;
  function ende() {
    const n = punkte();
    zeige('ende');
    $('.punkte').textContent = `${n} von ${fragen.length} getroffen`;
    $('.fazit').textContent = n === 12 ? 'Alle. Da hat jemand ein feines Ohr.' : n >= 9 ? 'Du triffst fast immer das genaue Wort.' : n >= 6 ? 'Meist getroffen, ein paarmal lag das Nachbarwort näher.' : 'Die Nachbarwörter waren heute stark. Genau dafür gibt es den Test.';
    $('.reihe').replaceChildren(...stand.map(s => el('i', '', s.richtig ? 'ja' : 'nein')));
    const daneben = stand.filter(s => !s.richtig);
    $('.daneben').hidden = !daneben.length;
    $('.fehler').replaceChildren(...daneben.map(s => {
      const li = el('li'), satz = el('p', '', 'satz'), [vor, nach] = s.a.satz.split('___');
      satz.append(vor, el('span', s.a.antwort, 'luecke voll'), nach);
      const f = el('p', s.a.frage, 'leitfrage');
      const p = el('p'); p.append(el('b', `${s.a.antwort}: `), s.ziel.regel);
      const q = el('p', '', 'leise'); q.append(el('b', `${s.w.wort}: `), s.w.regel);
      li.append(satz, f, p, q); return li;
    }));
    $('.geteilt').textContent = 'Wer deinen Link öffnet, bekommt dieselben zwölf Fragen.';
    $('.punkte').focus({ preventScroll: true });
  }

  async function teile_mit() {
    const n = punkte(), url = `https://wortgut.app/test/?n=${nr}&p=${n}`;
    const text = `Wortschatz-Test: Ich habe ${n} von 12 getroffen. ${stand.map(s => s.richtig ? '🟩' : '⬜').join('')} Und du?`;
    try {
      if (navigator.share) { await navigator.share({ text, url }); return; }
      await navigator.clipboard.writeText(`${text}\n${url}`);
      $('.geteilt').textContent = 'Kopiert. Du kannst den Text jetzt einfügen.';
    } catch (e) {
      if (e && e.name === 'AbortError') return;
      $('.geteilt').textContent = url;
    }
  }

  $('[data-teil=start] .los').hidden = false;
  $('[data-teil=start] .los').onclick = starte;
  $('.weiter').onclick = () => { i++; i < fragen.length ? frage() : ende(); };
  $('.teilen').onclick = teile_mit;
  $('.neu').onclick = () => { nr = null; starte(); };
  if (/Android/i.test(navigator.userAgent)) { $('.fuer-iphone').hidden = true; $('.fuer-android').hidden = false; }
})();
