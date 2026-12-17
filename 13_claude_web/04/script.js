/* 건강 계산기 — BMI · BMR/TDEE · 적정 체중
 * 계산 함수는 순수 함수로 두고(아래 "계산"), 화면 처리는 그 뒤(아래 "화면")에 둔다.
 * 내부 값은 항상 cm / kg 로 들고 있고, ft·in / lb 는 입력·표시할 때만 변환한다.
 */

/* ---------- 계산 ---------- */

var BMI_MIN = 15;   // 눈금자 왼쪽 끝
var BMI_MAX = 40;   // 눈금자 오른쪽 끝

// 대한비만학회 기준 (아래 값 미만이면 해당 구간)
var BMI_BANDS = [
  { key: 'under',  below: 18.5 },
  { key: 'normal', below: 23 },
  { key: 'pre',    below: 25 },
  { key: 'ob1',    below: 30 },
  { key: 'ob2',    below: 35 },
  { key: 'ob3',    below: Infinity }
];

var ACTIVITY = [
  { key: 'sedentary', factor: 1.2 },
  { key: 'light',     factor: 1.375 },
  { key: 'moderate',  factor: 1.55 },
  { key: 'active',    factor: 1.725 },
  { key: 'athlete',   factor: 1.9 }
];

var LIMITS = {
  cm:  { min: 100, max: 250 },
  kg:  { min: 20,  max: 300 },
  age: { min: 10,  max: 100 }
};

function calcBmi(kg, cm) {
  var m = cm / 100;
  return kg / (m * m);
}

function classifyBmi(bmi) {
  // 소수 첫째 자리로 반올림한 값으로 판정해야 화면에 보이는 숫자와 판정이 어긋나지 않는다.
  var shown = Math.round(bmi * 10) / 10;
  for (var i = 0; i < BMI_BANDS.length; i++) {
    if (shown < BMI_BANDS[i].below) return BMI_BANDS[i].key;
  }
  return 'ob3';
}

// Mifflin-St Jeor
function calcBmr(sex, age, kg, cm) {
  return 10 * kg + 6.25 * cm - 5 * age + (sex === 'male' ? 5 : -161);
}

function calcTdee(bmr, factor) {
  return bmr * factor;
}

// 정상 구간(BMI 18.5 ~ 22.9)에 해당하는 체중 범위와 BMI 22 기준 체중
function idealWeightRange(cm) {
  var m2 = Math.pow(cm / 100, 2);
  return { min: 18.5 * m2, max: 22.9 * m2, target: 22 * m2 };
}

function bmiToPercent(bmi) {
  var p = (bmi - BMI_MIN) / (BMI_MAX - BMI_MIN) * 100;
  return Math.min(100, Math.max(0, p));
}

var CM_PER_IN = 2.54;
var KG_PER_LB = 0.45359237;

function cmToFtIn(cm) {
  var totalIn = Math.round(cm / CM_PER_IN * 10) / 10;
  var ft = Math.floor(totalIn / 12);
  var inch = Math.round((totalIn - ft * 12) * 10) / 10;
  return { ft: ft, inch: inch };
}
function ftInToCm(ft, inch) { return (ft * 12 + inch) * CM_PER_IN; }
function kgToLb(kg) { return kg / KG_PER_LB; }
function lbToKg(lb) { return lb * KG_PER_LB; }

/* ---------- 문구 ---------- */

