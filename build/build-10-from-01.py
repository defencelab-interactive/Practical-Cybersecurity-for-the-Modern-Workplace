#!/usr/bin/env python3
"""Builds course 10 (what is safe to paste into an AI tool) from the course 1 file.

  0. A prompt with real work in it. The reader taps the parts to replace
     before sending, sends it, and sees what left with it.
  1. Edda introduces herself, tied to the prompt that was just sent.
  2. One question about the reader's own tool; Edda tells the Samsung case.
  3. A second prompt, this time with a customer's personal data in it.
  4. A summary made of what the reader did; Edda says where to start.
The company, the client, the people and the AI tool are invented.
The case is real (FACT-CHECK).
"""
import sys, os
REPO = '/home/claude/defencelab-interactive/practical-cybersecurity-for-the-modern-workplace/'
OUT = sys.argv[1] if len(sys.argv) > 1 else 'preview/10-ai-tools.html'
s = open(REPO + 'courses/01-security-basics.html').read()

def cut(s, a, b, new):
    assert s.count(a) == 1, a
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]

def one(s, a, b):
    assert s.count(a) == 1, (a, s.count(a))
    return s.replace(a, b)

TITLE = 'AI Tools at Work: What Is Safe to Paste'
s = one(s, '<title>Defence Lab &middot; Two-Step Login: Why a Password Alone Is Not Enough</title>',
        '<title>Defence Lab &middot; ' + TITLE + '</title>')
if OUT.startswith('preview/'):
    s = s.replace('href="../preview/icons/edda-', 'href="icons/edda-')
s = one(s, '<h2 class="rt">How a breach unfolds</h2>', '<h2 class="rt">What is safe to paste</h2>')
s = cut(s, '<p class="rd">', '</p>',
        '<p class="rd">Two prompts with real work in them. What to replace before you send, and which tool to send it to.')

