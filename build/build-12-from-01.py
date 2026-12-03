#!/usr/bin/env python3
"""Builds course 12 (who can open your link) from the course 1 file.

  0. One shared link followed along a track for a year: the reader sets what,
     who and until when, then five stops show who can open it. Two stops ask
     for a decision (a client who cannot sign in, an assistant who asks for
     access).
  (The file is a price offer for a client's buyer: she forwards it to a
     competing supplier, and a year later she works somewhere else.)
  1. The same track for the real Microsoft link (38 TB, found by Wiz), with
     one decision: extend the end date or make a new, narrower link.
  2. A summary made of what the reader did. No narrator in this course.
The companies and the people in part 0 are invented. The case is real (FACT-CHECK).
"""
import sys, os
REPO = '/home/claude/defencelab-interactive/practical-cybersecurity-for-the-modern-workplace/'
OUT = sys.argv[1] if len(sys.argv) > 1 else 'preview/12-file-sharing.html'
s = open(REPO + 'courses/01-security-basics.html').read()

def cut(s, a, b, new):
    assert s.count(a) == 1, a
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]

def one(s, a, b):
    assert s.count(a) == 1, (a, s.count(a))
    return s.replace(a, b)

TITLE = 'Sharing Files: Who Can Open Your Link'
s = one(s, '<title>Defence Lab &middot; Two-Step Login: Why a Password Alone Is Not Enough</title>',
        '<title>Defence Lab &middot; ' + TITLE + '</title>')
if OUT.startswith('preview/'):
    s = s.replace('href="../preview/icons/edda-', 'href="icons/edda-')
s = one(s, '<h2 class="rt">How a breach unfolds</h2>', '<h2 class="rt">One link, one year</h2>')
s = cut(s, '<p class="rd">', '</p>',
        '<p class="rd">You share one price offer and follow the link for a year. Three settings decide who can open it at each point.')

