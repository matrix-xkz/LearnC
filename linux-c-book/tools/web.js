/* Web edition interactions: collapsible TOC tree, scroll-spy, drawer, filter. */
(function () {
  'use strict';

  var body = document.body;
  var sidebar = document.getElementById('sidebar');
  var treeScroll = document.getElementById('treeScroll');
  var content = document.getElementById('content');
  var crumb = document.getElementById('crumb');

  /* ----------------------------------------------------------------- theme */
  var themeBtn = document.getElementById('themeBtn');
  var themeColor = document.querySelector('meta[name="theme-color"]');
  function applyTheme(t) {
    document.documentElement.dataset.theme = t;
    try { localStorage.setItem('lc-theme', t); } catch (e) {}
    if (themeColor) themeColor.setAttribute('content', t === 'dark' ? '#0D3B7A' : '#1565C0');
  }
  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      applyTheme(document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark');
    });
  }
  // follow the OS only while the reader has not chosen explicitly
  if (window.matchMedia) {
    var mq = window.matchMedia('(prefers-color-scheme: dark)');
    var onScheme = function (e) {
      var saved = null;
      try { saved = localStorage.getItem('lc-theme'); } catch (err) {}
      if (saved !== 'light' && saved !== 'dark') {
        document.documentElement.dataset.theme = e.matches ? 'dark' : 'light';
      }
    };
    if (mq.addEventListener) mq.addEventListener('change', onScheme);
  }
  if (themeColor) {
    themeColor.setAttribute('content',
      document.documentElement.dataset.theme === 'dark' ? '#0D3B7A' : '#1565C0');
  }

  /* ---------------------------------------------------------------- twisties */
  sidebar.addEventListener('click', function (e) {
    var btn = e.target.closest('.twisty');
    if (btn) {
      e.preventDefault();
      var li = btn.parentElement;
      li.classList.toggle('collapsed');
      var nowCollapsed = li.classList.contains('collapsed');
      // remember an explicit choice so the scroll-spy does not undo it
      if (nowCollapsed) li.dataset.userCollapsed = '1';
      else delete li.dataset.userCollapsed;
      btn.setAttribute('aria-expanded', String(!nowCollapsed));
      return;
    }
    var a = e.target.closest('a.link');
    if (a) reveal(a, true);      // explicit navigation re-opens folded branches
  });

  /* --------------------------------------------------------------- drawer */
  var menuBtn = document.getElementById('menuBtn');
  var scrim = document.getElementById('scrim');
  var drawerClose = document.getElementById('drawerClose');
  function closeDrawer() { body.classList.remove('drawer-open'); }
  if (menuBtn) menuBtn.addEventListener('click', function () { body.classList.toggle('drawer-open'); });
  if (drawerClose) drawerClose.addEventListener('click', closeDrawer);
  if (scrim) scrim.addEventListener('click', closeDrawer);
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') closeDrawer();
  });

  /* ------------------------------------------------------ expand / collapse */
  function setAll(collapsed) {
    sidebar.querySelectorAll('li.node').forEach(function (li) {
      if (!li.querySelector(':scope > .tree-list')) return;
      li.classList.toggle('collapsed', collapsed);
      if (collapsed) li.dataset.userCollapsed = '1';
      else delete li.dataset.userCollapsed;
      var b = li.querySelector(':scope > .twisty');
      if (b) b.setAttribute('aria-expanded', String(!collapsed));
    });
  }
  var btnExpand = document.getElementById('expandAll');
  var btnCollapse = document.getElementById('collapseAll');
  if (btnExpand) btnExpand.addEventListener('click', function () { setAll(false); });
  if (btnCollapse) btnCollapse.addEventListener('click', function () {
    setAll(true);
    // keep the chapter that is currently being read open
    if (activeLink) reveal(activeLink);
  });

  /* ----------------------------------------------------------------- filter */
  var filterInput = document.getElementById('filter');
  var allNodes = Array.prototype.slice.call(sidebar.querySelectorAll('li.node'));
  function applyFilter(q) {
    q = (q || '').trim().toLowerCase();
    allNodes.forEach(function (li) { li.classList.remove('hidden', 'match'); });
    if (!q) return;
    allNodes.forEach(function (li) {
      var a = li.querySelector(':scope > .link');
      if (a && a.textContent.toLowerCase().indexOf(q) >= 0) li.classList.add('match');
    });
    allNodes.filter(function (li) { return li.classList.contains('match'); })
      .forEach(function (li) {
        var p = li.parentElement.closest('li.node');
        while (p) { p.classList.add('match'); p = p.parentElement.closest('li.node'); }
      });
    allNodes.forEach(function (li) {
      if (li.classList.contains('match')) li.classList.remove('collapsed');
      else li.classList.add('hidden');
    });
  }
  if (filterInput) {
    filterInput.addEventListener('input', function () { applyFilter(filterInput.value); });
    document.addEventListener('keydown', function (e) {
      if (e.key === '/' && document.activeElement !== filterInput) {
        e.preventDefault();
        filterInput.focus();
        filterInput.select();
      }
    });
  }

  /* ------------------------------------------------------------- scroll spy */
  var links = Array.prototype.slice.call(sidebar.querySelectorAll('a.link'));
  var seen = {};
  var targets = [];
  links.forEach(function (a) {
    var href = a.getAttribute('href') || '';
    if (href.charAt(0) !== '#') return;
    var id = decodeURIComponent(href.slice(1));
    if (seen[id]) return;
    var el = document.getElementById(id);
    if (!el) return;
    seen[id] = true;
    targets.push({ el: el, a: a });
  });

  var activeLink = null;
  function reveal(a, force) {
    var li = a.closest('li.node');
    while (li) {
      // a branch the reader folded by hand stays folded, unless they navigate
      // to it explicitly (force)
      if (force || li.dataset.userCollapsed !== '1') {
        delete li.dataset.userCollapsed;
        li.classList.remove('collapsed');
        var b = li.querySelector(':scope > .twisty');
        if (b) b.setAttribute('aria-expanded', 'true');
      }
      li = li.parentElement ? li.parentElement.closest('li.node') : null;
    }
    // keep the active row visible inside the sidebar scroller
    var r = a.getBoundingClientRect();
    var box = treeScroll.getBoundingClientRect();
    if (r.top < box.top + 8) {
      treeScroll.scrollTop -= (box.top + 8 - r.top);
    } else if (r.bottom > box.bottom - 8) {
      treeScroll.scrollTop += (r.bottom - box.bottom + 8);
    }
  }
  function setActive(t) {
    var a = t ? t.a : null;
    if (a === activeLink) return;
    if (activeLink) activeLink.classList.remove('active');
    activeLink = a;
    if (a) {
      a.classList.add('active');
      reveal(a);
      if (crumb) crumb.textContent = a.textContent.trim();
    } else if (crumb) {
      crumb.textContent = '';
    }
  }

  var progress = document.getElementById('progress');
  var toTop = document.getElementById('toTop');
  var ticking = false;

  function update() {
    ticking = false;
    var y = window.scrollY + 96;
    var current = null;
    for (var i = 0; i < targets.length; i++) {
      var top = targets[i].el.getBoundingClientRect().top + window.scrollY;
      if (top <= y) current = targets[i];
      else break;
    }
    setActive(current);

    var doc = document.documentElement;
    var max = doc.scrollHeight - window.innerHeight;
    if (progress) progress.style.width = (max > 0 ? (window.scrollY / max) * 100 : 0) + '%';
    if (toTop) toTop.classList.toggle('show', window.scrollY > 600);
  }
  function onScroll() {
    if (!ticking) { ticking = true; requestAnimationFrame(update); }
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  if (toTop) toTop.addEventListener('click', function () {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });

  /* --------------------------------------------------------- figure zoom */
  content.addEventListener('click', function (e) {
    var img = e.target.closest('.figure img');
    if (img && !img.classList.contains('zoomed')) {
      img.classList.add('zoomed');
      var sc = document.createElement('div');
      sc.className = 'zoom-scrim';
      sc.id = 'zoomScrim';
      document.body.appendChild(sc);
      sc.addEventListener('click', function () { closeZoom(); });
      document.addEventListener('keydown', escZoom);
    }
  });
  function escZoom(e) { if (e.key === 'Escape') closeZoom(); }
  function closeZoom() {
    var img = document.querySelector('.figure img.zoomed');
    if (img) img.classList.remove('zoomed');
    var sc = document.getElementById('zoomScrim');
    if (sc) sc.remove();
    document.removeEventListener('keydown', escZoom);
  }

  /* ---------------------------------------------------------------- init */
  // open the branch that holds the first entry, then start the spy
  if (targets.length) {
    var first = targets[0];
    var li0 = first.a.closest('li.node');
    while (li0) { li0.classList.remove('collapsed'); li0 = li0.parentElement ? li0.parentElement.closest('li.node') : null; }
  }
  // arriving with #anchor (or changing it) re-opens the branch it lives in
  function revealForHash() {
    var h = window.location.hash;
    if (!h) return;
    for (var i = 0; i < targets.length; i++) {
      if ('#' + targets[i].el.id === h) { reveal(targets[i].a, true); return; }
    }
  }
  window.addEventListener('hashchange', revealForHash);
  revealForHash();

  update();
  // images change the layout: recompute once they are in
  window.addEventListener('load', update);
})();
