/* figure-type-match project page — theme toggle, motion pause, copy buttons, size calculator. */
(function () {
  'use strict';
  var root = document.documentElement;

  /* ---------- theme: auto -> light -> dark ---------- */
  var THEME_KEY = 'ftm-theme';
  var themeBtn = document.getElementById('themeBtn');
  var THEME_LABEL = { auto: '主题：自动', light: '主题：浅色', dark: '主题：深色' };
  var THEME_ORDER = ['auto', 'light', 'dark'];
  var theme = 'auto';
  try { theme = localStorage.getItem(THEME_KEY) || 'auto'; } catch (e) { theme = 'auto'; }
  if (THEME_ORDER.indexOf(theme) < 0) theme = 'auto';

  function applyTheme(next) {
    theme = next;
    if (theme === 'auto') root.removeAttribute('data-theme');
    else root.setAttribute('data-theme', theme);
    if (themeBtn) {
      themeBtn.textContent = THEME_LABEL[theme];
      themeBtn.setAttribute('aria-label', THEME_LABEL[theme] + '，点击切换');
    }
    try { localStorage.setItem(THEME_KEY, theme); } catch (e) { /* storage blocked */ }
  }
  applyTheme(theme);
  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      applyTheme(THEME_ORDER[(THEME_ORDER.indexOf(theme) + 1) % THEME_ORDER.length]);
    });
  }

  /* ---------- motion pause ---------- */
  var motionBtn = document.getElementById('motionBtn');
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function setMotion(paused) {
    root.classList.toggle('motion-paused', paused);
    if (motionBtn) {
      motionBtn.textContent = paused ? '动效：关' : '动效：开';
      motionBtn.setAttribute('aria-pressed', paused ? 'true' : 'false');
    }
  }
  setMotion(!!reduce);
  if (motionBtn) {
    motionBtn.addEventListener('click', function () {
      setMotion(!root.classList.contains('motion-paused'));
    });
  }

  /* ---------- copy buttons ---------- */
  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand('copy'); resolve(); } catch (err) { reject(err); }
      document.body.removeChild(ta);
    });
  }
  Array.prototype.forEach.call(document.querySelectorAll('.copy[data-copy]'), function (btn) {
    var idle = btn.textContent;
    btn.addEventListener('click', function () {
      copyText(btn.getAttribute('data-copy')).then(function () {
        btn.textContent = '已复制';
      }).catch(function () {
        btn.textContent = '请手动复制';
      }).then(function () {
        setTimeout(function () { btn.textContent = idle; }, 1600);
      });
    });
  });

  /* ---------- size calculator (same formula as scripts/type.cjs plan) ---------- */
  var form = document.getElementById('calcForm');
  if (form) {
    var big = document.getElementById('calcBig');
    var formula = document.getElementById('calcFormula');
    var hint = document.getElementById('calcHint');
    var inputs = {
      bodyPt: document.getElementById('bodyPt'),
      placedWidthPt: document.getElementById('placedWidthPt'),
      canvasWidth: document.getElementById('canvasWidth')
    };
    var outs = {
      bodyPt: document.getElementById('bodyPtOut'),
      placedWidthPt: document.getElementById('placedWidthPtOut'),
      canvasWidth: document.getElementById('canvasWidthOut')
    };
    var roleRadios = form.querySelectorAll('input[name="role"]');
    var ROLE_NAME = { compact: 'compact（0.9×）', body: 'body（1.0×）', heading: 'heading（1.16×）', title: 'title（1.35×）' };

    function fmt(v) {
      var r = Math.round(v * 10) / 10;
      return (Math.abs(r - Math.round(r)) < 1e-9) ? String(Math.round(r)) : r.toFixed(1);
    }
    function currentRole() {
      for (var i = 0; i < roleRadios.length; i++) {
        if (roleRadios[i].checked) return { name: roleRadios[i].value, mult: parseFloat(roleRadios[i].getAttribute('data-mult')) };
      }
      return { name: 'body', mult: 1 };
    }
    function update() {
      var bodyPt = parseFloat(inputs.bodyPt.value);
      var placed = parseFloat(inputs.placedWidthPt.value);
      var width = parseFloat(inputs.canvasWidth.value);
      var role = currentRole();
      outs.bodyPt.textContent = fmt(bodyPt);
      outs.placedWidthPt.textContent = fmt(placed);
      outs.canvasWidth.textContent = fmt(width);
      var pt = bodyPt * role.mult;
      var size = pt * width / placed;
      big.textContent = fmt(size) + ' u';
      formula.innerHTML = fmt(bodyPt) + ' pt × ' + role.mult.toFixed(2) + ' × ' + fmt(width) + ' ÷ ' + fmt(placed) + ' = <em>' + fmt(size) + ' u</em>';
      if (bodyPt === 10 && placed === 240 && width === 1200 && role.name === 'body') {
        hint.textContent = '默认值：10 pt 正文，240 pt 放置宽度，1200 u 画布；与示例布局的 Input / Output 标签一致（50 u）。';
      } else if (bodyPt === 10 && placed === 240 && width === 1200 && role.name === 'heading') {
        hint.textContent = '示例里的 Calibration 为 heading 角色：10 pt × 1.16 = 11.6 pt，在 1200 ÷ 240 的比例下得到 58 u。';
      } else {
        hint.textContent = '当前角色 ' + ROLE_NAME[role.name] + '；公式与 node scripts/type.cjs plan 一致（pt = bodyPt × 倍率，size = pt × width ÷ placedWidthPt）。';
      }
    }
    form.addEventListener('input', update);
    update();
  }
})();
