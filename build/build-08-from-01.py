#!/usr/bin/env python3
"""Builds course 8 (app permissions on a phone) from the course 1 file.

Three parts, none of them a quiz:
  1. The reader installs a scanner app in a hurry and answers its five
     permission prompts the way they normally would. Then the other side:
     what the app can now take from the phone.
  2. The microphone list of a phone: eight apps, four with no reason to listen.
     The reader switches off the ones that do not need it, and checks.
  3. The same list on their own phone, counted, and a report.
No narrator. The apps in the example are invented.
"""
import sys, os
REPO = '/home/claude/defencelab-interactive/practical-cybersecurity-for-the-modern-workplace/'
OUT = sys.argv[1] if len(sys.argv) > 1 else 'preview/08-phone-security.html'
s = open(REPO + 'courses/01-security-basics.html').read()

def cut(s, a, b, new):
    assert s.count(a) == 1, a
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]

def one(s, a, b):
    assert s.count(a) == 1, (a, s.count(a))
    return s.replace(a, b)

s = one(s, '<title>Defence Lab &middot; Two-Step Login: Why a Password Alone Is Not Enough</title>',
        '<title>Defence Lab &middot; Phone Security: What Your Apps Are Allowed to See</title>')
if OUT.startswith('preview/'):
    s = s.replace('href="../preview/icons/edda-', 'href="icons/edda-')
s = one(s, '<h2 class="rt">How a breach unfolds</h2>', '<h2 class="rt">What an app is allowed to see</h2>')
s = cut(s, '<p class="rd">', '</p>',
        '<p class="rd">What a phone app can take once you tap Allow, and which apps on your own phone can hear you.')