var TEXT = {
  ko: {
    pageTitle: '건강 계산기 — BMI, 기초대사량, 적정 체중',
    title: '건강 계산기',
    lede: '키와 몸무게를 넣으면 BMI, 하루 소비 칼로리, 적정 체중이 바로 나와요.',
    langLabel: '언어', unitLabel: '단위',
    unitMetric: 'cm · kg', unitImperial: 'ft · lb',
    inputsHeading: '내 정보',
    sex: '성별', female: '여성', male: '남성',
    age: '나이', ageUnit: '세',
    height: '키', weight: '몸무게',
    activity: '활동량',
    resultsHeading: '계산 결과',
    bmiLabel: 'BMI',
    emptyBmi: '키와 몸무게를 입력하면 BMI가 나와요.',
    minorNote: '만 19세 미만은 성인 BMI 기준을 그대로 쓸 수 없어요. 숫자만 참고하고, 판정은 성장 곡선으로 확인하세요.',
    rulerLabel: 'BMI 구간 (대한비만학회 기준)',
    statsHeading: '하루 기준 수치',
    bmr: '기초대사량', tdee: '하루 소비 칼로리', ideal: '적정 체중', gap: '정상 범위까지',
    needSexAge: '성별과 나이를 선택하면 계산돼요.',
    needBodyFirst: '키와 몸무게를 먼저 입력해 주세요.',
    needHeight: '키를 입력하면 계산돼요.',
    needWeight: '몸무게를 입력하면 계산돼요.',
    bmrHint: '가만히 누워 있어도 쓰는 칼로리예요.',
    tdeeHint: '활동량까지 더한 값이에요. 이만큼 먹으면 체중이 유지돼요.',
    cutHint: '하루 약 500kcal 적게 먹으면 일주일에 0.5kg 정도 줄어드는 계산이에요.',
    idealHint: '키에 맞는 BMI 18.5~22.9 구간이에요. 목표로 삼기 좋은 체중은 BMI 22 기준 {t}예요.',
    gapIn: '이미 정상 범위 안에 있어요.',
    gapDown: '{d} 줄이면 정상 범위에 들어가요.',
    gapUp: '{d} 늘리면 정상 범위에 들어가요.',
    kcal: 'kcal', perDay: '/일',
    errHeight: '키는 {min}~{max}{u} 사이로 입력해 주세요.',
    errWeight: '몸무게는 {min}~{max}{u} 사이로 입력해 주세요.',
    errAge: '나이는 {min}~{max}세 사이로 입력해 주세요.',
    glance: 'BMI',
    disclaimer: '이 계산기는 참고용이에요. 의학적 진단이나 처방을 대신하지 않아요. 임신 중이거나 질환이 있다면 의료진과 상담하세요.',
    bands: {
      under: '저체중', normal: '정상', pre: '비만 전단계',
      ob1: '1단계 비만', ob2: '2단계 비만', ob3: '3단계 비만'
    },
    meaning: {
      under: '체중이 정상 범위보다 낮아요. 근력 운동과 균형 잡힌 식사로 천천히 늘려 보세요.',
      normal: '건강한 체중 범위예요. 지금의 식사와 운동 습관을 유지하세요.',
      pre: '정상보다 조금 높아요. 활동량을 늘리고 식사량을 살짝 조절하면 정상으로 돌아올 수 있어요.',
      ob1: '체중 관리가 필요한 단계예요. 무리한 식단보다 꾸준한 운동과 식습관 조정부터 시작해 보세요.',
      ob2: '건강 위험이 커지는 단계예요. 생활 습관을 바꾸는 것과 함께 의료진 상담을 권해요.',
      ob3: '고도 비만 단계예요. 혼자 해결하기보다 의료진과 상담해서 계획을 세우세요.'
    },
    activities: {
      sedentary: '거의 안 움직여요 (주로 앉아서 생활)',
      light: '가볍게 움직여요 (주 1~3회 운동)',
      moderate: '보통이에요 (주 3~5회 운동)',
      active: '활동적이에요 (주 6~7회 운동)',
      athlete: '매우 활동적이에요 (하루 두 번 운동·육체노동)'
    }
  },
  en: {
    pageTitle: 'Health calculator — BMI, BMR and ideal weight',
    title: 'Health calculator',
    lede: 'Enter your height and weight to see your BMI, daily calorie burn and ideal weight.',
    langLabel: 'Language', unitLabel: 'Units',
    unitMetric: 'cm · kg', unitImperial: 'ft · lb',
    inputsHeading: 'Your details',
    sex: 'Sex', female: 'Female', male: 'Male',
    age: 'Age', ageUnit: 'yrs',
    height: 'Height', weight: 'Weight',
    activity: 'Activity level',
    resultsHeading: 'Results',
    bmiLabel: 'BMI',
    emptyBmi: 'Enter your height and weight to see your BMI.',
    minorNote: 'Adult BMI categories do not apply under age 19. Treat the number as a reference and check growth charts for a verdict.',
    rulerLabel: 'BMI ranges (Korean Society for the Study of Obesity)',
    statsHeading: 'Daily numbers',
    bmr: 'Basal metabolic rate', tdee: 'Daily calorie burn', ideal: 'Ideal weight', gap: 'To reach normal range',
    needSexAge: 'Choose your sex and age to calculate this.',
    needBodyFirst: 'Enter your height and weight first.',
    needHeight: 'Enter your height to calculate this.',
    needWeight: 'Enter your weight to calculate this.',
    bmrHint: 'Calories your body uses even at complete rest.',
    tdeeHint: 'BMR plus your activity. Eating this much keeps your weight steady.',
    cutHint: 'Eating about 500 kcal less per day works out to roughly 0.5 kg lost per week.',
    idealHint: 'This is the BMI 18.5–22.9 range for your height. A good target is {t} (BMI 22).',
    gapIn: 'You are already in the normal range.',
    gapDown: 'Lose {d} to reach the normal range.',
    gapUp: 'Gain {d} to reach the normal range.',
    kcal: 'kcal', perDay: '/day',
    errHeight: 'Enter a height between {min} and {max} {u}.',
    errWeight: 'Enter a weight between {min} and {max} {u}.',
    errAge: 'Enter an age between {min} and {max}.',
    glance: 'BMI',
    disclaimer: 'This calculator is for reference only and is not medical advice. If you are pregnant or have a medical condition, talk to your doctor.',
    bands: {
      under: 'Underweight', normal: 'Normal', pre: 'Pre-obese',
      ob1: 'Obese class 1', ob2: 'Obese class 2', ob3: 'Obese class 3'
    },
    meaning: {
      under: 'Your weight is below the normal range. Strength training and balanced meals can help you build up gradually.',
      normal: 'This is a healthy weight range. Keep up your current eating and exercise habits.',
      pre: 'Slightly above normal. A bit more activity and slightly smaller portions can bring you back.',
      ob1: 'Weight management is worth starting. Begin with steady exercise and eating habits rather than a crash diet.',
      ob2: 'Health risks rise at this level. Change your routine and consider talking to a doctor.',
      ob3: 'This is severe obesity. Work with a doctor to build a plan instead of going it alone.'
    },
    activities: {
      sedentary: 'Barely move (mostly seated)',
      light: 'Lightly active (exercise 1–3 days a week)',
      moderate: 'Moderately active (3–5 days a week)',
      active: 'Very active (6–7 days a week)',
      athlete: 'Extremely active (twice a day or physical job)'
    }
  }
};

