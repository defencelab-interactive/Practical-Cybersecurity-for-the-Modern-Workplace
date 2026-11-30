#!/usr/bin/env python3
"""Builds preview/03-physical-security.html from the course 1 file.
Engine, styles, Edda and the stage are course 1's. Only step content and the
content functions are replaced. Way in: find it in the photo. Main mechanic:
two minutes at somebody else's desk."""
REPO = '/home/claude/defencelab-interactive/practical-cybersecurity-for-the-modern-workplace/'
s = open(REPO + 'courses/01-security-basics.html').read()

def cut(s, a, b, new):
    assert s.count(a) == 1, a
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]

def one(s, a, b):
    assert s.count(a) == 1, (a, s.count(a))
    return s.replace(a, b)

s = one(s, '<title>Defence Lab &middot; How a Breach Unfolds</title>',
        '<title>Defence Lab &middot; What a Visitor Can Read on Your Desk</title>')
s = s.replace('href="../preview/icons/edda-', 'href="icons/edda-')
s = one(s, '<h2 class="rt">How a breach unfolds</h2>', '<h2 class="rt">Your desk</h2>')
s = cut(s, '<p class="rd">', '</p>',
        '<p class="rd">What somebody near your desk can read or photograph, and two habits that stop it.')

CSS = r'''
/* ===== course 3: your desk ===== */
.opts .opt[hidden]{display:none}
.pk{appearance:none;text-align:left;width:100%;cursor:pointer;font:inherit;font-size:15px;
 background:#fff;border:1.5px solid var(--line);border-radius:11px;padding:12px 14px;
 color:var(--ink);display:flex;align-items:flex-start;gap:10px;line-height:1.38;
 transition:border-color .16s,background .16s,box-shadow .16s}
.pk:hover{border-color:var(--acd);box-shadow:0 2px 10px rgba(0,0,0,.14)}
.pk:focus-visible{outline:2px solid var(--ac);outline-offset:2px}
.pk .mk{width:17px;height:17px;border-radius:5px;border:1.5px solid #CBD2CD;flex:none;margin-top:2px;
 display:grid;place-items:center;font-size:11px;color:#fff;line-height:1}
.pk.sel{border-color:var(--gd);background:#F9F1E2}
.pk.sel .mk{background:var(--gd);border-color:var(--gd)}
.scanbtn{appearance:none;cursor:pointer;font:inherit;font-size:15.5px;width:100%;margin-top:12px;
 display:flex;justify-content:space-between;align-items:center;gap:12px;text-align:left;
 padding:14px 18px;border-radius:11px;border:1px solid rgba(52,183,125,.55);
 background:rgba(52,183,125,.16);color:var(--tw);transition:background .16s,opacity .16s}
.scanbtn i{font-style:normal;color:var(--ac)}
.scanbtn:hover{background:rgba(52,183,125,.26)}
.scanbtn:disabled{opacity:.42;cursor:default;background:rgba(237,239,236,.05);border-color:var(--ln)}
.dec.done .pk,.dec.done .scanbtn{display:none}
@media(min-width:720px){ .dec[data-k="s4"] .opts{display:grid;grid-template-columns:1fr 1fr;gap:9px} }
html.staged .pk{padding:8px 12px;font-size:14px}
html.staged .dec[data-k="s4"] .opts{gap:7px}
html.staged .scanbtn{margin-top:9px;padding:11px 16px}

/* the gate: one heading line, the photo centred beside the column */
@media(min-width:720px){ #gate h1{white-space:nowrap;max-width:none;font-size:clamp(28px,2.7vw,38px)} }
@media(min-width:1100px){ #gate:not(.done) .gr{align-self:center;padding-top:0} }
html.staged #gate:not(.done) .gr{align-self:center;padding-top:0}
html.staged .gate h1{font-size:34px;margin-bottom:10px}
html.staged .gate .sub{font-size:15.5px;line-height:1.5;margin-bottom:14px}
html.staged .gate .ask{margin-bottom:10px}
html.staged .gate .tag{margin-bottom:12px}
#gate .cue{display:none}
.scene.two.edda.told .sit{display:none}

/* the published photo */
.qv.vphoto{background:#fff;border:0;border-radius:6px;padding:9px 9px 7px;box-shadow:0 16px 30px rgba(0,0,0,.4);
 overflow:visible}
.gate .qv.vphoto{max-width:400px}
.vphoto svg{display:block;width:100%;height:auto;border-radius:3px}
.vphoto .hs{fill:transparent;stroke:transparent;stroke-width:2;stroke-dasharray:5 4;cursor:pointer;rx:6}
.vphoto .hs:hover,.vphoto .hs:focus{stroke:#D9A94B;fill:rgba(217,169,75,.14);outline:none}
.vph-cap{display:flex;justify-content:space-between;gap:10px;margin-top:6px;font-size:11px;color:var(--ink-f);line-height:1.35}
.vph-cap b{font-weight:500;color:var(--ink-m)}

/* small cards on the question pages */
.qv.vcard{background:linear-gradient(#fff,#F5F7F5);border:0;border-radius:14px;color:var(--ink);
 padding:13px 14px 12px;box-shadow:0 16px 30px rgba(0,0,0,.34)}
.scene.two .qv.vcard{max-width:330px}
.vcard svg{display:block;width:100%;height:auto}
.vcard .vcap{margin-top:8px;padding-top:8px;border-top:1px dashed #D8C28E;font-size:13px;color:var(--ink-m)}

/* the desk the reader searches */
.qv.vdesk{background:linear-gradient(#E9E2D3,#DDD4C2);border:0;border-radius:14px;color:var(--ink);
 padding:11px;box-shadow:0 16px 30px rgba(0,0,0,.34)}
@media(min-width:1100px){ .scene.two .qv.vdesk{display:grid;max-width:400px;grid-template-columns:repeat(6,1fr);gap:8px} }
.vd{appearance:none;font:inherit;text-align:left;cursor:pointer;background:#fff;border:1.5px solid #D9D2C2;
 border-radius:8px;padding:7px 8px 8px;font-size:11.5px;line-height:1.3;color:var(--ink);min-height:58px;
 box-shadow:0 2px 5px rgba(0,0,0,.12);transition:border-color .16s,box-shadow .16s,background .16s}
.vd small{display:block;font-family:var(--mono);font-size:8.5px;letter-spacing:.1em;text-transform:uppercase;
 color:var(--ink-f);margin-bottom:3px}
.vd:hover{border-color:#D9A94B}
.vd.on{border-color:#D9A94B;background:#F9EFD6;box-shadow:0 0 0 2px rgba(217,169,75,.5)}
.vd.wb{grid-column:1/-1;min-height:0;font-family:var(--mono);font-size:11px;background:#FDFDFB}
.vd.mon{grid-column:1/5;background:#1E2A31;color:#E9EEF0;border-color:#11191D;position:relative;min-height:84px}
.vd.mon small{color:#93A3AA}
.vd.mon.on{background:#2B3A2C;border-color:#D9A94B}
.vd.note{grid-column:5/7;background:#F6E27A;border-color:#E2C94F;font-family:var(--mono);transform:rotate(2deg)}
.vd.note.on{background:#F3D94F}
.vd.half{grid-column:span 3}
.vd.third{grid-column:span 2}
html.staged .scene.two.set.told .qv.vdesk{display:none}

/* the last page: a list for the reader's own desk */
.yrow .yl{white-space:nowrap}
html.staged .recap{padding-top:18px}
html.staged .redo{margin-top:14px;padding-top:12px}
'''
s = one(s, '</style>\n</head><body>', CSS + '</style>\n</head><body>')

