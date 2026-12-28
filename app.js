(function () {
  var b = document.querySelector('.menu'), n = document.getElementById('nav');
  b.addEventListener('click', function () { b.setAttribute('aria-expanded', n.classList.toggle('open')); });
  n.addEventListener('click', function () { n.classList.remove('open'); b.setAttribute('aria-expanded', false); });

  var d = document.getElementById('d');
  if (!d) return;
  var LAT = 31.10, LON = -4.01, R = Math.PI / 180;
  function sun(t) {
    var day = Math.floor((t - Date.UTC(t.getUTCFullYear(), 0, 1)) / 864e5) + 1, g = 2 * Math.PI / 365 * (day - 0.5), c = Math.cos, s = Math.sin;
    var eq = 229.18 * (0.000075 + 0.001868 * c(g) - 0.032077 * s(g) - 0.014615 * c(2 * g) - 0.040849 * s(2 * g));
    var dec = 0.006918 - 0.399912 * c(g) + 0.070257 * s(g) - 0.006758 * c(2 * g) + 0.000907 * s(2 * g) - 0.002697 * c(3 * g) + 0.00148 * s(3 * g);
    var ha = Math.acos(c(90.833 * R) / (c(LAT * R) * c(dec)) - Math.tan(LAT * R) * Math.tan(dec)) / R, noon = 720 - 4 * LON - eq;
    return [noon - 4 * ha, noon + 4 * ha];
  }
  function hm(m) { m = Math.round(m); return String(Math.floor(m / 60)).padStart(2, '0') + ':' + String(m % 60).padStart(2, '0'); }
  // Moon phase from the sun-moon elongation, using the main periodic terms.
  function phase(t) {
    var D = (t - Date.UTC(2000, 0, 1, 12)) / 864e5, s = function (x) { return Math.sin(x * R); };
    var L = 218.316 + 13.176396 * D, Mm = 134.963 + 13.064993 * D, Ms = 357.529 + 0.98560028 * D, F = 93.272 + 13.22935 * D, S = 280.459 + 0.98564736 * D, E = L - S;
    var moon = L + 6.289 * s(Mm) + 1.274 * s(2 * E - Mm) + 0.658 * s(2 * E) + 0.214 * s(2 * Mm) - 0.186 * s(Ms) - 0.114 * s(2 * F);
    var e = (moon - (S + 1.915 * s(Ms) + 0.02 * s(2 * Ms))) % 360;
    return (e < 0 ? e + 360 : e) / 360;
  }
  var names = ['New moon', 'Waxing crescent', 'First quarter', 'Waxing gibbous', 'Full moon', 'Waning gibbous', 'Last quarter', 'Waning crescent'];
  function show() {
    if (!d.value) return;
    var p = d.value.split('-'), t = new Date(Date.UTC(+p[0], p[1] - 1, +p[2], 22)), r = sun(t), f = phase(t);
    document.getElementById('rise').textContent = hm(r[0]);
    document.getElementById('set').textContent = hm(r[1]);
    var k = 46 * Math.cos(2 * Math.PI * f), w = f <= 0.5, lit = Math.round((1 - Math.cos(2 * Math.PI * f)) * 50);
    document.getElementById('lit').setAttribute('d', 'M0 -46 A46 46 0 0 ' + (w ? 1 : 0) + ' 0 46 A' + Math.abs(k) + ' 46 0 0 ' + (w ? (k > 0 ? 0 : 1) : (k > 0 ? 1 : 0)) + ' 0 -46');
    var tip = lit < 25 ? 'Dark sky, good for stars.' : lit > 75 ? 'Bright night, good for walking the dunes.' : 'Some moonlight. The stars are best while the moon is down.';
    document.getElementById('phase').textContent = names[Math.round(f * 8) % 8] + ', ' + lit + '% lit. ' + tip;
  }
  var now = new Date();
  d.value = now.getFullYear() + '-' + String(now.getMonth() + 1).padStart(2, '0') + '-' + String(now.getDate()).padStart(2, '0');
  d.addEventListener('input', show);
  d.form.addEventListener('submit', function (e) { e.preventDefault(); show(); });
  show();
})();