CSS = r'''
/* ===== course 10: what is safe to paste ===== */
.opts.hid{display:none !important}
#gate.on{display:flex;flex-direction:column}
#gate{position:relative}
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
.done .vnote{display:none}
.vcap{font-size:12px;color:var(--tf);margin-top:8px;text-align:center}
.introsay .intro2{margin-top:12px;font-size:.88em;color:var(--tn)}

/* the AI tool window and the panel beside it */
.pw{display:grid;gap:16px;width:100%;align-self:stretch}
.pw>*{min-width:0}
@media(min-width:900px){ .pw{grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:22px;align-items:stretch} }
.aiw{background:#fff;color:var(--ink);border-radius:14px;box-shadow:0 12px 26px rgba(0,0,0,.34);display:flex;flex-direction:column;overflow:hidden}
.aiw-h{display:flex;gap:10px;align-items:center;padding:9px 14px;border-bottom:1px solid #E3E7EA}
.aiw-h u{text-decoration:none;width:26px;height:26px;border-radius:8px;background:linear-gradient(140deg,#6B5BD6,#2F9FD6);display:grid;place-items:center;color:#fff;font-weight:700;font-size:13px;flex:none}
.aiw-h b{font-size:14.5px;font-weight:700}
.aiw-h span{margin-left:auto;font-size:11.5px;color:#8A5A12;background:#FBF0D8;border:1px solid #EAD9A8;border-radius:20px;padding:3px 10px;white-space:nowrap}
.aiw-b{padding:12px 14px 6px;flex:1}
.aiw-l{font-size:11.5px;color:#7A878E;margin-bottom:6px}
.ptext{border:1.5px solid #C9D3D8;border-radius:12px;padding:11px 13px;font-size:15px;line-height:1.75;color:var(--ink);background:#FAFBFB}
.ch{cursor:pointer;border-radius:5px;padding:1px 3px;background:#EEF2F4;box-shadow:inset 0 -2px 0 #9FB1BA;transition:background .15s}
.ch:hover{background:#E0EEF9;box-shadow:inset 0 -2px 0 #2F6FB0}
.ch.off{background:#E9E4F7;box-shadow:none;color:#5A45A8;font-family:var(--mono);font-size:.84em;letter-spacing:.02em;padding:2px 6px}
.ch.left{background:#FBE3E1;box-shadow:inset 0 -2px 0 #D2493F}
.locked .ch{cursor:default;pointer-events:none}
.pw.plain .ch{background:none;box-shadow:none;padding:1px 0}
.pw.plain .ch:hover,.pw.plain .ch:focus-visible{background:#E0EEF9;outline:none}
.pw.plain .ch.off{background:#E9E4F7;padding:2px 6px}
.pw.plain .ch.left{background:#FBE3E1;box-shadow:inset 0 -2px 0 #D2493F}
.pw.plain .ch.need{background:#FFF3D6;box-shadow:inset 0 -2px 0 #D9A94B;color:#6A5518}
.aiw-f{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:8px 14px 12px}
.aiw-f small{font-size:12px;color:#7A878E}
.sendb{appearance:none;cursor:pointer;font:inherit;font-size:14.5px;font-weight:700;color:#fff;background:#1F6A41;border:0;border-radius:20px;padding:9px 20px;display:inline-flex;gap:8px;align-items:center;flex:none}
.sendb:hover{background:#18563A}
.locked .sendb,.locked .aiw-f small{display:none}
.areply{display:none;margin:0 14px 12px;border-radius:12px;background:#F1EEFA;padding:10px 13px;font-size:13.5px;line-height:1.45}
.areply b{display:block;font-size:11px;font-weight:600;color:#5A45A8;letter-spacing:.06em;text-transform:uppercase;margin-bottom:4px}
.areply ul{margin:0;padding-left:18px}
.locked .areply{display:block;animation:p10in .4s ease both}
@keyframes p10in{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
.side10{background:rgba(237,239,236,.06);border:1px solid var(--ln);border-radius:14px;padding:14px 16px;display:flex;flex-direction:column;gap:9px}
.side10-h{font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--gd)}
.side10 p{font-size:15px;line-height:1.45;color:var(--tn)}
.side10 .cnt{font-size:15px;color:var(--tw)}
.side10 .cnt b{font-size:26px;font-weight:600;margin-right:6px}
.wl{list-style:none;margin:0;padding:0;display:grid;gap:7px}
.wl li{font-size:14px;line-height:1.38;color:var(--tn);padding-left:18px;position:relative}
.wl li::before{content:"";position:absolute;left:2px;top:.5em;width:8px;height:8px;border-radius:50%;background:#E0574F}
.wl li b{color:var(--tw);font-weight:500}
.wl li.ok::before{background:#34B77D}
.wl li.nb::before{background:var(--tf)}
.wl li.nb{color:var(--tm)}
.recap .yrow{display:block}
.recap .yrow .yl{display:block;white-space:nowrap;font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--tm);margin-bottom:3px}
.recap .yrow .yv{display:block;text-wrap:pretty}

html.staged .gate h1{font-size:31px;margin-bottom:6px}
html.staged .gate .tag{margin-bottom:6px}
html.staged #gate .sub{font-size:16px;line-height:1.42;margin-bottom:10px}
html.staged .ptext{font-size:14px;line-height:1.7;padding:9px 12px}
html.staged .aiw-b{padding:10px 14px 4px}
html.staged .side10 p{font-size:14px}
html.staged .wl li{font-size:13px}
html.staged .done .sub,html.staged .done .tag,html.staged .dec.done .q{display:none}
html.staged #gate.done h1{font-size:26px;margin-bottom:8px}
html.staged .done .ptext{font-size:12.5px;line-height:1.55;padding:7px 10px}
html.staged .done .areply{font-size:12.5px;padding:7px 11px;margin-bottom:9px}
html.staged .done .aiw-l{display:none}
html.staged .done .side10{padding:10px 14px;gap:6px}
html.staged .done .wl{gap:4px}
html.staged .done .wl li{font-size:12.5px;line-height:1.32}
html.staged .scene.brd .dec.done .beat,html.staged .scene.brd .dec.done .lede,html.staged .done .aiw-h{display:none}
html.staged .done .wl li{font-size:12px}
html.staged .dec.done .pw{grid-template-columns:minmax(0,1fr) minmax(0,1.2fr)}
html.staged .scene.brd .lede{font-size:25px;line-height:1.22;margin-bottom:8px}
html.staged .scene.brd .dec.done .lede{font-size:21px;margin-bottom:6px}
html.staged .scene.brd .q{font-size:16px;margin-bottom:10px}
html.staged .scene.brd .pay p,html.staged #g-pay p{font-size:15px}
html.staged .scene.brd .pay,html.staged #g-pay{margin-top:9px}
html.staged .recap{padding-top:4px}
html.staged .recap .yrow{padding-top:7px;padding-bottom:7px}
html.staged .redo{margin-top:14px;padding-top:12px}
'''
s = one(s, '</style>\n</head><body>', CSS + '</style>\n</head><body>')