GATE = r'''<!-- ENTRANCE -->
  <!-- Course 1 opens with a question about the reader and course 2 with the
       reader as the attacker. This one opens with a picture to search. The
       photo is drawn after a real published one; only the note is from it. -->
  <section class="gate step" id="gate" data-mood="rgba(237,239,236,.08)">
    <div class="gl">
      <div class="tag">Physical security: your desk</div>
      <h1>This photo ran in a news story.</h1>
      <p class="sub">A news agency photographed an employee at his desk for a routine article about the office where he worked. The picture was published and stayed online. One thing in it should never have been in the frame.</p>
      <p class="ask">What is it? Click it in the photo, or choose here.</p>
    <div class="opts" id="g-opts">
      <button class="opt" data-v="map" data-fb="The map on the screen was what the article was about, so it was meant to be seen. The problem was the yellow note stuck to the monitor. It had a password on it, and the password could be read in the published photo."><span class="mk"></span>The map open on his screen</span></button>
      <button class="opt" data-ok="1" data-v="note" data-fb="The yellow note had a password on it, and the password could be read in the published photo. Nobody broke into anything to get it. A photographer took a picture of a desk, and the picture went online."><span class="mk"></span>The note stuck to his monitor</button>
      <button class="opt" data-v="sched" data-fb="A duty schedule shows who works when, which is worth something, but it was not the problem here. The problem was the yellow note stuck to the monitor. It had a password on it, and the password could be read in the published photo."><span class="mk"></span>The schedule on the wall behind</button>
      <button class="opt" data-v="badge" data-fb="A badge in a photo can be copied well enough to pass a glance, but it was not the problem here. The problem was the yellow note stuck to the monitor. It had a password on it, and the password could be read in the published photo."><span class="mk"></span>The badge he wears on a lanyard</button>
    </div>
    </div>
    <div class="gr">
      <div class="qv vphoto">
        <svg viewBox="0 0 400 270" role="img" aria-label="A drawing of the published photo: an employee in an office beside a desk with two monitors, a duty roster on the wall, a badge on a lanyard and a small note stuck to the monitor">
          <defs>
            <linearGradient id="pw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9ECE7"/><stop offset="1" stop-color="#D3D9D2"/></linearGradient>
            <linearGradient id="pd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9B592"/><stop offset="1" stop-color="#A48F69"/></linearGradient>
            <linearGradient id="ps" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#BFE0EF"/><stop offset="1" stop-color="#9CC9E0"/></linearGradient>
            <linearGradient id="psh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3F566B"/><stop offset="1" stop-color="#5B748A"/></linearGradient>
            <radialGradient id="pv" cx="50%" cy="45%" r="75%"><stop offset=".62" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".3"/></radialGradient>
            <linearGradient id="pl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/></linearGradient>
          </defs>
          <rect width="400" height="270" fill="url(#pw)"/>
          <!-- window blinds, top right -->
          <rect x="292" y="0" width="108" height="58" fill="#F4F6F2"/>
          <g stroke="#C9D0C9" stroke-width="2"><path d="M292 8h108M292 17h108M292 26h108M292 35h108M292 44h108M292 53h108"/></g>
          <rect x="288" y="0" width="4" height="60" fill="#B9C0B9"/><rect x="288" y="58" width="112" height="4" fill="#B9C0B9"/>
          <!-- duty roster -->
          <rect x="22" y="22" width="112" height="76" rx="2" fill="#B9C0B9"/>
          <rect x="20" y="20" width="112" height="76" rx="2" fill="#FBFBF8" stroke="#AEB6AF"/>
          <rect x="20" y="20" width="112" height="14" fill="#5E7C6C"/>
          <text x="27" y="30.5" font-size="8" fill="#fff" font-family="monospace" letter-spacing="1.2">DUTY ROSTER</text>
          <g stroke="#D3D8D3" stroke-width="1"><path d="M20 49h112M20 64h112M20 79h112M57 34v62M95 34v62"/></g>
          <g fill="#8FA39A"><rect x="25" y="39" width="26" height="5" rx="2"/><rect x="100" y="39" width="22" height="5" rx="2"/><rect x="62" y="54" width="27" height="5" rx="2"/><rect x="25" y="69" width="20" height="5" rx="2"/><rect x="100" y="69" width="26" height="5" rx="2"/><rect x="62" y="84" width="22" height="5" rx="2"/></g>
          <g fill="#D9A94B"><rect x="62" y="39" width="18" height="5" rx="2"/><rect x="25" y="84" width="24" height="5" rx="2"/></g>
          <!-- wall clock -->
          <circle cx="166" cy="42" r="17" fill="#FBFBF8" stroke="#5B666B" stroke-width="2.5"/>
          <path d="M166 42V31M166 42l8 5" stroke="#26323A" stroke-width="2" stroke-linecap="round"/>
          <!-- desk -->
          <path d="M0 198h400v72H0z" fill="url(#pd)"/>
          <rect y="198" width="400" height="4" fill="#DCCBAA"/>
          <!-- second monitor, cut by the frame -->
          <rect x="344" y="82" width="70" height="96" rx="5" fill="#1C262C"/>
          <rect x="350" y="88" width="60" height="80" fill="#1F3B4B"/>
          <g fill="#7FB3C8"><rect x="355" y="94" width="40" height="4"/><rect x="355" y="104" width="45" height="3" opacity=".7"/><rect x="355" y="112" width="34" height="3" opacity=".7"/><rect x="355" y="120" width="45" height="3" opacity=".7"/><rect x="355" y="128" width="28" height="3" opacity=".7"/><rect x="355" y="136" width="40" height="3" opacity=".7"/></g>
          <rect x="372" y="178" width="20" height="14" fill="#1C262C"/><rect x="356" y="190" width="50" height="6" rx="3" fill="#1C262C"/>
          <!-- main monitor -->
          <ellipse cx="270" cy="200" rx="64" ry="5" fill="#000" opacity=".16"/>
          <rect x="190" y="66" width="158" height="108" rx="6" fill="#222D34"/>
          <rect x="197" y="73" width="144" height="88" rx="1.5" fill="url(#ps)"/>
          <g stroke="#fff" stroke-opacity=".35" stroke-width=".7"><path d="M197 105h144M197 131h144M233 85v76M269 85v76M305 85v76"/></g>
          <rect x="197" y="73" width="144" height="12" fill="#2F4856"/>
          <text x="202" y="81.6" font-size="7" font-weight="700" fill="#E6EEF2" font-family="sans-serif" letter-spacing=".6">REGIONAL MAP</text>
          <rect x="300" y="76" width="36" height="6" rx="3" fill="#48677A"/>
          <g stroke="#4F8F6C" stroke-width="1" stroke-linejoin="round">
          <path d="M208 126c6-9 15-12 22-8s9 12 3 17-20 1-25-9z" fill="#8CC79F"/>
          <path d="M244 112c5-6 14-7 19-2s3 12-4 14-16-4-15-12z" fill="#8CC79F"/>
          <path d="M270 100c8-5 20-3 25 4s0 16-9 18-18-4-20-11 1-9 4-11z" fill="#8CC79F"/>
          <path d="M300 124c10-6 24-2 29 8s-2 21-14 22-20-8-21-17 2-11 6-13z" fill="#8CC79F"/>
          <path d="M216 148c4-3 10-2 12 2s-2 7-7 7-8-6-5-9z" fill="#8CC79F"/></g>
          <g fill="#E0574F" stroke="#fff" stroke-width=".8">
          <path d="M314 139c-4-5-6-8-6-11a6 6 0 0 1 12 0c0 3-2 6-6 11z"/>
          <path d="M282 112c-3-4-4.5-6-4.5-8.500a4.500 4.500 0 0 1 9 0c0 2.500-1.500 4.500-4.500 8.500z"/>
          <path d="M222 130c-3-4-4.500-6-4.500-8.500a4.500 4.500 0 0 1 9 0c0 2.500-1.500 4.500-4.500 8.500z"/></g>
          <circle cx="314" cy="128" r="2" fill="#fff"/><circle cx="282" cy="103.500" r="1.500" fill="#fff"/><circle cx="222" cy="121.500" r="1.500" fill="#fff"/>
          <rect x="200" y="88" width="30" height="20" rx="2" fill="#fff" fill-opacity=".85"/>
          <circle cx="205" cy="93.500" r="2" fill="#E0574F"/><rect x="210" y="92" width="16" height="3" rx="1.500" fill="#7C8A92"/>
          <rect x="203" y="99" width="5" height="4" fill="#8CC79F"/><rect x="210" y="99.500" width="13" height="3" rx="1.500" fill="#7C8A92"/>
          <path d="M306 156h28" stroke="#2F4856" stroke-width="1.600"/><path d="M306 153.500v5M334 153.500v5" stroke="#2F4856" stroke-width="1.200"/>
          <path d="M197 73h70l-40 88h-30z" fill="url(#pl)" opacity=".5"/>
          <circle cx="269" cy="168" r="1.6" fill="#59D08F"/>
          <rect x="258" y="174" width="24" height="18" fill="#222D34"/><rect x="236" y="190" width="68" height="7" rx="3.5" fill="#222D34"/>
          <!-- a label and the note on the bezel -->
          <rect x="199" y="162.5" width="26" height="9" rx="1" fill="#F4F6F2"/><path d="M202 167h20" stroke="#8A938E" stroke-width="1.4"/>
          <g transform="rotate(5 334 166)"><rect x="323" y="155" width="23" height="22" fill="#000" opacity=".18" transform="translate(1.5 2)"/>
          <rect x="323" y="155" width="23" height="22" fill="#F3E48E"/>
          <path d="M326.5 161h16M326.5 166h12M326.5 171h14" stroke="#5E5010" stroke-width="1.5" stroke-linecap="round"/></g>
          <!-- on the desk -->
          <path d="M206 214h112l8 14H198z" fill="#2B373E"/><path d="M206 214h112l1.6 3H204.4z" fill="#46545C"/>
          <g stroke="#55646D" stroke-width="1"><path d="M203 220h118M201 224h122"/></g>
          <rect x="334" y="214" width="14" height="20" rx="7" fill="#2B373E"/>
          <path d="M362 204h22v24a5 5 0 0 1-5 5h-12a5 5 0 0 1-5-5z" fill="#F4F6F2"/><path d="M384 210h5a5 5 0 0 1 0 12h-5" fill="none" stroke="#F4F6F2" stroke-width="3"/>
          <rect x="150" y="212" width="40" height="24" rx="3" fill="#39464E"/><rect x="153" y="208" width="12" height="30" rx="5" fill="#222D34"/>
          <g fill="#7C8A92"><rect x="170" y="217" width="4" height="3"/><rect x="176" y="217" width="4" height="3"/><rect x="182" y="217" width="4" height="3"/><rect x="170" y="223" width="4" height="3"/><rect x="176" y="223" width="4" height="3"/><rect x="182" y="223" width="4" height="3"/></g>
          <!-- the employee -->
          <path d="M22 270c2-64 22-102 70-104 50-2 72 38 76 104z" fill="url(#psh)"/>
          <path d="M70 170l22 34 24-34c-8-6-38-6-46 0z" fill="#EDF0F2"/>
          <path d="M92 204l-18-30 8-8 10 14 10-14 8 8z" fill="#EDF0F2" stroke="#C6CDD2" stroke-width="1"/>
          <path d="M80 152h26v30c-4 8-22 8-26 0z" fill="#B98B6E"/>
          <ellipse cx="92" cy="128" rx="27" ry="31" fill="#C99A7C"/>
          <ellipse cx="65" cy="131" rx="4" ry="7" fill="#B98B6E"/><ellipse cx="119" cy="131" rx="4" ry="7" fill="#B98B6E"/>
          <path d="M65 124c-3-24 10-36 28-36s31 11 27 36c-4-12-10-18-26-18s-24 6-29 18z" fill="#3A2F2A"/>
          <ellipse cx="82" cy="130" rx="2.4" ry="2.8" fill="#2A211D"/><ellipse cx="103" cy="130" rx="2.4" ry="2.8" fill="#2A211D"/>
          <path d="M76 122q6-3 11 0M98 122q6-3 11 0" stroke="#3A2F2A" stroke-width="1.6" fill="none" stroke-linecap="round"/>
          <path d="M83 144q9 6 18 0" stroke="#8E5F48" stroke-width="2" fill="none" stroke-linecap="round"/>
          <path d="M75 176l17 52 17-52" fill="none" stroke="#1F5E86" stroke-width="2.6"/>
          <rect x="79" y="228" width="26" height="34" rx="3" fill="#FCFCFB" stroke="#AEB6AF"/>
          <rect x="88" y="225" width="8" height="6" rx="1.5" fill="#8A938E"/>
          <rect x="84" y="235" width="16" height="13" rx="1.5" fill="#C99A7C"/><rect x="84" y="251" width="16" height="2.6" rx="1.3" fill="#8A938E"/><rect x="84" y="256" width="10" height="2.6" rx="1.3" fill="#B4BCB6"/>
          <rect width="400" height="270" fill="url(#pv)"/>
          <!-- places to click -->
          <rect class="hs" data-v="sched" x="14" y="14" width="124" height="88" tabindex="0"><title>The schedule on the wall</title></rect>
          <rect class="hs" data-v="badge" x="72" y="220" width="40" height="46" tabindex="0"><title>The badge</title></rect>
          <rect class="hs" data-v="map" x="194" y="70" width="124" height="94" tabindex="0"><title>The map on the screen</title></rect>
          <rect class="hs" data-v="note" x="317" y="149" width="34" height="34" tabindex="0"><title>The note on the monitor</title></rect>
        </svg>
        <div class="vph-cap"><b>Photo:&nbsp;news&nbsp;agency</b><span>Drawn after the published photo. Only the note is taken from it.</span></div>
      </div>
    <div class="pay" id="g-pay">
      <span class="vt" id="g-vt">That's right, it is the note</span>
      <p class="fb"></p>
      <div class="cue"><i>&darr;</i> Keep going</div>
    </div>
    </div>
  </section>

  '''
