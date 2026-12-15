# Temporary script: add EXPERIENCE nav link + rail dot, renumber labels.
p = 'index.html'
s = open(p, encoding='utf-8').read()


def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:80])
    s = s.replace(old, new)


rep(
    ".experience{margin-top:clamp(34px,4.5vw,56px);padding-top:26px;border-top:1px solid var(--line)}",
    ".experience{margin-top:clamp(34px,4.5vw,56px);padding-top:26px;border-top:1px solid var(--line);scroll-margin-top:70px}",
)

rep(
    '''      <a href="#about" data-sec="about"><i>01</i>PROFILE</a>
      <a href="#arsenal" data-sec="arsenal"><i>02</i>ARSENAL</a>
      <a href="#work" data-sec="work"><i>03</i>BUILDS</a>
      <a href="#systems" data-sec="systems"><i>04</i>SYSTEMS</a>
      <a href="#honours" data-sec="honours"><i>05</i>HONOURS</a>
      <a href="#evidence" data-sec="evidence"><i>06</i>PROOF</a>
      <a href="#journey" data-sec="journey"><i>07</i>PATH</a>
      <a href="#contact" data-sec="contact"><i>08</i>CONTACT</a>''',
    '''      <a href="#about" data-sec="about"><i>01</i>PROFILE</a>
      <a href="#experience" data-sec="experience"><i>02</i>EXPERIENCE</a>
      <a href="#arsenal" data-sec="arsenal"><i>03</i>ARSENAL</a>
      <a href="#work" data-sec="work"><i>04</i>BUILDS</a>
      <a href="#systems" data-sec="systems"><i>05</i>SYSTEMS</a>
      <a href="#honours" data-sec="honours"><i>06</i>HONOURS</a>
      <a href="#evidence" data-sec="evidence"><i>07</i>PROOF</a>
      <a href="#journey" data-sec="journey"><i>08</i>PATH</a>
      <a href="#contact" data-sec="contact"><i>09</i>CONTACT</a>''',
)

rep(
    '''      <button data-sec="hero" aria-label="Hero"></button>
      <button data-sec="about" aria-label="Profile"></button>
      <button data-sec="arsenal" aria-label="Arsenal"></button>''',
    '''      <button data-sec="hero" aria-label="Hero"></button>
      <button data-sec="about" aria-label="Profile"></button>
      <button data-sec="experience" aria-label="Experience"></button>
      <button data-sec="arsenal" aria-label="Arsenal"></button>''',
)

rep(
    '<div class="experience reveal-up" aria-label="Experience">',
    '<div class="experience reveal-up" id="experience" aria-label="Experience">',
)
rep(
    '<div class="eyebrow"><span class="tick"></span>EXPERIENCE \u00b7 CURRENT</div>',
    '<div class="eyebrow"><span class="tick"></span>02 / EXPERIENCE \u00b7 CURRENT</div>',
)

rep(
    '<section class="stage" id="arsenal" data-stage="02">',
    '<section class="stage" id="arsenal" data-stage="03">',
)
rep(
    '<div class="eyebrow"><span class="tick"></span>02 / ARSENAL</div>',
    '<div class="eyebrow"><span class="tick"></span>03 / ARSENAL</div>',
)
rep(
    '<div class="eyebrow"><span class="tick"></span>02B / THE UNGLAMOROUS LAYER</div>',
    '<div class="eyebrow"><span class="tick"></span>03B / THE UNGLAMOROUS LAYER</div>',
)
rep(
    '<section class="stage" id="work" data-stage="03">',
    '<section class="stage" id="work" data-stage="04">',
)
rep(
    '<div class="eyebrow"><span class="tick"></span>03 / SELECTED BUILDS</div>',
    '<div class="eyebrow"><span class="tick"></span>04 / SELECTED BUILDS</div>',
)
rep(
    '<section class="stage" id="systems" data-stage="04">',
    '<section class="stage" id="systems" data-stage="05">',
)
rep(
    '<div class="eyebrow"><span class="tick"></span>04 / SIGNAL \u2192 RECOVERY</div>',
    '<div class="eyebrow"><span class="tick"></span>05 / SIGNAL \u2192 RECOVERY</div>',
)
rep(
    '<section class="stage" id="honours" data-stage="05">',
    '<section class="stage" id="honours" data-stage="06">',
)
rep(
    '<div class="eyebrow"><span class="tick"></span>05 / HONOURS &amp; EVIDENCE OF WORK</div>',
    '<div class="eyebrow"><span class="tick"></span>06 / HONOURS &amp; EVIDENCE OF WORK</div>',
)
rep(
    '<section class="stage" id="evidence" data-stage="05">',
    '<section class="stage" id="evidence" data-stage="07">',
)
rep(
    '<div class="eyebrow"><span class="tick"></span>06 / PROOF</div>',
    '<div class="eyebrow"><span class="tick"></span>07 / PROOF</div>',
)
rep(
    '<section class="stage" id="journey" data-stage="06">',
    '<section class="stage" id="journey" data-stage="08">',
)
rep(
    '<div class="eyebrow"><span class="tick"></span>07 / COORDINATES</div>',
    '<div class="eyebrow"><span class="tick"></span>08 / COORDINATES</div>',
)
rep(
    '<section class="stage stage-contact" id="contact" data-stage="07">',
    '<section class="stage stage-contact" id="contact" data-stage="09">',
)
rep(
    '<div class="eyebrow center"><span class="tick"></span>08 / YOUR MOVE</div>',
    '<div class="eyebrow center"><span class="tick"></span>09 / YOUR MOVE</div>',
)

