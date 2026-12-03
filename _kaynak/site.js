(function () {
  var b = document.querySelector('.menu-ac'), m = document.getElementById('menu');
  if (b && m) b.addEventListener('click', function () {
    var a = m.classList.toggle('acik'); b.setAttribute('aria-expanded', a);
  });
  document.querySelectorAll('.acilir>button').forEach(function (x) {
    x.addEventListener('click', function () {
      var a = x.parentNode.classList.toggle('acik'); x.setAttribute('aria-expanded', a);
    });
  });
  var f = document.querySelector('.hesap-form');
  if (f) {
    var g = function (k) { return f.querySelector('[data-h="' + k + '"]'); };
    var hesap = function () {
      var u = parseFloat(g('u').value) || 0, w = parseFloat(g('g').value) || 0, y = parseFloat(g('y').value) || 0, t = parseFloat(g('t').value) || 0;
      var hacim = u * w * y, debi = Math.round(hacim * t / 50) * 50;
      g('s').innerHTML = 'Hacim ≈ ' + Math.round(hacim).toLocaleString('tr-TR') + ' m³ · saatte ' + t + ' değişim<b>≈ ' + debi.toLocaleString('tr-TR') + ' m³/saat</b>';
    };
    f.addEventListener('input', hesap); hesap();
  }
  document.querySelectorAll('.galeri-oge').forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      var d = document.createElement('div'); d.className = 'isik';
      d.innerHTML = '<img alt="" src="' + a.getAttribute('href') + '">';
      d.addEventListener('click', function () { d.remove(); });
      document.body.appendChild(d);
    });
  });
})();