s = cut(s, '<!-- ENTRANCE -->', '<!-- 2: hers', GATE)
s = s.replace('The map open on his screen</span></button>', 'The map open on his screen</button>')

s = one(s, 'I am Edda. You answer each question first, and then I show you what the same situation led to at a real American company.',
        'I am Edda. That photo is real, and I will tell you what happened to it. First, each question asks about your own desk.')

STEPS = r'''<!-- 1 -->
  <section class="scene step two edda" data-stage="Your own desk" data-mood="rgba(78,124,168,.17)">
    <div class="dec" data-k="s1" data-poll="1">
      <div class="colq">
        <div class="beat"><i></i><span class="bk">Your own desk</span></div>
        <p class="lede">Look at your desk as it is right now.</p>
        <p class="sit">If you are at home today, answer for the last place where you worked around other people.</p>
        <p class="q">What could somebody walking past read most easily?</p>
        <div class="pollnote">No right answer &middot; whichever is true for you</div>
        <div class="opts">
        <button class="opt" data-c="screen"><span class="mk"></span>My screen, because it faces the room</button>
        <button class="opt" data-c="paper"><span class="mk"></span>A printout or notes lying on the desk</button>
        <button class="opt" data-c="note"><span class="mk"></span>A password or code written on a note</button>
        <button class="opt" data-c="none"><span class="mk"></span>Nothing that I can see from my chair</button>
      </div>
      </div>
      <div class="cola">
        <div class="qv vcard" aria-hidden="true">
          <svg viewBox="0 0 300 150" role="presentation">
            <rect y="112" width="300" height="38" rx="4" fill="#CDBFA3"/>
            <rect x="84" y="22" width="132" height="84" rx="6" fill="#26323A"/>
            <rect x="91" y="29" width="118" height="70" rx="2" fill="#EEF1EE"/>
            <text x="150" y="74" text-anchor="middle" font-size="30" font-weight="700" fill="#B5862A">?</text>
            <rect x="138" y="106" width="24" height="8" fill="#26323A"/>
            <g transform="rotate(-6 46 110)"><rect x="18" y="86" width="56" height="44" rx="2" fill="#FCFCFB" stroke="#C8CEC9"/>
            <text x="46" y="116" text-anchor="middle" font-size="20" font-weight="700" fill="#B5862A">?</text></g>
            <g transform="rotate(5 252 106)"><rect x="234" y="88" width="36" height="36" fill="#F6E27A" stroke="#DCC34B"/>
            <text x="252" y="114" text-anchor="middle" font-size="18" font-weight="700" fill="#8A6B14">?</text></g>
          </svg>
          <div class="vcap">Your desk, seen from the aisle</div>
        </div>
      </div>
      <div class="pay">
        <span class="vt note">What that means for you</span>
        <p class="mine" id="s1-mine"></p>
      </div>
    </div>
  </section>

  <!-- 2 -->
  <section class="scene step two edda" data-stage="Behind you on a call" data-mood="rgba(237,239,236,.045)">
    <div class="dec" data-k="s2" data-poll="1">
      <div class="colq">
        <div class="beat"><i></i><span class="bk">Behind you on a call</span></div>
        <p class="lede">Think of your last video call from your desk.</p>
        <p class="q">What was in the picture behind you?</p>
        <div class="pollnote">No right answer &middot; whichever is true for you</div>
        <div class="opts">
        <button class="opt" data-c="clear"><span class="mk"></span>A plain wall or a blurred background</button>
        <button class="opt" data-c="stuff"><span class="mk"></span>Shelves, a whiteboard or notes on a wall</button>
        <button class="opt" data-c="unknown"><span class="mk"></span>I have never checked what the camera shows</button>
      </div>
      </div>
      <div class="cola">
        <div class="qv vcard" aria-hidden="true">
          <svg viewBox="0 0 300 170" role="presentation">
            <rect width="300" height="170" rx="8" fill="#1E2A31"/>
            <rect x="10" y="10" width="280" height="128" rx="5" fill="#33434D"/>
            <rect x="22" y="20" width="256" height="62" rx="4" fill="none" stroke="#D9A94B" stroke-width="1.6" stroke-dasharray="6 5"/>
            <text x="150" y="60" text-anchor="middle" font-size="26" font-weight="700" fill="#D9A94B">?</text>
            <circle cx="150" cy="92" r="20" fill="#8C7B6A"/>
            <path d="M104 138c0-22 20-30 46-30s46 8 46 30z" fill="#4E6477"/>
            <circle cx="118" cy="154" r="8" fill="#4A5963"/><circle cx="150" cy="154" r="8" fill="#E0574F"/><circle cx="182" cy="154" r="8" fill="#4A5963"/>
          </svg>
          <div class="vcap">What the camera sees behind you</div>
        </div>
      </div>
      <div class="pay">
        <span class="vt note">What usually happens</span>
        <p>Most people check their face on a call and not what is behind it. The French television channel TV5Monde once gave an interview in its own office with passwords on notes behind the speaker, and one of them was for its YouTube account.</p>
      </div>
    </div>
  </section>

  <!-- 3: the same thing in another place, with nothing on the page hinting at it -->
  <section class="scene step two" data-stage="The same thing on a train" data-mood="rgba(224,87,79,.15)">
    <div class="dec" data-k="s5" data-noconf="1">
      <div class="colq">
        <div class="beat"><i></i><span class="bk">The same thing on a train</span></div>
        <p class="lede">You are on a train with a confidential document open.</p>
        <p class="sit">The carriage is half full. There are seats behind you and across the aisle, and you have forty minutes of work to do.</p>
        <p class="q">What protects the screen best?</p>
      <div class="opts">
        <button class="opt" data-fb="A dim screen is hard to read for you first, and the person in the seat behind can still see it. What works is position: sit where a wall is behind your screen, so that nobody can get behind it."><span class="mk"></span>Turn the screen brightness right down</button>
        <button class="opt" data-ok="1" data-fb="That's right. If nobody can get behind the screen, nothing else is needed. Dimming the screen or turning the lid helps against one seat and not against the seat across the aisle."><span class="mk"></span>Sit where a wall is behind my screen</button>
        <button class="opt" data-fb="Turning the lid hides the screen from one seat and shows it to another. What works is position: sit where a wall is behind your screen, so that nobody can get behind it."><span class="mk"></span>Angle the lid away from the aisle</button>
      </div>
      </div>
      <div class="cola">
        <div class="qv vcard" aria-hidden="true">
          <svg viewBox="0 0 300 170" role="presentation">
            <rect x="6" y="6" width="288" height="158" rx="14" fill="#EEF1EE" stroke="#C8CEC9"/>
            <g fill="#B9C2BC">
              <rect x="26" y="20" width="40" height="30" rx="6"/><rect x="72" y="20" width="40" height="30" rx="6"/>
              <rect x="188" y="20" width="40" height="30" rx="6"/><rect x="234" y="20" width="40" height="30" rx="6"/>
              <rect x="26" y="70" width="40" height="30" rx="6"/>
              <rect x="188" y="70" width="40" height="30" rx="6"/><rect x="234" y="70" width="40" height="30" rx="6"/>
              <rect x="26" y="120" width="40" height="30" rx="6"/><rect x="72" y="120" width="40" height="30" rx="6"/>
              <rect x="188" y="120" width="40" height="30" rx="6"/><rect x="234" y="120" width="40" height="30" rx="6"/>
            </g>
            <rect x="72" y="70" width="40" height="30" rx="6" fill="#34B77D"/>
            <text x="92" y="89" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">You</text>
            <rect x="78" y="56" width="28" height="9" rx="2" fill="#26323A"/>
            <g fill="#7B6FAE"><circle cx="92" cy="135" r="7"/><circle cx="208" cy="85" r="7"/><circle cx="46" cy="135" r="7"/></g>
            <g stroke="#D9A94B" stroke-width="1.5" stroke-dasharray="4 4" fill="none"><path d="M92 128V68"/><path d="M201 83 108 62"/></g>
            <text x="150" y="92" text-anchor="middle" font-size="9" fill="#8A938E" font-family="monospace" letter-spacing="1" transform="rotate(-90 150 88)">AISLE</text>
          </svg>
          <div class="vcap">Your seat, and who can see the screen</div>
        </div>
      <div class="pay">
        <span class="vt">Sit with a wall behind the screen</span>
        <p class="fb">That's right. If nobody can get behind the screen, nothing else is needed. Dimming the screen or turning the lid helps against one seat and not against the seat across the aisle.</p>
      </div>
      </div>
    </div>
  </section>

  <!-- 4: the main thing in this course. The reader searches a desk. Six items
       are worth having and two only look it. Two hidden options carry the
       result into the engine. -->
  <section class="scene step set two" data-stage="Two minutes at a desk" data-mood="rgba(52,183,125,.17)">
    <div class="dec" data-k="s4" data-noconf="1">
      <div class="colq">
        <div class="beat"><i></i><span class="bk">Two minutes at a desk</span></div>
        <p class="lede">A colleague has gone for coffee, and you are alone at their desk.</p>
        <p class="q">Think like a visitor with a phone camera. Tap everything that is worth a photo.</p>
        <div class="opts">
        <button type="button" class="pk" data-d="screen"><span class="mk"></span>The unlocked screen with email</button>
        <button type="button" class="pk" data-d="note"><span class="mk"></span>The note stuck to the monitor</button>
        <button type="button" class="pk" data-d="print"><span class="mk"></span>The printout with salary bands</button>
        <button type="button" class="pk" data-d="badge"><span class="mk"></span>The staff badge on its lanyard</button>
        <button type="button" class="pk" data-d="phone"><span class="mk"></span>The phone showing a message</button>
        <button type="button" class="pk" data-d="board"><span class="mk"></span>The server names on the board</button>
        <button type="button" class="pk" data-d="frame"><span class="mk"></span>The framed photo of the family</button>
        <button type="button" class="pk" data-d="book"><span class="mk"></span>The closed notebook by the keys</button>
        <button type="button" class="opt" id="d-ok" data-ok="1" hidden tabindex="-1"><span class="mk"></span></button>
        <button type="button" class="opt" id="d-no" hidden tabindex="-1"><span class="mk"></span></button>
      </div>
        <button type="button" class="scanbtn" id="scanbtn" disabled><span>That is all I would take</span><i>&rarr;</i></button>
        <div class="cklist">
    <p class="sit">Now your own desk. There are two things to do, and each takes a minute.</p>

    <div class="ck">
      <div class="ckh">
        <input type="checkbox" class="cb" id="c1">
        <label class="ckt" for="c1">Lock the screen every time you stand up</label>
        <button class="tg" aria-expanded="false" data-d="h1"><span class="cv">&rsaquo;</span> How</button>
      </div>
      <div class="how" id="h1" hidden>
        <p>An unlocked screen is the one thing on that desk that lets a visitor act as you, and not only read.</p>
        <ol>
          <li>On Windows, press the Windows key and L</li>
          <li>On a Mac, press Control, Command and Q</li>
          <li>Set the screen to lock by itself after two to five minutes, in case you forget</li>
        </ol>
        <div class="inf">If your company sets the lock time for you, leave it as it is and use the shortcut.</div>
      </div>
    </div>

    <div class="ck">
      <div class="ckh">
        <input type="checkbox" class="cb" id="c5">
        <label class="ckt" for="c5">Take written passwords and printouts off the desk</label>
        <button class="tg" aria-expanded="false" data-d="h5"><span class="cv">&rsaquo;</span> How</button>
      </div>
      <div class="how" id="h5" hidden>
        <p>People write passwords down when there are too many to remember, so the note is a sign of that and not of carelessness.</p>
        <ol>
          <li>Move the password into a password manager, or ask IT which one your company uses</li>
          <li>Put printouts with names, salaries or customer data in a drawer or the shredding bin before you leave the desk</li>
          <li>Before a photo or a video call, look at what the camera sees behind you</li>
        </ol>
        <div class="inf">If nobody has told you where confidential paper goes, ask. That is a gap in the process, and it is not yours to solve alone.</div>
      </div>
    </div>

    </div>
      </div>
      <div class="cola">
        <div class="qv vdesk">
          <button type="button" class="vd wb" data-d="board"><small>Whiteboard</small>srv-db-01 &rarr; srv-app-02 &rarr; backup-nas</button>
          <button type="button" class="vd mon" data-d="screen"><small>Screen &middot; unlocked</small>Inbox &middot; 3 unread<br>Re: supplier bank details<br>Board pack, draft 2</button>
          <button type="button" class="vd note" data-d="note"><small>Note</small>VPN:<br>Sunny-Day!7</button>
          <button type="button" class="vd half" data-d="print"><small>Printout</small>Q3 headcount: salary bands</button>
          <button type="button" class="vd half" data-d="phone"><small>Phone</small>Your code is 482 913</button>
          <button type="button" class="vd third" data-d="badge"><small>Badge</small>Staff &middot; Level 3</button>
          <button type="button" class="vd third" data-d="frame"><small>Frame</small>Two children on a beach</button>
          <button type="button" class="vd third" data-d="book"><small>Notebook</small>Closed</button>
        </div>
        <div class="pay">
        <span class="vt" id="d-vt">Six of these were worth taking</span>
        <p class="fb"></p>
      </div>
      </div>
    </div>
  </section>

  <!-- recap: a list for the reader's own desk, made of their answers. Edda is
       already on her branch and says where to start. -->
  <section class="recap step" data-mood="rgba(52,183,125,.14)">
    <div class="yours" id="yours" hidden>
      <div class="yh">Before you stand up from your desk</div>
      <div class="yrow" id="y-desk"><span class="yl">Your desk</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-call"><span class="yl">Your video calls</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-scan"><span class="yl">The desk you searched</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-plan"><span class="yl">Your to-do list</span><span class="yv">&mdash;</span></div>
    </div>

    <div class="redo">
      <button type="button" class="again" id="restart">Start again from the top</button>
      <p class="redot">All questions open again and your answers are cleared.</p>
    </div>
  </section>
'''
s = cut(s, '<!-- 1 -->', '</main>', STEPS)