CSS = r'''/* ===== shared with course 10: window, side panel, recap ===== */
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
/* ===== course 12: a link followed along a track ===== */
.t12{width:100%;display:grid;gap:16px}
.t12-track{list-style:none;margin:0;padding:0;display:grid;grid-auto-flow:column;grid-auto-columns:1fr;position:relative}
.t12-track::before{content:"";position:absolute;left:0;right:0;top:9px;height:2px;background:var(--ln)}
.t12-track li{position:relative;display:grid;justify-items:start;gap:5px;padding-right:10px;opacity:.5;transition:opacity .3s}
.t12-track li i{width:20px;height:20px;border-radius:50%;background:#1E2A30;border:2px solid var(--ln);position:relative;z-index:1;transition:all .3s}
.t12-track li b{font-size:14px;color:var(--tw);font-weight:600;line-height:1.2}
.t12-track li span{font-size:12px;color:var(--tf);line-height:1.25}
.t12-track li.on,.t12-track li.past{opacity:1}
.t12-track li.on i{border-color:var(--g);background:var(--g);box-shadow:0 0 0 6px rgba(52,183,125,.2)}
.t12-track li.past i{background:#3A474E;border-color:#5C6B73}
.t12-track li.past.bad i{background:#D2493F;border-color:#D2493F}
.t12-track li.past.ok i{background:#2C8F63;border-color:#2C8F63}
.t12-stage{display:grid;gap:14px}
@media(min-width:900px){ .t12-stage{grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:22px;align-items:start} }
.t12-ev{background:#fff;color:#1B2428;border-radius:14px;box-shadow:0 12px 26px rgba(0,0,0,.34);padding:16px 18px;display:grid;gap:10px;min-width:0}
.t12-ev h4{font-family:var(--mono);font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;color:#51616A;margin:0;font-weight:500}
.t12-ev p{font-size:16px;line-height:1.45;margin:0;text-wrap:pretty}
.t12-ev p.res{border-left:3px solid #B9C5CB;padding-left:10px;color:#26323A}
.t12-ev p.res.bad{border-left-color:#D2493F;color:#7E241D}
.t12-ev p.res.good{border-left-color:#2C8F63;color:#1D5A40}
.t12-msg{background:#EEF2F4;border-radius:12px 12px 12px 3px;padding:9px 12px;font-size:15px;line-height:1.4}
.t12-msg b{display:block;font-size:12.5px;color:#51616A;margin-bottom:2px}
.t12-grp{display:grid;gap:5px}
.t12-grp>span{font-size:12.5px;color:#51616A;font-weight:600}
.t12-grp>span em{font-style:normal;font-weight:400;color:#7A878E}
.t12-seg{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.t12-seg button,.t12-ch button{appearance:none;font:inherit;font-size:14.5px;line-height:1.3;text-align:left;color:#1B2428;background:#F4F6F7;border:1.5px solid #C9D3D8;border-radius:10px;padding:8px 12px;cursor:pointer}
.t12-seg button:hover,.t12-ch button:hover{border-color:#51616A}
.t12-seg button.on{background:#E3F3EA;border-color:#2C8F63;box-shadow:inset 0 0 0 1px #2C8F63}
.t12-ch{display:grid;gap:8px}
@media(min-width:700px){ .t12-ch{grid-template-columns:1fr 1fr} }
.t12-go{appearance:none;justify-self:start;font:inherit;font-size:15px;font-weight:600;color:#fff;background:#1D7044;border:0;border-radius:24px;padding:9px 20px;cursor:pointer}
.t12-go:disabled{opacity:.4;cursor:default}
.t12-go.alt{background:none;color:#1D7044;border:1.5px solid #1D7044}
.t12-who{background:rgba(237,239,236,.06);border:1px solid var(--ln);border-radius:14px;padding:14px 16px;display:grid;gap:9px;min-width:0}
.t12-who h4{font-family:var(--mono);font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--gd);margin:0;font-weight:500}
.t12-who .set{display:grid;gap:3px;font-size:14px;color:var(--tm);border-bottom:1px solid var(--ln);padding-bottom:9px}
.t12-who .set b{color:var(--tw);font-weight:600}
.t12-who .set em{font-style:normal;color:var(--tf)}
.t12-p{display:grid;grid-template-columns:auto 1fr auto;gap:10px;align-items:center;font-size:14.5px;color:var(--tm)}
.t12-p u{text-decoration:none;width:28px;height:28px;border-radius:50%;background:#3A474E;color:#C9D3D8;font-size:11px;font-weight:700;display:grid;place-items:center}
.t12-p b{color:var(--tw);font-weight:600;display:block;line-height:1.2}
.t12-p small{font-size:12px;color:var(--tf)}
.t12-p em{font-style:normal;font-size:12px;font-weight:600;border-radius:12px;padding:3px 10px;background:rgba(237,239,236,.08);color:var(--tf);white-space:nowrap}
.t12-p.can em{background:rgba(52,183,125,.2);color:#9FE0BF}
.t12-p.can.bad em{background:rgba(210,73,63,.25);color:#F2B8B3}
.t12-p.can.bad u{background:#D2493F;color:#fff}
.t12-p.can u{background:#2C8F63;color:#fff}
.t12-who .none{font-size:14px;color:var(--tf)}
html.staged .t12{gap:12px}
html.staged .t12-ev{padding:12px 16px;gap:8px}
html.staged .t12-ev p{font-size:14.5px;line-height:1.4}
html.staged .t12-seg button,html.staged .t12-ch button{font-size:13.5px;padding:6px 11px}
html.staged .t12-msg{font-size:14px}
html.staged .t12-who{padding:11px 14px;gap:7px}
html.staged .t12-p{font-size:13.5px}
html.staged .t12-p u{width:24px;height:24px;font-size:10px}
html.staged .t12-p b{display:inline}
html.staged .t12-p small::before{content:" \00B7  "}
html.staged .t12-p em{padding:2px 9px}
html.staged #gate h1{font-size:30px;margin-bottom:8px}
html.staged #gate .sub{margin-bottom:12px}
html.staged .t12-who .set{font-size:13px}
html.staged .t12-track li b{font-size:13px}
html.staged #gate.done h1,html.staged #gate.done .vnote,html.staged .dec.done .vnote{display:none}
html.staged .recap .yrow .yv{font-size:15px;line-height:1.38}
'''
s = one(s, '</style>\n</head><body>', CSS + '</style>\n</head><body>')