def window(pid, sid):
    return '''      <div class="pw" id="%s">
        <div class="aiw">
          <div class="aiw-h"><u>A</u><b>AskAI</b><span>Free plan &middot; your personal account</span></div>
          <div class="aiw-b"><div class="aiw-l">Your message</div><div class="ptext" data-p></div></div>
          <div class="areply" data-r></div>
          <div class="aiw-f"><small data-tip>Tap a marked part to replace it. Tap again to put it back.</small><button type="button" class="sendb" data-send>Send <span>&rarr;</span></button></div>
        </div>
        <div class="side10" id="%s"></div>
      </div>''' % (pid, sid)

GATE = r'''<!-- ENTRANCE -->
  <!-- 0. A prompt with real work in it. -->
  <section class="gate step" id="gate" data-mood="rgba(78,124,168,.15)">
      <div class="tag">AI tools at work &middot; level 1, the parts are marked</div>
      <h1>You have 20 minutes and a page of notes from a client call.</h1>
      <p class="sub">An AI tool can turn them into a summary for your manager in seconds. This is the message you are about to send. Tap everything you would replace before it goes, then press Send.</p>
''' + window('pw1', 'side1') + r'''
      <div class="vnote">An invented example. AskAI, Halden Foods and Marta Kovacs are not real.</div>
      <div class="opts hid" id="g-opts"><button type="button" class="opt" id="g-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button><button type="button" class="opt" id="g-no" tabindex="-1"><span class="mk"></span></button></div>
      <div class="pay" id="g-pay">
        <span class="vt" id="g-vt">What went with the message</span>
        <p class="fb"></p>
        <div class="cue"><i>&darr;</i> Keep going</div>
      </div>
  </section>

'''
s = cut(s, '<!-- ENTRANCE -->', '<!-- 2: hers', GATE)

s = one(s, 'I am Edda. You answer each question first, and then I show you what the same situation led to at a real American company.',
        'I am Edda. You have just sent a message with real work in it to an AI tool. On the next pages I tell you about engineers at a real company who did the same on an ordinary working day: what they pasted, and what their company did when it found out.')