s = one(s, 'var EXP={ work:"unknown", dwell:null, plan:{} };',
        'var EXP={ work:"unknown", dwell:null, plan:{}, desk:null, cam:null, scan:null };\n  window.__eddaAsked=true;')

READ = r'''function readPoll(k,label,opt){
    var c=opt && opt.dataset ? opt.dataset.c : null;
    if(k==="s1"){
      EXP.desk=c||"screen";
      var SAID={
        screen:["unsure","You said your screen. <b>A screen can be read from further away than it feels</b> from your own chair, and you never see it from behind."],
        paper:["unsure","You said paper. <b>Paper does not lock itself</b>, and it never tells you that somebody has photographed it."],
        note:["open","You said a written password. <b>Everyone who comes into the room gets the access you have</b>, and so does everyone who sees a photo of the desk."],
        none:["held","You said nothing. <b>Check it once from where a visitor would stand</b>, because the view from the doorway is different from the view from your chair."]
      };
      var m=document.getElementById("s1-mine"), v=SAID[EXP.desk];
      if(m && v){ m.innerHTML=v[1]; m.dataset.state=v[0]; }
    }
    if(k==="s2"){ EXP.cam=c||"unknown"; }
  }
  '''
s = cut(s, 'function readPoll(k,label){', 'window.__expo=EXP;', READ)
s = one(s, 'readPoll(dec.dataset.k, (opt.textContent||"").replace(/[\\u2713\\u2715]/g,"").trim());',
        'readPoll(dec.dataset.k, (opt.textContent||"").replace(/[\\u2713\\u2715]/g,"").trim(), opt);')