BODY = r'''<!-- ENTRANCE -->
  <section class="gate step" id="gate" data-mood="rgba(52,140,96,.15)">
      <div class="tag">Sharing files &middot; one link, followed for a year</div>
      <h1>You share one price offer. Then you follow the link for a year.</h1>
      <p class="sub">Your price offer has to go to Sarah Blake, who buys for Avery Hotels. She needs to read it until she decides, by 30 April.</p>
      <div class="t12" id="sim">
        <ol class="t12-track" data-track></ol>
        <div class="t12-stage"><div class="t12-ev" data-ev></div><div class="t12-who" data-who></div></div>
      </div>
      <div class="vnote">An invented example. The companies and the people are not real.</div>
      <div class="opts hid" id="g-opts"><button type="button" class="opt" id="g-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button><button type="button" class="opt" id="g-no" tabindex="-1"><span class="mk"></span></button></div>
      <div class="pay" id="g-pay">
        <span class="vt" id="g-vt">The link after a year</span>
        <p class="fb"></p>
        <div class="cue"><i>&darr;</i> Keep going</div>
      </div>
  </section>

  <section class="scene step two brd" data-stage="A real case" data-mood="rgba(224,87,79,.10)">
    <div class="dec" data-k="ms" data-noconf="1">
        <div class="beat"><i></i><span class="bk">A real case</span></div>
        <p class="lede">The same three settings, on a link made at Microsoft.</p>
        <p class="q">A research team at Microsoft published AI models for anyone to download, and put a link to them on a public website. Follow that link.</p>
        <div class="t12" id="ms1">
          <ol class="t12-track" data-track></ol>
          <div class="t12-stage"><div class="t12-ev" data-ev></div><div class="t12-who" data-who></div></div>
        </div>
        <div class="opts hid"><button type="button" class="opt" id="ms-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button><button type="button" class="opt" id="ms-no" tabindex="-1"><span class="mk"></span></button></div>
        <div class="pay">
          <span class="vt" id="ms-vt">Why nobody noticed</span>
          <p class="fb"></p>
        </div>
    </div>
  </section>

  <section class="recap step" data-mood="rgba(52,183,125,.14)">
    <div class="yours" id="yours" hidden>
      <div class="yh">Before you share a link</div>
      <div class="yrow" id="y-sim"><span class="yl">Your link after a year</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-ms"><span class="yl">The link at Microsoft</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-do"><span class="yl">Three settings</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-lim"><span class="yl">What the settings cannot do</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-own"><span class="yl">One thing to do today</span><span class="yv">&mdash;</span></div>
    </div>

    <div class="redo">
      <button type="button" class="again" id="restart">Start again from the top</button>
      <p class="redot">Everything opens again and your answers are cleared.</p>
    </div>
  </section>
'''
s = cut(s, '<!-- ENTRANCE -->', '</main>', BODY)

s = one(s, 'var EXP={ work:"unknown", dwell:null, plan:{} };',
        'var EXP={ work:"unknown", dwell:null, plan:{}, sim:null, ms:null };\n  window.__eddaAsked=true;')

YOURS = r'''window.__showYours=function(){
    var box=document.getElementById("yours"); if(!box) return;
    box.hidden=false;
    function row(id,state,text){
      var r=document.getElementById(id); if(!r) return;
      r.className="yrow"+(state?" "+state:"");
      r.querySelector(".yv").textContent=text; r.hidden=false;
    }
    var a=EXP.sim||{bad:[],still:false}, m=EXP.ms||{c:"extend"};
    row("y-sim", a.bad.length?"open":(a.still?"unsure":"held"),
      a.bad.length ? a.bad.join(" ") : (a.still ? "Nobody opened it who should not. The access has no end date, so it stays until you remove it." : "Nobody opened it who should not, and the end date closed the link."));
    row("y-ms", m.c==="new"?"held":"unsure", m.c==="new" ? "You chose a new link for one folder. The team moved the end date by 30 years." : "You moved the end date, as the team did. Theirs moved by 30 years.");
    row("y-do","", "Share the file, not its folder. Name the people. Set an end date, or remove the access when the work is done.");
    row("y-lim","", "Someone who can open a file can still save a copy and send it on.");
    row("y-own","", "Open Share on a file you sent months ago and see who still has access.");
    box.classList.remove("said"); void box.offsetWidth; box.classList.add("said");
  };
  '''
s = cut(s, 'window.__showYours=function(){', 'var tpl=document.getElementById("bldg-tpl")', YOURS)
s = cut(s, 'var TALE={', 'var introSlot=', 'var TALE={};\n  ')
PROMPTS = r'''var PROMPTS=[
   "Has a link like this gone wrong for real?",
   "See your summary"
  ];
  '''
