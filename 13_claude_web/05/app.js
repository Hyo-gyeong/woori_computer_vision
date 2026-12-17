'use strict';

/* ───────── 계산 (순수 함수) ─────────
   월 이율 i = 연 이율 / 12. 표시할 때만 원 단위로 반올림합니다. */

function depositCalc({ principal, months, rate, method, taxRate }) {
  const r = rate / 100, i = r / 12;
  const rows = [];
  for (let k = 1; k <= months; k++) {
    const interest = method === 'simple' ? principal * r * k / 12 : principal * (Math.pow(1 + i, k) - 1);
    rows.push({ k, interest, value: principal + interest });
  }
  const interest = rows[rows.length - 1].interest;
  const tax = interest * taxRate;
  return { principal, interest, tax, net: interest - tax, total: principal + interest - tax, rows };
}

function savingsCalc({ monthly, months, rate, method, taxRate }) {
  const r = rate / 100, i = r / 12;
  const rows = [];
  for (let k = 1; k <= months; k++) {
    const paid = monthly * k;
    let interest;
    if (method === 'simple') interest = monthly * r / 12 * k * (k + 1) / 2;
    else interest = (i === 0 ? paid : monthly * (1 + i) * (Math.pow(1 + i, k) - 1) / i) - paid;
    rows.push({ k, paid, interest, value: paid + interest });
  }
  const last = rows[rows.length - 1];
  const tax = last.interest * taxRate;
  return { paid: last.paid, interest: last.interest, tax, net: last.interest - tax, total: last.paid + last.interest - tax, rows };
}

function growth(principal, monthly, i, m) {
  const g = Math.pow(1 + i, m);
  return principal * g + (i === 0 ? monthly * m : monthly * (g - 1) / i);
}

function investCalc({ principal, monthly, rate, years }) {
  const i = rate / 100 / 12;
  const rows = [];
  for (let y = 1; y <= years; y++) {
    const invested = principal + monthly * 12 * y;
    const value = growth(principal, monthly, i, 12 * y);
    rows.push({ y, invested, value, gain: value - invested });
  }
  const last = rows[rows.length - 1];
  return { invested: last.invested, value: last.value, gain: last.gain, yieldPct: last.invested > 0 ? last.gain / last.invested * 100 : 0, rows };
}

function goalCalc({ target, current, rate, years }) {
  const i = rate / 100 / 12, n = years * 12;
  const g = Math.pow(1 + i, n);
  const need = target - current * g;
  let monthly = 0;
  if (need > 0) monthly = Math.ceil(i === 0 ? need / n : need * i / (g - 1));
  const rows = [];
  for (let y = 1; y <= years; y++) {
    const invested = current + monthly * 12 * y;
    rows.push({ y, invested, value: growth(current, monthly, i, 12 * y) });
  }
  const last = rows[rows.length - 1];
  return { monthly, reached: need <= 0, invested: last.invested, value: last.value, gain: last.value - last.invested, rows };
}

/* ───────── 화면 정의 ───────── */

const TAX_FIELDS = [
  { id: 'tax', label: '이자소득세', kind: 'seg', def: 'general',
    opts: [['general', '일반과세 15.4%'], ['exempt', '비과세'], ['custom', '직접 입력']] },
  { id: 'taxCustom', label: '세율', kind: 'dec', unit: '%', def: 9.5, min: 0, max: 100, showIf: v => v.tax === 'custom' },
];
const METHOD = { id: 'method', label: '이자 계산 방식', kind: 'seg', def: 'simple', opts: [['simple', '단리'], ['compound', '월복리']] };
const taxRateOf = v => v.tax === 'general' ? 0.154 : v.tax === 'exempt' ? 0 : v.taxCustom / 100;

const fmt = n => (Math.round(n) || 0).toLocaleString('ko-KR');
const won = n => fmt(n) + '원';
const pctText = x => String(Math.round(x * 100) / 100);

