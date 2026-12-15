# Temporary script: smooth scroll spy, clickable rail dots, mobile nav a11y.
p = 'index.html'
s = open(p, encoding='utf-8').read()


def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:80])
    s = s.replace(old, new)


rep(
    "html{-webkit-text-size-adjust:100%}\nhtml,body{margin:0;padding:0}",
    "html{-webkit-text-size-adjust:100%;scrollbar-gutter:stable}\nhtml,body{margin:0;padding:0}",
)

rep(
    """    padding:10px 16px 18px;transform:translateY(-120%);transition:transform .5s var(--ease);
  }
  .hud-nav.open{transform:none}""",
    """    padding:10px 16px 18px;transform:translateY(-120%);visibility:hidden;
    transition:transform .5s var(--ease),visibility 0s linear .5s;
    max-height:calc(100vh - 64px);overflow-y:auto;overscroll-behavior:contain;
  }
  .hud-nav.open{transform:none;visibility:visible;transition:transform .5s var(--ease),visibility 0s}""",
)

rep(
    '<button class="hud-burger" id="burger" aria-label="Menu"><i></i><i></i></button>',
    '<button class="hud-burger" id="burger" aria-label="Menu" aria-controls="hudNav" aria-expanded="false"><i></i><i></i></button>',
)

rep(
    '<aside class="rail" aria-hidden="true">',
    '<aside class="rail" aria-label="Section shortcuts">',
)

rep(
    '<div><i class="kbd">1</i>\u2013<i class="kbd">8</i><span>jump to a section</span></div>',
    '<div><i class="kbd">1</i>\u2013<i class="kbd">9</i><span>jump to a section</span></div>',
)

rep(
    """    // 1\u20138 jump to the numbered section, 0 goes back to the top
    addEventListener('keydown', function (e) {
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      var tag = (document.activeElement.tagName || '');
      if (tag === 'INPUT' || tag === 'TEXTAREA') return;
      var n = parseInt(e.key, 10);
      if (isNaN(n)) return;
      if (n > 8) return;""",
    """    // 1\u20139 jump to the numbered section, 0 goes back to the top
    addEventListener('keydown', function (e) {
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      var tag = (document.activeElement.tagName || '');
      if (tag === 'INPUT' || tag === 'TEXTAREA') return;
      var n = parseInt(e.key, 10);
      if (isNaN(n)) return;
      if (n > 9) return;""",
)

