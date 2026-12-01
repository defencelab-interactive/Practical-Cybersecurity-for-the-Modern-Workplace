#!/usr/bin/env python3
"""Builds course 7 (laptop security) from the course 1 file.

Form: the reader checks three settings on their own laptop while the course
waits. First they say which laptop they have; then each check is one card with
the exact path to open and four things they might see there. What they report
decides what the course tells them to do. The last page is a report on their
laptop. No quiz, no picture beside a question, no narrator.

Header, progress, XP, the stage and the step engine are course 1's.
"""
import sys
REPO = '/home/claude/defencelab-interactive/practical-cybersecurity-for-the-modern-workplace/'
OUT = sys.argv[1] if len(sys.argv) > 1 else 'preview/07-laptop-security.html'
s = open(REPO + 'courses/01-security-basics.html').read()

def cut(s, a, b, new):
    assert s.count(a) == 1, a
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]

def one(s, a, b):
    assert s.count(a) == 1, (a, s.count(a))
    return s.replace(a, b)

s = one(s, '<title>Defence Lab &middot; Two-Step Login: Why a Password Alone Is Not Enough</title>',
        '<title>Defence Lab &middot; Laptop Security: Three Settings to Check Today</title>')
if OUT.startswith('preview/'):
    s = s.replace('href="../preview/icons/edda-', 'href="icons/edda-')
s = one(s, '<h2 class="rt">How a breach unfolds</h2>', '<h2 class="rt">Laptop security</h2>')
s = cut(s, '<p class="rd">', '</p>',
        '<p class="rd">Three settings on your own laptop, checked while the course waits.')

