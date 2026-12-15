# Temporary script: anchor settle for reveal-up + dialog guard on digit keys.
p = 'index.html'
s = open(p, encoding='utf-8').read()


def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:80])
    s = s.replace(old, new)


rep(
    """    function goTo(id) {
      var target = document.getElementById(id);
      if (!target) return;
      target.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' });""",
    """    function goTo(id) {
      var target = document.getElementById(id);
      if (!target) return;
      // settle a pending reveal so the anchor lands at its final position
      if (target.classList.contains('reveal-up') && !target.classList.contains('in')) {
        target.style.transition = 'none';
        target.classList.add('in');
        void target.offsetHeight;
        target.style.transition = '';
      }
      target.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' });""",
)

rep(
    """      var tag = (document.activeElement.tagName || '');
      if (tag === 'INPUT' || tag === 'TEXTAREA') return;
      var n = parseInt(e.key, 10);""",
    """      var tag = (document.activeElement.tagName || '');
      if (tag === 'INPUT' || tag === 'TEXTAREA') return;
      if (document.body.classList.contains('modal-open') || document.body.classList.contains('pal-open')) return;
      var n = parseInt(e.key, 10);""",
)

open(p, 'w', encoding='utf-8').write(s)
print('index.html settled')