rep(
    """    function onScroll() {
      var h = document.documentElement.scrollHeight - innerHeight;
      var y = scrollY;
      progress.style.width = (h > 0 ? (y / h * 100) : 0) + '%';
      hud.classList.toggle('stuck', y > 40);
    }
    addEventListener('scroll', onScroll, { passive: true });
    onScroll();

    // active-section tracking based on scroll position (robust for short sections)
    function syncActive() {
      var mid = innerHeight * 0.4;
      var active = null, bestD = Infinity;
      stages.forEach(function (s) {
        var r = s.getBoundingClientRect();
        if (r.top <= mid && r.bottom >= mid) active = s.id;
        var d = Math.abs(r.top - 90);
        if (d < bestD) { bestD = d; }
      });
      if (!active) {
        // nothing straddles the midline: pick nearest to the top
        var nearest = null, nd = Infinity;
        stages.forEach(function (s) {
          var d = Math.abs(s.getBoundingClientRect().top - 90);
          if (d < nd) { nd = d; nearest = s.id; }
        });
        active = nearest;
      }
      navLinks.forEach(function (a) { a.classList.toggle('on', a.dataset.sec === active); });
      dots.forEach(function (d) { d.classList.toggle('on', d.dataset.sec === active); });
      if (railLabel && labels[active]) railLabel.textContent = labels[active];
    }
    addEventListener('scroll', syncActive, { passive: true });
    syncActive();
    setInterval(syncActive, 1200);""",
    """    function paintScroll() {
      var h = document.documentElement.scrollHeight - innerHeight;
      var y = scrollY;
      progress.style.width = (h > 0 ? (y / h * 100) : 0) + '%';
      hud.classList.toggle('stuck', y > 40);
    }

    // active-section tracking: the last block whose top has passed the
    // reading line wins, so short blocks like Experience still light up
    function syncActive() {
      var line = innerHeight * 0.35;
      var active = stages.length ? stages[0].id : null;
      stages.forEach(function (s) {
        if (s.getBoundingClientRect().top <= line) active = s.id;
      });
      // at the very bottom the last stage may never reach the line
      if (innerHeight + scrollY >= document.documentElement.scrollHeight - 2) {
        active = stages[stages.length - 1].id;
      }
      navLinks.forEach(function (a) {
        var on = a.dataset.sec === active;
        a.classList.toggle('on', on);
        if (on) a.setAttribute('aria-current', 'true');
        else a.removeAttribute('aria-current');
      });
      dots.forEach(function (d) { d.classList.toggle('on', d.dataset.sec === active); });
      if (railLabel && labels[active]) railLabel.textContent = labels[active];
    }

    // one read-and-write pass per frame, shared by the progress bar and spy
    var queued = false;
    function flush() {
      queued = false;
      paintScroll();
      syncActive();
    }
    function requestUpdate() {
      if (!queued) { queued = true; requestAnimationFrame(flush); }
    }
    addEventListener('scroll', requestUpdate, { passive: true });
    addEventListener('resize', requestUpdate, { passive: true });
    // recalculate after late layout changes (fonts, images, opened panels)
    addEventListener('load', requestUpdate);
    flush();""",
)

rep(
    """    // nav click
    $$('a[href^="#"]').forEach(function (a) {
      a.addEventListener('click', function (e) {
        var id = a.getAttribute('href').slice(1);
        var target = document.getElementById(id);
        if (!target) return;
        e.preventDefault();
        target.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' });
        $('#hudNav').classList.remove('open');
        $('#burger').classList.remove('open');
        if (Audio && Audio.ready) {
        Audio.sfx.click();
        Audio.sfx.portalIn();
      }
      });
    });

    $('#burger').addEventListener('click', function () {
      this.classList.toggle('open');
      $('#hudNav').classList.toggle('open');
    });

    $('#scrollCue').addEventListener('click', function () {
      $('#about').scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth' });
    });""",
    """    // one scroll helper for anchors and rail dots
    var burger = $('#burger'), hudNav = $('#hudNav');
    function closeMenu() {
      hudNav.classList.remove('open');
      burger.classList.remove('open');
      burger.setAttribute('aria-expanded', 'false');
    }
    function goTo(id) {
      var target = document.getElementById(id);
      if (!target) return;
      target.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' });
      closeMenu();
      if (Audio && Audio.ready) {
        Audio.sfx.click();
        Audio.sfx.portalIn();
      }
    }

    // nav click
    $$('a[href^="#"]').forEach(function (a) {
      a.addEventListener('click', function (e) {
        var id = a.getAttribute('href').slice(1);
        if (!document.getElementById(id)) return;
        e.preventDefault();
        goTo(id);
      });
    });

    // rail dots jump to their section
    dots.forEach(function (d) {
      d.addEventListener('click', function () { goTo(d.dataset.sec); });
    });

    burger.addEventListener('click', function () {
      var open = !hudNav.classList.contains('open');
      burger.classList.toggle('open', open);
      hudNav.classList.toggle('open', open);
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.addEventListener('click', function (e) {
      if (!hudNav.classList.contains('open')) return;
      if (hudNav.contains(e.target) || burger.contains(e.target)) return;
      closeMenu();
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && hudNav.classList.contains('open')) {
        closeMenu();
        burger.focus();
      }
    });

    $('#scrollCue').addEventListener('click', function () {
      $('#about').scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth' });
    });""",
)

open(p, 'w', encoding='utf-8').write(s)
print('index.html polished')