CSS = r'''
/* ===== course 7: three checks on your own laptop ===== */
.opts.hid{display:none !important}
#gate.on{display:flex;flex-direction:column}
@media(min-width:1100px){ .scene.brd.on .dec{display:block} }
#gate .cue{display:none}
#gate h1{max-width:none;margin-bottom:16px}
@media(min-width:720px){ #gate h1{white-space:nowrap;font-size:clamp(28px,2.7vw,38px)} }
#gate .sub{max-width:none;margin-bottom:22px;text-wrap:balance}
@media(min-width:1100px){ #gate .sub{font-size:21px;line-height:1.45} }
.scene.brd .pay,#g-pay{margin-top:20px}
.scene.brd .pay p,#g-pay p{font-size:17px;max-width:none;text-wrap:pretty}

/* which laptop */
.osrow{display:grid;gap:12px;max-width:760px}
@media(min-width:720px){ .osrow{grid-template-columns:1fr 1fr} }
.os{appearance:none;cursor:pointer;font:inherit;text-align:left;background:linear-gradient(#fff,#F6F8F6);color:var(--ink);
 border:2px solid #E4E7E3;border-radius:14px;padding:18px 20px;display:flex;gap:14px;align-items:center;
 box-shadow:0 10px 22px rgba(0,0,0,.28);transition:border-color .16s,transform .16s}
.os:hover{border-color:var(--acd);transform:translateY(-2px)}
.os svg{width:34px;height:34px;flex:none;fill:none;stroke:#3A4A42;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.os b{display:block;font-size:17px;font-weight:600}
.os span{display:block;font-size:13.5px;color:var(--ink-m);margin-top:2px}
.os.sel{border-color:var(--gd);background:#F9F1E2}
#gate.done .os:not(.sel){opacity:.5;pointer-events:none}
#gate.done .os.sel{pointer-events:none}
.osnote{font-size:14.5px;color:var(--tm);margin-top:14px;max-width:760px}
#gate.done .osnote{display:none}

/* the tracker over each check */
.trk{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 16px}
.trk span{font-family:var(--mono);font-size:10.5px;letter-spacing:.11em;text-transform:uppercase;border:1px solid var(--ln);border-radius:20px;
 padding:5px 12px;color:var(--tf);display:flex;align-items:center;gap:7px}
.trk span i{width:7px;height:7px;border-radius:50%;background:currentColor;opacity:.5}
.trk span.now{color:var(--tw);border-color:rgba(237,239,236,.5)}
.trk span.good{color:#6FD6A4;border-color:rgba(52,183,125,.6)} .trk span.good i{opacity:1}
.trk span.bad{color:#F08A82;border-color:rgba(224,87,79,.6)} .trk span.bad i{opacity:1}
.trk span.soft{color:#E7C06F;border-color:rgba(217,169,75,.6)} .trk span.soft i{opacity:1}

/* the check card */
.chk{display:grid;gap:16px}

.chk-l .lede{max-width:none;margin-bottom:10px}
.chk-why{font-size:17px;line-height:1.5;color:var(--tn);margin:0 0 14px;text-wrap:pretty}
.todo{background:linear-gradient(#fff,#F6F8F6);color:var(--ink);border-radius:14px;padding:14px 18px 14px;box-shadow:0 10px 22px rgba(0,0,0,.28)}
.todo-h{display:flex;justify-content:space-between;gap:10px;align-items:center;font-family:var(--mono);font-size:10px;letter-spacing:.13em;
 text-transform:uppercase;color:var(--ink-f);margin-bottom:8px}
.todo-h b{font-weight:500;color:#1F6A41;display:flex;align-items:center;gap:6px}
.todo-h b::before{content:"";width:7px;height:7px;border-radius:50%;background:#2EAD6B;animation:qvpulse 1.8s ease-in-out infinite}
.todo ol{margin:0;padding:0;list-style:none;display:grid;gap:10px;counter-reset:st}
@media(min-width:900px){ .todo ol{grid-template-columns:repeat(3,1fr);gap:0} .todo li+li{border-left:1px solid var(--line);padding-left:18px;margin-left:18px} }
.todo li{font-size:15px;line-height:1.42;counter-increment:st;display:flex;gap:10px;align-items:flex-start}
.todo li::before{content:counter(st);flex:none;width:24px;height:24px;border-radius:50%;background:#E2F4EA;color:#1F6A41;font-weight:700;font-size:13px;display:grid;place-items:center;margin-top:-1px}
.todo li em{font-style:normal;font-weight:600}
.chk-q{font-size:16.5px;font-weight:500;color:var(--tw);margin:0 0 10px}
.res{display:grid;gap:8px}
@media(min-width:900px){ .res{grid-template-columns:repeat(4,1fr);gap:10px} .res .rs.lite{grid-column:1/-1;justify-self:start} .res .rs:not(.lite){min-height:66px;display:flex;align-items:center} }
.chk-l .lede{text-wrap:balance}
.dec.done .res{grid-template-columns:1fr}
.dec.done .rs.sel{min-height:0 !important;max-width:560px}
.rs{appearance:none;cursor:pointer;font:inherit;font-size:15px;text-align:left;line-height:1.35;background:#fff;color:var(--ink);
 border:1.5px solid var(--line);border-radius:11px;padding:11px 14px;transition:border-color .16s,background .16s}
.rs:hover{border-color:var(--acd)}
.rs.sel{border-color:var(--gd);background:#F9F1E2}
.rs.lite{background:none;border:1px dashed var(--ln);color:var(--tm);font-size:14px;padding:8px 14px}
.rs.lite:hover{border-color:rgba(237,239,236,.5)}
.dec.done .rs:not(.sel){display:none}
.dec.done .rs.sel{pointer-events:none}
.dec.done .chk-q{display:none}
.dec.done .todo-h b{display:none}
.scene.brd.told .lede{font-size:inherit}

/* the report */
.yrow .yl{white-space:nowrap}
.yrow .yv{text-wrap:balance}

html.staged .gate h1{font-size:32px;margin-bottom:10px}
html.staged #gate .sub{font-size:17.5px;line-height:1.42;margin-bottom:16px}
html.staged .os{padding:13px 18px}
html.staged .trk{margin-bottom:10px}
html.staged .chk{gap:12px}
html.staged .res .rs:not(.lite){min-height:54px}
html.staged .chk-l .lede{font-size:25px;line-height:1.22;margin-bottom:8px}
html.staged .chk-why{font-size:15.5px;line-height:1.45;margin-bottom:10px}
html.staged .todo{padding:11px 16px 12px}
html.staged .todo li{font-size:14px}
html.staged .rs{padding:8px 13px;font-size:14px}
html.staged .rs.lite{padding:6px 13px;font-size:13px}
html.staged .res{gap:6px}
html.staged .chk-q{font-size:15.5px;margin-bottom:8px}
html.staged .scene.brd .pay p,html.staged #g-pay p{font-size:15.5px}
html.staged .scene.brd .pay,html.staged #g-pay{margin-top:12px}
html.staged .recap{padding-top:18px}
html.staged .redo{margin-top:14px;padding-top:12px}
'''
s = one(s, '</style>\n</head><body>', CSS + '</style>\n</head><body>')

