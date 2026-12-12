// Orbit calculator (circular orbit, Kepler's third law) and satellite spotting checklist.
(function () {
  var o = document.querySelector('[data-orbit]');
  if (o) {
    var D = JSON.parse(o.querySelector('.orb-data').textContent), inp = o.querySelector('[data-alt-in]'), oo = o.querySelector('[data-out]');
    var MU = 398600.4418, R = 6371;
    function f(n, d) { return n.toLocaleString(document.documentElement.lang, { maximumFractionDigits: d, minimumFractionDigits: d }); }
    function calc() {
      var h = Math.max(160, Math.min(100000, +inp.value || 0)), a = R + h;
      var T = 2 * Math.PI * Math.sqrt(a * a * a / MU), v = Math.sqrt(MU / a), min = T / 60;
      var per = min >= 120 ? f(min / 60, 2) + ' ' + D.hours : f(min, 1) + ' ' + D.minutes;
      oo.innerHTML = '<div class="on"><span>' + D.period + '</span><b>' + per + '</b></div>' +
        '<div><span>' + D.speed + '</span><b>' + f(v, 2) + ' ' + D.kms + '</b><span>' + f(v * 3600, 0) + ' ' + D.kmh + '</span></div>' +
        '<div><span>' + D.perday + '</span><b>' + f(86164.1 / T, 2) + '</b></div>';
    }
    o.querySelector('[data-go]').addEventListener('click', calc);
    inp.addEventListener('input', calc);
    o.querySelectorAll('[data-alt]').forEach(function (b) { b.addEventListener('click', function () { inp.value = b.dataset.alt; calc(); }); });
    calc();
  }
  var k = document.querySelector('[data-check]');
  if (k) {
    var d = JSON.parse(k.querySelector('.chk-data').textContent), out = k.querySelector('[data-out]');
    var esc = function (s) { var x = document.createElement('div'); x.textContent = s; return x.innerHTML; };
    k.querySelector('[data-go]').addEventListener('click', function () {
      var score = 0, miss = [];
      Object.keys(d.tips).forEach(function (q) {
        var r = k.querySelector('input[name="' + q + '"]:checked');
        if (r && r.value === '1') score++; else miss.push(d.tips[q]);
      });
      var lv = d.levels.filter(function (l) { return score >= l[0]; })[0];
      out.hidden = false;
      out.innerHTML = '<div>' + esc(d.result) + '</div><div class="score">' + score + '/' + d.n + '</div><div class="lvl" style="margin-top:6px">' +
        esc(lv[1]) + '</div><p style="margin-top:6px">' + esc(lv[2]) + '</p>' +
        (miss.length ? '<ul>' + miss.map(function (m) { return '<li>' + esc(m) + '</li>'; }).join('') + '</ul>' : '');
      out.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });
  }
})();