YOURS = r'''window.__showYours=function(){
    var box=document.getElementById("yours"); if(!box) return;
    if(!EXP.desk && !EXP.cam && !EXP.scan) return;
    box.hidden=false;
    function row(id,state,text){
      var r=document.getElementById(id); if(!r) return;
      if(text===null){ r.hidden=true; return; }
      r.className="yrow"+(state?" "+state:"");
      r.querySelector(".yv").textContent=text; r.hidden=false;
    }
    row("y-desk", EXP.desk==="none"?"held":(EXP.desk==="note"?"open":"unsure"),
      EXP.desk==="screen" ? "You said your screen faces the room, so lock it each time you leave." :
      EXP.desk==="paper" ? "You said paper lies on the desk, so it goes in a drawer when you leave." :
      EXP.desk==="note" ? "You said a password is written down, so move it today." :
      EXP.desk==="none" ? "You said nothing is readable, so check once from the doorway." : null);
    row("y-call", EXP.cam==="clear"?"held":"unsure",
      EXP.cam==="clear" ? "Your background is plain or blurred, so there is nothing to change." :
      EXP.cam==="stuff" ? "There are shelves or notes behind you, so blur the background." :
      EXP.cam==="unknown" ? "You have never checked, so open the camera preview before your next call." : null);
    row("y-scan", EXP.scan && EXP.scan.n===6 ? "held" : "",
      EXP.scan ? "At a colleague's desk you took "+EXP.scan.n+" of the six things worth having." : null);
    var c1=!!EXP.plan.c1, c5=!!EXP.plan.c5;
    row("y-plan", c1?"held":"",
      (c1 && c5) ? "You chose both: locking the screen, and clearing passwords and printouts." :
      c1 ? "You chose to lock the screen. Clearing passwords and printouts is still to do." :
      c5 ? "You chose to clear passwords and printouts. Locking the screen is still to do." :
      "Both are still to do: locking the screen, and clearing passwords and printouts.");
    box.classList.remove("said"); void box.offsetWidth; box.classList.add("said");
  };
  '''