def scene(k, stage, mood):
    return '''
  <section class="scene step two brd" data-stage="%s" data-mood="%s">
    <div class="dec" data-k="%s" data-noconf="1">
        <div class="trk" data-trk></div>
        <div class="chk">
          <div class="chk-l">
            <div class="beat"><i></i><span class="bk" data-f="beat"></span></div>
            <p class="lede" data-f="q"></p>
            <p class="chk-why" data-f="why"></p>
            <div class="todo"><div class="todo-h"><span data-f="os"></span><b>The course waits while you look</b></div><ol data-f="steps"></ol></div>
          </div>
          <div class="chk-r">
            <p class="chk-q">What do you see there?</p>
            <div class="res" data-f="res"></div>
            <div class="opts hid"><button type="button" class="opt" data-ok="1" tabindex="-1"><span class="mk"></span></button></div>
            <div class="pay">
              <span class="vt note" data-f="vt">What to do with that</span>
              <p class="fb"></p>
            </div>
          </div>
        </div>
    </div>
  </section>
''' % (stage, mood, k)

BODY = r'''<!-- ENTRANCE -->
  <section class="gate step" id="gate" data-mood="rgba(78,124,168,.15)">
      <div class="tag">Laptop security</div>
      <h1>Check three settings on your own laptop.</h1>
      <p class="sub">They decide what somebody gets if your laptop is lost or left open: nothing, or everything on it. You look at each one now, while the course waits. A check takes about a minute, and nothing changes unless you change it yourself.</p>
      <p class="chk-q">Which laptop are you checking?</p>
      <div class="osrow" id="osrow">
        <button type="button" class="os" data-os="win"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5.5 11 4.3v7.2H3zM12.5 4.1 21 3v8.500h-8.500zM3 13h8v7.200L3 19zM12.500 13H21v8l-8.500-1.200z"/></svg><div><b>A Windows laptop</b><span>Settings open with the Windows key and I</span></div></button>
        <button type="button" class="os" data-os="mac"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="12" rx="2"/><path d="M2 20h20M9.500 17v3M14.500 17v3"/></svg><div><b>A Mac</b><span>Settings open from the Apple menu</span></div></button>
      </div>
      <p class="osnote">If you are not at your laptop right now, choose the one you have. On each check you can say that you will look later.</p>
      <div class="opts hid" id="g-opts"><button type="button" class="opt" id="g-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button></div>
      <div class="pay" id="g-pay">
        <span class="vt" id="g-vt">How this works</span>
        <p class="fb"></p>
        <div class="cue"><i>&darr;</i> Keep going</div>
      </div>
  </section>

  <!-- 1 -->
''' .replace('.500', '.5').replace('.200', '.2') + scene('k1', 'Screen lock', 'rgba(78,124,168,.17)') + scene('k2', 'Disk encryption', 'rgba(224,87,79,.13)') + scene('k3', 'Updates', 'rgba(52,183,125,.17)') + r'''
  <section class="recap step" data-mood="rgba(52,183,125,.14)">
    <div class="yours" id="yours" hidden>
      <div class="yh">Your laptop today</div>
      <div class="yrow" id="y-lock"><span class="yl">Screen lock</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-enc"><span class="yl">Disk encryption</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-upd"><span class="yl">Updates</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-todo"><span class="yl">To do today</span><span class="yv">&mdash;</span></div>
    </div>

    <div class="redo">
      <button type="button" class="again" id="restart">Start again from the top</button>
      <p class="redot">All three checks open again and your answers are cleared.</p>
    </div>
  </section>
'''
s = cut(s, '<!-- ENTRANCE -->', '</main>', BODY)