CSS = r'''
/* ===== course 8: app permissions ===== */
.opts.hid{display:none !important}
#gate.on{display:flex;flex-direction:column}
@media(min-width:1100px){ .scene.brd.on .dec{display:block} }
#gate .cue{display:none}
#gate h1{max-width:none;margin-bottom:12px}
@media(min-width:720px){ #gate h1{white-space:nowrap;font-size:clamp(28px,2.7vw,38px)} }
#gate .sub{max-width:none;margin-bottom:16px;text-wrap:pretty}
@media(min-width:1100px){ #gate .sub{font-size:19px;line-height:1.45} }
.scene.brd .lede{max-width:none;margin-bottom:10px;text-wrap:pretty}
.scene.brd .q{max-width:none;margin-bottom:16px;text-wrap:pretty}
.scene.brd .pay,#g-pay{margin-top:16px}
.scene.brd .pay p,#g-pay p{font-size:17px;max-width:none;text-wrap:pretty}
.vnote{font-size:11.5px;color:var(--tf);margin-top:10px}
#gate.done .vnote{display:none}

/* part 1: the phone and the other side */
.inst{display:grid;gap:16px;width:100%;align-self:stretch}
.inst>*{min-width:0}
@media(min-width:820px){ .inst{grid-template-columns:286px minmax(0,1fr);gap:24px;align-items:stretch} }
.ph{background:#12181C;border-radius:30px;padding:9px;box-shadow:0 16px 32px rgba(0,0,0,.42);justify-self:center;width:100%;max-width:286px}
.phs{background:#EEF2F4;border-radius:22px;min-height:356px;height:100%;display:flex;flex-direction:column;color:var(--ink);overflow:hidden;position:relative}
.phbar{display:flex;justify-content:space-between;padding:7px 16px 3px;font-size:11px;font-weight:600;color:#3A474E}
.store{padding:10px 16px 14px;display:flex;flex-direction:column;gap:9px;flex:1}
.store .top{display:flex;gap:11px;align-items:center}
.aic{width:50px;height:50px;border-radius:13px;background:linear-gradient(140deg,#2F7FD6,#35B7A2);display:grid;place-items:center;flex:none}
.aic svg{width:28px;height:28px}
.aic.sm{width:34px;height:34px;border-radius:9px} .aic.sm svg{width:19px;height:19px}
.store b{font-size:16px;font-weight:700;display:block}
.store small{font-size:12px;color:#5C6A72}
.store .stats{display:grid;grid-template-columns:repeat(3,1fr);text-align:center;border-top:1px solid #D7DEE1;border-bottom:1px solid #D7DEE1;padding:7px 0;font-size:11px;color:#5C6A72}
.store .stats b{font-size:13.5px}
.store p{font-size:12.5px;line-height:1.4;color:#3A474E}
.pbtn{appearance:none;cursor:pointer;font:inherit;font-size:14.5px;font-weight:700;color:#fff;background:#1F7A4D;border:0;border-radius:22px;padding:10px;margin-top:auto}
.pbtn:hover{background:#18643E}
.appscr{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:9px;padding:16px;text-align:center;background:#DDE5E8}
.appscr p{font-size:13px;color:#3A474E;line-height:1.4}
.appscr .ok{font-size:14.5px;font-weight:700;color:#1F6A41}
.appscr .bad{font-size:14.5px;font-weight:700;color:#B5372F}
.dlg{position:absolute;left:14px;right:14px;top:50%;transform:translateY(-50%);background:#fff;border-radius:16px;box-shadow:0 12px 30px rgba(0,0,0,.35);padding:15px 15px 11px;text-align:center}
.dlg .aic{margin:0 auto 8px}
.dlg h5{font-size:14.5px;font-weight:700;line-height:1.3;margin:0 0 6px}
.dlg p{font-size:12.5px;line-height:1.4;color:#5C6A72;margin:0 0 11px}
.dlg button{appearance:none;cursor:pointer;font:inherit;font-size:14px;font-weight:600;display:block;width:100%;padding:9px;border:0;border-top:1px solid #E2E7EA;background:none;color:#2F6FB0}
.dlg button:hover{background:#F1F5F8}
.dlg .cnt{font-size:10.5px;color:#8A979E;margin-top:6px}
.dim{position:absolute;inset:0;background:rgba(18,24,28,.42);animation:c8fade .25s ease both}
.dlg{animation:c8pop .28s cubic-bezier(.2,.8,.3,1) both}
@keyframes c8fade{from{opacity:0}to{opacity:1}}
@keyframes c8pop{from{opacity:0;transform:translateY(-46%) scale(.94)}to{opacity:1;transform:translateY(-50%) scale(1)}}
.dlg button.picked{background:#E3EEF9;font-weight:700}
.appscr b{font-size:15.5px;font-weight:700;color:var(--ink)}
.appscr .dots{display:flex;gap:5px;margin-top:4px}
.appscr .dots i{width:6px;height:6px;border-radius:50%;background:#B4C0C6}
.appscr .dots i.cur{background:#2F7FD6}
.appscr .said{font-size:12px;color:#5C6A72;min-height:1.4em}
@media(prefers-reduced-motion:reduce){ .dim,.dlg{animation:none} }
.side{background:rgba(237,239,236,.06);border:1px solid var(--ln);border-radius:14px;padding:14px 18px;display:flex;flex-direction:column}
.side-h{font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--gd);margin-bottom:9px}
.side .wait{font-size:16px;line-height:1.5;color:var(--tm);margin:auto 0;max-width:460px}
.take{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.take li{display:grid;grid-template-columns:104px 1fr;gap:12px;align-items:baseline;font-size:14.5px;line-height:1.4;color:var(--tn);border-top:1px solid var(--ln);padding-top:8px}
.take li:first-child{border-top:0;padding-top:0}
.take b{font-weight:500;color:var(--tw);display:block}
.take i{font-style:normal;font-family:var(--mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase}
.take li.got i{color:#F08A82} .take li.got span{color:#F3B3AE}
.take li.need i{color:#6FD6A4}
.take li.no i{color:var(--tf)} .take li.no span{color:var(--tm)}
@media(max-width:560px){ .take li{grid-template-columns:1fr;gap:2px} }

/* part 2: the microphone list */
.mic{background:linear-gradient(#fff,#F6F8F6);color:var(--ink);border-radius:14px;padding:6px 18px;box-shadow:0 10px 22px rgba(0,0,0,.28);display:grid}
@media(min-width:820px){ .mic{grid-template-columns:1fr 1fr;column-gap:30px} }
.mrw{appearance:none;cursor:pointer;font:inherit;text-align:left;background:none;border:0;border-bottom:1px solid var(--line);padding:9px 0;display:grid;
 grid-template-columns:32px 1fr auto;gap:11px;align-items:center;color:var(--ink);min-width:0}
.mrw u{text-decoration:none;width:32px;height:32px;border-radius:9px;color:#fff;font-weight:700;font-size:14px;display:grid;place-items:center}
.mrw b{display:block;font-size:15px;font-weight:600}
.mrw span{display:block;font-size:12.5px;color:var(--ink-m)}
.mrw .tg2{width:42px;height:24px;border-radius:20px;background:#C9D0CB;position:relative;transition:background .18s}
.mrw .tg2::after{content:"";position:absolute;top:3px;left:3px;width:18px;height:18px;border-radius:50%;background:#fff;transition:left .18s;box-shadow:0 1px 3px rgba(0,0,0,.3)}
.mrw.on .tg2{background:#2EAD6B} .mrw.on .tg2::after{left:21px}
.mrw.bad span{color:#B5372F;font-weight:500} .mrw.good span{color:#1F6A41}
.dec.done .mrw{pointer-events:none}
.micbar{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin-top:14px}
.runbtn{appearance:none;cursor:pointer;font:inherit;font-size:15.5px;display:inline-flex;align-items:center;justify-content:space-between;gap:12px;
 padding:11px 18px;border-radius:11px;border:1px solid rgba(52,183,125,.55);background:rgba(52,183,125,.16);color:var(--tw)}
.runbtn i{font-style:normal;color:var(--ac)}
.runbtn:hover{background:rgba(52,183,125,.26)}
.showbtn{appearance:none;cursor:pointer;font:inherit;font-size:14.5px;padding:10px 16px;border-radius:10px;border:1.5px solid rgba(237,239,236,.45);background:rgba(237,239,236,.1);color:var(--tw)}
.showbtn:hover{border-color:var(--ac)}
.showbtn[hidden]{display:none}
.blog{font-size:16px;line-height:1.45;color:var(--tn);flex:1;min-width:240px;text-wrap:pretty}
.blog b{color:var(--tw);font-weight:500}
.dec.done .micbar,.dec.done #micnote{display:none}
#micnote{margin-top:8px}

/* part 3: your own phone */
.own{display:grid;gap:14px}
.chk-why{font-size:17px;line-height:1.5;color:var(--tn);margin:0 0 12px;text-wrap:pretty}
.todo{background:linear-gradient(#fff,#F6F8F6);color:var(--ink);border-radius:14px;padding:14px 18px;box-shadow:0 10px 22px rgba(0,0,0,.28)}
.todo-h{display:flex;justify-content:space-between;gap:10px;align-items:center;font-family:var(--mono);font-size:10px;letter-spacing:.13em;
 text-transform:uppercase;color:var(--ink-f);margin-bottom:10px;flex-wrap:wrap}
.todo-h b{font-weight:500;color:#1F6A41;display:flex;align-items:center;gap:6px}
.todo-h b::before{content:"";width:7px;height:7px;border-radius:50%;background:#2EAD6B;animation:qvpulse 1.8s ease-in-out infinite}
.ospick{display:flex;gap:5px;align-items:center}
.ospick>span{font-family:var(--body);font-size:14px;letter-spacing:0;text-transform:none;color:var(--ink);font-weight:600;margin-right:4px}
.ospick button{appearance:none;cursor:pointer;font:inherit;font-family:var(--mono);font-size:11.5px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;
 background:#fff;border:1.5px solid #B9C4BD;border-radius:20px;padding:6px 16px;color:var(--ink)}
.ospick button.cur{background:#1F6A41;border-color:#1F6A41;color:#fff}
.todo ol{margin:0;padding:0;list-style:none;display:grid;gap:10px;counter-reset:st}
@media(min-width:900px){ .todo ol{grid-template-columns:repeat(3,1fr);gap:0} .todo li+li{border-left:1px solid var(--line);padding-left:18px;margin-left:18px} }
.todo li{font-size:15px;line-height:1.42;counter-increment:st;display:flex;gap:10px;align-items:flex-start}
.todo li::before{content:counter(st);flex:none;width:24px;height:24px;border-radius:50%;background:#E2F4EA;color:#1F6A41;font-weight:700;font-size:13px;display:grid;place-items:center;margin-top:-1px}
.todo li em{font-style:normal;font-weight:600}
.cnts{display:grid;gap:10px}
@media(min-width:820px){ .cnts{grid-template-columns:1fr 1fr;align-items:stretch} .ownbar{grid-column:1/-1} }
.cn{background:rgba(237,239,236,.06);border:1.5px solid var(--ln);border-radius:13px;padding:10px 16px;display:flex;justify-content:space-between;align-items:center;gap:14px}
.cn label{font-size:15.5px;line-height:1.35;color:var(--tw)}
.stp{display:flex;align-items:center;gap:4px;flex:none}
.stp button{appearance:none;cursor:pointer;font:inherit;font-size:20px;width:36px;height:36px;border-radius:10px;border:1.5px solid rgba(237,239,236,.4);background:rgba(237,239,236,.08);color:var(--tw);line-height:1}
.stp button:hover{border-color:var(--ac)}
.stp output{font-size:22px;font-weight:600;color:var(--tw);min-width:40px;text-align:center;font-variant-numeric:tabular-nums}
.ownbar{display:flex;gap:10px;flex-wrap:wrap}
.dec.done .ownbar,.dec.done .todo-h b,.dec.done .ospick{display:none}
.dec.done .stp button{visibility:hidden}
.yrow .yl{white-space:nowrap}
.yrow .yv{text-wrap:pretty}

html.staged .gate h1{font-size:31px;margin-bottom:6px}
html.staged .gate .tag{margin-bottom:6px}
html.staged #gate .sub{font-size:16px;line-height:1.42;margin-bottom:10px}
html.staged .phs{min-height:318px}
html.staged #gate.done .take li{font-size:13px;padding-top:4px;line-height:1.32}
html.staged #gate.done .take{gap:4px}
html.staged #gate.done .side{padding:10px 16px}
html.staged #gate.done .inst{grid-template-columns:230px minmax(0,1fr)}
html.staged #gate.done .sub{display:none}
html.staged #gate.done .store p,html.staged #gate.done .appscr p{display:none}
html.staged .take li{font-size:13.5px;padding-top:6px} html.staged .take{gap:6px}
html.staged .scene.brd .lede{font-size:25px;line-height:1.22;margin-bottom:8px}
html.staged .scene.brd .q{font-size:16.5px;margin-bottom:12px}
html.staged .mrw{padding:7px 0}
html.staged .mrw b{font-size:14.5px}
html.staged .micbar{margin-top:10px}
html.staged .blog{font-size:15px}
html.staged .dec.done .q{display:none}
html.staged .dec[data-k="p2"].done .lede{font-size:21px;margin-bottom:6px}
html.staged .dec[data-k="p2"].done .mrw{padding:4px 0}
html.staged .dec[data-k="p2"].done .beat{margin-bottom:4px}
html.staged #gate.done .tag{display:none}
html.staged #gate.done h1{font-size:27px;margin-bottom:8px}
html.staged #gate.done .phs{min-height:176px}
html.staged .chk-why{font-size:15.5px;line-height:1.45;margin-bottom:10px}
html.staged .todo{padding:11px 16px 12px}
html.staged .todo li{font-size:14px}
html.staged .scene.brd .pay p,html.staged #g-pay p{font-size:15.5px}
html.staged .scene.brd .pay,html.staged #g-pay{margin-top:10px}
html.staged .recap{padding-top:18px}
html.staged .redo{margin-top:14px;padding-top:12px}
'''
s = one(s, '</style>\n</head><body>', CSS + '</style>\n</head><body>')