s = cut(s, 'window.__showYours=function(){', 'var tpl=document.getElementById("bldg-tpl")', YOURS)

TALE = r'''var TALE={
   /* She does not name the year: to a reader in 2027 it would sound like old
      news, and desks have not changed. */
   2:{w:"The same note, in the news",
      c:["What happened to the photo?"],
      p:["The photo you just searched was taken at <b>Hawaii's emergency management agency</b>. A news agency ran it with a routine story about the office, and the password on the note could be read in the published picture.",
         "Nobody at the agency noticed. The photo stayed online for about six months with the password in it."]},
   3:{w:"Hawaii, six months later",
      c:["Who was blamed for it?","What did it take?"],
      p:["Compare that with their office. Six months after the photo, the agency sent a <b>false missile alert</b> to phones across Hawaii. People went through everything ever published about the agency, and that is when the note was found.",
         "The man in the photo had nothing to do with the alert. He was simply the person sitting at the desk in the picture, and he was the one who received threats.",
         "Which systems that password opened was never made public. Nobody had to break in to get it. A photographer took a picture of a desk, and it stayed online for half a year."]},
   6:{w:"Where to start today",
      get c(){ var e=window.__expo||{}; return e.desk==="note" ? ["And the written password?"] : []; },
      get p(){
        var e=window.__expo||{plan:{}}, plan=e.plan||{};
        var act=
          (plan.c1 && plan.c5) ? "Start with the shortcut, because it takes one second: the next time you stand up, press the Windows key and L, or Control, Command and Q on a Mac. Then clear the written passwords and printouts off the desk before you go home today." :
          plan.c1 ? "Use the shortcut the next time you stand up: the Windows key and L, or Control, Command and Q on a Mac. The written passwords and printouts can wait until the end of today, and not longer than that." :
          plan.c5 ? "Clear the written passwords and printouts off the desk before you go home today. Then learn the lock shortcut, the Windows key and L or Control, Command and Q on a Mac, because an unlocked screen lets a visitor act as you." :
          "Start with one key press. The next time you stand up, lock the screen with the Windows key and L, or Control, Command and Q on a Mac, because an unlocked screen lets a visitor act as you.";
        var note= e.desk==="note" ? "Taking the note down is not enough, because you cannot know who has already read it. Change that password today, and keep the new one in a password manager." : null;
        return note ? [act,note] : [act];
      }}
  };
  '''
