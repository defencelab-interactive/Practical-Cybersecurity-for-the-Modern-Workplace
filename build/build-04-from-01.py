#!/usr/bin/env python3
"""Builds course 4 (one password on many sites) from the course 1 file.

The form is different from courses 1 to 3 on purpose. There are no questions
with answer options and no picture beside them. The whole course is one board
of accounts, played three times: as the attacker, as the person attacked, and
with the reader's own accounts. Edda is not in this course at all: there is no
real case for her to tell, and a reader who starts here would not know her.

The header, the progress bar, XP, the stage for the LMS and the step engine are
course 1's. Each board hands its result to the engine through a hidden option.
"""
import sys, os
REPO = '/home/claude/defencelab-interactive/practical-cybersecurity-for-the-modern-workplace/'
OUT = sys.argv[1] if len(sys.argv) > 1 else 'preview/04-passwords-mfa.html'
s = open(REPO + 'courses/01-security-basics.html').read()

def cut(s, a, b, new):
    assert s.count(a) == 1, a
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]

def one(s, a, b):
    assert s.count(a) == 1, (a, s.count(a))
    return s.replace(a, b)

s = one(s, '<title>Defence Lab &middot; Two-Step Login: Why a Password Alone Is Not Enough</title>',
        "<title>Defence Lab &middot; Reused Passwords: How One Leak Opens Your Other Accounts</title>")
if OUT.startswith('preview/'):
    s = s.replace('href="../preview/icons/edda-', 'href="icons/edda-')
s = one(s, '<h2 class="rt">How a breach unfolds</h2>', '<h2 class="rt">One password, many sites</h2>')
s = cut(s, '<p class="rd">', '</p>',
        '<p class="rd">What a leak from one forgotten site opens, and the two passwords to change first.')

