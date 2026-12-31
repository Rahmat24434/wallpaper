(function () {
  'use strict'; var d = document, L = [].slice.call(d.querySelectorAll('.kisi a[data-id]')), D = d.getElementById('lihat'); if (!D) return;
  var hp = D.querySelector('.hp'), im = hp.querySelector('img'), nm = D.querySelector('h2'), kt = D.querySelector('.ket p'), un = D.querySelector('.unduh'), jm = D.querySelector('.jam'), kini = -1, tema = d.body.dataset.jenis === 'tema';
  function tampil() { return L.filter(function (a) { return !a.parentNode.hidden; }); }
  function jam() { var t = new Date(); jm.firstChild.nodeValue = ('0' + t.getHours()).slice(-2) + '.' + ('0' + t.getMinutes()).slice(-2); jm.lastChild.textContent = t.toLocaleDateString('id-ID', { weekday: 'long', day: 'numeric', month: 'long' }); }
  function buka(a, ganti) {
    kini = L.indexOf(a); hp.style.setProperty('--w', a.dataset.w); im.src = a.querySelector('img').currentSrc || a.querySelector('img').src; var b = new Image(), i = kini; b.onload = function () { if (kini === i) im.src = b.src; }; b.src = a.dataset.besar; im.alt = a.dataset.nama; nm.textContent = a.dataset.nama; kt.textContent = a.dataset.ket; jam();
    if (!tema) { un.href = a.dataset.unduh; un.download = a.dataset.file; un.dataset.stat = 'wallpaper-' + a.dataset.id; un.querySelector('small').textContent = a.dataset.ukuran; } if (!D.open) { D.showModal(); D.scrollTop = 0; } var h = '#' + a.dataset.id; if (ganti) history.replaceState({ w: 1 }, '', h); else history.pushState({ w: 1 }, '', h);
  }
  function tutup() { if (D.open) D.close(); }
  L.forEach(function (a) { a.addEventListener('click', function (e) { if (e.ctrlKey || e.metaKey || e.shiftKey) return; e.preventDefault(); buka(a); }); });
  function pindah(n) { var T = tampil(), i = T.indexOf(L[kini]); buka(T[(i + n + T.length) % T.length], true); }
  D.querySelector('.tutup').addEventListener('click', function () { history.state && history.state.w ? history.back() : tutup(); }); D.querySelector('.lalu').addEventListener('click', function () { pindah(-1); }); D.querySelector('.lanjut').addEventListener('click', function () { pindah(1); });
  D.addEventListener('cancel', function (e) { e.preventDefault(); D.querySelector('.tutup').click(); }); d.addEventListener('keydown', function (e) { if (!D.open) return; if (e.key === 'ArrowRight') pindah(1); if (e.key === 'ArrowLeft') pindah(-1); });
  var sx = null; hp.addEventListener('pointerdown', function (e) { sx = e.clientX; }); hp.addEventListener('pointerup', function (e) { if (sx === null) return; var x = e.clientX - sx; sx = null; if (Math.abs(x) > 40) pindah(x < 0 ? 1 : -1); else if (!tema) hp.classList.toggle('polos'); });
  window.addEventListener('popstate', dariAlamat); function dariAlamat() { var a = L.filter(function (x) { return x.dataset.id === location.hash.slice(1); })[0]; if (a) buka(a, true); else tutup(); }
  var P = [].slice.call(d.querySelectorAll('.pilah button')); P.forEach(function (b) { b.addEventListener('click', function () { P.forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); var k = b.dataset.k; L.forEach(function (a) { a.parentNode.hidden = !(k === 'semua' || (' ' + a.dataset.k + ' ').indexOf(' ' + k + ' ') >= 0); }); d.querySelector('.kisi').scrollIntoView({ block: 'start' }); }); });
  var bg = D.querySelector('.bagi'); if (bg) bg.addEventListener('click', function () { var u = location.href; if (navigator.share) navigator.share({ title: nm.textContent, url: u }).catch(function () {}); else if (navigator.clipboard) navigator.clipboard.writeText(u).then(function () { bg.textContent = 'Tautan disalin'; setTimeout(function () { bg.textContent = 'Bagikan'; }, 1800); }); }); if (location.hash) dariAlamat();
})();