/* ---------- 화면 ---------- */

var STORE_KEY = 'healthcalc.v1';

var state = {
  lang: 'ko',
  unit: 'metric',     // 'metric' | 'imperial'
  sex: null,          // 'female' | 'male'
  age: null,
  cm: null,
  kg: null,
  activity: 'light',
  errors: {}
};

function t() { return TEXT[state.lang]; }

function fill(str, vars) {
  return str.replace(/\{(\w+)\}/g, function (_, k) { return vars[k]; });
}

function fmtNum(n, digits) {
  return n.toLocaleString(state.lang === 'ko' ? 'ko-KR' : 'en-US', {
    minimumFractionDigits: digits,
    maximumFractionDigits: digits
  });
}

function fmtWeight(kg) {
  return state.unit === 'metric'
    ? fmtNum(kg, 1) + ' kg'
    : fmtNum(kgToLb(kg), 1) + ' lb';
}

// 화면에 보이는 단위·자릿수로 반올림한 차이(0.04kg 처럼 0.0 으로 보이는 값은 0 취급)
function shownDiff(kgDiff) {
  var v = state.unit === 'metric' ? kgDiff : kgToLb(kgDiff);
  return Math.round(v * 10) / 10;
}

function $(id) { return document.getElementById(id); }

function loadState() {
  try {
    var saved = JSON.parse(localStorage.getItem(STORE_KEY));
    if (saved) {
      ['lang', 'unit', 'sex', 'age', 'cm', 'kg', 'activity'].forEach(function (k) {
        if (saved[k] !== undefined) state[k] = saved[k];
      });
    } else if (navigator.language && navigator.language.toLowerCase().indexOf('ko') !== 0) {
      state.lang = 'en';
    }
  } catch (e) { /* 저장값을 못 읽어도 기본값으로 계속한다 */ }
}