const CALCS = {
  deposit: {
    nav: '예금 이자', title: '예금 이자 계산기',
    desc: '목돈을 한 번에 맡길 때 만기에 받는 이자를 계산합니다.',
    fields: [
      { id: 'principal', label: '예치 금액', kind: 'money', unit: '원', def: 10000000, min: 1, max: 1e13 },
      { id: 'months', label: '예치 기간', kind: 'int', unit: '개월', def: 12, min: 1, max: 600 },
      { id: 'rate', label: '연 이자율', kind: 'dec', unit: '%', def: 3.5, min: 0, max: 100 },
      METHOD, ...TAX_FIELDS,
    ],
    compute(v) {
      const t = taxRateOf(v);
      const d = depositCalc({ ...v, taxRate: t });
      return {
        heroLabel: '만기 수령액 (세후)', hero: d.total,
        stats: [
          ['예치 원금', won(d.principal)],
          ['세전 이자', won(d.interest)],
          [`이자소득세 (${pctText(t * 100)}%)`, '−' + won(d.tax)],
          ['세후 이자', won(d.net), true],
        ],
        tableTitle: '월별 이자', head: ['경과', '누적 이자 (세전)', '평가 금액 (세전)'],
        rows: d.rows.map(r => [`${r.k}개월`, won(r.interest), won(r.value)]),
        note: v.method === 'simple'
          ? '단리는 원금에만 이자가 붙습니다.'
          : '연 이자율을 12로 나눈 월 이율로 매월 복리 계산합니다.',
        copy: `예금 이자 계산\n예치 ${won(d.principal)} · ${v.months}개월 · 연 ${v.rate}%`,
      };
    },
  },
  savings: {
    nav: '적금 이자', title: '적금 이자 계산기',
    desc: '매월 같은 금액을 넣을 때 만기 금액과 이자를 계산합니다.',
    fields: [
      { id: 'monthly', label: '월 납입액', kind: 'money', unit: '원', def: 500000, min: 1, max: 1e11 },
      { id: 'months', label: '납입 기간', kind: 'int', unit: '개월', def: 12, min: 1, max: 600 },
      { id: 'rate', label: '연 이자율', kind: 'dec', unit: '%', def: 3.5, min: 0, max: 100 },
      METHOD, ...TAX_FIELDS,
    ],
    compute(v) {
      const t = taxRateOf(v);
      const d = savingsCalc({ ...v, taxRate: t });
      return {
        heroLabel: '만기 수령액 (세후)', hero: d.total,
        stats: [
          ['총 납입 원금', won(d.paid)],
          ['세전 이자', won(d.interest)],
          [`이자소득세 (${pctText(t * 100)}%)`, '−' + won(d.tax)],
          ['세후 이자', won(d.net), true],
        ],
        tableTitle: '월별 내역', head: ['경과', '납입 누계', '누적 이자 (세전)', '평가 금액 (세전)'],
        rows: d.rows.map(r => [`${r.k}개월`, won(r.paid), won(r.interest), won(r.value)]),
        note: '매월 초에 납입하는 것으로 계산합니다. ' + (v.method === 'simple' ? '단리는 납입한 달수만큼만 이자가 붙습니다.' : '연 이자율을 12로 나눈 월 이율로 매월 복리 계산합니다.'),
        copy: `적금 이자 계산\n월 ${won(v.monthly)} · ${v.months}개월 · 연 ${v.rate}%`,
      };
    },
  },
  invest: {
    nav: '복리 투자 수익', title: '복리 투자 수익 계산기',
    desc: '처음 넣은 돈과 매월 적립금이 시간이 지나며 얼마가 되는지 계산합니다.',
    fields: [
      { id: 'principal', label: '시작 금액', kind: 'money', unit: '원', def: 10000000, min: 0, max: 1e13 },
      { id: 'monthly', label: '월 적립액', kind: 'money', unit: '원', def: 500000, min: 0, max: 1e11 },
      { id: 'rate', label: '연 수익률', kind: 'dec', unit: '%', def: 7, min: 0, max: 100 },
      { id: 'years', label: '투자 기간', kind: 'int', unit: '년', def: 20, min: 1, max: 100 },
    ],
    compute(v) {
      const d = investCalc(v);
      return {
        heroLabel: `${v.years}년 후 예상 자산`, hero: d.value,
        stats: [
          ['총 투자 원금', won(d.invested)],
          ['예상 수익', won(d.gain), true],
          ['원금 대비 수익률', pctText(d.yieldPct) + '%'],
        ],
        tableTitle: '연도별 자산', head: ['경과', '누적 원금', '평가 금액', '수익'],
        rows: d.rows.map(r => [`${r.y}년`, won(r.invested), won(r.value), won(r.gain)]),
        note: '세금·수수료·물가상승률은 반영하지 않았습니다. 연 수익률을 12로 나눈 월 수익률로 매월 복리 계산하고, 적립은 매월 말에 합니다.',
        copy: `복리 투자 수익 계산\n시작 ${won(v.principal)} · 월 ${won(v.monthly)} · 연 ${v.rate}% · ${v.years}년`,
      };
    },
  },
  goal: {
    nav: '목표 금액 역산', title: '목표 금액 역산 계산기',
    desc: '모으고 싶은 금액을 정하면 매월 얼마를 적립해야 하는지 계산합니다.',
    fields: [
      { id: 'target', label: '목표 금액', kind: 'money', unit: '원', def: 100000000, min: 1, max: 1e13 },
      { id: 'current', label: '현재 보유 금액', kind: 'money', unit: '원', def: 0, min: 0, max: 1e13 },
      { id: 'years', label: '목표 기간', kind: 'int', unit: '년', def: 10, min: 1, max: 100 },
      { id: 'rate', label: '연 수익률', kind: 'dec', unit: '%', def: 5, min: 0, max: 100 },
    ],
    compute(v) {
      const d = goalCalc(v);
      return {
        heroLabel: '매월 적립해야 하는 금액', hero: d.monthly,
        stats: [
          ['목표 금액', won(v.target)],
          ['총 납입 원금', won(d.invested)],
          ['예상 수익', won(d.gain), true],
        ],
        tableTitle: '연도별 자산', head: ['경과', '누적 원금', '평가 금액'],
        rows: d.rows.map(r => [`${r.y}년`, won(r.invested), won(r.value)]),
        callout: d.reached ? '현재 보유 금액만으로 목표 기간 안에 목표 금액에 도달합니다. 매월 적립하지 않아도 됩니다.' : '',
        note: '세금·수수료는 반영하지 않았습니다. 적립은 매월 말에 하고, 필요 금액은 원 단위로 올림합니다.',
        copy: `목표 금액 역산\n목표 ${won(v.target)} · 보유 ${won(v.current)} · 연 ${v.rate}% · ${v.years}년`,
      };
    },
  },
};