BODY = r'''<!-- ENTRANCE -->
  <!-- Part 1. The reader installs an app in a hurry and answers its prompts
       the way they normally would. Then they see the other side. -->
  <section class="gate step" id="gate" data-mood="rgba(78,124,168,.15)">
      <div class="tag">Phone security</div>
      <h1>You need to scan one page, and you have ten minutes.</h1>
      <p class="sub">HR wants a signed form today and there is no scanner near you. A colleague says a free scanner app will do it. Install this one on the phone below and answer what it asks, the way you normally would.</p>
      <div class="inst">
        <div class="ph"><div class="phs" id="phs"></div></div>
        <div class="side">
          <div class="side-h" id="side-h">The other side of the screen</div>
          <p class="wait" id="side-wait">The app will ask you five questions before it scans. After the last one, this panel shows what the app can take from the phone with the answers you gave.</p>
          <ul class="take" id="take" hidden></ul>
        </div>
      </div>
      <div class="vnote">An invented example. QuickScan PDF is not a real app.</div>
      <div class="opts hid" id="g-opts"><button type="button" class="opt" id="g-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button><button type="button" class="opt" id="g-no" tabindex="-1"><span class="mk"></span></button></div>
      <div class="pay" id="g-pay">
        <span class="vt" id="g-vt">What the scanner needed</span>
        <p class="fb"></p>
        <div class="cue"><i>&darr;</i> Keep going</div>
      </div>
  </section>

  <!-- 1 -->
  <!-- Part 2. One list, one question per app. -->
  <section class="scene step two brd" data-stage="The microphone list" data-mood="rgba(224,87,79,.12)">
    <div class="dec" data-k="p2" data-noconf="1">
        <div class="beat"><i></i><span class="bk">Apps already on a phone</span></div>
        <p class="lede">Every Allow you tap is kept in a list on the phone. This is one phone&rsquo;s list for the microphone.</p>
        <p class="q">The owner tapped Allow for each of these eight apps at some point, the way you answered the scanner. Four of them have no reason to listen. For each app, ask: would its main job stop working without the microphone? Switch off the ones where the answer is no, then press &ldquo;Check the list&rdquo;.</p>
        <div class="mic" id="mic"></div>
        <div class="vnote" id="micnote">An invented phone. The apps in this list are not real.</div>
        <div class="micbar">
          <button type="button" class="runbtn" id="checkbtn"><span>Check the list</span><i>&rarr;</i></button>
          <button type="button" class="showbtn" id="showbtn" hidden>Show me the four</button>
          <div class="blog" id="log2" aria-live="polite">All eight are switched on now, the way the phone's owner left them.</div>
        </div>
        <div class="opts hid"><button type="button" class="opt" id="m-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button><button type="button" class="opt" id="m-no" tabindex="-1"><span class="mk"></span></button></div>
        <div class="pay">
          <span class="vt" id="m-vt">The question that sorts them</span>
          <p class="fb"></p>
        </div>
    </div>
  </section>

  <!-- Part 3. The same list on the reader's own phone. -->
  <section class="scene step two brd" data-stage="Your own phone" data-mood="rgba(52,183,125,.16)">
    <div class="dec" data-k="p3" data-noconf="1">
        <div class="beat"><i></i><span class="bk">Your own phone</span></div>
        <p class="lede">Now open the same list on your own phone and count.</p>
        <div class="own">
          <div class="todo"><div class="todo-h"><span id="osbox"></span><b>The course waits while you look</b></div><ol id="steps3"></ol></div>
          <div class="cnts">
            <div class="cn"><label>Apps allowed to use the microphone</label><div class="stp" data-c="all"><button type="button" aria-label="One fewer">&minus;</button><output>0</output><button type="button" aria-label="One more">+</button></div></div>
            <div class="cn"><label>Of those, apps with no reason to listen</label><div class="stp" data-c="odd"><button type="button" aria-label="One fewer">&minus;</button><output>0</output><button type="button" aria-label="One more">+</button></div></div>
            <div class="ownbar">
              <button type="button" class="runbtn" id="savebtn"><span>That is my count</span><i>&rarr;</i></button>
              <button type="button" class="showbtn" id="laterbtn">I cannot check right now</button>
            </div>
          </div>
        </div>
        <div class="opts hid"><button type="button" class="opt" id="o-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button></div>
        <div class="pay">
          <span class="vt note" id="o-vt">What to do with that</span>
          <p class="fb"></p>
        </div>
    </div>
  </section>

  <section class="recap step" data-mood="rgba(52,183,125,.14)">
    <div class="yours" id="yours" hidden>
      <div class="yh">You and your apps today</div>
      <div class="yrow" id="y-inst"><span class="yl">The scanner app</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-list"><span class="yl">The microphone list</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-own"><span class="yl">Your own phone</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-todo"><span class="yl">To do today</span><span class="yv">&mdash;</span></div>
    </div>

    <div class="redo">
      <button type="button" class="again" id="restart">Start again from the top</button>
      <p class="redot">Everything opens again and your answers are cleared.</p>
    </div>
  </section>
'''
s = cut(s, '<!-- ENTRANCE -->', '</main>', BODY)