s = cut(s, 'var TALE={', 'var introSlot=', TALE)

PROMPTS = r'''var PROMPTS=[
   "Meet Edda, your guide",
   "Now look at your own desk",
   "What the camera sees behind you",
   "The same thing on a train",
   "Two minutes at somebody else's desk",
   "See your list"
  ];
  '''
s = cut(s, 'var PROMPTS=[', 'function show(i){', PROMPTS)
s = one(s, 'Not quite, it is the second step', 'Not quite, it is the note on the monitor')
s = one(s, 'Pick one. The page then shows what actually happens', 'Click it in the photo, or pick one here')

GJS = r'''<script>
/* Course 3. The photo on the first page can be clicked, and the desk on the
   fifth step is searched item by item. Both hand their result to the engine
   through its own options. */
(function(){
  if(window.__SHELL) return;
  /* the photo */
  document.querySelectorAll(".vphoto .hs").forEach(function(h){
    function go(){
      var o=document.querySelector('#g-opts .opt[data-v="'+h.dataset.v+'"]');
      if(o) o.click();
    }
    h.addEventListener("click",go);
    h.addEventListener("keydown",function(e){ if(e.key==="Enter"||e.key===" "){ e.preventDefault(); go(); } });
  });
  var gate=document.getElementById("gate"), ph=gate && gate.querySelector(".vphoto"), ask=gate && gate.querySelector(".ask");
  if(ph && ask && window.matchMedia && window.matchMedia("(max-width:1099px)").matches){
    ph.style.display="block"; ph.style.margin="0 0 18px"; ask.parentNode.insertBefore(ph, ask);
  }
  /* the desk */
  var dec=document.querySelector('.dec[data-k="s4"]'); if(!dec) return;
  var WORTH={
    screen:["the unlocked screen","An unlocked screen is more than something to read: two minutes is enough to send email as its owner."],
    note:["the note","The note gives the same access to everybody who sees it, in the room or in a photo."],
    print:["the printout","The printout has personal data about named colleagues, and paper keeps no record of who photographed it."],
    badge:["the badge","A badge in a photo can be copied well enough to pass a glance at the door."],
    phone:["the phone","A phone that shows message previews shows a login code to whoever is standing next to it."],
    board:["the whiteboard","Server names on a whiteboard save an attacker weeks of finding out how the network is laid out."]
  };
  var PLAIN={ frame:"the family photo", book:"the closed notebook" };
  var ORDER=["screen","note","print","badge","phone","board"];
  var picked=[], btn=document.getElementById("scanbtn");
  function all(d){ return dec.querySelectorAll('[data-d="'+d+'"].pk, .vdesk [data-d="'+d+'"]'); }
  function paint(){
    dec.querySelectorAll(".pk, .vdesk .vd").forEach(function(el){
      var on=picked.indexOf(el.dataset.d)>=0;
      el.classList.toggle(el.classList.contains("pk")?"sel":"on",on);
      el.setAttribute("aria-pressed",String(on));
      var mk=el.querySelector(".mk"); if(mk) mk.textContent=on?"✓":"";
    });
    if(btn) btn.disabled=picked.length===0;
  }
  function toggle(d){
    if(dec.classList.contains("done")) return;
    var i=picked.indexOf(d);
    if(i>=0) picked.splice(i,1); else picked.push(d);
    paint();
  }
  dec.querySelectorAll(".pk, .vdesk .vd").forEach(function(el){
    el.addEventListener("click",function(){ toggle(el.dataset.d); });
  });
  function list(a){ return a.length<2 ? a.join("") : a.slice(0,-1).join(", ")+" and "+a[a.length-1]; }
  if(btn) btn.addEventListener("click",function(){
    if(!picked.length || dec.classList.contains("done")) return;
    var got=ORDER.filter(function(d){return picked.indexOf(d)>=0;});
    var missed=ORDER.filter(function(d){return picked.indexOf(d)<0;});
    var extra=["frame","book"].filter(function(d){return picked.indexOf(d)>=0;});
    var fb;
    if(!missed.length && !extra.length)
      fb="You took all six and left the two that only look useful. Nothing on this desk needed breaking into: every item was left there by somebody doing ordinary work.";
    else{
      fb="You took "+got.length+" of the six that were worth it.";
      if(missed.length) fb+=" You left "+list(missed.map(function(d){return WORTH[d][0];}))+". "+WORTH[missed[0]][1];
      if(extra.length) fb+=" "+(extra.length===2?"The family photo and the closed notebook give":(PLAIN[extra[0]].replace(/^t/,"T")+" gives"))+" a stranger nothing to use.";
    }
    var E=window.__expo||{}; E.scan={n:got.length, missed:missed, extra:extra};
    var perfect=!missed.length && !extra.length;
    var hid=document.getElementById(perfect?"d-ok":"d-no");
    hid.dataset.fb=fb; hid.click();
    var vt=document.getElementById("d-vt");
    if(vt){ vt.textContent = perfect ? "All six, and nothing else" : "Six of these were worth taking"; vt.classList.remove("miss"); }
  });
  paint();
})();
</script>
</body></html>'''
assert s.rstrip().endswith('</body></html>')
s = s.rstrip()[:-len('</body></html>')] + GJS + '\n'
open(REPO + 'preview/03-physical-security.html', 'w').write(s)
print('written', len(s))