STEPS = r'''<!-- 1 -->
  <section class="scene step two edda" data-stage="Which tool" data-mood="rgba(78,124,168,.17)">
    <div class="dec" data-k="s1" data-poll="1">
      <div class="colq">
        <div class="beat"><i></i><span class="bk">Your own tool</span></div>
        <p class="lede">What happens to a message depends on the tool it goes to.</p>
        <p class="sit">Think of the last time you pasted work text into an AI tool.</p>
        <p class="q">Which tool was it?</p>
        <div class="pollnote">No right answer &middot; whichever is true for you</div>
        <div class="opts">
        <button class="opt" data-c="approved"><span class="mk"></span>The AI tool my company provides or has approved</button>
        <button class="opt" data-c="free"><span class="mk"></span>A free AI tool, signed in with my own account</button>
        <button class="opt" data-c="builtin"><span class="mk"></span>An AI helper built into a browser or another app</button>
        <button class="opt" data-c="never"><span class="mk"></span>I have never pasted work text into an AI tool</button>
      </div>
      </div>
      <div class="cola">
        <div class="qv vcard" aria-hidden="true">
          <svg viewBox="0 0 300 150" role="presentation">
            <rect x="20" y="14" width="260" height="122" rx="12" fill="#FCFCFB" stroke="#C8CEC9"/>
            <rect x="36" y="30" width="26" height="26" rx="8" fill="#6B5BD6"/>
            <rect x="72" y="38" width="90" height="9" rx="4" fill="#26323A"/>
            <rect x="36" y="70" width="228" height="34" rx="10" fill="#F1F4F5" stroke="#C8CEC9"/>
            <rect x="48" y="83" width="120" height="8" rx="4" fill="#9AA7AE"/>
            <rect x="214" y="78" width="40" height="18" rx="9" fill="#1F6A41"/>
            <text x="150" y="126" text-anchor="middle" font-size="11" fill="#7A878E">Who runs this, and what do they keep?</text>
          </svg>
          <div class="vcap">The box you paste into</div>
        </div>
      </div>
      <div class="pay">
        <span class="vt note">What that means for you</span>
        <p class="mine" id="s1-mine"></p>
      </div>
    </div>
  </section>

  <!-- 3. A second message, with a customer's personal data in it. -->
  <section class="scene step two brd" data-stage="A customer's email" data-mood="rgba(237,239,236,.05)">
    <div class="dec" data-k="p2" data-noconf="1">
        <div class="beat"><i></i><span class="bk">Level 2 &middot; nothing is marked</span></div>
        <p class="lede">The next message has a customer in it, and this time nothing is marked.</p>
        <p class="q">You want the tool to draft a reply to a complaint, so you paste the customer's email. Every part of the message can be tapped. Decide for yourself which parts the tool does not need, replace them, then press Send.</p>
''' + window('pw2', 'side2') + r'''
        <div class="vnote">An invented example. Elif Demir and her order are not real.</div>
        <div class="opts hid"><button type="button" class="opt" id="p2-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button><button type="button" class="opt" id="p2-no" tabindex="-1"><span class="mk"></span></button></div>
        <div class="pay">
          <span class="vt" id="p2-vt">What went with the message</span>
          <p class="fb"></p>
        </div>
    </div>
  </section>

  <section class="recap step" data-mood="rgba(52,183,125,.14)">
    <div class="yours" id="yours" hidden>
      <div class="yh">Before you paste work into an AI tool</div>
      <div class="yrow" id="y-p1"><span class="yl">The notes from the client call</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-tool"><span class="yl">The tool you use</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-p2"><span class="yl">The customer's email</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-do"><span class="yl">Next time</span><span class="yv">&mdash;</span></div>
    </div>

    <div class="redo">
      <button type="button" class="again" id="restart">Start again from the top</button>
      <p class="redot">Everything opens again and your answers are cleared.</p>
    </div>
  </section>
'''
s = cut(s, '<!-- 1 -->', '</main>', STEPS)

s = one(s, 'var EXP={ work:"unknown", dwell:null, plan:{} };',
        'var EXP={ work:"unknown", dwell:null, plan:{}, p1:null, p2:null, tool:null };\n  window.__eddaAsked=true;')

