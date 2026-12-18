// Site menu: the "What we do" dropdown on desktop, the Menu panel on phones.
// Opens on click (and on hover where a mouse is used, via CSS); closes on Escape or a click elsewhere.
(function () {
  var buttons = document.querySelectorAll('.site .menu-btn, .site .sub-btn');
  if (!buttons.length) return;
  function closeAll(except) {
    buttons.forEach(function (b) { if (b !== except) b.setAttribute('aria-expanded', 'false'); });
  }
  buttons.forEach(function (b) {
    b.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = b.getAttribute('aria-expanded') === 'true';
      if (!b.classList.contains('sub-btn')) closeAll(b);
      b.setAttribute('aria-expanded', open ? 'false' : 'true');
    });
  });
  document.addEventListener('click', function (e) {
    if (!e.target.closest('.site')) closeAll();
  });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    var open = document.querySelector('.site [aria-expanded="true"]');
    closeAll();
    if (open) open.focus();
  });
})();

// Practice pages: start the squiggle and ball once the panel is mostly on screen.
// A plain scroll check (not IntersectionObserver), so it works in every browser and embedded preview.
(function () {
  var panels = [].slice.call(document.querySelectorAll('.p-panel'));
  if (!panels.length) return;
  function check() {
    var h = window.innerHeight || document.documentElement.clientHeight;
    panels = panels.filter(function (p) {
      var r = p.getBoundingClientRect();
      if (r.top < h * 0.85 && r.bottom > h * 0.15) { p.classList.add('play'); return false; }
      return true;
    });
    if (!panels.length) { window.removeEventListener('scroll', check); window.removeEventListener('resize', check); clearInterval(timer); }
  }
  window.addEventListener('scroll', check, { passive: true });
  window.addEventListener('resize', check);
  var timer = setInterval(check, 500);   // backup for views that don't send scroll events
  check();
})();

// Practice-page video: pause control, and no motion for people who ask for less of it.
(function () {
  var box = document.querySelector('.p-photo'); if (!box) return;
  var v = box.querySelector('video'), b = box.querySelector('.loop-toggle'); if (!v || !b) return;
  function set(paused) { b.setAttribute('aria-label', paused ? 'Play video' : 'Pause video'); b.setAttribute('aria-pressed', paused ? 'true' : 'false'); }
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { v.removeAttribute('autoplay'); v.pause(); set(true); }
  b.addEventListener('click', function () { if (v.paused) { v.play(); set(false); } else { v.pause(); set(true); } });
})();

// Autoplay fallback: Safari in Low Power Mode (and some phones) refuse muted autoplay.
// Try to start the loops; if the browser says no, start them at the visitor's first tap, click or key.
(function () {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var vids = [].slice.call(document.querySelectorAll('video[autoplay]')); if (!vids.length) return;
  var evts = ['pointerdown', 'touchstart', 'keydown'];
  function userPaused() { return !!document.querySelector('.loop-toggle[aria-pressed="true"]'); }
  function start() {
    evts.forEach(function (e) { document.removeEventListener(e, start, true); });
    if (userPaused()) return;
    vids.forEach(function (v) { if (v.paused) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } });
  }
  function wait() { evts.forEach(function (e) { document.addEventListener(e, start, { capture: true, passive: true }); }); }
  vids.forEach(function (v) { var p = v.play(); if (p && p.catch) p.catch(wait); });
})();

// Practice-page hero stills (N3): a slow crossfade every 7 s,
// with the same pause control, and no motion for people who ask for less of it.
(function () {
  var box = document.querySelector('.p-hero.stills'); if (!box) return;
  var imgs = box.querySelectorAll('img'), b = box.querySelector('.loop-toggle'); if (imgs.length < 2 || !b) return;
  var i = 0, timer = null;
  function set(paused) { b.setAttribute('aria-label', paused ? 'Play slideshow' : 'Pause slideshow'); b.setAttribute('aria-pressed', paused ? 'true' : 'false'); }
  function next() { imgs[i].classList.remove('on'); i = (i + 1) % imgs.length; imgs[i].classList.add('on'); }
  function play() { timer = setInterval(next, 7000); set(false); }
  function stop() { clearInterval(timer); timer = null; set(true); }
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) set(true); else play();
  b.addEventListener('click', function () { timer ? stop() : play(); });
})();