s = cut(s, 'var PROMPTS=[', 'function show(i){', PROMPTS)
s = one(s, '{sel:"#g-opts", side:"side", t:"Pick one. The page then shows what actually happens"}',
        '{sel:"#no-such-thing", side:"up", t:""}')

GJS = r'''<script>
/* Course 12: who can open your link. */
(function(){
  if(window.__SHELL) return;
  var E=window.__expo||{};
  function $(id){ return document.getElementById(id); }
  function finish(ok,no,vt,clean,fb,label){
    var hid=$(clean?ok:no); hid.dataset.fb=fb; hid.click();
    var v=$(vt); if(v){ v.textContent=label; v.classList.remove("miss"); }
  }
  function track(el,stops,cur,marks){
    el.innerHTML=stops.map(function(s,i){ return '<li class="'+(i===cur?"on":i<cur?"past "+(marks[i]||""):"")+'"><i></i><b>'+s[0]+"</b><span>"+s[1]+"</span></li>"; }).join("");
  }
  function person(ini,name,role,can,bad){
    return '<div class="t12-p'+(can?" can":"")+(can&&bad?" bad":"")+'"><u>'+ini+"</u><span><b>"+name+"</b><small>"+role+"</small></span><em>"+(can?"can open it":"cannot")+"</em></div>";
  }

  /* ---------- 0: your link ---------- */
  (function(){
    var root=$("sim"); if(!root) return;
    var tr=root.querySelector("[data-track]"), ev=root.querySelector("[data-ev]"), who=root.querySelector("[data-who]");
    var STOPS=[["Today","You share the offer"],["Next morning","Sarah opens it"],["A week later","She forwards your email"],["Three months later","New files in the folder"],["A year later","Sarah has changed jobs"]];
    var st, cur, marks, sub, finished=false;
    function reset(){ st={what:null,who:null,until:null,paul:false,changed:false}; cur=0; marks=[]; sub=null; }
    function expired(){ return st.until==="date" && cur>=3; }
    function things(){ return st.what==="folder" ? (cur>=3?"the folder, now 8 files":"the folder, 6 files") : "the offer"; }
    function drawWho(){
      if(cur===0){ who.innerHTML='<h4>Who can open it</h4><p class="none">Nobody outside your company yet.</p>'; return; }
      var ex=expired(), any=st.who==="any";
      var h='<h4>Your Share window says</h4><div class="set"><span><b>'+(st.what==="folder"?"Folder: Avery offer":"File: Offer for Avery Hotels.pdf")+'</b></span><span>'+(any?"Anyone who has the link":"Sarah Blake"+(st.paul?", Paul Grant":""))+'</span><em>'+(st.until==="date"?(ex?"Ended on 30 April":"Ends on 30 April"):"No end date")+"</em></div><h4>Who can really open "+(st.what==="folder"?"the folder":"it")+" now</h4>";
      if(cur<4) h+=person("SB","Sarah Blake","buyer at Avery Hotels",!ex,false);
      else h+=person("SB","Sarah Blake","now at another company",!ex&&any,true);
      if(cur>=2){
        var seen=cur>2||sub==="done"||any;
        h+=person("PG","Paul Grant","finance at Avery Hotels",!ex&&seen&&(any||st.paul),false);
        h+=person("?","Another supplier","your competitor",!ex&&seen&&any,true);
      }
      who.innerHTML=h;
    }
    function nextBtn(label){ return '<button type="button" class="t12-go" data-next>'+label+" →</button>"; }
    var NEXT=["","A week later","Three months later","A year later","See the result"];
    function draw(){
      track(tr,STOPS,cur,marks);
      var h="<h4>"+STOPS[cur][0]+"</h4>";
      if(cur===0){
        function grp(k,label,o,note){ return '<div class="t12-grp"><span>'+label+(note?" <em>"+note+"</em>":"")+'</span><div class="t12-seg">'+o.map(function(x){ return '<button type="button" data-set="'+k+":"+x[0]+'"'+(st[k]===x[0]?' class="on"':"")+">"+x[1]+"</button>"; }).join("")+"</div></div>"; }
        h+=grp("what","What you share",[["file","Only the offer"],["folder","The folder “Avery offer”, 6 files"]])
          +grp("who","Who can open the link",[["any","Anyone who has the link"],["named","Only Sarah, after she signs in"]])
          +grp("until","Until when",[["none","No end date"],["date","Until 30 April"]],"(where a service has no end date, you remove the access yourself on that day)")
          +'<button type="button" class="t12-go" data-share'+(st.what&&st.who&&st.until?"":" disabled")+">Share with Sarah →</button>";
      } else if(cur===1){
        if(st.who==="any" && !st.changed) h+="<p>Sarah opens the offer on her phone. Nothing asks her to sign in.</p>"+nextBtn(NEXT[1]);
        else if(!sub) h+='<div class="t12-msg"><b>Sarah Blake</b>I am on the train and it wants me to sign in. Could you just send an ordinary link?</div><div class="t12-ch"><button type="button" data-pick="loosen">Change it to “Anyone who has the link”</button><button type="button" data-pick="ask">Ask her to sign in with her work email</button></div>';
        else h+='<p class="res">'+(st.changed?"You change the setting, and Sarah opens the offer at once. From now on the link opens for anyone who has it.":"Sarah signs in ten minutes later and opens the offer.")+"</p>"+nextBtn(NEXT[1]);
      } else if(cur===2){
        h+="<p>Sarah forwards your email to Paul Grant in her finance team. She also forwards it to another supplier and asks him to beat your price.</p>";
        if(st.who==="any") h+='<p class="res bad">Both press the link, and it opens. Your competitor now reads your whole offer. Your Share window does not list either name.</p>'+nextBtn(NEXT[2]);
        else if(!sub) h+='<p class="res">Both press the link and see “You need access”. Paul sends you a request. The other supplier does not.</p><div class="t12-ch"><button type="button" data-pick="give">Give Paul access</button><button type="button" data-pick="keep">Leave it with Sarah only</button></div>';
        else h+='<p class="res good">'+(st.paul?"Paul is added by name.":"Sarah shows Paul the offer herself.")+" The other supplier cannot open the link. He knows only what Sarah chose to tell him.</p>"+nextBtn(NEXT[2]);
      } else if(cur===3){
        h+="<p>Avery Hotels signed with you in April. Today you save two new files into the folder Avery offer: your cost calculation, and the offer you are preparing for another hotel group.</p>";
        if(st.until==="date") h+='<p class="res good">The link stopped working on 30 April. Nobody outside your company can open the offer'+(st.what==="folder"?" or the folder":"")+".</p>";
        else if(st.what==="folder") h+='<p class="res bad">Everyone who can open the folder now sees both new files, your costs included. A shared folder also shares what is put into it later.</p>';
        else h+='<p class="res">You shared one file, so the new files reach nobody. The offer itself can still be opened: the link has no end date.</p>';
        h+=nextBtn(NEXT[3]);
      } else {
        h+="<p>Sarah left Avery Hotels in the summer and now buys for a different company. She kept your link in her own notes.</p>";
        if(st.until==="date") h+='<p class="res good">The link ended on 30 April. It opens nothing.</p>';
        else if(st.who==="any") h+='<p class="res bad">The link still opens '+things()+" for her, at her new company.</p>";
        else h+='<p class="res good">The link asks for her Avery Hotels sign-in, and that account was closed when she left. It opens nothing for her.</p>';
        h+= finished ? '<button type="button" class="t12-go alt" data-again>Run the year again with other settings</button>' : nextBtn(NEXT[4]);
      }
      ev.innerHTML=h; drawWho();
    }
    function mark(){
      var any=st.who==="any";
      if(cur===1) marks[1]=st.changed?"bad":"ok";
      if(cur===2) marks[2]=any?"bad":"ok";
      if(cur===3) marks[3]=(st.until!=="date" && st.what==="folder")?"bad":"ok";
    }
    function end(){
      var ex=st.until==="date", any=st.who==="any", bad=[];
      if(any) bad.push("A competing supplier read your offer.");
      if(!ex && st.what==="folder") bad.push("Your cost calculation and an offer for another client reached "+(any?"everyone who had the link":"Avery Hotels")+".");
      if(!ex && any) bad.push("A year later the link still worked for Sarah at her new company.");
      marks[4]=(!ex && any)?"bad":"ok";
      E.sim={bad:bad, still:!ex};
      finished=true; draw();
      var fb = bad.length ? bad.join(" ")+" Three settings decide this: share the file and not the folder, name the people, and set an end date or remove the access when the work is done."
        : ex ? "Nobody opened the offer who should not, and after 30 April the link opened nothing. The end date did that without you."
        : "Nobody opened the offer who should not. The access has no end date, so it stays until you remove it yourself.";
      finish("g-ok","g-no","g-vt",!bad.length,fb,"The link after a year");
    }
    root.addEventListener("click",function(e){
      var b=e.target.closest("button"); if(!b) return;
      if(b.dataset.set){ var p=b.dataset.set.split(":"); st[p[0]]=p[1]; draw(); return; }
      if(b.hasAttribute("data-share")){ cur=1; sub=null; draw(); return; }
      if(b.dataset.pick){
        if(b.dataset.pick==="loosen"){ st.who="any"; st.changed=true; }
        if(b.dataset.pick==="give") st.paul=true;
        sub="done"; draw(); return;
      }
      if(b.hasAttribute("data-next")){ mark(); if(cur===4){ end(); return; } cur++; sub=null; draw(); return; }
      if(b.hasAttribute("data-again")){ reset(); draw(); }
    });
    reset(); draw();
  })();

  /* ---------- 1: the link at Microsoft ---------- */
  (function(){
    var root=$("ms1"); if(!root) return;
    var tr=root.querySelector("[data-track]"), ev=root.querySelector("[data-ev]"), who=root.querySelector("[data-who]");
    var STOPS=[["Day one","The link is published"],["15 months later","The end date arrives"],["20 months after that","Outside researchers find it"],["Two days later","The link is switched off"]];
    var cur=0, choice=null, done=false;
    function draw(){
      track(tr,STOPS,cur,["bad","bad","bad"]);
      var h="<h4>"+STOPS[cur][0]+"</h4>";
      if(cur===0) h+="<p>The link was meant to open one folder with the models. It was made for the whole storage account instead, with the right to change and delete files, and with an end date 15 months away.</p>"+'<button type="button" class="t12-go" data-next>15 months later →</button>';
      else if(cur===1){
        h+="<p>The end date is here, and people still download the models through the link. What would you do?</p>";
        if(!choice) h+='<div class="t12-ch"><button type="button" data-c="extend">Move the end date further away</button><button type="button" data-c="new">Make a new link for the models folder only</button></div>';
        else h+='<p class="res bad">'+(choice==="new"?"A new link would have opened the models and nothing else. ":"")+"The team moved the end date. The new one was 30 years away.</p>"+'<button type="button" class="t12-go" data-next>20 months after that →</button>';
      }
      else if(cur===2) h+="<p>Researchers from a security company find the link on the public website. Besides the models it opens 38 terabytes of other data: backups of two employees’ computers with passwords and keys, and over 30,000 internal chat messages.</p>"+'<button type="button" class="t12-go" data-next>Two days later →</button>';
      else h+="<p>The researchers report it, and Microsoft switches the link off. It had worked for almost three years. Microsoft said that no customer data was in the account.</p>";
      ev.innerHTML=h;
      var until = cur===0 ? "Ends in 15 months" : (cur===1 && !choice) ? "Ends today" : cur<3 ? "Ends in 30 years" : "Switched off";
      who.innerHTML='<h4>What the link was set to</h4><div class="set"><span>What: <b>the whole storage account</b> <em>(meant: one folder)</em></span><span>Who: <b>anyone who has the link</b></span><span>Can: <b>read, change and delete</b> <em>(meant: read)</em></span><span>Until: <b>'+until+"</b></span></div>"
        +(cur>=2?'<h4>What it opened</h4>'+person("38","terabytes of data","beside the models",cur<3,true).replace("can open it","open").replace("cannot","closed"):'<p class="none">On the website it looks like any other download link.</p>');
    }
    root.addEventListener("click",function(e){
      var b=e.target.closest("button"); if(!b) return;
      if(b.dataset.c){ choice=b.dataset.c; draw(); return; }
      if(b.hasAttribute("data-next")){
        cur++; draw();
        if(cur===3 && !done){ done=true; E.ms={c:choice};
          finish("ms-ok","ms-no","ms-vt",choice==="new","For almost three years the link did what it was set to do: people pressed it and downloaded the models. Nothing failed, so nobody looked at what else it opened. A link that is about to end is the moment to make a new, narrower one.","Why nobody noticed"); }
      }
    });
    draw();
  })();
})();
</script>
</body></html>'''
assert s.rstrip().endswith('</body></html>')
s = s.rstrip()[:-len('</body></html>')] + GJS + '\n'
open(REPO + OUT, 'w').write(s)
print('written', OUT, len(s))
import subprocess; subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'covers.py'), REPO + OUT], check=True)
