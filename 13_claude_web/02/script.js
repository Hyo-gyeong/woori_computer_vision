'use strict';

/* ---------- 계산 엔진 (eval 미사용: 토크나이저 + 재귀 하강 파서) ---------- */

let deg = true;

const NAMES = ['asin', 'acos', 'atan', 'sin', 'cos', 'tan', 'exp', 'log', 'ln', 'e'];

function tokenize(src) {
  const toks = [];
  let i = 0;
  while (i < src.length) {
    const c = src[i];
    if (/[\d.]/.test(c)) {
      let j = i;
      while (j < src.length && /[\d.]/.test(src[j])) j++;
      const s = src.slice(i, j);
      if (s === '.' || !/^\d*\.?\d*$/.test(s)) throw new Error('number');
      toks.push({ t: 'num', v: parseFloat(s) });
      i = j;
    } else if (c === 'π') { toks.push({ t: 'num', v: Math.PI }); i++; }
    else if (c === '√') { toks.push({ t: 'fn', v: 'sqrt' }); i++; }
    else if (c === '∛') { toks.push({ t: 'fn', v: 'cbrt' }); i++; }
    else if ('+−×÷^'.includes(c)) { toks.push({ t: 'op', v: c }); i++; }
    else if (c === '(' || c === ')') { toks.push({ t: c }); i++; }
    else if (c === '!' || c === '%') { toks.push({ t: 'post', v: c }); i++; }
    else {
      const name = NAMES.find(n => src.startsWith(n, i));
      if (!name) throw new Error('char');
      if (name === 'e') toks.push({ t: 'num', v: Math.E });
      else toks.push({ t: 'fn', v: name });
      i += name.length;
    }
  }
  return toks;
}

const clean = v => parseFloat(v.toPrecision(12));
const tiny = v => (Math.abs(v) < 1e-12 ? 0 : v);

function factorial(n) {
  if (!Number.isInteger(n) || n < 0 || n > 170) throw new Error('factorial');
  let r = 1;
  for (let k = 2; k <= n; k++) r *= k;
  return r;
}

function applyFn(name, x) {
  const rad = deg ? (x * Math.PI) / 180 : x;
  switch (name) {
    case 'sin': return tiny(Math.sin(rad));
    case 'cos': return tiny(Math.cos(rad));
    case 'tan':
      if (Math.abs(Math.cos(rad)) < 1e-12) throw new Error('tan');
      return tiny(Math.tan(rad));
    case 'asin': { const r = Math.asin(x); return deg ? (r * 180) / Math.PI : r; }
    case 'acos': { const r = Math.acos(x); return deg ? (r * 180) / Math.PI : r; }
    case 'atan': { const r = Math.atan(x); return deg ? (r * 180) / Math.PI : r; }
    case 'ln': return Math.log(x);
    case 'log': return Math.log10(x);
    case 'exp': return Math.exp(x);
    case 'sqrt': return Math.sqrt(x);
    case 'cbrt': return Math.cbrt(x);
  }
  throw new Error('fn');
}

function evaluate(src) {
  let open = 0;
  for (const ch of src) { if (ch === '(') open++; else if (ch === ')') open--; }
  if (open < 0) throw new Error('paren');
  const toks = tokenize(src + ')'.repeat(open)); // 닫지 않은 괄호는 자동으로 닫음
  let p = 0;

  const peek = () => toks[p];
  const isOp = (...vs) => peek() && peek().t === 'op' && vs.includes(peek().v);

  function parseExpr() {
    let v = parseTerm();
    while (isOp('+', '−')) {
      const o = toks[p++].v;
      const r = parseTerm();
      v = o === '+' ? v + r : v - r;
    }
    return v;
  }
  function parseTerm() {
    let v = parseUnary();
    for (;;) {
      const tk = peek();
      if (isOp('×')) { p++; v *= parseUnary(); }
      else if (isOp('÷')) { p++; const d = parseUnary(); if (d === 0) throw new Error('div0'); v /= d; }
      else if (tk && (tk.t === 'num' || tk.t === 'fn' || tk.t === '(')) v *= parseUnary(); // 2π, 3(4)
      else return v;
    }
  }
  function parseUnary() {
    if (isOp('−')) { p++; return -parseUnary(); }
    if (isOp('+')) { p++; return parseUnary(); }
    return parsePower();
  }
  function parsePower() {
    const b = parsePostfix();
    if (isOp('^')) { p++; return Math.pow(b, parseUnary()); } // 우결합
    return b;
  }
  function parsePostfix() {
    let v = parsePrimary();
    while (peek() && peek().t === 'post') {
      v = toks[p++].v === '!' ? factorial(v) : v / 100;
    }
    return v;
  }
  function expect(t) { if (!peek() || peek().t !== t) throw new Error('expected ' + t); p++; }
  function parsePrimary() {
    const tk = toks[p++];
    if (!tk) throw new Error('end');
    if (tk.t === 'num') return tk.v;
    if (tk.t === '(') { const v = parseExpr(); expect(')'); return v; }
    if (tk.t === 'fn') { expect('('); const v = parseExpr(); expect(')'); return applyFn(tk.v, v); }
    throw new Error('unexpected');
  }

  const v = parseExpr();
  if (p < toks.length) throw new Error('trailing');
  if (!Number.isFinite(v)) throw new Error('range');
  return clean(v);
}