function saveState() {
  try {
    localStorage.setItem(STORE_KEY, JSON.stringify({
      lang: state.lang, unit: state.unit, sex: state.sex, age: state.age,
      cm: state.cm, kg: state.kg, activity: state.activity
    }));
  } catch (e) { /* 저장 실패는 무시 */ }
}

/* 입력칸 → state */

function readNumber(el) {
  var raw = el.value.trim();
  if (raw === '') return { empty: true };
  var n = Number(raw);
  return isFinite(n) ? { value: n } : { empty: true };
}

function readHeight() {
  var cm;
  if (state.unit === 'metric') {
    var r = readNumber($('heightCm'));
    if (r.empty) return { empty: true };
    cm = r.value;
  } else {
    var ft = readNumber($('heightFt'));
    var inch = readNumber($('heightIn'));
    if (ft.empty && inch.empty) return { empty: true };
    cm = ftInToCm(ft.empty ? 0 : ft.value, inch.empty ? 0 : inch.value);
  }
  return { value: cm };
}

function readWeight() {
  var r = readNumber($('weightVal'));
  if (r.empty) return { empty: true };
  return { value: state.unit === 'metric' ? r.value : lbToKg(r.value) };
}

function syncFromInputs() {
  state.errors = {};

  var h = readHeight();
  if (h.empty) { state.cm = null; }
  else if (h.value < LIMITS.cm.min || h.value > LIMITS.cm.max) { state.cm = null; state.errors.height = true; }
  else { state.cm = h.value; }

  var w = readWeight();
  if (w.empty) { state.kg = null; }
  else if (w.value < LIMITS.kg.min || w.value > LIMITS.kg.max) { state.kg = null; state.errors.weight = true; }
  else { state.kg = w.value; }

  var a = readNumber($('age'));
  if (a.empty) { state.age = null; }
  else if (a.value < LIMITS.age.min || a.value > LIMITS.age.max) { state.age = null; state.errors.age = true; }
  else { state.age = Math.round(a.value); }
}

/* state → 입력칸 (단위 전환, 저장값 복원 때 사용) */

function round1(n) { return Math.round(n * 10) / 10; }

function fillInputs() {
  var metric = state.unit === 'metric';
  $('heightCm').value = metric && state.cm != null ? round1(state.cm) : '';
  if (!metric && state.cm != null) {
    var f = cmToFtIn(state.cm);
    $('heightFt').value = f.ft;
    $('heightIn').value = f.inch;
  } else {
    $('heightFt').value = '';
    $('heightIn').value = '';
  }
  $('weightVal').value = state.kg != null ? round1(metric ? state.kg : kgToLb(state.kg)) : '';
  $('age').value = state.age != null ? state.age : '';
  document.querySelectorAll('input[name="sex"]').forEach(function (r) { r.checked = r.value === state.sex; });
}

/* 문구 적용 */