CSS = r'''
/* ===== course 4: one board, played three times ===== */
.opts.hid{display:none !important}
#gate.on{display:flex;flex-direction:column}
@media(min-width:1100px){ .scene.brd.on .dec{display:block} }
#gate .cue{display:none}
#gate h1{max-width:none}
@media(min-width:720px){ #gate h1{white-space:nowrap;font-size:clamp(28px,2.7vw,38px)} }
#gate .sub{max-width:none;margin-bottom:14px;text-wrap:balance}
@media(min-width:1100px){ #gate .sub{font-size:22px;line-height:1.42} }
.scene.brd .lede{max-width:none}
.scene.brd .q{max-width:none;text-wrap:balance}
.brd-do{font-size:16.5px;font-weight:500;color:var(--tw);margin:0 0 14px;max-width:none}
.leakline{display:inline-flex;flex-wrap:wrap;gap:6px 14px;align-items:center;align-self:flex-start;background:rgba(237,239,236,.07);
 border:1px solid var(--ln);border-radius:9px;padding:8px 13px;margin:0 0 14px;font-family:var(--mono);font-size:13.5px;color:var(--tw)}
.leakline small{font-family:var(--mono);font-size:9.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--tf)}
.leakline b{font-weight:500;color:var(--gd)}

.board{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}
@media(min-width:720px){ .board{grid-template-columns:repeat(5,1fr)} .board.six{grid-template-columns:repeat(6,1fr)} }
.bcard{background:linear-gradient(#fff,#F6F8F6);border:2px solid #E4E7E3;border-radius:13px;padding:12px 12px 11px;color:var(--ink);
 display:flex;flex-direction:column;gap:5px;min-height:136px;text-align:left;font:inherit;
 box-shadow:0 8px 18px rgba(0,0,0,.24);transition:border-color .25s,background .25s,transform .25s}
.bcard svg{width:22px;height:22px;fill:none;stroke:#55605A;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.bcard .nm{font-size:14.5px;font-weight:600;line-height:1.25}
.bcard .st{font-size:12.5px;line-height:1.35;color:var(--ink-m);flex:1}
.bcard.open{border-color:#E0574F;background:#FBEBEA}
.bcard.open svg{stroke:#C0453E}
.bcard.open .st{color:#9B2F28}
.bcard.via{border-color:#D9A94B;background:#F9F1E2}
.bcard.via .st{color:#7A5B12}
.bcard.safe{border-color:#2EAD6B;background:#E2F4EA}
.bcard.safe svg{stroke:#1F7F4C}
.bcard.safe .st{color:#1F6A41}
.bcard.gone{opacity:.55}
.bcard.bump{transform:translateY(-3px)}
.bbtn{appearance:none;cursor:pointer;font:inherit;font-size:12.5px;font-weight:600;line-height:1.2;text-align:center;
 background:#fff;color:#1F6A41;border:1.5px solid #2EAD6B;border-radius:8px;padding:7px 8px;width:100%;transition:background .16s}
.bbtn:hover{background:#E2F4EA}
.bbtn:disabled{opacity:.45;cursor:default;background:#F2F4F2;color:#8A938E;border-color:#D9DED9}
button.bcard{cursor:pointer}
button.bcard:hover{border-color:#D9A94B}
button.bcard.sel{border-color:#D9A94B;background:#F9F1E2}
button.bcard.sel .st{color:#7A5B12}
.blog{margin-top:14px;font-size:16.5px;line-height:1.5;color:var(--tn);min-height:3em;max-width:none;text-wrap:balance}
.blog b{color:var(--tw);font-weight:500}
.rwrow{display:grid;gap:8px;margin:0 0 12px}
@media(min-width:720px){ .rwrow{grid-template-columns:repeat(3,1fr)} }
.rw{appearance:none;cursor:pointer;font:inherit;font-size:15px;text-align:left;line-height:1.35;background:#fff;color:var(--ink);
 border:1.5px solid var(--line);border-radius:11px;padding:12px 14px;transition:border-color .16s,background .16s}
.rw:hover{border-color:var(--acd)}
.rw.sel{border-color:var(--gd);background:#F9F1E2}
.rw.tried{background:#F2F4F2;color:#8A938E;border-color:#E9ECE9}
.runbtn{appearance:none;cursor:pointer;font:inherit;font-size:15.5px;display:inline-flex;align-items:center;gap:12px;align-self:flex-start;
 padding:12px 18px;border-radius:11px;border:1px solid rgba(52,183,125,.55);background:rgba(52,183,125,.16);color:var(--tw);
 margin:0 0 14px;transition:background .16s,opacity .16s}
.runbtn i{font-style:normal;color:var(--ac)}
.runbtn:hover{background:rgba(52,183,125,.26)}
.runbtn:disabled{opacity:.42;cursor:default;background:rgba(237,239,236,.05);border-color:var(--ln)}
.dec.done .runbtn,.dec.done .rwrow{display:none}
.scene.brd .pay{margin-top:12px}
.scene.brd .pay p{font-size:16.5px;max-width:none;text-wrap:balance}
#g-pay{margin-top:12px}
#g-pay p{font-size:16.5px;max-width:none;text-wrap:balance}
.scene.brd .cklist{max-width:640px}
.vnote{font-size:11.5px;color:var(--tf);margin-top:8px}
#gate.done .vnote{display:none}
/* once a board is finished its running commentary gives way to the summary */
#gate.done .blog,.dec.done .blog{display:none}
#gate.done .brd-do,.scene.brd.told .q{display:none}

/* air between the blocks: the text, the board and what follows it */
#gate h1{margin-bottom:18px}
#gate .sub{margin-bottom:20px}
.leakline{margin-bottom:22px}
.brd-do{margin-bottom:20px}
.board{margin-top:6px}
.scene.brd.told .board{margin-top:20px}
html.staged .scene.brd.told .board{margin-top:14px}
.blog{margin-top:22px}
.scene.brd .lede{margin-bottom:14px;text-wrap:balance}
.scene.brd .q{margin-bottom:20px}
.rwrow{margin-bottom:16px}
.runbtn{margin-bottom:22px}
#minebtn{margin-top:22px !important}
.scene.brd .pay,#g-pay{margin-top:22px}
.scene.brd .cklist{margin-top:20px}
.scene.brd .cklist .sit{text-wrap:balance}
.yrow .yv{text-wrap:balance}
html.staged .gate h1{font-size:32px;margin-bottom:12px}
html.staged #gate .sub{margin-bottom:14px !important}
html.staged .leakline{margin-bottom:14px !important}
html.staged .brd-do{margin-bottom:14px !important}
html.staged .blog{margin-top:16px !important}
html.staged .scene.brd .q{margin-bottom:14px}
html.staged .rwrow{margin-bottom:12px}
html.staged .runbtn{margin-bottom:16px !important}
html.staged #minebtn{margin-top:16px !important}
html.staged .scene.brd .pay,html.staged #g-pay{margin-top:16px}
html.staged .scene.brd .cklist{margin-top:14px}
html.staged .gate .tag{margin-bottom:10px}
html.staged #gate .sub{font-size:19.5px;line-height:1.42;margin-bottom:10px}
html.staged .brd-do{font-size:15.5px;margin-bottom:10px}
html.staged .leakline{margin-bottom:10px;padding:6px 12px;font-size:13px}
html.staged .bcard{min-height:118px;padding:10px 10px 9px}
html.staged .blog{font-size:15.5px;margin-top:10px;min-height:2.9em}
html.staged .scene.brd .pay p,html.staged #g-pay p{font-size:15.5px}
html.staged .scene.brd.told .lede{font-size:22px;line-height:1.25}
html.staged .rw{padding:9px 13px;font-size:14.5px}
html.staged .runbtn{padding:9px 16px;margin-bottom:10px}
html.staged .recap{padding-top:18px}
html.staged .redo{margin-top:14px;padding-top:12px}
.yrow .yl{white-space:nowrap}
'''
s = one(s, '</style>\n</head><body>', CSS + '</style>\n</head><body>')