READ = r'''function readPoll(k,label,opt){
    var c=opt && opt.dataset ? opt.dataset.c : null;
    if(k==="s1"){
      EXP.tool=c||"free";
      var SAID={
        approved:["held","You said the tool your company approved. <b>Then your company has an agreement about what happens to the text.</b> Passwords and details of people’s health or pay still stay out of it, because no task needs them."],
        free:["open","You said a free tool on your own account. <b>Your company has no agreement with it.</b> Depending on its settings, what you paste can be kept and used to improve the tool, and your employer cannot ask for it back."],
        builtin:["unsure","You said a helper built into a browser or another app. <b>It may be able to read the whole page you have open, not only what you paste.</b> Find out who provides it, and whether your company has approved it."],
        never:["held","You said never. <b>The same applies to online translators, grammar checkers and file converters.</b> They are also somebody else’s computers, and what you paste goes there."]
      };
      var m=document.getElementById("s1-mine"), v=SAID[EXP.tool];
      if(m && v){ m.innerHTML=v[1]; m.dataset.state=v[0]; }
    }
  }
  '''
s = cut(s, 'function readPoll(k,label){', 'window.__expo=EXP;', READ)
s = one(s, 'readPoll(dec.dataset.k, (opt.textContent||"").replace(/[\\u2713\\u2715]/g,"").trim());',
        'readPoll(dec.dataset.k, (opt.textContent||"").replace(/[\\u2713\\u2715]/g,"").trim(), opt);')

YOURS = r'''window.__showYours=function(){
    var box=document.getElementById("yours"); if(!box) return;
    box.hidden=false;
    function row(id,state,text){
      var r=document.getElementById(id); if(!r) return;
      r.className="yrow"+(state?" "+state:"");
      r.querySelector(".yv").textContent=text; r.hidden=false;
    }
    function list(a){ return a.length<2 ? a.join("") : a.slice(0,-1).join(", ")+" and "+a[a.length-1]; }
    var a=EXP.p1||{left:[]}, b=EXP.p2||{left:[]}, t=EXP.tool||"free";
    var pw=a.left.indexOf("a login and password")>=0;
    function cnt(n,what){ return n===1 ? "1 "+what : n+" "+what+"s"; }
    row("y-p1", a.left.length?"open":"held", a.left.length ? "Sent with "+cnt(a.left.length,"confidential detail")+" still in it"+(pw?", including a login and password.":".") : "Sent with every name, number and password replaced.");
    row("y-tool", t==="free"?"open":t==="builtin"?"unsure":"held",
      t==="approved" ? "The one your company approved. Work text belongs there, and nowhere else." :
      t==="free" ? "A free tool on your own account. Your company has no agreement with it." :
      t==="builtin" ? "A helper built into a browser or app. Find out who provides it." :
      "You do not paste work text into AI tools. The same care applies to translators and converters.");
    row("y-p2", b.left.length?"open":"held", b.left.length ? "Sent with "+cnt(b.left.length,"personal detail")+" of the customer still in it." : "Sent without anything that identifies the customer.");
    row("y-do","", (pw ? "A password that was pasted anywhere gets changed the same day. " : "")
      + "Replace names, numbers, personal details and passwords before you send, and put them back yourself in the answer.");
    box.classList.remove("said"); void box.offsetWidth; box.classList.add("said");
  };
  '''
s = cut(s, 'window.__showYours=function(){', 'var tpl=document.getElementById("bldg-tpl")', YOURS)

TALE = r'''var TALE={
   /* She does not name the year. Facts: FACT-CHECK, Samsung rows. */
   2:{w:"The same paste, at a real company",
      c:["What did they paste?","What did the company do?"],
      p:["<b>Samsung</b> allowed the engineers in its chip division to use ChatGPT at work, and warned them to keep internal information out of it.",
         "Within 20 days, three of them had pasted company secrets into it. One pasted source code to find a bug, one pasted code to make it run faster, and one pasted the record of a meeting to get the minutes written.",
         "Samsung first limited how much could be typed into one question. A few weeks later it banned such tools on company computers and phones, and told staff that what had already been sent was hard to get back or delete."]},
   4:{w:"Where to start today",
      c:[],
      get p(){
        var e=window.__expo||{}, t=e.tool;
        return [ t==="approved" ? "You already use the tool your company approved. Keep replacing names and passwords there too: an agreement covers the company’s text, and no task needs a colleague’s health or a login."
               : t==="never" ? "If you start using an AI tool for work, ask first which one your company has approved, and use only that one for work text."
               : "Start by asking your manager or IT which AI tool your company has approved, and move your work text there.",
                 "One rule holds in every tool: a password or an access key never goes into a message." ];
      }}
  };
  '''
