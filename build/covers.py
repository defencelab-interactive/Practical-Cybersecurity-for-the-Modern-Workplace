#!/usr/bin/env python3
"""Adds an animated cover to a built course file (idempotent).

usage: covers.py <path-to-course.html> [...]
The course number is read from the file name (07-..., 09-...).
The cover sits above the first page. "Start" removes it. While it is up,
window.__coverUp is true, and a "dl:start" event fires when it goes, so that
anything that plays by itself on the first page can wait for the reader.
"""
import re, sys, os

A = '<!--COVER:START-->'; B = '<!--COVER:END-->'

COURSES = {
 '01': dict(n=1, mins=5, topic='Two-Step Login', head='Why a Password Alone Is Not Enough',
            tease='You will know why a password alone can be used by somebody else, and where to switch on a second step today.',
            acc='#34B77D'),
 '02': dict(n=2, mins=5, topic='Phone Scams at Work', head='When “IT” Calls You',
            tease='You will be able to tell a real call from IT from one that only sounds like it, and know what to say.',
            acc='#D9A94B'),
 '03': dict(n=3, mins=5, topic='Your Desk and Screen', head='What Others Can Read and Photograph',
            tease='You will see your desk, your screen and your video calls the way a stranger with a camera sees them.',
            acc='#4E9FD0'),
 '04': dict(n=4, mins=5, topic='Reused Passwords', head='How One Leak Opens Your Other Accounts',
            tease='You will find out which of your accounts share a password, and which one to change first.',
            acc='#E0574F'),
 '06': dict(n=6, mins=6, topic='Phishing Emails', head='Telling a Real Message From a Fake',
            tease='You will read where a link leads before you click it, and find the Report button in your own mail.',
            acc='#D9A94B'),
 '07': dict(n=7, mins=6, topic='Laptop Security', head='What a Lost Laptop Gives Away',
            tease='You will check two settings on your own laptop, and know who to tell if it goes missing.',
            acc='#4E9FD0'),
 '08': dict(n=8, mins=6, topic='Phone Security', head='What Your Apps Are Allowed to See',
            tease='You will see which apps on your phone can use the microphone, and switch off the ones with no reason to.',
            acc='#34B77D'),
 '09': dict(n=9, mins=6, topic='Fake Job Offers', head='What to Ask a Recruiter Before Opening a File',
            tease='You will know what to ask a recruiter before you open anything she sends.',
            acc='#D9A94B'),
 '10': dict(n=10, mins=6, topic='AI Tools at Work', head='What Is Safe to Paste',
            tease='You will rewrite a message so that the AI tool still does the job, and nothing confidential leaves with it.',
            acc='#8E7DF0'),
 '12': dict(n=12, mins=5, topic='Sharing Files', head='Who Can Open Your Link',
            tease='You will follow one shared link for a year and learn the three settings that decide who can open it.',
            acc='#4FA3E0'),
 '11': dict(n=11, mins=6, topic='Handling Data', head='What Else Goes Out With Your Message',
            tease='You will learn three quick checks for an email, a file and a screenshot before you send them.',
            acc='#3FBF7F'),
}

# ---------- the pictures: one animated scene per course, viewBox 0 0 520 520 ----------
ART = {}
ART['01'] = '''
 <g class="o cvfloat">
  <rect x="70" y="150" width="270" height="230" rx="22" class="card"/>
  <rect x="100" y="196" width="210" height="14" rx="7" class="dim"/>
  <rect x="100" y="238" width="210" height="46" rx="12" class="field"/>
  <g class="ink">''' + ''.join('<circle cx="%d" cy="261" r="6.5" class="o cvdot" style="--d:%.2fs"/>' % (124+i*23, i*0.22) for i in range(8)) + '''</g>
  <rect x="100" y="310" width="210" height="40" rx="12" class="accf o cvpulse"/>
 </g>
 <g class="o cvphone">
  <rect x="330" y="200" width="130" height="230" rx="24" class="card2"/>
  <rect x="372" y="214" width="46" height="6" rx="3" class="dim"/>
  <g class="acc">''' + ''.join('<rect x="%d" y="296" width="14" height="22" rx="4" class="o cvblink" style="--d:%.2fs"/>' % (347+i*17, i*0.18) for i in range(6)) + '''</g>
  <circle cx="395" cy="372" r="15" class="accs o cvring" style="--d:0s"/>
  <circle cx="395" cy="372" r="15" class="accs o cvring" style="--d:1.1s"/>
  <circle cx="395" cy="372" r="9" class="accf"/>
 </g>
 <g class="o cvlock">
  <path d="M176 118v-22a29 29 0 0 1 58 0v22" class="stroke o cvshackle"/>
  <rect x="160" y="116" width="90" height="62" rx="14" class="accf"/>
  <circle cx="205" cy="147" r="8" class="hole"/>
 </g>'''