/* ───────── 화면 코드 ───────── */

if (typeof document !== 'undefined') {
  const $ = (s, r = document) => r.querySelector(s);
  const reduceMotion = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

  // 하나의 이징(cubic-bezier .31,.27,.15,.99)을 숫자 롤링에도 같이 씁니다.
  function bezier(x1, y1, x2, y2) {
    return t => {
      let lo = 0, hi = 1, s = t;
      for (let n = 0; n < 24; n++) {
        const x = 3 * (1 - s) * (1 - s) * s * x1 + 3 * (1 - s) * s * s * x2 + s * s * s;
        if (x < t) lo = s; else hi = s;
        s = (lo + hi) / 2;
      }
      return 3 * (1 - s) * (1 - s) * s * y1 + 3 * (1 - s) * s * s * y2 + s * s * s;
    };
  }
  const ease = bezier(0.31, 0.27, 0.15, 0.99);

  function rollTo(el, to) {
    cancelAnimationFrame(el._raf);
    const from = typeof el._v === 'number' ? el._v : to;
    el._v = to;
    const text = v => { const s = won(v); el.textContent = s; el.dataset.long = String(s.length > 13); };
    if (reduceMotion() || from === to) { text(to); return; }
    const t0 = performance.now(), dur = 300;
    const step = now => {
      const p = Math.min(1, (now - t0) / dur);
      text(from + (to - from) * ease(p));
      if (p < 1) el._raf = requestAnimationFrame(step);
    };
    el._raf = requestAnimationFrame(step);
  }

  let toastTimer;
  function toast(msg) {
    const el = $('#toast');
    el.textContent = msg;
    el.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.remove('show'), 2400);
  }

  /* 입력 필드 */
  function fieldHTML(key, f) {
    const id = `${key}-${f.id}`;
    if (f.kind === 'seg') {
      return `<div class="field" data-field="${f.id}"><span class="field-label" id="${id}-l">${f.label}</span>
        <div class="seg" role="radiogroup" aria-labelledby="${id}-l">${f.opts.map(([val, text]) =>
          `<label class="seg-opt"><input type="radio" name="${key}-${f.id}" value="${val}"${val === f.def ? ' checked' : ''}>${text}</label>`).join('')}</div></div>`;
    }
    const mode = f.kind === 'dec' ? 'decimal' : 'numeric';
    return `<div class="field" data-field="${f.id}"><label class="field-label" for="${id}">${f.label}</label>
      <div class="field-box"><input id="${id}" name="${f.id}" type="text" inputmode="${mode}" autocomplete="off" aria-describedby="${id}-e"
        value="${f.kind === 'money' ? fmt(f.def) : f.def}"><span class="unit">${f.unit}</span></div>
      <p class="error" id="${id}-e" hidden></p></div>`;
  }

  function buildPanel(key, c) {
    const sec = document.createElement('section');
    sec.className = 'panel'; sec.id = 'panel-' + key; sec.hidden = true;
    sec.setAttribute('aria-label', c.title);
    sec.innerHTML = `<form class="inputs" novalidate>${c.fields.map(f => fieldHTML(key, f)).join('')}
        <div class="inputs-actions"><button type="reset" class="btn btn-outlined">초기화</button></div></form>
      <div class="results"></div>`;
    return sec;
  }

  function readValues(sec, key) {
    const c = CALCS[key], v = {}, errors = {};
    for (const f of c.fields) {
      if (f.kind === 'seg') { v[f.id] = $(`input[name="${key}-${f.id}"]:checked`, sec).value; continue; }
    }
    for (const f of c.fields) {
      if (f.kind === 'seg') continue;
      if (f.showIf && !f.showIf(v)) { v[f.id] = 0; continue; }
      const raw = $(`[name="${f.id}"]`, sec).value.trim().replace(/,/g, '');
      const ok = f.kind === 'dec' ? /^\d+(\.\d+)?$|^\.\d+$/.test(raw) : /^\d+$/.test(raw);
      const n = ok ? Number(raw) : NaN;
      v[f.id] = n;
      if (!(n >= f.min && n <= f.max)) {
        errors[f.id] = `${f.label}은 ${fmt(f.min)}${f.unit} 이상 ${fmt(f.max)}${f.unit} 이하로 입력해주세요.`;
        if (f.kind === 'dec' && f.max === 100) errors[f.id] = `${f.label}은 0 이상 100 이하의 숫자로 입력해주세요.`;
      }
    }
    return { v, errors };
  }

  function renderResults(sec, key, res) {
    const box = $('.results', sec);
    if (!res) {
      box.innerHTML = '<p class="empty">입력값을 올바르게 채우면 결과가 표시됩니다.</p>';
      box._hero = null; return;
    }
    const hasTable = res.rows.length > 0;
    box.innerHTML = `
      <p class="hero-label">${res.heroLabel}</p>
      <p class="hero-value" aria-hidden="true"></p>
      <p class="sr-only" role="status">${res.heroLabel} ${won(res.hero)}</p>
      <dl class="stats">${res.stats.map(([l, val, strong]) =>
        `<div class="stat${strong ? ' strong' : ''}"><dt>${l}</dt><dd>${val}</dd></div>`).join('')}</dl>
      ${res.callout ? `<p class="callout"><strong>${res.callout}</strong></p>` : ''}
      <p class="callout">${res.note} 참고용 계산이며 실제 상품의 금리·세율·지급 방식과 다를 수 있습니다.</p>
      ${hasTable ? `<div class="table-head"><h2>${res.tableTitle}</h2><button type="button" class="btn btn-filled" data-copy>결과 복사</button></div>
      <div class="table-wrap" tabindex="0" role="region" aria-label="${res.tableTitle}"><table>
        <thead><tr>${res.head.map(h => `<th scope="col">${h}</th>`).join('')}</tr></thead>
        <tbody>${res.rows.map(r => `<tr>${r.map(c => `<td>${c}</td>`).join('')}</tr>`).join('')}</tbody></table></div>` : ''}`;
    const hero = $('.hero-value', box);
    hero._v = box._hero; // 이전 값에서 이어서 굴립니다.
    rollTo(hero, res.hero);
    box._hero = res.hero;
    box._copy = [res.copy, `${res.heroLabel}: ${won(res.hero)}`, ...res.stats.map(([l, val]) => `${l}: ${val}`)].join('\n');
  }

  function update(sec, key) {
    const c = CALCS[key];
    const { v, errors } = readValues(sec, key);
    for (const f of c.fields) {
      const wrap = $(`[data-field="${f.id}"]`, sec);
      if (f.showIf) wrap.hidden = !f.showIf(v);
      if (f.kind === 'seg') continue;
      const err = $('.error', wrap), input = $('input', wrap);
      const msg = errors[f.id];
      wrap.classList.toggle('invalid', !!msg);
      input.setAttribute('aria-invalid', msg ? 'true' : 'false');
      err.hidden = !msg; err.textContent = msg || '';
    }
    renderResults(sec, key, Object.keys(errors).length ? null : c.compute(v));
  }

  function formatMoneyInput(el) {
    const pos = el.selectionStart ?? el.value.length;
    const digitsBefore = el.value.slice(0, pos).replace(/\D/g, '').length;
    const digits = el.value.replace(/\D/g, '').slice(0, 14).replace(/^0+(?=\d)/, '');
    el.value = digits ? Number(digits).toLocaleString('ko-KR') : '';
    let seen = 0, caret = el.value.length;
    if (digitsBefore === 0) caret = 0;
    else for (let i = 0; i < el.value.length; i++) {
      if (/\d/.test(el.value[i]) && ++seen === digitsBefore) { caret = i + 1; break; }
    }
    el.setSelectionRange(caret, caret);
  }

  const panels = $('#panels');
  const secs = {};
  for (const [key, c] of Object.entries(CALCS)) {
    const sec = buildPanel(key, c);
    panels.appendChild(sec);
    secs[key] = sec;
    sec.addEventListener('input', e => {
      const f = CALCS[key].fields.find(x => x.id === e.target.name);
      if (f && f.kind === 'money') formatMoneyInput(e.target);
      update(sec, key);
    });
    sec.addEventListener('reset', () => {
      // reset 은 값을 되돌린 뒤에 일어나므로 한 틱 뒤에 다시 그립니다.
      setTimeout(() => update(sec, key));
    });
    sec.addEventListener('click', e => {
      if (!e.target.closest('[data-copy]')) return;
      const text = $('.results', sec)._copy;
      const done = () => toast('결과를 복사했습니다.');
      const fail = () => toast('복사하지 못했습니다. 브라우저의 클립보드 권한을 확인해주세요.');
      if (navigator.clipboard) navigator.clipboard.writeText(text).then(done, fail); else fail();
    });
    update(sec, key);
  }

  /* 해시 라우팅 */
  function route() {
    const key = CALCS[location.hash.slice(1)] ? location.hash.slice(1) : 'deposit';
    for (const [k, sec] of Object.entries(secs)) sec.hidden = k !== key;
    document.querySelectorAll('[data-nav]').forEach(a => {
      if (a.dataset.nav === key) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
    });
    $('#page-title').textContent = CALCS[key].title;
    $('#page-desc').textContent = CALCS[key].desc;
    document.title = `${CALCS[key].title} · 모아보다`;
  }
  addEventListener('hashchange', route);
  route();

  /* 테마 */
  const root = document.documentElement, toggle = $('#theme-toggle');
  const paint = () => { toggle.textContent = root.classList.contains('dark') ? '라이트 모드' : '다크 모드'; };
  toggle.addEventListener('click', () => {
    const dark = root.classList.toggle('dark');
    try { localStorage.setItem('moabogda-theme', dark ? 'dark' : 'light'); } catch (e) {}
    paint();
  });
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', e => {
    let saved = null;
    try { saved = localStorage.getItem('moabogda-theme'); } catch (err) {}
    if (!saved) { root.classList.toggle('dark', e.matches); paint(); }
  });
  paint();
}

if (typeof module !== 'undefined') module.exports = { depositCalc, savingsCalc, investCalc, goalCalc };