s = cut(s, 'var TALE={', 'var introSlot=', TALE)

PROMPTS = r'''var PROMPTS=[
   "Has this happened at a real company?",
   "Which tool did your message go to?",
   "Now a message with a customer in it",
   "See your summary"
  ];
  '''
s = cut(s, 'var PROMPTS=[', 'function show(i){', PROMPTS)
s = one(s, '{sel:"#g-opts", side:"side", t:"Pick one. The page then shows what actually happens"}',
        '{sel:"#no-such-thing", side:"up", t:""}')

GJS = r'''<script>
/* Course 10: what is safe to paste. */
(function(){
  if(window.__SHELL) return;
  var E=window.__expo||{};
  function esc(t){ return String(t).replace(/&/g,"&amp;").replace(/</g,"&lt;"); }
  function join(a){ return a.length<2 ? a.join("") : a.slice(0,-1).join(", ")+" and "+a[a.length-1]; }

  /* One message. Parts in {curly} are the ones the reader can replace.
     s:1 means the part should not be sent as it is. */
  function prompt(cfg){
    var root=document.getElementById(cfg.root); if(!root) return;
    var holder=root.closest(".gate,.dec"), text=root.querySelector("[data-p]"), reply=root.querySelector("[data-r]"), side=document.getElementById(cfg.side);
    var P=cfg.parts, off={};
    if(cfg.plain){ root.classList.add("plain"); var tip=root.querySelector("[data-tip]"); if(tip) tip.textContent="Tap any part of the message to replace it. Tap again to put it back."; }
    function isOff(k){ return !!off[k]; }
    function val(k){ return off[k] ? P[k].sub : P[k].t; }
    function draw(){
      text.innerHTML=cfg.text.replace(/\{(\w+)\}/g,function(m,k){
        return '<span class="ch'+(off[k]?" off":"")+'" data-k="'+k+'" role="button" tabindex="0">'+esc(val(k))+'</span>'; });
      var n=Object.keys(off).filter(function(k){ return off[k]; }).length;
      if(!holder.classList.contains("done"))
        side.innerHTML='<div class="side10-h">'+(cfg.plain?"Level 2 \u00B7 you decide":"Level 1 \u00B7 the parts are marked")+'</div><p>'+cfg.hint+'</p><div class="cnt"><b>'+n+'</b>replaced so far</div>';
    }
    function tap(e){
      var c=e.target.closest(".ch"); if(!c || root.classList.contains("locked")) return;
      if(e.type==="keydown" && e.key!=="Enter" && e.key!==" ") return;
      e.preventDefault(); off[c.dataset.k]=!off[c.dataset.k]; draw();
    }
    text.addEventListener("click",tap); text.addEventListener("keydown",tap);
    root.querySelector("[data-send]").addEventListener("click",function(){
      if(root.classList.contains("locked")) return;
      root.classList.add("locked");
      var left=Object.keys(P).filter(function(k){ return P[k].s && !off[k]; });
      var extra=Object.keys(P).filter(function(k){ return !P[k].s && off[k]; });
      text.querySelectorAll(".ch").forEach(function(c){ if(left.indexOf(c.dataset.k)>=0) c.classList.add("left"); });
      reply.innerHTML="<b>AskAI</b>"+cfg.reply(val,isOff);
      text.querySelectorAll(".ch").forEach(function(c){ if(extra.indexOf(c.dataset.k)>=0 && P[c.dataset.k].keep) c.classList.add("need"); });
      var h='<div class="side10-h">'+(left.length?"What went to AskAI with this message":"Nothing confidential went with it")+'</div><ul class="wl">';
      left.forEach(function(k){ h+="<li><b>"+P[k].name+".</b> "+P[k].why+"</li>"; });
      if(!left.length) h+='<li class="ok">'+cfg.clean+'</li>';
      extra.slice(0,2).forEach(function(k){ h+='<li class="nb">You replaced \u201C'+esc(P[k].t.replace(/[\u201C\u201D]/g,""))+'\u201D. '+(P[k].keep || ("It could stay: "+P[k].why))+'</li>'; });
      if(extra.length>2) h+='<li class="nb">And '+(extra.length-2)+' more, marked in yellow in the message.</li>';
      side.innerHTML=h+"</ul>";
      E[cfg.key]={left:left.map(function(k){ return P[k].short; })};
      var hid=document.getElementById(left.length?cfg.no:cfg.ok); hid.dataset.fb=cfg.fb(left.map(function(k){ return P[k].short; }), left, extra); hid.click();
      var vt=document.getElementById(cfg.vt); if(vt){ vt.textContent=left.length?"What went with the message":"What you kept back"; vt.classList.remove("miss"); }
    });
    draw();
  }

  prompt({ root:"pw1", side:"side1", key:"p1", ok:"g-ok", no:"g-no", vt:"g-vt",
    hint:"The marked parts are the ones you can replace with a placeholder. The tool still writes the summary, and you put the real names and numbers back afterwards.",
    text:"Summarise these notes for my manager in three bullet points. Call with {client} {day}. They accept the new price of {price} and want to sign before {launch}. {marta} is {sick}, so a colleague takes over the account. Their system login for the handover is {cred}. Next call {next}. Keep it {tone}.",
    parts:{
      client:{t:"Halden Foods", sub:"[Client]", s:1, name:"The client’s name", short:"the client’s name", why:"With the price and the date next to it, it shows who your company works with and on what terms."},
      day:{t:"on Tuesday", sub:"[day]", why:"a weekday identifies nobody."},
      price:{t:"€1.24 million a year", sub:"[price]", s:1, name:"The contract price", short:"the contract price", why:"A competitor would pay to know it."},
      launch:{t:"their product launch on 3 March, which is not public yet", sub:"[a date]", s:1, name:"The client’s launch date", short:"the client’s unannounced launch date", why:"It is the client’s secret, and they trusted your company with it."},
      marta:{t:"Marta Kovacs", sub:"[Colleague A]", s:1, name:"A colleague’s full name", short:"a colleague’s name", why:"She did not agree to be in somebody else’s system."},
      sick:{t:"on sick leave until April", sub:"away", s:1, name:"A colleague’s health", short:"a colleague’s sick leave", why:"Health is the kind of personal detail that privacy law protects most strictly."},
      cred:{t:"halden_admin / Spring2026!", sub:"[removed]", s:1, name:"A login and password", short:"a login and password", why:"Change it today. A password that has been pasted anywhere is no longer a secret."},
      next:{t:"on Friday at 10:00", sub:"[time]", why:"a meeting time identifies nobody."},
      tone:{t:"neutral and short", sub:"[tone]", why:"it is an instruction to the tool, and it needs it."}
    },
    reply:function(v){ return "<ul><li>"+esc(v("client"))+" accepts the new price of "+esc(v("price"))+" and wants to sign before "+esc(v("launch"))+".</li><li>"+esc(v("marta"))+" is "+esc(v("sick"))+"; a colleague takes over the account.</li><li>Next call "+esc(v("next"))+".</li></ul>"; },
    clean:"The summary is just as usable. You put the names and numbers back yourself when you paste it into your email.",
    fb:function(shorts,left){
      if(!left.length) return "You sent the task and kept the facts. The tool wrote the same summary with placeholders in it, and filling them back in takes you a minute.";
      return "The tool wrote the summary, and it would have written the same one with placeholders. It is a free tool and you are signed in with your own account, so your company has no say in what happens to "+(left.length===1?"the detail":"the "+left.length+" details")+" listed on the right."+(left.indexOf("cred")>=0?" The password has to be changed today.":"");
    }
  });

  prompt({ root:"pw2", side:"side2", key:"p2", ok:"p2-ok", no:"p2-no", vt:"p2-vt", plain:true,
    hint:"For each part, ask one thing: can the tool write the reply without it? If it can, the part does not have to leave your company.",
    text:"{ask} {intro} {name} {mail} {what} {health} {post} {refund} {iban} {review} {addr} {order}",
    parts:{
      ask:{t:"Write a polite reply", sub:"[instruction]", keep:"The tool needs this: it is the task."},
      intro:{t:"to this customer email.", sub:"[\u2026]", keep:"The tool needs this: it says what the text below is."},
      name:{t:"From Elif Demir,", sub:"From [Customer],", s:1, name:"The customer\u2019s name", short:"the customer\u2019s name", why:"The tool can write to “[Customer]”, and you add her name before sending."},
      mail:{t:"elif.demir@mailbox.example.", sub:"[email].", s:1, name:"Her email address", short:"her email address", why:"You send the reply, not the tool, so it never uses the address."},
      what:{t:"\u201CThe blender I ordered arrived broken.", sub:"\u201C[what happened]", keep:"The tool needs this to know what the reply is about."},
      health:{t:"I have a heart condition and", sub:"I", s:1, name:"Her health", short:"her heart condition", why:"“I cannot keep going to the post office” says enough for the reply."},
      post:{t:"cannot keep going to the post office.", sub:"[\u2026]", keep:"The tool needs this: it is why she should not have to send the blender back."},
      refund:{t:"Please refund the money", sub:"[her request]", keep:"The tool needs this: it is what she asks for."},
      iban:{t:"to my account GB29 TEST 6016 1331 9268 19,", sub:"to my account [account],", s:1, name:"Her bank account number", short:"her bank account number", why:"The refund is made in your payment system, not in the reply."},
      review:{t:"or I will leave a review.\u201D", sub:"[\u2026]\u201D", keep:"It could stay: it identifies nobody."},
      addr:{t:"Her delivery address is 12 Harbour Street, Leith.", sub:"[address removed]", s:1, name:"Her home address", short:"her home address", why:"The reply does not depend on where she lives."},
      order:{t:"Order number 48213.", sub:"[order]", keep:"It could stay: it means something only inside your company’s system."}
    },
    reply:function(v,off){
      return "Dear "+(off("name")?"[Customer]":"Elif Demir")+", "
        +(off("what") ? "I am sorry about the problem with your order." : "I am sorry that your blender arrived broken"+(off("post")?".":", and that getting to the post office is difficult for you."))
        +(off("refund") ? " Please tell us how we can put this right." : " We will refund you in full within three working days"+(off("post")?".":", and you do not need to send anything back."));
    },
    clean:"The draft reads the same. You add her name when you paste it into your reply.",
    fb:function(shorts,left,extra){
      var need=(extra||[]).filter(function(k){ return ["what","post","refund","ask","intro"].indexOf(k)>=0; }).length;
      var tail = need ? " You also took out "+(need===1?"one part":need+" parts")+" that the tool needed, so the draft came out weaker." : "";
      if(!left.length) return "The tool got the complaint and the tone, and nothing that identifies the customer. She gave her details to your company, and they stayed there."+tail;
      return "The draft would have been the same without "+(left.length===1?"the detail":"the "+left.length+" details")+" listed on the right. The customer gave them to your company to get a refund, and nobody asked her whether an AI tool may have them."+tail;
    }
  });
})();
</script>
</body></html>'''
assert s.rstrip().endswith('</body></html>')
s = s.rstrip()[:-len('</body></html>')] + GJS + '\n'
open(REPO + OUT, 'w').write(s)
print('written', OUT, len(s))
import subprocess; subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'covers.py'), REPO + OUT], check=True)