BODY = r'''<!-- ENTRANCE -->
  <!-- Round one: the reader is the attacker and opens the accounts by hand. -->
  <section class="gate step" id="gate" data-mood="rgba(224,87,79,.13)">
      <div class="tag">Passwords: one for many sites</div>
      <h1>For two minutes, you are the attacker.</h1>
      <p class="sub">A gardening forum was hacked, and you have its list of members' emails and passwords. One line in it belongs to a woman called Amara. You want to get into her other accounts, and that one line is all you know about her.</p>
      <div class="leakline"><small>Her line in the list</small><span>amara.okafor@mailbox.example</span><b>Tulip-Garden#19</b></div>
      <p class="brd-do">These are her accounts. Press &ldquo;Try the password&rdquo; on a card to type her forum password into it.</p>
      <div class="board" id="board1"></div>
      <div class="blog" id="log1" aria-live="polite">Nothing has been tried yet. Start with any card.</div>
      <div class="vnote">An invented example. Amara, the forum and the address are not real.</div>
      <div class="opts hid" id="g-opts"><button type="button" class="opt" id="g-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button></div>
      <div class="pay" id="g-pay">
        <span class="vt" id="g-vt">What you just did</span>
        <p class="fb"></p>
        <div class="cue"><i>&darr;</i> Keep going</div>
      </div>
  </section>

  <!-- 1 -->
  <!-- Round two: the same board from the other side. One change, then the
       attack runs by itself, as many times as it takes to find what stops it. -->
  <section class="scene step two brd" data-stage="Rewind" data-mood="rgba(78,124,168,.17)">
    <div class="dec" data-k="s1" data-noconf="1">
        <div class="beat"><i></i><span class="bk">Rewind</span></div>
        <p class="lede">Now you are Amara, and you have just read that the forum was hacked.</p>
        <p class="q">You have time to do one thing before the attacker starts. Choose it, then press &ldquo;Run the attack&rdquo; and watch how far he gets this time.</p>
        <div class="rwrow" id="rwrow">
          <button type="button" class="rw" data-c="forum">Change my forum password to a longer one</button>
          <button type="button" class="rw" data-c="delete">Delete my forum account completely</button>
          <button type="button" class="rw" data-c="email">Change my email password to a new one</button>
        </div>
        <button type="button" class="runbtn" id="runbtn" disabled><span>Run the attack</span><i>&rarr;</i></button>
        <div class="board" id="board2"></div>
        <div class="blog" id="log2" aria-live="polite">Choose one change above. The board shows Amara's accounts before the attack.</div>
        <div class="opts hid"><button type="button" class="opt" id="f-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button><button type="button" class="opt" id="f-no" tabindex="-1"><span class="mk"></span></button></div>
        <div class="pay">
          <span class="vt" id="f-vt">What stopped him</span>
          <p class="fb"></p>
        </div>
    </div>
  </section>

  <!-- 2 -->
  <!-- Round three: the reader's own accounts on the same board. -->
  <section class="scene step set two brd" data-stage="Your accounts" data-mood="rgba(52,183,125,.17)">
    <div class="dec" data-k="s2" data-noconf="1">
        <div class="beat"><i></i><span class="bk">Your accounts</span></div>
        <p class="lede">Now the same board, with your own accounts on it.</p>
        <p class="q">Tap every account whose password you also use on another account here, exactly or with a small change such as a different number at the end. If every password is different, tap nothing.</p>
        <div class="board six" id="board3"></div>
        <button type="button" class="runbtn" id="minebtn" style="margin-top:14px"><span>Show what one leak would open</span><i>&rarr;</i></button>
        <div class="blog" id="log3" aria-live="polite">Nobody sees what you tap. Nothing is saved or sent.</div>
        <div class="opts hid"><button type="button" class="opt" id="m-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button></div>
        <div class="pay">
          <span class="vt" id="m-vt">What one leak would open for you</span>
          <p class="fb"></p>
        </div>
        <div class="cklist">
    <p class="sit">There are two things to do on your own accounts. Tick the ones you intend to do.</p>

    <div class="ck">
      <div class="ckh">
        <input type="checkbox" class="cb" id="c1">
        <label class="ckt" for="c1">Give your work sign-in and your main email their own passwords</label>
        <button class="tg" aria-expanded="false" data-d="h1"><span class="cv">&rsaquo;</span> How</button>
      </div>
      <div class="how" id="h1" hidden>
        <p>These two open everything else: the work sign-in opens every work system, and your email receives the reset links for the rest.</p>
        <ol>
          <li>If your work password is used anywhere else, change it the way your company tells you to</li>
          <li>Change the password of your main personal email to one you use nowhere else</li>
          <li>Make each of them three or four unrelated words, which is long and still easy to type</li>
        </ol>
        <div class="inf">If your company signs you in once for everything, that one password is the only work password you have to get right.</div>
      </div>
    </div>

    <div class="ck">
      <div class="ckh">
        <input type="checkbox" class="cb" id="c5">
        <label class="ckt" for="c5">Put the rest of your passwords in a password manager</label>
        <button class="tg" aria-expanded="false" data-d="h5"><span class="cv">&rsaquo;</span> How</button>
      </div>
      <div class="how" id="h5" hidden>
        <p>Nobody remembers forty different passwords, and with a password manager you do not have to.</p>
        <ol>
          <li>Ask IT which password manager your company provides or allows</li>
          <li>Let it create and save a new password each time you sign up somewhere</li>
          <li>Replace old reused passwords one at a time, when you next sign in to each site</li>
        </ol>
        <div class="inf">You do not have to change forty passwords this evening. The two above come first, and the rest can follow as you use them.</div>
      </div>
    </div>

    </div>
    </div>
  </section>

  <!-- recap: what the reader did in each round, in whole sentences -->
  <section class="recap step" data-mood="rgba(52,183,125,.14)">
    <div class="yours" id="yours" hidden>
      <div class="yh">What you did</div>
      <div class="yrow" id="y-attack"><span class="yl">As the attacker</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-fix"><span class="yl">As Amara</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-mine"><span class="yl">Your accounts</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-plan"><span class="yl">Your to-do list</span><span class="yv">&mdash;</span></div>
    </div>

    <div class="redo">
      <button type="button" class="again" id="restart">Start again from the top</button>
      <p class="redot">All three rounds open again and your answers are cleared.</p>
    </div>
  </section>
'''
s = cut(s, '<!-- ENTRANCE -->', '</main>', BODY)