s = one(s, 'var EXP={ work:"unknown", dwell:null, plan:{} };',
        'var EXP={ work:"unknown", dwell:null, plan:{}, inst:null, mic:null, own:null };\n  window.__eddaAsked=true;')

YOURS = r'''window.__showYours=function(){
    var box=document.getElementById("yours"); if(!box) return;
    box.hidden=false;
    function row(id,state,text){
      var r=document.getElementById(id); if(!r) return;
      r.className="yrow"+(state?" "+state:"");
      r.querySelector(".yv").textContent=text; r.hidden=false;
    }
    var a=EXP.inst||{extra:[]}, m=EXP.mic||{tries:1}, o=EXP.own||{later:true}, todo=[];
    row("y-inst", a.extra.length?"open":"held",
      a.extra.length ? "You allowed "+(a.extra.length<2?a.extra.join(""):a.extra.slice(0,-1).join(", ")+" and "+a.extra[a.extra.length-1])+", and the scanner did not need "+(a.extra.length===1?"it":"them")+"."
                     : "You allowed the camera and nothing the scanner did not need.");
    row("y-list", (m.shown||m.tries>1)?"unsure":"held",
      m.shown ? "The course showed you the four apps." : m.tries>1 ? "You found the four apps on try "+m.tries+"." : "You found the four apps on the first try.");
    if(o.later){ row("y-own","unsure","Not counted yet."); todo.push("Open the microphone list on your phone and count."); }
    else if(o.odd>0){ row("y-own","open", o.odd+" of "+o.all+" apps can listen without a reason."); todo.push("Switch the microphone off for "+(o.odd===1?"that app":"those "+o.odd+" apps")+"."); }
    else row("y-own","held", o.all+" apps can use the microphone, and each has a reason.");
    todo.push("Then open the same list for Location, Contacts and Photos.");
    row("y-todo","", todo.join(" "));
    box.classList.remove("said"); void box.offsetWidth; box.classList.add("said");
  };
  '''