s = one(s, 'var EXP={ work:"unknown", dwell:null, plan:{} };',
        'var EXP={ work:"unknown", dwell:null, plan:{}, os:null, chk:{} };\n  window.__eddaAsked=true;')

YOURS = r'''window.__showYours=function(){
    var box=document.getElementById("yours"); if(!box) return;
    box.hidden=false;
    var c=EXP.chk||{}, R=window.__chkReport||{};
    function row(id,state,text){
      var r=document.getElementById(id); if(!r) return;
      r.className="yrow"+(state?" "+state:"");
      r.querySelector(".yv").textContent=text; r.hidden=false;
    }
    var todo=[];
    [["lock","y-lock"],["enc","y-enc"],["upd","y-upd"]].forEach(function(p){
      var v=c[p[0]]||"later", t=(R[p[0]]||{})[v]||["","Not checked yet.",null];
      row(p[1], t[0], t[1]);
      if(t[2]) todo.push(t[2]);
    });
    row("y-todo", todo.length?"":"held",
      todo.length ? todo.join(" ") : "Nothing to change. Look at these three again after the next big system update.");
    box.classList.remove("said"); void box.offsetWidth; box.classList.add("said");
  };
  '''
s = cut(s, 'window.__showYours=function(){', 'var tpl=document.getElementById("bldg-tpl")', YOURS)
s = cut(s, 'var TALE={', 'var introSlot=', 'var TALE={};\n  ')

PROMPTS = r'''var PROMPTS=[
   "First check: the screen lock",
   "Second check: the disk",
   "Third check: updates",
   "See the report on your laptop"
  ];
  '''
s = cut(s, 'var PROMPTS=[', 'function show(i){', PROMPTS)
s = one(s, '{sel:"#g-opts", side:"side", t:"Pick one. The page then shows what actually happens"}',
        '{sel:"#no-such-thing", side:"up", t:""}')