s = one(s, 'var EXP={ work:"unknown", dwell:null, plan:{} };',
        'var EXP={ work:"unknown", dwell:null, plan:{}, attack:null, fix:null, mine:null };\n  window.__eddaAsked=true;')

YOURS = r'''window.__showYours=function(){
    var box=document.getElementById("yours"); if(!box) return;
    box.hidden=false;
    function row(id,state,text){
      var r=document.getElementById(id); if(!r) return;
      if(text===null){ r.hidden=true; return; }
      r.className="yrow"+(state?" "+state:"");
      r.querySelector(".yv").textContent=text; r.hidden=false;
    }
    row("y-attack","open", EXP.attack ? "You opened all five of her accounts with one leaked password." : null);
    row("y-fix","held", EXP.fix ? (EXP.fix.tries===1 ? "You stopped the attack on the first run, by changing the email password." :
        "You stopped the attack on run "+EXP.fix.tries+", by changing the email password.") : null);
    var m=EXP.mine;
    row("y-mine", m ? (m.n===0?"held":(m.email||m.work?"open":"unsure")) : "",
      !m ? null :
      m.n===0 ? "None of your accounts share a password." :
      m.email ? m.n+" of your accounts share a password, and your email is one of them." :
      m.work ? m.n+" of your accounts share a password, and your work sign-in is one of them." :
      m.n+" of your accounts share a password. Your email and your work sign-in do not.");
    var c1=!!EXP.plan.c1, c5=!!EXP.plan.c5;
    row("y-plan", c1?"held":"",
      (c1 && c5) ? "You chose both: separate passwords for work and email, and a password manager." :
      c1 ? "You chose separate passwords for work and email. The password manager is still to do." :
      c5 ? "You chose a password manager. Separate passwords for work and email are still to do." :
      "Both are still to do: separate passwords for work and email, and a password manager.");
    box.classList.remove("said"); void box.offsetWidth; box.classList.add("said");
  };
  '''