function applyLanguage() {
  var x = t();
  document.documentElement.lang = state.lang;
  document.title = x.pageTitle;

  document.querySelectorAll('[data-i18n]').forEach(function (el) {
    el.textContent = x[el.getAttribute('data-i18n')];
  });

  var sel = $('activity');
  var current = state.activity;
  sel.innerHTML = '';
  ACTIVITY.forEach(function (a) {
    var o = document.createElement('option');
    o.value = a.key;
    o.textContent = x.activities[a.key];
    sel.appendChild(o);
  });
  sel.value = current;

  document.querySelectorAll('[data-lang]').forEach(function (b) {
    b.setAttribute('aria-pressed', String(b.getAttribute('data-lang') === state.lang));
  });
}

function applyUnit() {
  var metric = state.unit === 'metric';
  $('heightMetric').hidden = !metric;
  $('heightImperial').hidden = metric;
  $('weightUnit').textContent = metric ? 'kg' : 'lb';
  document.querySelectorAll('[data-unit]').forEach(function (b) {
    b.setAttribute('aria-pressed', String(b.getAttribute('data-unit') === state.unit));
  });
}

/* 결과 그리기 */

function setError(id, message) {
  var el = $(id);
  el.textContent = message || '';
  el.hidden = !message;
}

function renderErrors() {
  var x = t();
  var metric = state.unit === 'metric';
  setError('errHeight', state.errors.height
    ? fill(x.errHeight, metric
        ? { min: LIMITS.cm.min, max: LIMITS.cm.max, u: 'cm' }
        : { min: '3\'3"', max: '8\'2"', u: '' })
    : '');
  setError('errWeight', state.errors.weight
    ? fill(x.errWeight, metric
        ? { min: LIMITS.kg.min, max: LIMITS.kg.max, u: 'kg' }
        : { min: Math.round(kgToLb(LIMITS.kg.min)), max: Math.round(kgToLb(LIMITS.kg.max)), u: 'lb' })
    : '');
  setError('errAge', state.errors.age
    ? fill(x.errAge, { min: LIMITS.age.min, max: LIMITS.age.max })
    : '');

  $('heightCm').setAttribute('aria-invalid', String(!!state.errors.height));
  $('heightFt').setAttribute('aria-invalid', String(!!state.errors.height));
  $('heightIn').setAttribute('aria-invalid', String(!!state.errors.height));
  $('weightVal').setAttribute('aria-invalid', String(!!state.errors.weight));
  $('age').setAttribute('aria-invalid', String(!!state.errors.age));
}

function setStat(id, value, hint) {
  $(id + 'Val').textContent = value;
  $(id + 'Hint').textContent = hint;
  $(id).classList.toggle('is-empty', value === '—');
}

function renderBands(key) {
  document.querySelectorAll('.band').forEach(function (b) {
    b.classList.toggle('is-dim', key !== null && b.getAttribute('data-band') !== key);
  });
}