rep(
    '''  // number matches the HUD nav (01 PROFILE \u2026 08 CONTACT); hero is "top"/0
  var SECTIONS = [
    ['hero', 'Hero \u2014 who I am', 'top'],
    ['about', 'Profile \u2014 the person', '01'],
    ['arsenal', 'Arsenal \u2014 tools and depth', '02'],
    ['work', 'Builds \u2014 five case files', '03'],
    ['systems', 'Systems \u2014 the 8-stage loop', '04'],
    ['honours', 'Honours \u2014 the short list', '05'],
    ['evidence', 'Proof \u2014 screenshots + terminal', '06'],
    ['journey', 'Path \u2014 where and when', '07'],
    ['contact', 'Contact \u2014 hire me', '08']
  ];''',
    '''  // number matches the HUD nav (01 PROFILE \u2026 09 CONTACT); hero is "top"/0
  var SECTIONS = [
    ['hero', 'Hero \u2014 who I am', 'top'],
    ['about', 'Profile \u2014 the person', '01'],
    ['experience', 'Experience \u2014 current role', '02'],
    ['arsenal', 'Arsenal \u2014 tools and depth', '03'],
    ['work', 'Builds \u2014 five case files', '04'],
    ['systems', 'Systems \u2014 the 8-stage loop', '05'],
    ['honours', 'Honours \u2014 the short list', '06'],
    ['evidence', 'Proof \u2014 screenshots + terminal', '07'],
    ['journey', 'Path \u2014 where and when', '08'],
    ['contact', 'Contact \u2014 hire me', '09']
  ];''',
)

rep(
    """  function initScroll() {
    var stages = $$('.stage, .hero');""",
    """  function initScroll() {
    var stages = $$('.stage, .hero, #experience');""",
)

rep(
    """    var labels = {
      hero: '00 / HERO', about: '01 / PROFILE', arsenal: '02 / ARSENAL', work: '03 / BUILDS',
      systems: '04 / SYSTEMS', honours: '05 / HONOURS', evidence: '06 / PROOF',
      journey: '07 / PATH', contact: '08 / CONTACT'
    };""",
    """    var labels = {
      hero: '00 / HERO', about: '01 / PROFILE', experience: '02 / EXPERIENCE', arsenal: '03 / ARSENAL',
      work: '04 / BUILDS', systems: '05 / SYSTEMS', honours: '06 / HONOURS',
      evidence: '07 / PROOF', journey: '08 / PATH', contact: '09 / CONTACT'
    };""",
)

rep(
    "        var ids = ['hero', 'about', 'arsenal', 'work', 'systems', 'honours', 'evidence', 'journey', 'contact'];",
    "        var ids = ['hero', 'about', 'experience', 'arsenal', 'work', 'systems', 'honours', 'evidence', 'journey', 'contact'];",
)

open(p, 'w', encoding='utf-8').write(s)
print('index.html patched')