function fmt(n) {
  if (n === 0) return '0';
  const a = Math.abs(n);
  let s;
  if (a >= 1e15 || a < 1e-6) {
    const [m, e] = n.toExponential(11).split('e');
    const ex = parseInt(e, 10);
    s = parseFloat(m) + '×10^' + (ex < 0 ? '(' + ex + ')' : ex);
  } else {
    s = String(clean(n));
  }
  return s.replace(/-/g, '−');
}

if (typeof module !== 'undefined') {
  module.exports = { evaluate, fmt, setDeg: v => { deg = v; } };
}

/* ---------- UI ---------- */

if (typeof document !== 'undefined') {
  const KEY = 'sci-calc-history';
  const LAB = {
    sin: ['sin', 'sin⁻¹'], cos: ['cos', 'cos⁻¹'], tan: ['tan', 'tan⁻¹'],
    ln: ['ln', 'eˣ'], log: ['log', '10ˣ'], sqrt: ['√', '∛'], sq: ['x²', 'x³'],
  };
  const INS = {
    sin: ['sin(', 'asin('], cos: ['cos(', 'acos('], tan: ['tan(', 'atan('],
    ln: ['ln(', 'exp('], log: ['log(', '10^('], sqrt: ['√(', '∛('], sq: ['^2', '^3'],
  };
  const OPERAND_END = /[\d)π!%e]$/;

  let expr = '', lastExpr = '', justEvaluated = false, err = false;
  let second = false, mem = 0, history = [];
  try { history = JSON.parse(localStorage.getItem(KEY)) || []; } catch (_) { history = []; }

  const $ = id => document.getElementById(id);
  const mainEl = $('main'), topEl = $('top');

  function begin(cont) {
    if (err) { expr = ''; err = false; justEvaluated = false; return; }
    if (justEvaluated) { if (!cont) expr = ''; justEvaluated = false; }
  }
  const useSecond = () => { if (second) { second = false; syncToggles(); } };

  function addDigit(d) {
    begin(false);
    if (d === '.') {
      const m = expr.match(/[\d.]*$/)[0];
      if (m.includes('.')) return;
      expr += m === '' ? '0.' : '.';
      return;
    }
    if (/(^|[^\d.])0$/.test(expr)) expr = expr.slice(0, -1);
    expr += d;
  }
  function addOp(o) {
    begin(true);
    const c = expr.slice(-1);
    if (expr === '') { if (o === '−') expr = '−'; return; }
    if (c === '(') { if (o === '−') expr += o; return; }
    if ('+−×÷^'.includes(c)) {
      if (o === '−' && '×÷^'.includes(c)) { expr += o; return; }
      expr = expr.replace(/[+−×÷^]+$/, '');
      if (expr === '') { if (o === '−') expr = '−'; return; }
    }
    expr += o;
  }
  function addFn(s) { begin(false); expr += s; }
  function addPost(s) {
    begin(true);
    if (!OPERAND_END.test(expr)) return;
    expr += s;
  }
  function addConst(c) { begin(false); expr += c; }
  function closeParen() {
    begin(true);
    const open = (expr.match(/\(/g) || []).length - (expr.match(/\)/g) || []).length;
    if (open > 0 && OPERAND_END.test(expr)) expr += ')';
  }
  function negate() {
    begin(true);
    let m = expr.match(/\(−([\d.]+)\)$/);
    if (m) { expr = expr.slice(0, -m[0].length) + m[1]; return; }
    m = expr.match(/[\d.]+$/);
    if (m) { expr = expr.slice(0, -m[0].length) + '(−' + m[0] + ')'; return; }
    if (expr === '' || '×÷^('.includes(expr.slice(-1))) expr += '−';
  }
  function backspace() {
    if (err) { clearAll(); return; }
    justEvaluated = false;
    expr = /(?:a?sin|a?cos|a?tan|ln|log|exp|[√∛])\($/.test(expr)
      ? expr.replace(/(?:a?sin|a?cos|a?tan|ln|log|exp|[√∛])\($/, '')
      : expr.slice(0, -1);
  }
  function clearAll() { expr = ''; lastExpr = ''; justEvaluated = false; err = false; }

  function equals() {
    if (err || expr === '' || justEvaluated) return;
    try {
      const v = evaluate(expr);
      const r = fmt(v);
      if (r !== expr) {
        history.unshift({ e: expr, r });
        history = history.slice(0, 30);
        try { localStorage.setItem(KEY, JSON.stringify(history)); } catch (_) {}
      }
      lastExpr = expr;
      expr = r;
      justEvaluated = true;
    } catch (_) {
      err = true;
    }
  }

  function currentValue() {
    try { return expr === '' ? 0 : evaluate(expr); } catch (_) { return null; }
  }
  function memory(a) {
    if (a === 'mc') { mem = 0; return; }
    if (a === 'mr') {
      begin(false);
      let s = fmt(mem);
      if (/[−×]/.test(s)) s = '(' + s + ')';
      if (/[\d.]$/.test(expr)) expr += '×';
      expr += s;
      return;
    }
    const v = currentValue();
    if (v === null) return;
    mem = clean(mem + (a === 'mp' ? v : -v));
  }

  function handle(a) {
    if (/^[0-9.]$/.test(a)) addDigit(a);
    else if ('+−×÷^'.includes(a) && a.length === 1) addOp(a);
    else if (a in INS && a !== 'sq') { addFn(INS[a][second ? 1 : 0]); useSecond(); }
    else switch (a) {
      case 'sq': addPost(INS.sq[second ? 1 : 0]); useSecond(); break;
      case 'inv': addPost('^(−1)'); break;
      case 'fact': addPost('!'); break;
      case 'pct': addPost('%'); break;
      case 'pi': addConst('π'); break;
      case 'const-e': addConst('e'); break;
      case 'lp': begin(false); expr += '('; break;
      case ')': closeParen(); break;
      case 'neg': negate(); break;
      case 'EXP': begin(true); if (OPERAND_END.test(expr)) expr += '×10^'; break;
      case 'del': backspace(); break;
      case 'ac': clearAll(); break;
      case 'eq': equals(); break;
      case 'mc': case 'mr': case 'mp': case 'mm': memory(a); break;
      case 'second': second = !second; syncToggles(); break;
      case 'deg': deg = !deg; syncToggles(); break;
      default: return;
    }
    render();
  }

  function syncToggles() {
    document.querySelector('[data-a="second"]').setAttribute('aria-pressed', String(second));
    document.querySelector('[data-a="deg"]').textContent = deg ? 'DEG' : 'RAD';
    for (const k in LAB) document.querySelector(`[data-a="${k}"]`).textContent = LAB[k][second ? 1 : 0];
  }

  function render() {
    const text = err ? '오류' : (expr || '0');
    mainEl.textContent = text;
    mainEl.classList.toggle('err', err);
    mainEl.style.fontSize = text.length > 22 ? '20px' : text.length > 14 ? '26px' : text.length > 9 ? '30px' : '36px';

    let top = '';
    if (justEvaluated) top = lastExpr + ' =';
    else if (!err && expr) {
      try {
        const r = fmt(evaluate(expr));
        if (r !== expr) top = '= ' + r;
      } catch (_) {}
    }
    topEl.textContent = top;
    $('mem').hidden = mem === 0;
    renderHistory();
  }

  function renderHistory() {
    const ul = $('hist-list');
    ul.textContent = '';
    if (!history.length) {
      const li = document.createElement('li');
      li.className = 'empty';
      li.textContent = '기록이 없습니다';
      ul.appendChild(li);
      return;
    }
    history.forEach((h, i) => {
      const li = document.createElement('li');
      li.dataset.i = i;
      const e = document.createElement('div'); e.className = 'e'; e.textContent = h.e + ' =';
      const r = document.createElement('div'); r.className = 'r'; r.textContent = h.r;
      li.append(e, r);
      ul.appendChild(li);
    });
  }

  $('keys').addEventListener('click', ev => {
    const b = ev.target.closest('button[data-a]');
    if (b) handle(b.dataset.a);
  });
  document.querySelector('.bar').addEventListener('click', ev => {
    const b = ev.target.closest('button[data-a]');
    if (b) handle(b.dataset.a);
  });
  $('hist-list').addEventListener('click', ev => {
    const li = ev.target.closest('li[data-i]');
    if (!li) return;
    expr = history[li.dataset.i].e;
    err = false; justEvaluated = false;
    render();
  });
  $('clear-hist').addEventListener('click', () => {
    history = [];
    try { localStorage.removeItem(KEY); } catch (_) {}
    render();
  });

  const KEYMAP = { '*': '×', '/': '÷', '-': '−', '+': '+', '^': '^', '(': 'lp', ')': ')', '!': 'fact', '%': 'pct', p: 'pi', e: 'const-e' };
  document.addEventListener('keydown', ev => {
    if (ev.ctrlKey || ev.metaKey || ev.altKey) return;
    const k = ev.key;
    let a = null;
    if (/^[0-9.]$/.test(k)) a = k;
    else if (k in KEYMAP) a = KEYMAP[k];
    else if (k === 'Enter' || k === '=') a = 'eq';
    else if (k === 'Backspace') a = 'del';
    else if (k === 'Escape') a = 'ac';
    if (a === null) return;
    ev.preventDefault();
    handle(a);
  });

  syncToggles();
  render();
}