function render() {
  var x = t();
  renderErrors();

  var hasBody = state.cm != null && state.kg != null;
  var minor = state.age != null && state.age < 19;
  var bmi = hasBody ? calcBmi(state.kg, state.cm) : null;
  var key = bmi !== null && !minor ? classifyBmi(bmi) : null;

  /* BMI */
  var hero = $('hero');
  hero.setAttribute('data-band', key || 'none');
  $('bmiNum').textContent = bmi !== null ? fmtNum(bmi, 1) : '—';
  $('bmiClass').textContent = key ? x.bands[key] : '';
  $('bmiClass').hidden = !key;
  $('bmiText').textContent = bmi === null ? x.emptyBmi : (minor ? x.minorNote : x.meaning[key]);

  var marker = $('marker');
  marker.hidden = key === null;
  if (bmi !== null) {
    marker.style.left = bmiToPercent(bmi) + '%';
    $('markerValue').textContent = fmtNum(bmi, 1);
  }
  renderBands(key);

  $('glanceVal').textContent = bmi !== null ? fmtNum(bmi, 1) : '—';
  $('glanceClass').textContent = key ? x.bands[key] : '';
  $('glance').setAttribute('data-band', key || 'none');

  /* 기초대사량 · 하루 소비 칼로리 */
  var bmr = null;
  var tdee = null;
  var needs = null;
  if (!hasBody) needs = x.needBodyFirst;
  else if (!state.sex || state.age == null) needs = x.needSexAge;

  if (!needs) {
    bmr = calcBmr(state.sex, state.age, state.kg, state.cm);
    var factor = ACTIVITY.filter(function (a) { return a.key === state.activity; })[0].factor;
    tdee = calcTdee(bmr, factor);
  }
  setStat('bmr', bmr !== null ? fmtNum(Math.round(bmr), 0) + ' ' + x.kcal : '—', bmr !== null ? x.bmrHint : needs);
  setStat('tdee', tdee !== null ? fmtNum(Math.round(tdee), 0) + ' ' + x.kcal : '—', tdee !== null ? x.tdeeHint + ' ' + x.cutHint : needs);

  /* 적정 체중 */
  if (state.cm != null) {
    var r = idealWeightRange(state.cm);
    setStat('ideal', fmtWeight(r.min) + ' ~ ' + fmtWeight(r.max), fill(x.idealHint, { t: fmtWeight(r.target) }));

    if (state.kg == null) {
      setStat('gap', '—', x.needWeight);
    } else if (shownDiff(state.kg - r.max) > 0) {
      setStat('gap', fmtWeight(state.kg - r.max), fill(x.gapDown, { d: fmtWeight(state.kg - r.max) }));
    } else if (shownDiff(r.min - state.kg) > 0) {
      setStat('gap', fmtWeight(r.min - state.kg), fill(x.gapUp, { d: fmtWeight(r.min - state.kg) }));
    } else {
      setStat('gap', '0', x.gapIn);
    }
  } else {
    setStat('ideal', '—', x.needHeight);
    setStat('gap', '—', x.needHeight);
  }
}

function update() {
  syncFromInputs();
  saveState();
  render();
}

function init() {
  loadState();
  fillInputs();
  $('activity').value = state.activity;
  applyLanguage();
  applyUnit();
  fillInputs();
  render();

  ['heightCm', 'heightFt', 'heightIn', 'weightVal', 'age'].forEach(function (id) {
    $(id).addEventListener('input', update);
  });
  document.querySelectorAll('input[name="sex"]').forEach(function (r) {
    r.addEventListener('change', function () { state.sex = r.value; saveState(); render(); });
  });
  $('activity').addEventListener('change', function () { state.activity = $('activity').value; saveState(); render(); });

  document.querySelectorAll('[data-lang]').forEach(function (b) {
    b.addEventListener('click', function () {
      state.lang = b.getAttribute('data-lang');
      applyLanguage();
      saveState();
      render();
    });
  });
  document.querySelectorAll('[data-unit]').forEach(function (b) {
    b.addEventListener('click', function () {
      if (state.unit === b.getAttribute('data-unit')) return;
      syncFromInputs();            // 바꾸기 전에 지금 입력값을 cm/kg 로 확정
      state.unit = b.getAttribute('data-unit');
      applyUnit();
      fillInputs();
      state.errors = {};
      saveState();
      render();
    });
  });

  $('form').addEventListener('submit', function (e) { e.preventDefault(); });
}

if (typeof document !== 'undefined') {
  init();
}

if (typeof module !== 'undefined' && module.exports) {
  module.exports = {
    calcBmi: calcBmi, classifyBmi: classifyBmi, calcBmr: calcBmr, calcTdee: calcTdee,
    idealWeightRange: idealWeightRange, bmiToPercent: bmiToPercent,
    cmToFtIn: cmToFtIn, ftInToCm: ftInToCm, kgToLb: kgToLb, lbToKg: lbToKg,
    ACTIVITY: ACTIVITY
  };
}