GJS = r'''<script>
/* Course 7: three checks on the reader's own laptop. */
(function(){
  if(window.__SHELL) return;
  var E=window.__expo||{}; E.chk=E.chk||{};
  var CHECKS=[
   {id:"lock", k:"k1", pill:"Screen lock", beat:"Check 1 of 3",
    q:"Does your laptop ask for your password after you walk away?",
    why:"An unlocked laptop lets anybody who walks past read your email and send messages as you. A laptop that locks by itself covers the times you forget to.",
    steps:{
      win:["Open Settings: press the <em>Windows key and I</em> together.","Go to <em>Accounts</em>, then <em>Sign-in options</em>.","Under “Additional settings”, find the line <em>“If you’ve been away, when should Windows require you to sign in again?”</em>"],
      mac:["Open <em>System Settings</em> from the Apple menu in the top left corner.","Go to <em>Lock Screen</em>.","Find the line <em>“Require password after screen saver begins or display is turned off”</em>."]},
    res:{
      win:[["good","It says “Every time” or “When PC wakes up from sleep”"],["bad","It says “Never”"],["managed","The line is there, but it is greyed out"],["lost","I cannot find this line"]],
      mac:[["good","It says “Immediately” or a time up to 5 minutes"],["bad","It says “Never” or a longer time"],["managed","The line is there, but it is greyed out"],["lost","I cannot find this line"]]},
    say:{
      good:"That is the right setting, and there is nothing to change. It works together with the screen switching itself off, so if your screen stays bright for longer than five minutes when you leave it, shorten that time too.",
      bad:{win:"Change it now, in the same place: choose “When PC wakes up from sleep” or “Every time”. If the list will not let you choose, tell IT that your laptop does not lock by itself.",
           mac:"Change it now, in the same place: choose “Immediately”. If the list will not let you choose, tell IT that your laptop does not lock by itself."},
      managed:"Greyed out means your company has set this for every laptop, which is how it should be. There is nothing for you to change.",
      lost:{win:"Type “sign-in” into the search box at the top of Settings and open “Sign-in options”. If the line still is not there, ask IT whether your laptop locks by itself.",
            mac:"Type “lock” into the search box at the top of System Settings and open “Lock Screen”. If the line still is not there, ask IT whether your laptop locks by itself."},
      later:"Then do this one first when you are back at your laptop. It takes under a minute, and it is the setting that covers every time you forget to lock the screen yourself."}},
   {id:"enc", k:"k2", pill:"Disk encryption", beat:"Check 2 of 3",
    q:"Is the disk inside your laptop encrypted?",
    why:"Your sign-in password does not protect the files. Somebody who takes the drive out of a lost laptop can read it on another computer, unless the disk is encrypted.",
    steps:{
      win:["Press the <em>Windows key</em> and type <em>encryption</em>.","Open <em>“Device encryption settings”</em> or <em>“Manage BitLocker”</em>, whichever of the two appears.","Read whether it says <em>On</em> or <em>Off</em>."],
      mac:["Open <em>System Settings</em> from the Apple menu.","Go to <em>Privacy &amp; Security</em> and scroll down to <em>FileVault</em>.","Read whether it says <em>On</em> or <em>Off</em>."]},
    res:{
      win:[["good","It says On"],["bad","It says Off"],["managed","It says my organisation manages it"],["lost","Neither of the two appears on my laptop"]],
      mac:[["good","It says On"],["bad","It says Off"],["managed","It says my organisation manages it"],["lost","I cannot find FileVault"]]},
    say:{
      good:"Then a lost laptop is a lost device, and not a leak of everything that was on it. There is nothing to change.",
      bad:"On a work laptop, do not switch it on yourself: tell IT today that the disk is not encrypted, because they have to keep the recovery key. On a laptop of your own, switch it on and keep the recovery key somewhere other than on the laptop.",
      managed:"That means IT switched it on and holds the recovery key, which is how it should be. There is nothing for you to change.",
      lost:{win:"Some editions of Windows do not offer disk encryption. Tell IT what you saw. On a laptop of your own, treat the disk as not encrypted and keep work files off it.",
            mac:"Type “FileVault” into the search box at the top of System Settings. If it still does not appear, tell IT what you saw."},
      later:"Then check it when you are back at your laptop. If it turns out to be off on a work laptop, tell IT the same day."}},
   {id:"upd", k:"k3", pill:"Updates", beat:"Check 3 of 3",
    q:"Is an update waiting to be installed?",
    why:"When a fix is published, the hole it closes becomes public knowledge. A laptop that has not installed the fix yet is exactly the one attackers go looking for.",
    steps:{
      win:["Open Settings: press the <em>Windows key and I</em> together.","Go to <em>Windows Update</em>.","Read the line at the top of that page."],
      mac:["Open <em>System Settings</em> from the Apple menu.","Go to <em>General</em>, then <em>Software Update</em>.","Wait a few seconds while it checks."]},
    res:{
      win:[["good","It says I am up to date"],["bad","An update is waiting, or a restart is needed"],["managed","It says my organisation manages updates"],["lost","I cannot find this page"]],
      mac:[["good","It says my Mac is up to date"],["bad","An update is waiting, or a restart is needed"],["managed","It says my organisation manages updates"],["lost","I cannot find this page"]]},
    say:{
      good:"Nothing is waiting. On the same page, check that automatic updates are switched on, so that it stays this way without you.",
      bad:"Install it today, or restart the laptop when your day ends. Most updates finish only after a restart, so a laptop that is never restarted never finishes them.",
      managed:"IT sends the updates to your laptop. Your part is to restart when it asks you to, and not to postpone it for days.",
      lost:"Type “update” into the search box at the top of Settings. If the page still does not open, ask IT how updates reach your laptop.",
      later:"Then check it when you are back at your laptop, and restart it tonight in any case: a restart is what finishes most updates."}}
  ];
  /* what the report says, per check and per answer: [colour, sentence, to-do or null] */
  window.__chkReport={
    lock:{good:["held","It asks for your password when it wakes.",null],
          bad:["open","It did not ask for your password after a break.","Change the sign-in setting, or tell IT that the laptop does not lock."],
          managed:["held","Your company has set it for every laptop.",null],
          lost:["unsure","You could not find the setting.","Ask IT whether your laptop locks by itself."],
          later:["unsure","Not checked yet.","Check the screen lock setting."]},
    enc:{good:["held","The disk is encrypted.",null],
         bad:["open","The disk is not encrypted.","Tell IT that the disk is not encrypted."],
         managed:["held","IT manages the encryption and holds the key.",null],
         lost:["unsure","You could not find the encryption setting.","Tell IT what you saw about disk encryption."],
         later:["unsure","Not checked yet.","Check whether the disk is encrypted."]},
    upd:{good:["held","Nothing is waiting to be installed.",null],
         bad:["open","An update is waiting.","Install the update or restart tonight."],
         managed:["held","IT sends the updates, and you restart when asked.",null],
         lost:["unsure","You could not find the update page.","Ask IT how updates reach your laptop."],
         later:["unsure","Not checked yet.","Restart the laptop tonight and check for updates."]}
  };
  var STATE={good:"good",managed:"good",bad:"bad",lost:"soft",later:"soft"};
  var os="win";
  function txt(v){ return typeof v==="string" ? v : v[os]; }
  function paintTrk(){
    document.querySelectorAll("[data-trk]").forEach(function(t,n){
      t.innerHTML=CHECKS.map(function(c,i){
        var r=E.chk[c.id], cls=r?STATE[r]:(i===n?"now":"");
        return '<span class="'+cls+'"><i></i>'+c.pill+'</span>';
      }).join("");
    });
  }
  function fill(){
    CHECKS.forEach(function(c){
      var dec=document.querySelector('.dec[data-k="'+c.k+'"]'); if(!dec || dec.classList.contains("done")) return;
      function f(n){ return dec.querySelector('[data-f="'+n+'"]'); }
      f("beat").textContent=c.beat; f("q").textContent=c.q; f("why").textContent=c.why;
      f("os").textContent = os==="mac" ? "On your Mac" : "On your Windows laptop";
      f("steps").innerHTML=c.steps[os].map(function(x){ return "<li><span>"+x+"</span></li>"; }).join("");
      var res=f("res"); res.innerHTML="";
      c.res[os].concat([["later","I cannot check this right now"]]).forEach(function(r){
        var b=document.createElement("button"); b.type="button"; b.className="rs"+(r[0]==="later"?" lite":""); b.textContent=r[1];
        b.addEventListener("click",function(){
          if(dec.classList.contains("done")) return;
          b.classList.add("sel"); E.chk[c.id]=r[0];
          var hid=dec.querySelector(".opts.hid .opt"); hid.dataset.fb=txt(c.say[r[0]]); hid.click();
          var vt=f("vt"); if(vt) vt.textContent = (r[0]==="good"||r[0]==="managed") ? "This one is fine" : "What to do with that";
          paintTrk();
        });
        res.appendChild(b);
      });
    });
    paintTrk();
  }
  document.querySelectorAll("#osrow .os").forEach(function(b){
    b.addEventListener("click",function(){
      var gate=document.getElementById("gate"); if(gate.classList.contains("done")) return;
      os=b.dataset.os; E.os=os; b.classList.add("sel"); fill();
      var hid=document.getElementById("g-ok");
      hid.dataset.fb="Each check shows you where to look on "+(os==="mac"?"a Mac":"Windows")+" and asks what you see there. Keep this page open, look in your settings, and come back to answer. If a setting is greyed out, that is an answer too: it usually means your company has already set it.";
      hid.click();
    });
  });
  fill();
})();
</script>
</body></html>'''
assert s.rstrip().endswith('</body></html>')
s = s.rstrip()[:-len('</body></html>')] + GJS + '\n'
open(REPO + OUT, 'w').write(s)
print('written', OUT, len(s))