s = cut(s, 'window.__showYours=function(){', 'var tpl=document.getElementById("bldg-tpl")', YOURS)
s = cut(s, 'var TALE={', 'var introSlot=', 'var TALE={};\n  ')

PROMPTS = r'''var PROMPTS=[
   "See where those answers are kept",
   "Now open the list on your own phone",
   "See what you found"
  ];
  '''
s = cut(s, 'var PROMPTS=[', 'function show(i){', PROMPTS)
s = one(s, '{sel:"#g-opts", side:"side", t:"Pick one. The page then shows what actually happens"}',
        '{sel:"#no-such-thing", side:"up", t:""}')

GJS = r'''<script>
/* Course 8: app permissions. */
(function(){
  if(window.__SHELL) return;
  var E=window.__expo||{};
  var SCAN='<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 8V5a1 1 0 0 1 1-1h3M16 4h3a1 1 0 0 1 1 1v3M20 16v3a1 1 0 0 1-1 1h-3M8 20H5a1 1 0 0 1-1-1v-3M7 12h10"/></svg>';

  /* ---------- part 1 ---------- */
  (function(){
    var phs=document.getElementById("phs"), gate=document.getElementById("gate"); if(!phs) return;
    var BAR='<div class="phbar"><span>10:42</span><span>5G &middot; 81%</span></div>';
    var P=[
     {k:"camera", st:"Scan with your camera", sd:"Point the phone at a page and QuickScan does the rest.", label:"Camera", h:"Allow QuickScan to take pictures and record video?", p:"QuickScan uses the camera to scan your documents.", need:true,
      got:"Needed. A scanner cannot scan a page without the camera.", no:"Denied, so the app could not scan the page. This is the one request it really needed."},
     {k:"photos", st:"Import from your gallery", sd:"Turn pictures you already have into PDFs.", label:"All photos", word:"all your photos", h:"Allow QuickScan to access all photos on this phone?", p:"QuickScan can import pictures you already have and turn them into PDFs.",
      got:"It can read all 1,948 photos, not only scans: the whiteboard from Tuesday’s meeting, a picture of your passport.", no:"Denied. The page was scanned anyway."},
     {k:"contacts", st:"Share in one tap", sd:"Send a scan straight to a colleague.", label:"Contacts", word:"your contacts", h:"Allow QuickScan to access your contacts?", p:"Share your scans with friends and colleagues in one tap.",
      got:"It can copy all 312 contacts: names, mobile numbers and work emails of your colleagues and clients.", no:"Denied. The page was scanned anyway."},
     {k:"location", st:"Find scans by place", sd:"Every scan remembers where it was made.", label:"Location", word:"your location", h:"Allow QuickScan to access this phone’s location?", p:"QuickScan adds the place to every scan so that you can find it later.",
      got:"It can see where the phone is: your home at night, your office by day, the client you visited on Thursday.", no:"Denied. The page was scanned anyway."},
     {k:"mic", st:"Add a voice note", sd:"Say what the document is, instead of typing.", label:"Microphone", word:"the microphone", h:"Allow QuickScan to record audio?", p:"Add a voice note to any scan.",
      got:"It can record sound while the app is open, including the meeting you are sitting in when you scan.", no:"Denied. The page was scanned anyway."}
    ];
    var ans={}, i=0;
    function store(){
      phs.innerHTML=BAR+'<div class="store"><div class="top"><div class="aic">'+SCAN+'</div><div><b>QuickScan PDF</b><small>Brightleaf Apps &middot; Free</small></div></div>'+
        '<div class="stats"><div><b>4.6 &#9733;</b><br>38K reviews</div><div><b>5M+</b><br>downloads</div><div><b>Free</b><br>with ads</div></div>'+
        '<p>Scan any document with your camera and save it as a PDF. Fast, free, no account needed.</p>'+
        '<button type="button" class="pbtn" id="instbtn">Install</button></div>';
      document.getElementById("instbtn").addEventListener("click",function(){ ask(); });
    }
    var busy=false;
    function ask(){
      var q=P[i];
      phs.innerHTML=BAR+'<div class="appscr"><div class="aic">'+SCAN+'</div><p>QuickScan PDF</p></div><div class="dim"></div>'+
        '<div class="dlg"><div class="aic sm">'+SCAN+'</div><h5>'+q.h+'</h5><p>'+q.p+'</p>'+
        '<button type="button" data-a="1">Allow</button><button type="button" data-a="0">Don’t allow</button><div class="cnt">'+(i+1)+' of '+P.length+'</div></div>';
      phs.querySelectorAll(".dlg button").forEach(function(b){
        b.addEventListener("click",function(){
          if(busy) return; busy=true;
          ans[q.k]=b.dataset.a==="1"; b.classList.add("picked");
          setTimeout(function(){ busy=false; i++; if(i<P.length) ask(); else done(); },380);
        });
      });
    }
    function done(){
      var cam=ans.camera;
      phs.innerHTML=BAR+'<div class="appscr"><div class="aic">'+SCAN+'</div>'+
        (cam ? '<div class="ok">&#10003; Saved: HR-form.pdf</div><p>1 page &middot; ready to send</p>' : '<div class="bad">Camera access needed</div><p>QuickScan cannot scan without the camera.</p>')+'</div>';
      var take=document.getElementById("take");
      document.getElementById("side-wait").hidden=true;
      document.getElementById("side-h").textContent="What QuickScan can take from the phone now";
      take.hidden=false;
      take.innerHTML=P.map(function(q){
        var cls=ans[q.k] ? (q.need?"need":"got") : "no";
        return '<li class="'+cls+'"><div><b>'+q.label+'</b><i>'+(ans[q.k]?"Allowed":"Denied")+'</i></div><span>'+(ans[q.k]?q.got:q.no)+'</span></li>';
      }).join("");
      var extra=P.filter(function(q){ return !q.need && ans[q.k]; }).map(function(q){ return q.word; });
      E.inst={extra:extra, camera:cam};
      function join(a){ return a.length<2 ? a.join("") : a.slice(0,-1).join(", ")+" and "+a[a.length-1]; }
      var fb, RULE=" So the rule for any app is short: allow what it needs for the job you installed it for, and refuse the rest. An answer you give stays in force until you change it yourself.";
      if(!extra.length) fb=(cam?"You gave the scanner the camera and nothing else, and it scanned the page.":"You refused everything, including the camera, so nothing was scanned. The camera was the one request a scanner needs.")+
        " The other four requests each came with a friendly reason, and none of them was needed to turn a page into a PDF."+RULE;
      else fb="To scan a page, the app needed the camera. You also gave it "+join(extra)+", and it would have scanned the same page without "+(extra.length===1?"that":"any of those")+
        ". Most people tap Allow here, because the question stands between them and the thing they came to do."+RULE;
      var hid=document.getElementById(extra.length?"g-no":"g-ok"); hid.dataset.fb=fb; hid.click();
      var vt=document.getElementById("g-vt"); if(vt){ vt.textContent="What the scanner needed"; vt.classList.remove("miss"); }
    }
    store();
  })();

  /* ---------- part 2 ---------- */
  (function(){
    var mic=document.getElementById("mic"); if(!mic) return;
    var dec=mic.closest(".dec"), log=document.getElementById("log2"), showb=document.getElementById("showbtn");
    var A=[
     {n:"Phone", d:"Calls", c:"#2EAD6B", need:1, off:"Nobody would hear you on a call."},
     {n:"Torch Plus", d:"Turns the light on", c:"#D9A94B", need:0, on:"A torch has no use for sound."},
     {n:"MeetNow", d:"Video meetings", c:"#2F6FB0", need:1, off:"You would be silent in every meeting."},
     {n:"Weather Daily", d:"Forecast for your city", c:"#35A7C2", need:0, on:"A forecast has no use for sound."},
     {n:"Voice Memos", d:"Records voice notes", c:"#C0392B", need:1, off:"It could not record anything."},
     {n:"Solitaire Gold", d:"Card game", c:"#7A4FA3", need:0, on:"A card game has no use for sound."},
     {n:"ChatLine", d:"Messages and voice messages", c:"#1E9A8A", need:1, off:"Voice messages and calls would stop working."},
     {n:"QuickScan PDF", d:"Scans documents", c:"#2F7FD6", need:0, on:"A scanner has no use for sound."}
    ];
    var order=[0,1,3,2,4,6,5,7];
    var on=A.map(function(){ return true; }), tries=0, shown=false;
    mic.innerHTML=order.map(function(k){ var a=A[k];
      return '<button type="button" class="mrw on" data-i="'+k+'" aria-pressed="true"><u style="background:'+a.c+'">'+a.n.charAt(0)+'</u><div><b>'+a.n+'</b><span>'+a.d+'</span></div><i class="tg2"></i></button>'; }).join("");
    function paint(){
      mic.querySelectorAll(".mrw").forEach(function(r){ var k=+r.dataset.i;
        r.className="mrw"+(on[k]?" on":""); r.setAttribute("aria-pressed",String(on[k])); r.querySelector("span").textContent=A[k].d; });
    }
    mic.addEventListener("click",function(e){
      var r=e.target.closest(".mrw"); if(!r || dec.classList.contains("done")) return;
      var k=+r.dataset.i; on[k]=!on[k]; paint();
    });
    function check(){
      var wrong=0;
      mic.querySelectorAll(".mrw").forEach(function(r){ var k=+r.dataset.i, a=A[k], sp=r.querySelector("span");
        if(a.need && !on[k]){ r.classList.add("bad"); sp.textContent=a.off; wrong++; }
        else if(!a.need && on[k]){ r.classList.add("bad"); sp.textContent=a.on; wrong++; }
        else { r.classList.add("good"); sp.textContent = a.need ? "Needs it: "+a.d.toLowerCase() : "Works the same without it"; }
      });
      return wrong;
    }
    function finish(){
      E.mic={tries:tries, shown:shown};
      var hid=document.getElementById((tries===1&&!shown)?"m-ok":"m-no");
      hid.dataset.fb=(shown?"The course switched the four off for you. ":"")+"The phone, the meeting app, the recorder and the chat keep the microphone, because sound is their job. The torch, the forecast, the card game and the scanner work exactly as before without it. This is common: when a security company examined 937 torch apps in one app store, 77 of them asked to record audio.";
      hid.click();
      var vt=document.getElementById("m-vt"); if(vt){ vt.textContent="The question that sorts them"; vt.classList.remove("miss"); }
    }
    document.getElementById("checkbtn").addEventListener("click",function(){
      if(dec.classList.contains("done")) return;
      tries++; paint();
      var w=check();
      if(!w){ finish(); return; }
      log.innerHTML="<b>"+w+(w===1?" app is":" apps are")+" marked in red.</b> Read the red lines, change the switches and check again.";
      showb.hidden=false;
    });
    showb.addEventListener("click",function(){
      if(dec.classList.contains("done")) return;
      shown=true; on=A.map(function(a){ return !!a.need; }); paint(); check(); finish();
    });
  })();

  /* ---------- part 3 ---------- */
  (function(){
    var save=document.getElementById("savebtn"); if(!save) return;
    var dec=save.closest(".dec"), os=/iPhone|iPad|Mac/.test(navigator.platform||"")?"ios":"and";
    var STEPS={
      ios:["Open <em>Settings</em> on your iPhone.","Go to <em>Privacy &amp; Security</em>.","Tap <em>Microphone</em>. The apps with a green switch are the ones allowed."],
      and:["Open <em>Settings</em> on your phone.","Go to <em>Security &amp; privacy</em>, then <em>Privacy</em>, then <em>Permission manager</em>. If your phone has no such menu, type <em>Permission manager</em> into the search box at the top of Settings.","Tap <em>Microphone</em> and count the apps under <em>Allowed</em>."]};
    function fill(){
      var box=document.getElementById("osbox");
      box.innerHTML='<span class="ospick"><span>My phone is an</span><button type="button" data-o="ios"'+(os==="ios"?' class="cur"':'')+'>iPhone</button><button type="button" data-o="and"'+(os==="and"?' class="cur"':'')+'>Android</button></span>';
      box.querySelectorAll("button").forEach(function(b){ b.addEventListener("click",function(){ os=b.dataset.o; fill(); }); });
      document.getElementById("steps3").innerHTML=STEPS[os].map(function(x){ return "<li><span>"+x+"</span></li>"; }).join("");
    }
    fill();
    var v={all:0,odd:0};
    dec.querySelectorAll(".stp").forEach(function(st){
      var k=st.dataset.c, out=st.querySelector("output"), bs=st.querySelectorAll("button");
      function set(n){ v[k]=Math.max(0,Math.min(99,n)); if(k==="all"&&v.odd>v.all) v.odd=v.all; if(k==="odd"&&v.odd>v.all) v.all=v.odd;
        dec.querySelectorAll(".stp").forEach(function(s2){ s2.querySelector("output").textContent=v[s2.dataset.c]; }); }
      bs[0].addEventListener("click",function(){ set(v[k]-1); });
      bs[1].addEventListener("click",function(){ set(v[k]+1); });
    });
    function end(fb,vt){
      var hid=document.getElementById("o-ok"); hid.dataset.fb=fb; hid.click();
      var t=document.getElementById("o-vt"); if(t) t.textContent=vt;
    }
    save.addEventListener("click",function(){
      if(dec.classList.contains("done")) return;
      E.own={all:v.all, odd:v.odd, os:os};
      var off = os==="ios" ? "turn its switch off" : "tap the app and choose “Don’t allow”";
      if(v.odd>0) end("Switch "+(v.odd===1?"that one":"those "+v.odd)+" off now, while the list is open: "+off+". Nothing breaks. If an app does need the microphone one day, it will ask you again, and then you can decide with the reason in front of you.","What to do with that");
      else if(v.all>0) end("Then every app on your list has a reason to listen, and there is nothing to switch off. The same screen has lists for Location, Contacts and Photos, and those are usually longer.","This list is fine");
      else end("A count of zero usually means the list was not opened yet, because the Phone app alone is normally on it. If you did open it and it is empty, there is nothing to switch off.","Check the count");
    });
    document.getElementById("laterbtn").addEventListener("click",function(){
      if(dec.classList.contains("done")) return;
      E.own={later:true};
      end("Then do it the next time the phone is in your hand. The path is on this page, and it takes about a minute.","For later");
    });
  })();
})();
</script>
</body></html>'''
assert s.rstrip().endswith('</body></html>')
s = s.rstrip()[:-len('</body></html>')] + GJS + '\n'
open(REPO + OUT, 'w').write(s)
print('written', OUT, len(s))
import subprocess; subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'covers.py'), REPO + OUT], check=True)