s = cut(s, 'window.__showYours=function(){', 'var tpl=document.getElementById("bldg-tpl")', YOURS)

# no narrator in this course
s = cut(s, 'var TALE={', 'var introSlot=', 'var TALE={};\n  ')

PROMPTS = r'''var PROMPTS=[
   "Now go back and change one thing",
   "Now the same board with your accounts",
   "See what you did"
  ];
  '''
s = cut(s, 'var PROMPTS=[', 'function show(i){', PROMPTS)
s = one(s, '{sel:"#g-opts", side:"side", t:"Pick one. The page then shows what actually happens"}',
        '{sel:"#board1", side:"up", t:"Press a button on any card"}')

GJS = r'''<script>
/* Course 4: one board of accounts, played three times. */
(function(){
  if(window.__SHELL) return;
  var E=window.__expo||{};
  var IC={
    forum:'<path d="M12 21V11M12 11c0-4 3-7 7-7 0 4-3 7-7 7zM12 14c0-3-2.5-5-6-5 0 3 2.5 5 6 5z"/>',
    email:'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    bank:'<path d="M3 10 12 4l9 6M5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 20h18"/>',
    shop:'<path d="M5 8h14l-1 12H6zM9 8V6a3 3 0 0 1 6 0v2"/>',
    work:'<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/>',
    social:'<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>',
    play:'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m10 9 5 3-5 3z"/>'
  };
  function svg(k){ return '<svg viewBox="0 0 24 24" aria-hidden="true">'+IC[k]+'</svg>'; }
  function build(host,list,tag){
    host.innerHTML=list.map(function(a){
      return '<'+tag+' class="bcard" data-a="'+a[0]+'"'+(tag==="button"?' type="button" aria-pressed="false"':'')+'>'+svg(a[0])+
        '<span class="nm">'+a[1]+'</span><span class="st"></span>'+(tag==="div"?'<span class="act"></span>':'')+'</'+tag+'>';
    }).join("");
  }
  function cardOf(host,a){ return host.querySelector('[data-a="'+a+'"]'); }
  function set(host,a,cls,text){
    var c=cardOf(host,a); if(!c) return;
    c.classList.remove("open","via","safe","gone");
    if(cls) c.classList.add(cls);
    c.querySelector(".st").textContent=text;
    c.classList.add("bump"); setTimeout(function(){ c.classList.remove("bump"); },260);
  }
  var AMARA=[["forum","Gardening forum"],["email","Personal email"],["bank","Bank"],["shop","Online shop"],["work","Work sign-in"]];
  var HER={email:"her email", bank:"her bank", shop:"the online shop", work:"her work sign-in"};

  /* ---------- round one: by hand ---------- */
  (function(){
    var host=document.getElementById("board1"), log=document.getElementById("log1"), gate=document.getElementById("gate");
    if(!host) return;
    build(host,AMARA,"div");
    var open={forum:true}, failed={}, clicks=0;
    function act(a,label,fn,disabled){
      var box=cardOf(host,a).querySelector(".act"); box.innerHTML="";
      if(!label) return;
      var b=document.createElement("button"); b.type="button"; b.className="bbtn"; b.textContent=label; b.disabled=!!disabled;
      if(fn) b.addEventListener("click",fn);
      box.appendChild(b);
    }
    function paint(){
      ["email","bank","shop","work"].forEach(function(a){
        if(open[a]){ act(a,null); return; }
        if(a==="email"){ act(a,"Try the password",function(){ tryPw(a); }); return; }
        if(open.email) act(a,"Send a reset link",function(){ reset(a); });
        else if(failed[a]) act(a,"Wrong password",null,true);
        else act(a,"Try the password",function(){ tryPw(a); });
      });
    }
    function tryPw(a){
      if(gate.classList.contains("done")) return;
      clicks++;
      if(a==="email"){
        open.email=true;
        set(host,"email","open","Opened. She used the forum password here too.");
        log.innerHTML="<b>Her email opened on the first try</b>, because she used the same password there as on the forum. You are now reading her inbox. The other three accounts send their password reset links to this inbox, so press &ldquo;Send a reset link&rdquo; on each of them.";
      }else{
        failed[a]=true;
        set(host,a,"","Wrong password. She uses a different one here.");
        log.innerHTML="<b>The forum password did not open "+HER[a]+".</b> She uses a different password there. Try it on the cards you have not tried yet.";
      }
      paint();
    }
    function reset(a){
      if(gate.classList.contains("done")) return;
      clicks++; open[a]=true;
      set(host,a,"open","Opened with a reset link. You set a new password.");
      var left=["bank","shop","work"].filter(function(x){ return !open[x]; });
      log.innerHTML="<b>The reset link for "+HER[a]+" arrived in the inbox you are reading.</b> You pressed it and set a new password, so Amara can no longer sign in there."+(left.length?" Do the same for the "+(left.length===1?"last card":"other cards")+".":"");
      paint();
      if(!left.length) finish();
    }
    function finish(){
      E.attack={clicks:clicks};
      var hid=document.getElementById("g-ok");
      hid.dataset.fb="You opened all five accounts with one leaked password, and only her email shared it. Her bank, her shop and her work sign-in each had a different password, and it did not help, because all three send their reset links to that email.";
      setTimeout(function(){ hid.click(); },700);
    }
    set(host,"forum","open","Open. The leaked password came from here.");
    ["email","bank","shop","work"].forEach(function(a){ cardOf(host,a).querySelector(".st").textContent="Locked."; });
    paint();
  })();

  /* ---------- round two: one change, then it runs by itself ---------- */
  (function(){
    var host=document.getElementById("board2"), log=document.getElementById("log2"), btn=document.getElementById("runbtn");
    if(!host) return;
    var dec=host.closest(".dec"), rws=[].slice.call(dec.querySelectorAll(".rw"));
    build(host,AMARA,"div");
    var pick=null, tries=0, busy=false;
    function start(){
      set(host,"forum","","Password: Tulip-Garden#19");
      set(host,"email","","Password: Tulip-Garden#19");
      set(host,"bank","","A different password.");
      set(host,"shop","","A different password.");
      set(host,"work","","A different password.");
    }
    start();
    rws.forEach(function(r){
      r.addEventListener("click",function(){
        if(busy || dec.classList.contains("done")) return;
        pick=r.dataset.c;
        rws.forEach(function(x){ x.classList.toggle("sel",x===r); });
        btn.disabled=false;
        start();
        if(pick==="forum") set(host,"forum","safe","New password, twice as long.");
        if(pick==="delete") set(host,"forum","gone","Account deleted.");
        if(pick==="email") set(host,"email","safe","New password, used nowhere else.");
        log.textContent="That is your one change. Press “Run the attack” to see what the attacker can still open.";
      });
    });
    function later(ms,fn){ setTimeout(fn,ms); }
    btn.addEventListener("click",function(){
      if(!pick || busy || dec.classList.contains("done")) return;
      busy=true; btn.disabled=true; tries++;
      log.textContent="The attacker takes your line from the stolen list and types the old password, Tulip-Garden#19, into your email.";
      if(pick==="email"){
        later(1100,function(){ set(host,"email","safe","Wrong password. The old one no longer works."); });
        later(2000,function(){ ["bank","shop","work"].forEach(function(a){ set(host,a,"safe","No reset link reaches him."); }); });
        later(2700,function(){
          set(host,"forum","open","Still open to him with the old password.");
          E.fix={tries:tries};
          var hid=document.getElementById(tries===1?"f-ok":"f-no");
          hid.dataset.fb="The old password still opens the forum, and that is all it opens. He never gets into your email, so the reset links for your bank, your shop and your work sign-in never reach him."+(tries>1?" It took you "+tries+" runs to find this, which is normal: the other two changes sound sensible and do nothing here.":"");
          hid.click();
          var vt=document.getElementById("f-vt"); if(vt){ vt.textContent="The new email password stopped him"; vt.classList.remove("miss"); }
          busy=false;
        });
        return;
      }
      var was=pick;
      later(1100,function(){ set(host,"email","open","Opened with the old password."); });
      later(1900,function(){ set(host,"bank","open","Opened with a reset link."); });
      later(2500,function(){ set(host,"shop","open","Opened with a reset link."); });
      later(3100,function(){ set(host,"work","open","Opened with a reset link."); });
      later(3500,function(){
        var r=rws.filter(function(x){ return x.dataset.c===was; })[0]; if(r){ r.classList.remove("sel"); r.classList.add("tried"); }
        log.innerHTML = was==="forum"
          ? "<b>Nothing changed for the attacker.</b> The longer password protects the forum from now on, but the old one is already in his list, and your email still uses it. Choose a different change and run the attack again."
          : "<b>Nothing changed for the attacker.</b> Deleting the account does not take your line out of a list that was already stolen, and your email still uses that password. Choose a different change and run the attack again.";
        pick=null; busy=false;
      });
    });
  })();

  /* ---------- round three: the reader's own accounts ---------- */
  (function(){
    var host=document.getElementById("board3"), log=document.getElementById("log3"), btn=document.getElementById("minebtn");
    if(!host) return;
    var dec=host.closest(".dec");
    var MINE=[["work","Work sign-in"],["email","Personal email"],["bank","Bank"],["social","Main social account"],["shop","Online shops"],["play","Streaming and games"]];
    var NAME={work:"your work sign-in",email:"your personal email",bank:"your bank",social:"your social account",shop:"your online shops",play:"your streaming and games accounts"};
    build(host,MINE,"button");
    var on={};
    MINE.forEach(function(a){ cardOf(host,a[0]).querySelector(".st").textContent="Its own password."; });
    host.querySelectorAll(".bcard").forEach(function(c){
      c.addEventListener("click",function(){
        if(dec.classList.contains("done")) return;
        var a=c.dataset.a; on[a]=!on[a];
        c.classList.toggle("sel",!!on[a]); c.setAttribute("aria-pressed",String(!!on[a]));
        c.querySelector(".st").textContent=on[a]?"Shares a password.":"Its own password.";
      });
    });
    function list(x){ return x.length<2 ? x.join("") : x.slice(0,-1).join(", ")+" and "+x[x.length-1]; }
    btn.addEventListener("click",function(){
      if(dec.classList.contains("done")) return;
      var S=MINE.map(function(a){return a[0];}).filter(function(a){return on[a];});
      if(S.length===1){
        log.innerHTML="<b>You tapped one account.</b> A password is shared only if at least two accounts use it. Tap the other account that has the same password, or untap this one.";
        return;
      }
      var rest=MINE.map(function(a){return a[0];}).filter(function(a){return !on[a];});
      var fb;
      host.querySelectorAll(".bcard").forEach(function(c){ c.classList.remove("sel"); });
      if(!S.length){
        MINE.forEach(function(a){ set(host,a[0],"safe","A leak here opens only this account."); });
        fb="Every password is different, so a leak from one of these sites opens that one site and nothing else. One thing is still worth checking: your personal email receives the reset links for most of the others, so it should also have a second step, such as a code from your phone.";
      }else{
        S.forEach(function(a){ set(host,a,"open","Opens with the leaked password."); });
        var nm=S.map(function(a){return NAME[a];});
        var lead = S.length===2 ? "If either "+nm[0]+" or "+nm[1]+" leaks, the same password opens the other."
                                : "If any one of "+list(nm)+" leaks, the same password opens the others.";
        if(on.email){
          rest.forEach(function(a){ set(host,a,"via","Opens with a reset link sent to your email."); });
          fb=lead+" Your email is one of them, and it receives the reset links for everything else, so one leak reaches all six.";
        }else{
          rest.forEach(function(a){ set(host,a,"safe","Stays closed."); });
          fb=lead+
            (on.work ? " Your work sign-in is one of them, and at work that one sign-in opens your email, your files and your chat." : " Your email and your work sign-in have their own passwords, so the damage stops at these "+S.length+".");
        }
      }
      E.mine={n:S.length,email:!!on.email,work:!!on.work};
      btn.style.display="none";
      var hid=document.getElementById("m-ok"); hid.dataset.fb=fb; hid.click();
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