ART['02'] = '''
 <circle cx="260" cy="270" r="74" class="accs o cvring" style="--d:0s"/>
 <circle cx="260" cy="270" r="74" class="accs o cvring" style="--d:.9s"/>
 <circle cx="260" cy="270" r="74" class="accs o cvring" style="--d:1.8s"/>
 <g class="o cvshake">
  <circle cx="260" cy="270" r="78" class="accf"/>
  <path d="M229 236c-9 9-8 27 12 50s38 30 49 22l9-10c3-4 2-8-2-11l-15-10c-4-3-8-2-11 1l-5 6c-9-4-20-15-25-25l6-5c3-3 4-7 1-11l-10-15c-3-4-7-5-11-2z" class="hole"/>
 </g>
 <g class="o cvfloat">
  <rect x="120" y="92" width="280" height="76" rx="20" class="card"/>
  <circle cx="160" cy="130" r="20" class="dimf"/>
  <text x="192" y="124" class="t1">IT Support</text>
  <text x="192" y="147" class="t2 o cvswapa">calling your desk phone…</text>
  <text x="192" y="147" class="t2 red o cvswapb">number not in the directory</text>
 </g>
 <g class="acc">''' + ''.join('<rect x="%d" y="%d" width="10" height="%d" rx="5" class="o cvbar" style="--d:%.2fs"/>' % (160+i*26, 420-h//2, h, i*0.12) for i, h in enumerate([24, 50, 34, 70, 44, 60, 28, 52, 36])) + '''</g>'''
ART['03'] = '''
 <g class="o cvfloat">
  <rect x="96" y="120" width="328" height="212" rx="16" class="card"/>
  <rect x="116" y="140" width="288" height="150" rx="8" class="screen"/>
  <rect x="134" y="160" width="150" height="10" rx="5" class="dim"/><rect x="134" y="182" width="210" height="8" rx="4" class="dim"/>
  <rect x="134" y="200" width="180" height="8" rx="4" class="dim"/><rect x="134" y="218" width="120" height="8" rx="4" class="dim"/>
  <rect x="300" y="226" width="86" height="46" rx="4" class="note"/>
  <rect x="236" y="332" width="48" height="34" class="dimf"/><rect x="186" y="364" width="148" height="12" rx="6" class="dimf"/>
  <rect x="64" y="396" width="92" height="56" rx="6" class="badge"/><circle cx="92" cy="424" r="13" class="dimf"/><rect x="112" y="414" width="34" height="6" rx="3" class="dim"/><rect x="112" y="428" width="26" height="6" rx="3" class="dim"/>
 </g>
 <g class="o cvscan">
  <path d="M0 26V0h26M146 0h26v26M172 96v26h-26M26 122H0V96" class="strokea"/>
  <circle cx="86" cy="61" r="5" class="accf o cvblink"/>
 </g>
 <rect x="0" y="0" width="520" height="520" class="flash o cvflash"/>
 <g class="acc">
  <circle cx="343" cy="249" r="15" class="accs o cvpop" style="--d:1.2s"/><circle cx="110" cy="424" r="15" class="accs o cvpop" style="--d:2.4s"/><circle cx="208" cy="176" r="15" class="accs o cvpop" style="--d:3.6s"/>
 </g>'''
_locks = [(392, 96), (440, 190), (452, 290), (420, 388), (336, 448), (300, 60)]
ART['04'] = '''
 <g class="reds">''' + ''.join('<path d="M150 270 Q%d %d %d %d" class="o cvdraw" pathLength="1" style="--d:%.2fs"/>' % ((150+x)//2, (270+y)//2-40, x-22, y, 0.5+i*0.55) for i, (x, y) in enumerate(_locks)) + '''</g>
 <g class="o cvfloat">
  <circle cx="110" cy="270" r="46" class="accf"/><circle cx="110" cy="270" r="18" class="hole"/>
  <rect x="150" y="260" width="96" height="20" rx="6" class="accf"/><rect x="206" y="280" width="14" height="22" rx="3" class="accf"/><rect x="228" y="280" width="14" height="16" rx="3" class="accf"/>
 </g>
 ''' + ''.join('''<g transform="translate(%d %d)"><g class="o cvlockhit" style="--d:%.2fs">
   <path d="M-13 -6v-12a13 13 0 0 1 26 0v12" class="stroke2"/><rect x="-22" y="-6" width="44" height="34" rx="8" class="lk"/></g></g>''' % (x, y, 0.9+i*0.55) for i, (x, y) in enumerate(_locks))
ART['06'] = '''
 <g class="o cvfloat" style="--d:0s"><rect x="80" y="120" width="230" height="150" rx="14" class="card"/><path d="M80 134l115 82 115-82" class="stroke3"/><rect x="104" y="238" width="80" height="8" rx="4" class="dim"/></g>
 <g class="o cvfloat" style="--d:.8s"><rect x="210" y="216" width="230" height="150" rx="14" class="card2"/><path d="M210 230l115 82 115-82" class="stroke3"/><rect x="234" y="334" width="110" height="8" rx="4" class="reda o cvblink"/></g>
 <g class="o cvfloat" style="--d:1.6s"><rect x="96" y="312" width="230" height="150" rx="14" class="card"/><path d="M96 326l115 82 115-82" class="stroke3"/><rect x="120" y="430" width="92" height="8" rx="4" class="dim"/></g>
 <g class="o cvhook">
  <path d="M388 0v176" class="strokea"/>
  <path d="M388 176v34a22 22 0 0 1-44 0v-8" class="strokea"/><path d="M344 202l-9 15 20 0z" class="accf"/>
 </g>'''
ART['07'] = '''
 <rect x="40" y="70" width="440" height="230" rx="34" class="win"/>
 <clipPath id="cvwin"><rect x="43" y="73" width="434" height="224" rx="31"/></clipPath>
 <g class="lights" clip-path="url(#cvwin)">''' + ''.join('<rect x="%d" y="%d" width="%d" height="5" rx="2.5" class="o cvpass" style="--d:%.2fs;--s:%.1fs"/>' % (500, 110+i*34, 60+(i*37) % 70, i*0.45, 2.2+(i % 3)*0.7) for i in range(6)) + '''</g>
 <rect x="40" y="70" width="440" height="230" rx="34" class="winf"/>
 <path d="M258 70v230" class="stroke3"/>
 <rect x="20" y="330" width="480" height="150" rx="26" class="seat"/><rect x="20" y="318" width="480" height="30" rx="15" class="seat2"/>
 <g class="o cvfloat">
  <g class="o cvlid"><rect x="150" y="234" width="220" height="140" rx="12" class="card"/><rect x="164" y="246" width="192" height="114" rx="6" class="screen o cvglow"/>
   <rect x="182" y="266" width="90" height="9" rx="4" class="dim"/><rect x="182" y="286" width="140" height="7" rx="3" class="dim"/><rect x="182" y="302" width="110" height="7" rx="3" class="dim"/></g>
  <path d="M126 376h268l16 26H110z" class="dimf"/>
 </g>'''
ART['08'] = '''
 <g class="acc">''' + ''.join('<path d="M300 %d C380 %d 400 %d 452 %d" class="o cvflow" style="--d:%.2fs"/>' % (y, y-10, ty+30, ty, i*0.5) for i, (y, ty) in enumerate([(200, 96), (270, 150), (340, 204)])) + '''</g>
 <g class="o cvfloat">
  <rect x="120" y="70" width="200" height="390" rx="34" class="card"/><rect x="134" y="86" width="172" height="358" rx="22" class="screen"/>
  <rect x="190" y="96" width="60" height="8" rx="4" class="dim"/>
  ''' + ''.join('<rect x="%d" y="%d" width="40" height="40" rx="11" class="app a%d o cvblink" style="--d:%.2fs"/>' % (150+(i % 3)*50, 130+(i//3)*56, i % 4, (i*0.37) % 2) for i in range(12)) + '''
  <rect x="150" y="368" width="140" height="56" rx="14" class="dlg"/><rect x="164" y="382" width="80" height="7" rx="3" class="dim"/><rect x="164" y="402" width="50" height="12" rx="6" class="accf o cvpulse"/><rect x="222" y="402" width="50" height="12" rx="6" class="dimf"/>
 </g>
 <g class="o cvfloat" style="--d:1s">
  <circle cx="452" cy="96" r="24" class="chip"/><rect x="445" y="82" width="14" height="22" rx="7" class="accf"/><path d="M439 96a13 13 0 0 0 26 0M452 109v6" class="strokea2"/>
  <circle cx="452" cy="150" r="24" class="chip"/><path d="M452 136a10 10 0 0 1 10 10c0 8-10 18-10 18s-10-10-10-18a10 10 0 0 1 10-10z" class="accf"/><circle cx="452" cy="146" r="3.5" class="hole"/>
  <circle cx="452" cy="204" r="24" class="chip"/><circle cx="446" cy="198" r="6" class="accf"/><path d="M436 216a10 10 0 0 1 20 0z" class="accf"/><path d="M458 196h10M458 204h10M458 212h7" class="strokea2"/>
 </g>'''
ART['09'] = '''
 <g class="o cvfloat">
  <rect x="70" y="60" width="380" height="400" rx="24" class="card"/>
  <circle cx="110" cy="100" r="18" class="dimf"/><rect x="138" y="90" width="120" height="10" rx="5" class="dim"/><rect x="138" y="106" width="70" height="6" rx="3" class="dim"/>
  <path d="M70 134h380" class="stroke3"/>
  <g class="o cvmsg" style="--d:.2s"><rect x="94" y="156" width="230" height="52" rx="16" class="b1"/><rect x="112" y="172" width="170" height="7" rx="3" class="dim"/><rect x="112" y="187" width="120" height="7" rx="3" class="dim"/></g>
  <g class="o cvmsg" style="--d:1.2s"><rect x="250" y="222" width="176" height="40" rx="16" class="accf"/><rect x="268" y="238" width="110" height="7" rx="3" class="hole2"/></g>
  <g class="o cvmsg" style="--d:2.2s"><rect x="94" y="278" width="250" height="40" rx="16" class="b1"/><rect x="112" y="294" width="190" height="7" rx="3" class="dim"/></g>
  <g class="o cvdrop" style="--d:3.2s"><rect x="94" y="332" width="214" height="54" rx="14" class="file"/><rect x="108" y="346" width="32" height="26" rx="6" class="accf"/><rect x="152" y="350" width="124" height="8" rx="4" class="dim"/><rect x="152" y="365" width="60" height="6" rx="3" class="dim"/></g>
  <g class="acc">''' + ''.join('<circle cx="%d" cy="422" r="6" class="o cvtype" style="--d:%.2fs"/>' % (108+i*20, i*0.18) for i in range(3)) + '''</g>
 </g>'''

ART['10'] = '''
 <g class="o cvfloat">
  <rect x="60" y="90" width="400" height="330" rx="24" class="card"/>
  <rect x="86" y="114" width="34" height="34" rx="10" class="accf"/><rect x="132" y="126" width="110" height="10" rx="5" class="dim"/>
  <rect x="86" y="170" width="348" height="170" rx="14" class="field"/>
  <rect x="104" y="190" width="150" height="9" rx="4" class="dim"/>
  <rect x="264" y="184" width="96" height="20" rx="6" class="reda o cvswapa"/><rect x="264" y="184" width="96" height="20" rx="6" class="accf o cvswapb"/>
  <rect x="104" y="222" width="70" height="9" rx="4" class="dim"/>
  <rect x="184" y="216" width="120" height="20" rx="6" class="reda o cvswapa" style="animation-delay:.5s"/><rect x="184" y="216" width="120" height="20" rx="6" class="accf o cvswapb" style="animation-delay:.5s"/>
  <rect x="314" y="222" width="90" height="9" rx="4" class="dim"/>
  <rect x="104" y="254" width="180" height="9" rx="4" class="dim"/>
  <rect x="294" y="248" width="80" height="20" rx="6" class="reda o cvswapa" style="animation-delay:1s"/><rect x="294" y="248" width="80" height="20" rx="6" class="accf o cvswapb" style="animation-delay:1s"/>
  <rect x="104" y="286" width="240" height="9" rx="4" class="dim"/><rect x="104" y="310" width="140" height="9" rx="4" class="dim"/>
  <rect x="330" y="362" width="104" height="38" rx="19" class="accf o cvpulse"/><path d="M366 381h30m-10-9 10 9-10 9" class="stroke3" style="stroke:#fff;stroke-width:3.5;stroke-linecap:round;stroke-linejoin:round"/>
 </g>
 <g class="acc"><path d="M430 96 C470 60 486 50 500 20" class="o cvflow"/></g>'''

ART['11'] = '''
 <g class="o cvfloat">
  <rect x="60" y="96" width="400" height="320" rx="22" class="card"/>
  <rect x="60" y="96" width="400" height="44" rx="22" class="accf"/><rect x="60" y="120" width="400" height="20" class="accf"/>
  <rect x="84" y="112" width="120" height="10" rx="5" style="fill:#fff;opacity:.85"/>
  <path d="M60 190h400M60 236h400M60 282h400M60 328h400M170 140v234M280 140v234M370 140v234" style="stroke:#D5DCD7;stroke-width:2;fill:none"/>
''' + ''.join('<rect x="%d" y="%d" width="%d" height="10" rx="5" class="dim"/>' % (x, y, w) for y in (160, 208, 254, 300, 346) for x, w in ((84, 64), (190, 70))) + ''.join('<rect x="%d" y="%d" width="%d" height="22" rx="5" class="reda o cvswapa" style="animation-delay:%.1fs"/><rect x="%d" y="%d" width="%d" height="10" rx="5" class="dim o cvswapb" style="animation-delay:%.1fs"/>' % (x, y-6, w, d, x, y, w, d) for d, y in ((0, 160), (.3, 208), (.6, 254), (.9, 300), (1.2, 346)) for x, w in ((294, 62), (384, 60))) + '''
  <rect x="60" y="374" width="400" height="20" style="fill:#EEF1EE"/><rect x="60" y="372" width="400" height="44" rx="22" style="fill:#EEF1EE"/>
  <rect x="84" y="374" width="96" height="30" class="card"/><rect x="84" y="374" width="96" height="4" class="accf"/><rect x="100" y="388" width="64" height="8" rx="4" class="accf"/>
  <rect x="186" y="374" width="96" height="30" rx="4" class="reda o cvswapa" style="animation-delay:1.6s"/><rect x="202" y="388" width="64" height="8" rx="4" style="fill:#fff" class="o cvswapa" />
 </g>
 <g class="acc"><path d="M430 96 C470 60 486 50 500 20" class="o cvflow"/></g>'''

ART['12'] = '''
 <g class="o cvfloat">
  <rect x="150" y="60" width="220" height="130" rx="18" class="card"/>
  <rect x="174" y="84" width="110" height="12" rx="6" class="accf"/>
  <rect x="174" y="110" width="170" height="9" rx="4.5" class="dim"/><rect x="174" y="130" width="150" height="9" rx="4.5" class="dim"/><rect x="174" y="150" width="120" height="9" rx="4.5" class="dim"/>
 </g>
 <g class="acc"><path d="M260 190 C260 250 100 240 100 320" class="o cvflow"/><path d="M260 190 C260 260 210 260 210 320" class="o cvflow" style="--d:.5s"/><path d="M260 190 C260 260 320 260 320 320" class="o cvflow" style="--d:1s"/><path d="M260 190 C260 250 430 240 430 320" class="o cvflow" style="--d:1.5s"/></g>
''' + ''.join('<g><circle cx="%d" cy="360" r="38" class="%s"%s/><circle cx="%d" cy="348" r="12" style="fill:#fff;opacity:.9"/><path d="M%d 384 a22 18 0 0 1 44 0" style="fill:#fff;opacity:.9"/></g>' % (x, cls, extra, x, x-22) for x, cls, extra in ((100, 'accf', ''), (210, 'accf', ''), (320, 'reda o cvswapa', ' style="animation-delay:1s"'), (430, 'reda o cvswapa', ' style="animation-delay:1.6s"'))) + '''
'''

CSS = r'''
#cover{position:fixed;inset:0;z-index:9000;display:grid;grid-template-columns:minmax(0,1.02fr) minmax(0,.98fr);align-items:center;gap:2vw;
 padding:0 5vw 0 7vw;background:#0B1418;color:#EDEFEC;overflow:hidden;transition:opacity .7s ease,transform .9s cubic-bezier(.2,.7,.2,1),filter .7s ease}
#cover.cv-out{opacity:0;transform:scale(1.06);filter:blur(6px);pointer-events:none}
.cv-bg{position:absolute;inset:-20%;pointer-events:none}
.cv-bg i{position:absolute;border-radius:50%;filter:blur(70px);opacity:.55;animation:cvDrift 16s ease-in-out infinite alternate}
.cv-bg i:nth-child(1){width:46vw;height:46vw;left:48%;top:8%;background:var(--cva);opacity:.28}
.cv-bg i:nth-child(2){width:38vw;height:38vw;left:2%;top:46%;background:#1F5A46;animation-duration:21s;animation-delay:-6s}
.cv-bg i:nth-child(3){width:30vw;height:30vw;left:62%;top:58%;background:#27557F;opacity:.4;animation-duration:26s;animation-delay:-11s}
.cv-stars{position:absolute;inset:0;pointer-events:none}
.cv-stars i{position:absolute;width:3px;height:3px;border-radius:50%;background:#EDEFEC;opacity:.5;animation:cvTwinkle 3.6s ease-in-out infinite}
.cv-txt{position:relative;z-index:2;max-width:640px}
.cv-k{font-family:var(--mono,ui-monospace,monospace);font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:rgba(237,239,236,.62);margin-bottom:22px;
 display:flex;gap:12px;align-items:center;flex-wrap:wrap;animation:cvRise .8s .1s both}
.cv-k b{font-weight:500;color:#EDEFEC} .cv-k b span{color:var(--cva)}
.cv-k i{width:26px;height:1px;background:rgba(237,239,236,.4)}
.cv-h{font-family:var(--disp,Georgia,serif);font-weight:600;font-size:clamp(32px,3.7vw,54px);line-height:1.08;letter-spacing:-.01em;margin:0 0 22px;max-width:none;text-wrap:balance}
.cv-h .cv-tp{display:block;color:var(--cva)}
.cv-h [data-w] span{display:inline-block;opacity:0;transform:translateY(.55em) rotate(2deg);animation:cvWord .8s cubic-bezier(.2,.8,.2,1) both}
.cv-t{font-size:clamp(17px,1.5vw,22px);line-height:1.45;color:rgba(237,239,236,.86);max-width:520px;margin:0 0 30px;text-wrap:pretty;animation:cvRise .9s 1s both}
.cv-go{appearance:none;cursor:pointer;font:inherit;font-size:19px;font-weight:600;color:#0B1418;background:var(--cva);border:0;border-radius:16px;padding:17px 30px;
 display:inline-flex;align-items:center;gap:16px;position:relative;animation:cvRise .9s 1.25s both;transition:transform .2s ease,box-shadow .2s ease;box-shadow:0 10px 34px rgba(0,0,0,.4)}
.cv-go::before{content:"";position:absolute;inset:-7px;border-radius:22px;border:1.5px solid var(--cva);opacity:0;animation:cvHalo 2.4s 2.2s ease-out infinite}
.cv-go:hover{transform:translateY(-2px);box-shadow:0 16px 40px rgba(0,0,0,.5)}
.cv-go i{font-style:normal;transition:transform .2s ease} .cv-go:hover i{transform:translateX(5px)}
.cv-m{font-size:13.5px;color:rgba(237,239,236,.55);margin-top:18px;animation:cvRise .9s 1.45s both}
.cv-art{position:relative;z-index:1;justify-self:center;width:min(100%,74vh);animation:cvArt 1.3s .2s cubic-bezier(.2,.8,.2,1) both}
.cv-art svg{display:block;width:100%;height:auto;overflow:visible;filter:drop-shadow(0 30px 50px rgba(0,0,0,.45))}
/* palette inside the pictures */
.cv-art .card{fill:#FCFCFB}.cv-art .card2{fill:#E7ECEA}.cv-art .field{fill:#EEF1EE;stroke:#C8CEC9;stroke-width:2}
.cv-art .dim{fill:#C3CCC6}.cv-art .dimf{fill:#9FADA6}.cv-art .ink circle{fill:#1A2620}
.cv-art .accf{fill:var(--cva)}.cv-art .acc rect,.cv-art .acc circle{fill:var(--cva)}
.cv-art .accs{fill:none;stroke:var(--cva);stroke-width:3}
.cv-art .stroke{fill:none;stroke:var(--cva);stroke-width:14;stroke-linecap:round}
.cv-art .stroke2{fill:none;stroke:#C3CCC6;stroke-width:7;stroke-linecap:round}
.cv-art .stroke3{fill:none;stroke:#C3CCC6;stroke-width:3}
.cv-art .strokea{fill:none;stroke:var(--cva);stroke-width:5;stroke-linecap:round;stroke-linejoin:round}
.cv-art .strokea2{fill:none;stroke:var(--cva);stroke-width:3;stroke-linecap:round}
.cv-art .hole{fill:#0B1418}.cv-art .hole2{fill:rgba(11,20,24,.5)}
.cv-art .screen{fill:#DCE6EA}.cv-art .note{fill:#F2D36B}.cv-art .badge{fill:#FCFCFB}
.cv-art .flash{fill:#fff;opacity:0;pointer-events:none}
.cv-art .t1{font:700 22px var(--body,system-ui,sans-serif);fill:#1A2620}.cv-art .t2{font:500 14px var(--body,system-ui,sans-serif);fill:#5C6A72}.cv-art .t2.red{fill:#C0392B}
.cv-art .reds path{fill:none;stroke:#E0574F;stroke-width:3.5;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1}
.cv-art .lk{fill:#E7ECEA}.cv-art .reda{fill:#E0574F}
.cv-art .win{fill:#0E1C26;stroke:#3A4A52;stroke-width:6}.cv-art .winf{fill:none;stroke:#3A4A52;stroke-width:6}
.cv-art .lights rect{fill:#F2D36B}
.cv-art .seat{fill:#22404E}.cv-art .seat2{fill:#2C5163}
.cv-art .app{opacity:.9}.cv-art .a0{fill:#34B77D}.cv-art .a1{fill:#4E9FD0}.cv-art .a2{fill:#D9A94B}.cv-art .a3{fill:#B9C4BD}
.cv-art .dlg{fill:#FCFCFB;stroke:#C8CEC9;stroke-width:1.5}.cv-art .chip{fill:#13222A;stroke:var(--cva);stroke-width:2}
.cv-art .acc path{fill:none;stroke:var(--cva);stroke-width:3;stroke-linecap:round;stroke-dasharray:3 11}
.cv-art .b1{fill:#E7ECEA}.cv-art .file{fill:#FCFCFB;stroke:var(--cva);stroke-width:2.5}
.cv-art .o{transform-box:fill-box;transform-origin:center}
.cvfloat{animation:cvFloat 6s var(--d,0s) ease-in-out infinite}
.cvdot{animation:cvDot 6s var(--d,0s) ease-in-out infinite}
.cvpulse{animation:cvBlink 2.2s ease-in-out infinite}
.cvblink{animation:cvBlink 1.8s var(--d,0s) ease-in-out infinite}
.cvring{animation:cvRing 2.7s var(--d,0s) ease-out infinite}
.cvphone{animation:cvPhone 6s ease-in-out infinite}
.cvshackle{transform-origin:100% 100% !important;animation:cvShackle 6s ease-in-out infinite}
.cvshake{animation:cvShake 1.4s ease-in-out infinite}
.cvswapa{animation:cvSwapA 5s steps(1) infinite}.cvswapb{animation:cvSwapB 5s steps(1) infinite}
.cvbar{animation:cvBar 1s var(--d,0s) ease-in-out infinite alternate}
.cvscan{animation:cvScan 7s ease-in-out infinite}
.cvflash{animation:cvFlash 7s linear infinite}
.cvpop{animation:cvPop 7s var(--d,0s) ease-out infinite both}
.cvdraw{animation:cvDraw 6s var(--d,0s) ease-in-out infinite both}
.cvlockhit{animation:cvHit 6s var(--d,0s) ease-in-out infinite both}
.cvlockhit .lk{animation:cvLk 6s var(--d,0s) ease-in-out infinite both}
.cvhook{transform-origin:50% 0 !important;animation:cvHook 4.5s ease-in-out infinite}
.cvpass{animation:cvPass var(--s,3s) var(--d,0s) linear infinite}
.cvlid{transform-origin:50% 100% !important;animation:cvLid 7s ease-in-out infinite}
.cvglow{animation:cvGlow 7s ease-in-out infinite}
.cvflow{animation:cvFlow 1.6s var(--d,0s) linear infinite}
.cvmsg{animation:cvMsg 7s var(--d,0s) ease-out infinite both}
.cvdrop{animation:cvDrop 7s var(--d,0s) cubic-bezier(.3,1.4,.5,1) infinite both}
.cvtype{animation:cvType 1s var(--d,0s) ease-in-out infinite}
@keyframes cvDrift{to{transform:translate(6%,-5%) scale(1.15)}}
@keyframes cvTwinkle{0%,100%{opacity:.15}50%{opacity:.8}}
@keyframes cvRise{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}
@keyframes cvWord{to{opacity:1;transform:none}}
@keyframes cvArt{from{opacity:0;transform:translateY(30px) scale(.94)}to{opacity:1;transform:none}}
@keyframes cvHalo{0%{opacity:.7;transform:scale(.96)}100%{opacity:0;transform:scale(1.12)}}
@keyframes cvFloat{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
@keyframes cvDot{0%,4%{opacity:0;transform:scale(.3)}10%,82%{opacity:1;transform:scale(1)}90%,100%{opacity:0;transform:scale(.3)}}
@keyframes cvBlink{0%,100%{opacity:.35}50%{opacity:1}}
@keyframes cvRing{0%{transform:scale(1);opacity:.8}100%{transform:scale(3.2);opacity:0}}
@keyframes cvPhone{0%,30%{transform:translateY(60px);opacity:0}42%,88%{transform:translateY(0);opacity:1}100%{transform:translateY(60px);opacity:0}}
@keyframes cvShackle{0%,58%{transform:rotate(0)}66%,90%{transform:rotate(38deg)}100%{transform:rotate(0)}}
@keyframes cvShake{0%,100%{transform:rotate(0)}15%{transform:rotate(-9deg)}30%{transform:rotate(8deg)}45%{transform:rotate(-6deg)}60%{transform:rotate(4deg)}75%{transform:rotate(0)}}
@keyframes cvSwapA{0%{opacity:1}55%{opacity:0}100%{opacity:0}}
@keyframes cvSwapB{0%{opacity:0}55%{opacity:1}100%{opacity:1}}
@keyframes cvBar{from{transform:scaleY(.35)}to{transform:scaleY(1)}}
@keyframes cvScan{0%{transform:translate(70px,110px)}30%{transform:translate(250px,190px)}36%{transform:translate(250px,190px)}66%{transform:translate(40px,360px)}72%{transform:translate(40px,360px)}100%{transform:translate(70px,110px)}}
@keyframes cvFlash{0%,31%{opacity:0}32.5%{opacity:.55}36%{opacity:0}67%{opacity:0}68.5%{opacity:.55}72%,100%{opacity:0}}
@keyframes cvPop{0%,2%{opacity:0;transform:scale(.4)}8%,60%{opacity:1;transform:scale(1)}70%,100%{opacity:0;transform:scale(1.5)}}
@keyframes cvDraw{0%{stroke-dashoffset:1}18%,82%{stroke-dashoffset:0}92%,100%{stroke-dashoffset:1}}
@keyframes cvHit{0%,14%{transform:scale(1)}18%{transform:scale(1.25)}24%,100%{transform:scale(1)}}
@keyframes cvLk{0%,16%{fill:#E7ECEA}20%,84%{fill:#E0574F}92%,100%{fill:#E7ECEA}}
@keyframes cvHook{0%,100%{transform:rotate(-5deg) translateY(-10px)}50%{transform:rotate(5deg) translateY(14px)}}
@keyframes cvPass{from{transform:translateX(0)}to{transform:translateX(-620px)}}
@keyframes cvLid{0%,12%{transform:perspective(600px) rotateX(-82deg)}30%,84%{transform:perspective(600px) rotateX(0)}100%{transform:perspective(600px) rotateX(-82deg)}}
@keyframes cvGlow{0%,26%{fill:#22323A}34%,84%{fill:#DCE6EA}100%{fill:#22323A}}
@keyframes cvFlow{to{stroke-dashoffset:-28}}
@keyframes cvMsg{0%{opacity:0;transform:translateY(14px) scale(.96)}7%,84%{opacity:1;transform:none}92%,100%{opacity:0;transform:none}}
@keyframes cvDrop{0%{opacity:0;transform:translateY(-40px) scale(.9)}8%,84%{opacity:1;transform:none}92%,100%{opacity:0;transform:none}}
@keyframes cvType{0%,100%{transform:translateY(0);opacity:.4}50%{transform:translateY(-7px);opacity:1}}
html.staged #cover{padding:0 56px 0 78px}
html.staged .cv-h{font-size:46px}
html.staged .cv-t{font-size:20px}
html.staged .cv-art{width:min(100%,470px)}
@media(max-width:820px){
 #cover{grid-template-columns:1fr;grid-template-rows:auto auto;align-content:center;gap:10px;padding:18px 22px 26px;overflow-y:auto}
 .cv-art{order:-1;width:min(64vw,36vh)} .cv-k{margin-bottom:12px;font-size:10.5px}
 .cv-h{font-size:clamp(27px,7.4vw,38px);margin-bottom:14px} .cv-t{font-size:16.5px;margin-bottom:20px} .cv-go{width:100%;justify-content:space-between;padding:15px 22px}
}
@media(prefers-reduced-motion:reduce){ #cover *,#cover *::before{animation:none !important} .cv-h [data-w] span{opacity:1;transform:none} }
'''

JS = r'''
(function(){
  var c=document.getElementById("cover"); if(!c) return;
  if(window.__SHELL){ c.parentNode.removeChild(c); return; }
  /* a reader who presses "Start again" has seen the cover already */
  var skip=false;
  try{ skip=sessionStorage.getItem("dlSkipCover")==="1"; sessionStorage.removeItem("dlSkipCover"); }catch(e){}
  document.addEventListener("click",function(e){ if(e.target && e.target.closest && e.target.closest("#restart")){ try{ sessionStorage.setItem("dlSkipCover","1"); }catch(x){} } },true);
  if(skip){ c.parentNode.removeChild(c); return; }
  window.__coverUp=true;
  var k=0;
  Array.prototype.forEach.call(c.querySelectorAll(".cv-h [data-w]"),function(el){
    el.innerHTML=el.textContent.trim().split(/\s+/).map(function(w){ k++; return '<span style="animation-delay:'+(0.25+k*0.08).toFixed(2)+'s">'+w.replace(/&/g,"&amp;").replace(/</g,"&lt;")+'</span>'; }).join(" ");
  });
  var st=c.querySelector(".cv-stars"), n=26, s="";
  for(var i=0;i<n;i++){ s+='<i style="left:'+((i*37+11)%100)+'%;top:'+((i*53+7)%100)+'%;animation-delay:'+((i*0.41)%3.6).toFixed(2)+'s;transform:scale('+(0.6+(i%4)*0.3)+')"></i>'; }
  st.innerHTML=s;
  function go(){
    if(!window.__coverUp) return;
    window.__coverUp=false; c.classList.add("cv-out");
    setTimeout(function(){ if(c.parentNode) c.parentNode.removeChild(c); },900);
    try{ document.dispatchEvent(new Event("dl:start")); }catch(e){}
    if(typeof window.__afterCover==="function"){ var f=window.__afterCover; window.__afterCover=null; setTimeout(f,700); }
  }
  c.querySelector(".cv-go").addEventListener("click",go);
  document.addEventListener("keydown",function(e){ if(window.__coverUp && (e.key==="Enter")){ e.preventDefault(); go(); } });
  setTimeout(function(){ var b=c.querySelector(".cv-go"); if(b && window.__coverUp) try{ b.focus({preventScroll:true}); }catch(e){} },1600);
})();
'''

def esc(t): return t.replace('&', '&amp;').replace('<', '&lt;')

def block(key):
    d = COURSES[key]
    html = ('<div id="cover" style="--cva:%s" role="dialog" aria-label="%s"><div class="cv-bg"><i></i><i></i><i></i></div><div class="cv-stars"></div>'
            '<div class="cv-txt"><div class="cv-k"><b>Defence<span>Lab</span></b></div>'
            '<h1 class="cv-h"><span class="cv-tp" data-w>%s:</span> <span data-w>%s</span></h1><p class="cv-t">%s</p>'
            '<button type="button" class="cv-go"><span>Start the course</span><i>&rarr;</i></button>'
            '<div class="cv-m">About %d minutes</div></div>'
            '<div class="cv-art" aria-hidden="true"><svg viewBox="0 0 520 520" role="presentation">%s</svg></div></div>') % (
            d['acc'], esc(d['topic'] + ': ' + d['head']), esc(d['topic']), esc(d['head']), esc(d['tease']), d['mins'], ART[key])
    return A + '<style>' + CSS + '</style>' + html + '<script>' + JS + '</script>' + B

def apply(path):
    key = os.path.basename(path)[:2]
    if key not in COURSES:
        print('no cover defined for', path); return
    s = open(path).read()
    s = re.sub(re.escape(A) + r'.*?' + re.escape(B), '', s, flags=re.S)
    i = s.index('<body>') + len('<body>')
    s = s[:i] + '\n' + block(key) + s[i:]
    # the tips on the first page wait until the cover is gone
    a = 'function start(){\n      if(started) return; started=true;'
    if a in s:
        s = s.replace(a, 'function start(){\n      if(window.__coverUp){ window.__afterCover=start; return; }\n      if(started) return; started=true;')
    open(path, 'w').write(s)
    print('cover added:', path)

if __name__ == '__main__':
    for p in sys.argv[1:]:
        apply(p)
