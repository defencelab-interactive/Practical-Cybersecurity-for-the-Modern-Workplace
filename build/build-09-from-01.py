#!/usr/bin/env python3
"""Builds course 9 (a job offer that ends with a file, on a professional network)
from the course 1 file.

  0. A chat with a recruiter the reader has never met. The reader answers her
     the way they would; the course records where they stopped.
  1. Edda introduces herself (course 1's own page, one changed line).
  2. One question about the reader's own profile; Edda tells the CoinsPaid case.
  3. Three searches that check a recruiter, run by the reader.
  4. A summary made of the reader's answers; Edda says where to start.
The recruiter and her company are invented. The case is real (FACT-CHECK).
"""
import sys
REPO = '/home/claude/defencelab-interactive/practical-cybersecurity-for-the-modern-workplace/'
OUT = sys.argv[1] if len(sys.argv) > 1 else 'preview/09-online-presence.html'
s = open(REPO + 'courses/01-security-basics.html').read()

def cut(s, a, b, new):
    assert s.count(a) == 1, a
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]

def one(s, a, b):
    assert s.count(a) == 1, (a, s.count(a))
    return s.replace(a, b)

TITLE = 'Fake Job Offers: What to Ask a Recruiter Before Opening a File'
s = one(s, '<title>Defence Lab &middot; Two-Step Login: Why a Password Alone Is Not Enough</title>',
        '<title>Defence Lab &middot; ' + TITLE + '</title>')
if OUT.startswith('preview/'):
    s = s.replace('href="../preview/icons/edda-', 'href="icons/edda-')
s = one(s, '<h2 class="rt">How a breach unfolds</h2>', '<h2 class="rt">Fake job offers</h2>')
s = cut(s, '<p class="rd">', '</p>',
        '<p class="rd">A recruiter writes to you with a good offer. Where the conversation leads, and how to check her in three minutes.')

CSS = r'''
/* ===== course 9: a job offer that comes with a file ===== */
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
.vcap{font-size:12px;color:var(--tf);margin-top:8px;text-align:center}

/* the chat and her profile */
.talk{display:grid;gap:16px;width:100%;align-self:stretch}
.talk>*{min-width:0}
.rcol{display:flex;flex-direction:column;justify-content:center;min-width:0}
#gate{position:relative}
.introsay .intro2{margin-top:12px;font-size:.88em;color:var(--tn)}
.thk{display:flex;flex-direction:column;justify-content:flex-end;height:100%;min-height:120px}
/* the thoughts are a layer of their own, above the page, top right */
.thk-sky{position:absolute;right:-8px;top:120px;width:44%;z-index:6;pointer-events:none;display:flex;flex-direction:column;align-items:flex-end;gap:4px}
.tb{position:relative;max-width:430px;padding:34px 48px 38px;filter:drop-shadow(0 16px 28px rgba(0,0,0,.5));animation:tbIn .7s cubic-bezier(.2,.8,.3,1) both,tbBob 6s ease-in-out .7s infinite}
.tb:nth-child(2){margin-right:13%;animation-delay:0s,1.9s}
.tb svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.tb svg path{fill:#243642;stroke:rgba(237,239,236,.62);stroke-width:1.6;vector-effect:non-scaling-stroke}
.tb p{position:relative;margin:0;font-family:var(--disp,Georgia,serif);font-style:italic;font-size:23px;line-height:1.28;color:#fff;text-align:center;text-wrap:balance}
.tb i{position:absolute;border-radius:50%;border:1.6px solid rgba(237,239,236,.62);background:#243642}
.tb i.d1{width:20px;height:20px;bottom:-12px;left:60%}
.tb i.d2{width:14px;height:14px;bottom:-34px;left:63%}
.tb i.d3{width:10px;height:10px;bottom:-54px;left:65%}
.tb i.d4{width:7px;height:7px;bottom:-72px;left:66.5%}
.tb:not(:last-child) i{display:none}
.thk-me{align-self:center;margin-left:30%;display:flex;flex-direction:column;align-items:center;gap:3px;opacity:.8}
.thk-me svg{width:52px;height:52px;display:block}
.thk-me svg *{fill:rgba(237,239,236,.4)}
.thk-me span{font-family:var(--mono);font-size:9.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--tf)}
@media(min-width:900px){ #gate:not(.done) .sub{max-width:56%} }
@keyframes tbIn{from{opacity:0;transform:translateY(16px) scale(.8);filter:blur(5px)}to{opacity:1;transform:none;filter:none}}
@keyframes tbBob{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}
@media(prefers-reduced-motion:reduce){ .tb{animation:none} }
.vp{appearance:none;cursor:pointer;font:inherit;font-size:12.5px;font-weight:600;margin-left:auto;flex:none;background:#fff;color:#1A4FA0;border:1.5px solid #9DB6DA;border-radius:18px;padding:5px 13px}
.vp:hover{background:#EAF2FB}
.prof{background:#fff;color:var(--ink);border-radius:14px;box-shadow:0 12px 26px rgba(0,0,0,.34);overflow:hidden;animation:c9in .3s ease both}
.prof[hidden]{display:none}
.prof-bar{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:6px 12px;background:#F1F4F5;border-bottom:1px solid #E3E7EA;font-size:12px;color:#5C6A72}
.prof-bar button{appearance:none;cursor:pointer;font:inherit;font-size:12.5px;font-weight:600;background:none;border:0;color:#1A4FA0;padding:2px 0}
.prof-ban{height:34px;background:linear-gradient(120deg,#7FA6C9,#B7C9D9)}
.prof-top{display:flex;gap:12px;align-items:flex-end;padding:0 16px;margin-top:-20px}
.prof-top .ava.lg{border:3px solid #fff}
.prof .nm{display:block;font-size:17px;font-weight:700;margin-top:22px}
.prof .ttl{font-size:13px;color:#3A474E;line-height:1.3}
.prof .loc{font-size:12px;color:#7A878E} .prof .loc u{color:#1A4FA0;text-decoration:none}
.prof .facts{padding:8px 10px 12px}
#gate.done .prof-bar button,#gate.done .vp{display:none}
.prof-cap{display:none;font-size:13px;line-height:1.4;color:#3A474E;border-top:1px solid #E3E7EA;margin:0 14px;padding:8px 0 12px}
#gate.done .prof-cap{display:block}
#gate.done .prof .facts li:not(.clue){display:none}
#gate.done .thk{display:none}
.live{display:inline-block;width:7px;height:7px;border-radius:50%;background:#2EAD6B;margin-right:5px}
.chat-h span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.chat-h>div:last-child{min-width:0}
@media(max-width:899px){ .thk{min-height:0} .thk-sky{position:static;width:auto;align-items:center;margin-bottom:30px} .tb{padding:24px 34px 28px} .tb p{font-size:18px} .thk-me{margin-left:0} }
@media(max-width:899px){ .chat{height:420px} }
@media(min-width:900px){ .talk{grid-template-columns:minmax(0,1.55fr) minmax(0,1fr);gap:22px;align-items:stretch} }
.chat{background:#fff;color:var(--ink);border-radius:14px;box-shadow:0 12px 26px rgba(0,0,0,.34);display:flex;flex-direction:column;overflow:hidden;height:360px}
.chat-h{display:flex;gap:10px;align-items:center;padding:8px 14px;border-bottom:1px solid #E3E7EA;background:#fff}
.chat-h .ava{width:30px;height:30px;font-size:11px}
.ava{width:36px;height:36px;border-radius:50%;background:linear-gradient(140deg,#C98A6B,#8E5A7A);color:#fff;font-weight:700;font-size:13px;display:grid;place-items:center;flex:none}
.ava.lg{width:58px;height:58px;font-size:20px}
.ava.col{background:linear-gradient(140deg,#4E7CA8,#2E8B6B)}
.chat{position:relative}
.chat.team .chat-h{background:#243B4A;border-bottom-color:#243B4A}
.chat.team .chat-h b{color:#fff} .chat.team .chat-h span{color:#B9C8D2}
.tag2{font-family:var(--mono);font-size:9.5px;letter-spacing:.12em;text-transform:uppercase;color:#B9C8D2;margin-left:auto;flex:none}
.ntf{position:absolute;left:14px;right:14px;top:74px;z-index:3;background:#243B4A;color:#fff;border-radius:14px;box-shadow:0 14px 30px rgba(0,0,0,.45);padding:11px 14px;
 display:grid;grid-template-columns:auto 1fr auto;gap:11px;align-items:center;animation:c9drop .4s cubic-bezier(.2,.8,.3,1) both}
@keyframes c9drop{from{opacity:0;transform:translateY(-14px)}to{opacity:1;transform:none}}
.ntf small{display:block;font-size:11px;color:#B9C8D2}
.ntf b{display:block;font-size:14px;font-weight:700}
.ntf span{display:block;font-size:13px;color:#E3EAEE;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ntf>div{min-width:0}
.ntf button{appearance:none;cursor:pointer;font:inherit;font-size:13.5px;font-weight:700;background:#fff;color:#243B4A;border:0;border-radius:18px;padding:8px 16px}
.chat.dimmed .msgs{opacity:.35}
.msg .plink{appearance:none;cursor:pointer;font:inherit;font-size:13px;font-weight:600;display:inline-block;margin-top:6px;background:#EAF2FB;color:#1A4FA0;border:1px solid #9DB6DA;border-radius:9px;padding:5px 10px}
#gate.done .msg .plink{pointer-events:none}
.chat-h b{display:block;font-size:14.5px;font-weight:700}
.chat-h span{display:block;font-size:12px;color:#5C6A72}
.msgs{flex:1;overflow-y:auto;padding:12px 16px;display:flex;flex-direction:column;gap:11px;min-height:0;scroll-behavior:smooth}
.msg{display:grid;grid-template-columns:32px 1fr;column-gap:10px;font-size:14.5px;line-height:1.45;animation:c9in .3s ease both}
.msg .av{grid-row:1/3;width:32px;height:32px;border-radius:50%;background:linear-gradient(140deg,#C98A6B,#8E5A7A);color:#fff;font-weight:700;font-size:11px;display:grid;place-items:center}
.msg.me .av{background:#8A979E}
.msg.dr .av{background:linear-gradient(140deg,#4E7CA8,#2E8B6B)}
.msg .hd{font-size:13.5px;font-weight:700;color:var(--ink)}
.msg .hd time{font-weight:400;color:#7A878E;font-size:12px;margin-left:6px}
.msg .tx{grid-column:2}
.msg.cont{margin-top:-4px}
.msg.cont .av,.msg.cont .hd{display:none}
.msg.sys{display:flex;align-items:center;gap:10px;font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:#7A878E}
.msg.sys::before,.msg.sys::after{content:"";flex:1;height:1px;background:#E3E7EA}
.cintro{display:grid;grid-template-columns:44px 1fr;column-gap:11px;align-items:start;padding:0 0 9px;border-bottom:1px solid #E3E7EA}
.cintro>*{grid-column:2}
.cintro>.ava{grid-column:1;grid-row:1/4}
.cintro .ava{width:44px;height:44px;font-size:15px}
.cintro b{font-size:15.5px;font-weight:700} .cintro b small{font-weight:400;color:#7A878E;font-size:12.5px}
.cintro p{font-size:13px;line-height:1.3;color:#3A474E;margin:0 0 2px}
.cintro button{justify-self:start}
.cintro button{appearance:none;cursor:pointer;font:inherit;font-size:13px;font-weight:600;background:none;border:0;padding:0;color:#1A4FA0}
.cintro button:hover{text-decoration:underline}
.chat-h .wic{margin-left:auto;display:flex;gap:16px;color:#5C6A72;font-size:15px;flex:none;overflow:visible} .wic i{font-style:normal}
.chat.team .wic{color:#B9C8D2}
#gate.done .cintro button{display:none}
.msg .file{display:flex;gap:8px;align-items:center;margin-top:7px;background:#fff;border:1px solid #D7DEE1;border-radius:9px;padding:6px 10px;font-size:13px;font-weight:600}
.msg .file u{text-decoration:none;background:#B9772B;color:#fff;font-size:9px;font-weight:700;border-radius:3px;padding:3px 4px}
@keyframes c9in{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.typing{align-self:flex-start;font-size:12.5px;color:#7A878E;padding:0 0 0 42px}
.reps{border-top:1px solid #E3E7EA;margin:0;padding:9px 12px 11px;display:flex;flex-wrap:wrap;gap:7px;background:#F4F2EE}
.reps-h{flex:0 0 100%}
.reps-h{font-size:11.5px;color:#5C6A72}
.rep{appearance:none;cursor:pointer;font:inherit;font-size:14.5px;text-align:left;line-height:1.35;background:#fff;color:var(--ink);border:1.5px solid #C9D3D8;border-radius:18px;padding:8px 14px}
.rep:hover{border-color:#1F6A41;background:#F1F8F4}
.reps.off{display:none}
.facts{list-style:none;margin:0;padding:0;display:grid;gap:5px;font-size:13.5px}
.facts li{padding:5px 9px;border-radius:8px;border:1.5px solid transparent;display:flex;justify-content:space-between;gap:10px}
.facts li span{color:#5C6A72}
.facts li b{font-weight:600;text-align:right}
#gate.done .facts li.clue{border-color:#D9A94B;background:#FBF3DF}
#gate.done .facts li.clue b::after{content:" \2190";color:#B5862A}

/* step 3: the same chat, with three requests */
.realc{background:rgba(237,239,236,.06);border:1px solid var(--ln);border-radius:14px;padding:13px 16px;display:flex;flex-direction:column;gap:9px}
.realc-h{font-family:var(--mono);font-size:10px;letter-spacing:.13em;text-transform:uppercase;color:#6FD6A4}
#realc{display:grid;gap:8px}
.rrq{display:block;font-family:var(--body);border:1px dashed var(--ln);border-radius:10px;padding:8px 11px;font-size:13.5px;line-height:1.38;color:var(--tf)}
.rrq.on{border:1px solid rgba(52,183,125,.5);background:rgba(52,183,125,.1);color:var(--tw);animation:c9in .35s ease both}
.rrq small{display:block;font-size:11.5px;color:var(--tm);margin-bottom:2px}
.dec[data-k="chk"] .chat{height:330px}
.dec[data-k="chk"].done .reps,.dec.done #snote{display:none}
html.staged .dec[data-k="chk"] .chat{height:286px}
html.staged .dec[data-k="chk"].done .chat{height:178px}
html.staged .dec[data-k="chk"].done .rrq{padding:5px 10px;font-size:12.5px}
html.staged .dec[data-k="chk"].done .rrq small{display:none}
html.staged .dec[data-k="chk"] .q{font-size:15.5px;margin-bottom:10px}
html.staged .rrq{font-size:13px;padding:7px 10px}
/* (old search styles below are unused) */
.srch{background:#fff;color:var(--ink);border-radius:14px;box-shadow:0 12px 26px rgba(0,0,0,.34);padding:14px 18px 16px}
.sbar{display:flex;gap:10px;align-items:center;border:1.5px solid #C9D3D8;border-radius:24px;padding:8px 16px;font-size:15px;color:#5C6A72;margin-bottom:11px;min-height:22px}
.sbar svg{width:16px;height:16px;flex:none;fill:none;stroke:#5C6A72;stroke-width:2;stroke-linecap:round}
.sbar b{color:var(--ink);font-weight:500}
.qs{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:12px}
.qs button{appearance:none;cursor:pointer;font:inherit;font-size:14px;background:#F1F5F8;border:1.5px solid #C9D3D8;border-radius:18px;padding:7px 14px;color:var(--ink)}
.qs button:hover{border-color:#2F6FB0}
.qs button.cur{border-color:#2F6FB0;background:#E3EEF9}
.qs button.vis::after{content:" \2713";color:#1F6A41}
.hits{display:grid;gap:10px}
@media(min-width:900px){ .hits{grid-template-columns:repeat(3,1fr)} }
.hit{border:1px solid #E3E7EA;border-radius:10px;padding:10px 12px;min-height:150px;font-size:13.5px;line-height:1.4}
.hit .you{font-weight:600;color:var(--ink);margin-bottom:7px}
.hit .ans{border-radius:8px;padding:6px 9px;margin-top:5px}
.hit .ans i{display:block;font-style:normal;font-family:var(--mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;margin-bottom:1px}
.hit .ans.real{background:#EAF6EF} .hit .ans.real i{color:#1F6A41}
.hit .ans.fake{background:#FBEDEC} .hit .ans.fake i{color:#B5372F}
.hit small{display:block;font-size:11.5px;color:#1F6A41;margin-bottom:2px}
.hit b{display:block;font-size:14.5px;color:#1A4FA0;font-weight:600;margin-bottom:3px}
.hit.empty{border-style:dashed;color:#8A979E;display:grid;place-items:center;text-align:center}
.hit em{font-style:normal;background:#FBF3DF;box-shadow:0 0 0 1px #D9A94B;border-radius:3px;padding:0 3px}
.sdone{appearance:none;cursor:pointer;font:inherit;font-size:15.5px;display:inline-flex;align-items:center;gap:12px;margin-top:14px;
 padding:11px 18px;border-radius:11px;border:1px solid rgba(52,183,125,.55);background:rgba(52,183,125,.16);color:var(--tw)}
.sdone i{font-style:normal;color:var(--ac)}
.sdone[hidden]{display:none}
.dec.done .sdone,.dec.done #snote{display:none}
.dec.done .qs button{pointer-events:none}
.recap .yrow{display:block}
.recap .yrow .yl{display:block;white-space:nowrap;font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--tm);margin-bottom:3px}
.recap .yrow .yv{display:block}
.yrow .yv{text-wrap:pretty}

html.staged .gate h1{font-size:31px;margin-bottom:6px}
html.staged .gate .tag{margin-bottom:6px}
html.staged #gate .sub{font-size:16px;line-height:1.42;margin-bottom:10px}
html.staged .chat{height:346px}
html.staged .facts li{padding:3px 9px}
html.staged .tb{padding:30px 44px 34px;max-width:400px}
html.staged .tb p{font-size:21px}
html.staged .prof .facts{padding:6px 10px 9px}
html.staged .msg{font-size:13.5px}
html.staged .rep{font-size:13.5px;padding:6px 13px}
html.staged .reps{padding:8px 12px;gap:5px}
html.staged .facts{font-size:13px}
html.staged #gate.done .sub,html.staged #gate.done .tag{display:none}
html.staged #gate.done h1{font-size:27px;margin-bottom:8px}
html.staged #gate.done .chat{height:204px}
html.staged #gate.done .prof-ban,html.staged #gate.done .prof-bar,html.staged #gate.done .prof .loc{display:none}
html.staged #gate.done .prof-top{margin-top:8px;align-items:center}
html.staged #gate.done .prof .nm{margin-top:0}
html.staged #gate.done .prof-top .ava.lg{width:42px;height:42px;font-size:15px}
html.staged #gate.done .facts li{padding:3px 9px}
html.staged .scene.brd .lede{font-size:25px;line-height:1.22;margin-bottom:8px}
html.staged .scene.brd .q{font-size:16.5px;margin-bottom:12px}
html.staged .dec.done .q{display:none}
html.staged .dec.done .lede{font-size:21px;margin-bottom:6px}
html.staged .dec.done .hit{min-height:0;padding:7px 10px}
html.staged .dec.done .srch{padding:10px 14px 12px}
html.staged .dec.done .sbar{display:none}
html.staged .hit{min-height:136px;font-size:13px;padding:8px 10px}
html.staged .hit .ans{padding:5px 8px;margin-top:4px}
html.staged .hit .you{margin-bottom:5px}
html.staged .dec.done .qs{display:none}
html.staged .scene.brd .pay p,html.staged #g-pay p{font-size:15.5px}
html.staged .scene.brd .pay,html.staged #g-pay{margin-top:10px}
html.staged .recap{padding-top:8px}
html.staged .recap .yrow{padding-top:7px;padding-bottom:7px}
html.staged .redo{margin-top:14px;padding-top:12px}
'''
s = one(s, '</style>\n</head><body>', CSS + '</style>\n</head><body>')

GATE = r'''<!-- ENTRANCE -->
  <!-- 0. The reader answers a recruiter they have never met. -->
  <section class="gate step" id="gate" data-mood="rgba(78,124,168,.15)">
      <div class="tag">Fake job offers</div>
      <h1>A recruiter writes to you with a good offer.</h1>
      <p class="sub">Recruiters write to people they have never met every day, and most of them are real. Answer this one the way you normally would.</p>
      <div class="talk">
        <div class="chat" id="chat">
          <div class="chat-h" id="chat-h"><div class="ava">LM</div><div><b>Laura Mitchell</b></div><span class="wic" aria-hidden="true"><i>&middot;&middot;&middot;</i><i>&#8690;</i><i>&#10005;</i></span></div>
          <div class="msgs" id="msgs"></div>
          <div class="reps" id="reps"></div>
        </div>
        <div class="rcol" id="rcol">
          <div class="thk" id="thk"><div class="thk-sky" id="thksky" aria-live="polite" aria-label="What goes through your head"></div><div class="thk-me" aria-hidden="true"><svg viewBox="0 0 46 46"><circle cx="23" cy="15" r="10"/><path d="M4 46c0-12 8-18 19-18s19 6 19 18z"/></svg><span>You</span></div></div>
          <div class="prof" id="prof" hidden>
            <div class="prof-bar"><span>Laura Mitchell &middot; profile</span><button type="button" id="profx">&larr; Back to the chat</button></div>
            <div class="prof-ban"></div>
            <div class="prof-top"><div class="ava lg">LM</div><div><b class="nm">Laura Mitchell</b><div class="ttl">Senior Talent Partner at Norbridge Digital</div><div class="loc">London area &middot; <u>Contact info</u></div></div></div>
            <ul class="facts">
              <li class="clue"><span>Joined the network</span><b>7 weeks ago</b></li>
              <li><span>Connections</span><b>500+</b></li>
              <li><span>Mutual connections</span><b>2</b></li>
              <li class="clue"><span>Experience</span><b>Norbridge Digital &middot; 12 years</b></li>
              <li><span>Posts and activity</span><b>14 posts about hiring</b></li>
            </ul>
            <p class="prof-cap">This profile looks normal, and a fake one looks the same: 500+ connections and posts can be collected in a few weeks. The two marked lines do not match: 12 years in the job, on an account that is 7 weeks old.</p>
          </div>
        </div>
      </div>
      <div class="vnote">An invented example. Laura Mitchell, Daniel Reed and Norbridge Digital are not real.</div>
      <div class="opts hid" id="g-opts"><button type="button" class="opt" id="g-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button><button type="button" class="opt" id="g-no" tabindex="-1"><span class="mk"></span></button></div>
      <div class="pay" id="g-pay">
        <span class="vt" id="g-vt">Where this conversation was going</span>
        <p class="fb"></p>
        <div class="cue"><i>&darr;</i> Keep going</div>
      </div>
  </section>

'''
s = cut(s, '<!-- ENTRANCE -->', '<!-- 2: hers', GATE)

s = one(s, 'I am Edda. You answer each question first, and then I show you what the same situation led to at a real American company.',
        'I am Edda. You have just seen where one message from a recruiter can lead. On the next pages I tell you about real people who received a message like this one: what they did, what it cost their company, and what would have stopped it.</p><p class="intro2">This course has several storylines, and you have seen one of them. At the end you can start again from the top and answer differently, to see where the other choices lead.')

STEPS = r'''<!-- 1 -->
  <section class="scene step two edda" data-stage="Why you" data-mood="rgba(78,124,168,.17)">
    <div class="dec" data-k="s1" data-poll="1">
      <div class="colq">
        <div class="beat"><i></i><span class="bk">Why she wrote to you</span></div>
        <p class="lede">A recruiter like Laura chooses people by where they work.</p>
        <p class="sit">Think of everything your work laptop is signed in to at this moment.</p>
        <p class="q">If a file like hers ran on it, which of these would be worth the most to her?</p>
        <div class="pollnote">No right answer &middot; whichever is true for you</div>
        <div class="opts">
        <button class="opt" data-c="money"><span class="mk"></span>Payments, invoices or the company&rsquo;s bank</button>
        <button class="opt" data-c="data"><span class="mk"></span>Personal data of customers or employees</button>
        <button class="opt" data-c="tech"><span class="mk"></span>Source code, servers or admin access</button>
        <button class="opt" data-c="mail"><span class="mk"></span>Only email and chat, nothing special</button>
      </div>
      </div>
      <div class="cola">
        <div class="qv vcard" aria-hidden="true">
          <svg viewBox="0 0 300 150" role="presentation">
            <rect x="20" y="10" width="260" height="130" rx="10" fill="#FCFCFB" stroke="#C8CEC9"/>
            <rect x="20" y="10" width="260" height="34" rx="10" fill="#C9D8E6"/>
            <circle cx="62" cy="50" r="24" fill="#EEF1EE" stroke="#C8CEC9"/>
            <text x="62" y="58" text-anchor="middle" font-size="22" font-weight="700" fill="#B5862A">?</text>
            <rect x="100" y="56" width="120" height="9" rx="4" fill="#26323A"/>
            <rect x="100" y="72" width="160" height="7" rx="3" fill="#9AA7AE"/>
            <rect x="38" y="96" width="224" height="7" rx="3" fill="#D2DACF"/>
            <rect x="38" y="110" width="190" height="7" rx="3" fill="#D2DACF"/>
            <rect x="38" y="124" width="150" height="7" rx="3" fill="#D2DACF"/>
          </svg>
          <div class="vcap">What your work laptop is signed in to</div>
        </div>
      </div>
      <div class="pay">
        <span class="vt note">What that means for you</span>
        <p class="mine" id="s1-mine"></p>
      </div>
    </div>
  </section>

  <!-- 3. Back in the chat with Laura, at the moment the file arrives. The
       reader sends three requests; her answers land in the chat, and a real
       recruiter's answers to the same requests are shown beside it. -->
  <section class="scene step two brd" data-stage="Ask her" data-mood="rgba(237,239,236,.05)">
    <div class="dec" data-k="chk" data-noconf="1">
        <div class="beat"><i></i><span class="bk">The same chat, one step back</span></div>
        <p class="lede">Back to the chat with Laura, at the moment she sends the file.</p>
        <p class="q">This time, ask before you run it. Send her each of the three requests under the chat. Her answer appears in the chat, and what a real recruiter says to the same request appears on the right.</p>
        <div class="talk">
          <div class="chat" id="chat2">
            <div class="chat-h"><div class="ava">LM</div><div><b>Laura Mitchell</b></div><span class="wic" aria-hidden="true"><i>&middot;&middot;&middot;</i><i>&#8690;</i><i>&#10005;</i></span></div>
            <div class="msgs" id="msgs2"></div>
            <div class="reps" id="reps2"></div>
          </div>
          <div class="realc">
            <div class="realc-h">A real recruiter, asked the same thing</div>
            <div id="realc"></div>
          </div>
        </div>
        <div class="vnote" id="snote">An invented example. Both sets of answers are written for this course.</div>
        <div class="opts hid"><button type="button" class="opt" id="c-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button></div>
        <div class="pay">
          <span class="vt" id="c-vt">What the three requests do</span>
          <p class="fb"></p>
        </div>
    </div>
  </section>

  <section class="recap step" data-mood="rgba(52,183,125,.14)">
    <div class="yours" id="yours" hidden>
      <div class="yh">The next time a recruiter writes to you first</div>
      <div class="yrow" id="y-chat"><span class="yl">Your answers to Laura</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-prof"><span class="yl">Your work laptop</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-todo"><span class="yl">Before you run a file</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-tell"><span class="yl">If she sends a file</span><span class="yv">&mdash;</span></div>
    </div>

    <div class="redo">
      <button type="button" class="again" id="restart">Start again from the top</button>
      <p class="redot">Start again and answer differently: this course has several storylines, and each one ends with its own summary.</p>
    </div>
  </section>
'''
s = cut(s, '<!-- 1 -->', '</main>', STEPS)

s = one(s, 'var EXP={ work:"unknown", dwell:null, plan:{} };',
        'var EXP={ work:"unknown", dwell:null, plan:{}, chat:null, prof:null };\n  window.__eddaAsked=true;')

READ = r'''function readPoll(k,label,opt){
    var c=opt && opt.dataset ? opt.dataset.c : null;
    if(k==="s1"){
      EXP.prof=c||"mail";
      var SAID={
        money:["open","You said payments. <b>That is the shortest way to money.</b> From a laptop that is already signed in, she can read how payments are approved here and prepare one that looks like yours."],
        data:["open","You said personal data. <b>It can be copied from a signed-in session in minutes.</b> After that the copy cannot be taken back, and the company may have to tell every person in the file."],
        tech:["open","You said code, servers or admin access. <b>That is what the engineer in this story had.</b> The keys on his laptop were enough to move the company’s money."],
        mail:["unsure","You said only email and chat. <b>That is enough to write to your colleagues as you</b>, from your real account, and they open what you send. From an ordinary laptop she moves on to the person who has what she wants."]
      };
      var m=document.getElementById("s1-mine"), v=SAID[EXP.prof];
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
    function row(id,state,text,label){
      var r=document.getElementById(id); if(!r) return;
      r.className="yrow"+(state?" "+state:"");
      if(label) r.querySelector(".yl").textContent=label;
      r.querySelector(".yv").textContent=text; r.hidden=false;
    }
    var c=EXP.chat||{end:"work"}, p=EXP.prof||"mail", end=c.end||"work";
    /* three tracks: the reader talked to Laura; the reader declined and a
       friend asked for an opinion; the reader declined and then asked the
       friend for the file */
    var track = c.fomo ? "back" : c.first==="no" ? "friend" : "laura";
    var said;
    if(track==="laura"){
      said = (c.s2==="moved" ? "You gave Laura your number for Telegram, " : "You kept the chat on the network, ")
           + (end==="stop" ? "and you did not run her file." : end==="home" ? "and you opened her file at home." : "and you ran her file on your work laptop.");
    } else if(track==="friend"){
      said = end==="stop" ? "You declined her offer, and suggested your friend ask her for a call before running her file."
           : end==="home" ? "You declined her offer, and suggested your friend open her file at home."
           : c.asked ? "You declined, heard that the call was about your friend’s access, and still wished him luck."
                     : "You declined her offer, and told your friend to go ahead with her file.";
    } else {
      said = end==="stop" ? "You declined, then wanted the job back, and wrote to Laura before opening her file."
           : end==="home" ? "You declined, then asked your friend for the file and opened it at home."
                          : "You declined, then asked your friend for the file and ran it on your work laptop.";
    }
    row("y-chat", end==="stop" ? "held" : end==="home" ? "unsure" : "open", said, track==="friend" ? "You and Daniel" : "Your answers to Laura");
    var has = p==="money" ? "Signed in to payments." : p==="data" ? "Signed in to personal data." : p==="tech" ? "Holds code, keys or admin access." : "Signed in to your email and chat.";
    var ranHere = track!=="friend" && end==="work";
    row("y-prof", ranHere ? "open" : "held",
      has + ( ranHere ? " The file ran on it, so this is what she can reach now."
            : track==="friend" ? ( end==="work" ? " No file ran on it. The laptop at risk is Daniel\u2019s." : " No file ran on it." )
            : end==="home" ? " The file ran on your home computer, so none of this was reached."
            : " No file ran on it, so none of this was reached." ));
    row("y-todo","",
      end==="stop" ? (track==="friend" ? "Your suggestion to Daniel works for you too: ask to do the task on a call." : "You asked before running anything. Ask every recruiter the same thing.")
      : track==="friend" ? "When a friend asks if a recruiter’s file looks fine, suggest he asks her for a call instead."
      : "Before you run anything a recruiter sends, ask to do the task on a call or in a shared document.",
      end==="stop" ? "Keep doing this" : "Next time");
    var tell, lab="If this happens for real";
    if(track==="friend") tell = end==="stop" ? "Tell your security team that this recruiter wrote to you. Daniel can tell his."
                              : "Daniel should tell his company’s security team the same day. Tell yours that she wrote to you too.";
    else if(end==="work") tell="You ran the file at work: tell your security team the same day, even if nothing looks wrong.";
    else if(end==="home") tell="You ran the file at home: change the passwords saved on that computer, starting with email and bank.";
    else tell="Tell your security team that a recruiter sent you a file to run. A colleague may have the same one.";
    row("y-tell","", tell, lab);
    box.classList.remove("said"); void box.offsetWidth; box.classList.add("said");
  };
  '''
s = cut(s, 'window.__showYours=function(){', 'var tpl=document.getElementById("bldg-tpl")', YOURS)

TALE = r'''var TALE={
   /* She does not name the year. Facts: FACT-CHECK, CoinsPaid rows. */
   2:{w:"The same message, at a real company",
      c:["What did he do?","What did it cost?"],
      p:["Messages like Laura's reached engineers at <b>CoinsPaid</b>, a payments company in Estonia. Recruiters wrote to several of them on LinkedIn, in the name of other companies in their industry, with salaries far above what they earned.",
         "One engineer agreed to an interview. It lasted 40 minutes, and during it he was asked to download a file for a technical test. He opened it on his work computer.",
         "The file copied the keys stored on that computer. The attackers took <b>37 million dollars</b> in about four and a half hours, before the company could shut them out."]},
   4:{w:"Where to start today",
      c:[],
      get p(){
        var e=window.__expo||{}, p=e.prof;
        var what = p==="money" ? "payments" : p==="data" ? "personal data" : p==="tech" ? "code and keys" : "your email and chat";
        var stopped=(e.chat||{}).end==="stop";
        return [ stopped ? "You asked before anything was run, so keep doing exactly that with every recruiter. A real one agrees to a call or a shared document, and you lose nothing by asking."
                         : "Start with one sentence you can send any recruiter today: \u201CCould I do the task in a shared document or on a call?\u201D A real one agrees, and you lose nothing by asking.",
                 "And one rule has no exceptions: a program from a recruiter does not run on the laptop that is signed in to "+what+"." ];
      }}
  };
  '''
s = cut(s, 'var TALE={', 'var introSlot=', TALE)

PROMPTS = r'''var PROMPTS=[
   "Has this happened at a real company?",
   "Why does she write to people like you?",
   "Go back and ask her three things",
   "See your summary"
  ];
  '''
s = cut(s, 'var PROMPTS=[', 'function show(i){', PROMPTS)
s = one(s, '{sel:"#g-opts", side:"side", t:"Pick one. The page then shows what actually happens"}',
        '{sel:"#no-such-thing", side:"up", t:""}')

GJS = r'''<script>
/* Course 9: a job offer that comes with a file. */
(function(){
  if(window.__SHELL) return;
  var E=window.__expo||{};

  /* ---------- the chat ---------- */
  (function(){
    var box=document.getElementById("msgs"), reps=document.getElementById("reps"), gate=document.getElementById("gate"); if(!box) return;
    var rec={first:null,fomo:false,asked:false,s2:null,end:null};
    var firstAsk=true;
    var WHO={her:{n:"Laura Mitchell",i:"LM",c:"her"}, me:{n:"You",i:"You",c:"me"}}, last=null, clock=[10,14];
    function tm(){ clock[1]+=1+Math.floor(Math.random()*2); if(clock[1]>59){clock[0]++;clock[1]-=60;} return clock[0]+":"+(clock[1]<10?"0":"")+clock[1]; }
    function add(cls,html){
      var d=document.createElement("div");
      if(cls==="sys"){ d.className="msg sys"; d.textContent=html; last=null; }
      else{
        var w=WHO[cls];
        d.className="msg "+w.c+(last===cls?" cont":"");
        d.innerHTML='<div class="av">'+w.i+'</div><div class="hd">'+w.n+'<time>'+tm()+'</time></div><div class="tx">'+html+'</div>';
        last=cls;
      }
      box.appendChild(d); box.scrollTop=box.scrollHeight; return d;
    }
    function intro(){
      var d=document.createElement("div"); d.className="cintro";
      d.innerHTML='<div class="ava">LM</div><b>Laura Mitchell <small>· 2nd</small></b><p>Senior Talent Partner at Norbridge Digital | Executive search for fintech</p><button type="button" data-vp="1">View profile</button>';
      box.appendChild(d);
    }
    var thk=document.getElementById("thk"), who="Laura";
    function think(a){
      var sky=document.getElementById("thksky"); sky.innerHTML="";
      var h1=gate.querySelector("h1"); if(h1 && getComputedStyle(sky).position==="absolute") sky.style.top=(h1.offsetTop+h1.offsetHeight+4)+"px";
      if(!a) return;
      a.forEach(function(t,n){ setTimeout(function(){
        var d=document.createElement("div"); d.className="tb";
        d.innerHTML='<svg viewBox="0 0 200 100" preserveAspectRatio="none" aria-hidden="true"><path d="M30 80C9 80 3 60 15 50C5 33 24 17 42 24C50 7 78 5 90 18C104 3 134 5 142 22C163 13 186 28 179 47C197 55 193 80 170 80C160 94 132 94 122 83C108 96 78 96 68 83C56 94 36 92 30 80Z"/></svg><p></p><i class="d1"></i><i class="d2"></i><i class="d3"></i><i class="d4"></i>';
        d.querySelector("p").textContent=t; sky.appendChild(d);
      }, 500+n*1500); });
    }
    function her(list,then){
      if(typeof list==="string") list=[list];
      reps.classList.add("off");
      var n=0;
      (function next(){
        var t=document.createElement("div"); t.className="typing"; t.textContent=who+" is typing…"; box.appendChild(t); box.scrollTop=box.scrollHeight;
        setTimeout(function(){
          t.remove(); add("her",list[n]); n++;
          if(n<list.length) setTimeout(next,350); else if(then) then();
        }, 650+Math.min(900,list[n].length*9));
      })();
    }
    function ask(opts,head){
      reps.classList.remove("off");
      setTimeout(function(){ box.scrollTop = firstAsk ? 0 : box.scrollHeight; firstAsk=false; },60);
      reps.innerHTML='<div class="reps-h">'+(head||"Your reply")+'</div>';
      opts.forEach(function(o){
        var b=document.createElement("button"); b.type="button"; b.className="rep"; b.textContent=o[0];
        b.addEventListener("click",function(){
          reps.classList.add("off"); think(null); add("me",o[2]||o[0]);
          if(o[3]) setTimeout(function(){ add("sys",o[3]); },350);
          setTimeout(o[1], o[3]?1100:450);
        });
        reps.appendChild(b);
      });
    }
    function finish(end,fb,ok){
      rec.end=end; rec.looked=looked; E.chat=rec; fb=fb.replace(CLUES,clues()); showProf(true);
      reps.classList.add("off");
      var hid=document.getElementById(ok?"g-ok":"g-no"); hid.dataset.fb=fb; hid.click();
      var vt=document.getElementById("g-vt"); if(vt){ vt.textContent="Where this conversation was going"; vt.classList.remove("miss"); }
      [80,500,1200].forEach(function(ms){ setTimeout(function(){ box.scrollTop=box.scrollHeight; },ms); });
    }
    var CLUES="§C§", looked=false;
    var prof=document.getElementById("prof");
    function showProf(on){ prof.hidden=!on; thk.style.display=on?"none":""; }
    document.getElementById("chat").addEventListener("click",function(e){
      if(!e.target.closest("[data-vp]") || gate.classList.contains("done")) return;
      looked=true; showProf(prof.hidden);
    });
    document.getElementById("profx").addEventListener("click",function(){ showProf(false); });
    function clues(){
      return looked ? "" : " Her profile is open on the right now; you did not look at it during the chat.";
    }
    function s1(){
      intro(); add("sys","Today");
      her(["Hi! I recruit for Norbridge Digital. We’re hiring a senior specialist for a fintech client: fully remote, and the package is around 40% above market. Your background stood out — open to a quick chat this week?"],function(){
        think(["40% more. Worth a look, at least.","Remote and 40% more, from someone I have never talked to?"]);
        ask([["Hi Laura, sure, tell me more.", s2],
             ["Thanks, but I’m not looking at the moment.", function(){
                her("No worries at all! I’ll leave the door open. Have a great week 🙂",function(){
                  rec.first="no";
                  setTimeout(colleague,900);
                });
             }]]);
      });
    }
    /* The reader said no. The same recruiter also wrote to a friend who works at
       another company in the same field. He said yes, and asks the reader for a
       second opinion in a private messenger. */
    function colleague(){
      add("sys","Laura does not write again");
      var chat=document.getElementById("chat");
      setTimeout(function(){
        chat.classList.add("dimmed");
        var n=document.createElement("div"); n.className="ntf";
        n.innerHTML='<div class="ava col">DR</div><div><small>Three days later · a private message</small><b>Daniel Reed</b><span>Hey! Need a second opinion on something…</span></div><button type="button">Open</button>';
        chat.appendChild(n);
        n.querySelector("button").addEventListener("click",function(){ n.remove(); chat.classList.remove("dimmed"); open(); });
      },900);
    }
    function open(){
      var chat=document.getElementById("chat");
      who="Daniel"; box.innerHTML=""; chat.classList.add("team"); last=null; clock=[16,40];
      WHO.her={n:"Daniel Reed",i:"DR",c:"dr"};
      document.getElementById("chat-h").innerHTML='<div class="ava col">DR</div><div><b>Daniel Reed</b><span><i class="live"></i>Active now · a friend, you used to work together</span></div><span class="tag2">Messenger</span>';
      add("sys","Thursday");
      her(['Hey! Need a second opinion on something. A recruiter called Laura Mitchell wrote to me on Monday about a senior role.<br><button type="button" class="plink" data-vp="1">Her profile: Laura Mitchell ↗</button>',
           "I’ve already had a video call with their hiring manager, it went well. 40% more than I get now.",
           'Now she’s sent a skills task, a small app to install, 20 minutes. I’m at the office and was going to run it now, on this laptop. Looks fine to you?'],function(){
        think(["Laura Mitchell. The same one who wrote to me.","And I said no. Now he may get that salary."]);
        var RUN="There is no job. Laura invented the role so that Daniel would run this file. On his office laptop it copies his saved passwords and the work accounts he is signed in to.";
        var HOME="There is no job. Laura invented the role so that Daniel would run this file. At home it cannot reach Daniel\u2019s employer, but it copies the saved passwords on his own computer, including his email and his bank.";
        function goWork(pre){ her("Thanks! Doing it now 👍",function(){ finish("work",pre+RUN,false); }); }
        function goHome(){ her("Fair enough, I’ll do it tonight at home.",function(){ finish("home",HOME,false); }); }
        ask([["Sounds great, congrats! Go for it.", function(){ goWork("You told Daniel to go ahead. "); }],
             ["Funny, she wrote to me too. I said no. How was the call?", function(){
                rec.asked=true;
                her(["Ha, really? Small world.",
                     "The call was short, 20 minutes. Nice guy. Mostly asked what I work on here and what I have access to. Didn’t say much about the role itself, to be honest."],function(){
                  think(["More about his access than about the job.","Or it was just a quick first call."]);
                  ask([["Sounds OK then. Good luck with the task!", function(){ goWork("She had written to you too, and on the call they asked what Daniel has access to. You still wished him luck. "); }],
                       ["Hm. Maybe do the task at home, just to be safe?", goHome],
                       ["Hm, that’s a bit odd. I’d ask her to do the task on a call first.", function(){
                          her("Feels a bit paranoid, but OK. I’ll ask her before I run anything.",function(){
                            finish("stop","You told Daniel that she had written to you too, asked about the call, and suggested one question for her. He did not run the file.",true);
                          });
                       }]]);
                });
             }],
             ["Nice! Out of curiosity, can you forward me the task? I’d like to see what they ask.", function(){
                rec.fomo=true;
                her(["Sure, here you go 🙂 Tell me if it looks hard.",
                     '<div class="file"><u>ZIP</u>Norbridge-skills-task.zip</div>'],function(){
                  think(["No need to tell him she wrote to me too.","A quick look. If it is easy, I write to Laura again."]);
                  function act(label,line,then){ return [label,then,"Thanks! 🙂",line]; }
                  ask([act("Say thanks, and open the file right now","You open the file on the laptop in front of you",function(){
                          finish("work","You said no to Laura and then ran her file anyway, because a friend sent it. There is no job: Laura invented the role so that somebody would run this file. On your work laptop it copies your saved passwords and the work accounts you are signed in to.",false);
                       }),
                       act("Say thanks, and open it tonight at home","That evening you open the file on your own computer",function(){
                          finish("home","The file came from a friend, but it is still Laura\u2019s file. On your own computer it copies your saved passwords, including your email and your bank.",false);
                       }),
                       act("Say thanks, and write to Laura before opening it","You leave the file closed and open the chat with Laura",function(){
                          finish("stop","You wanted the job back, and you did not run her file to get it. You are asking her first, and that costs you nothing.",true);
                       })],"What you do next");
                });
             }]]);
      });
    }
    function later(){ add("sys","Two days later · after a 30-minute video call"); s3(); }
    function s2(){
      her(["Great, thank you!",
           "The hiring manager is travelling this week and it’s much easier for him on Telegram. Could you share your number, or add me there? I’ll send the job description today."],function(){
        think(["Telegram is faster anyway.","Here I can at least see her profile."]);
        ask([["Sure, here’s my number.", function(){ rec.s2="moved"; later(); }],
             ["I’d rather keep it here, if that’s OK.", function(){ rec.s2="kept"; her("Of course, no problem. Here works too.",later); }]]);
      });
    }
    function s3(){
      her(["Great news, the team really liked you!",
           'One last step before the offer: a short skills task. I’m attaching it.<div class="file"><u>ZIP</u>Norbridge-skills-task.zip</div>',
           "It should take about 20 minutes. The client would love to have it by tomorrow, so the sooner the better \uD83D\uDE42"],function(){
        think(["Twenty minutes, and the offer is mine.","My work laptop is open in front of me. Or tonight, at home?"]);
        var moved = rec.s2==="moved" ? " Moving to a private messenger also took the conversation away from the network, where a fake profile can be reported and removed." : "";
        ask([["OK, I’ll do it right now, between meetings.", function(){
                her("Perfect, thank you! Message me when it’s done 🙂",function(){
                  finish("work","There is no job. Laura invented the role so that you would run this file. On your work laptop it copies your saved passwords and the work accounts you are signed in to.",false);
                });
             }],
             ["Thanks, I’ll do it tonight at home, on my own computer.", function(){
                her("Sure, tonight is fine. Message me when it\u2019s done!",function(){
                  finish("home","There is no job. Laura invented the role so that you would run this file. At home it cannot reach your employer, but it copies the saved passwords on your own computer, including your email and your bank.",false);
                });
             }],
             ["Before I run a file, I’d like to check a few things first.", function(){
                her("I understand, but the client is deciding tomorrow and I’d hate for you to miss out.",function(){
                  add("sys","She does not write again");
                  finish("stop","You did not run the file, so she got nothing from you. She named a deadline only after you said you wanted to check first.", true);
                });
             }]]);
      });
    }
    if(window.__coverUp) document.addEventListener("dl:start",function(){ setTimeout(s1,700); },{once:true}); else s1();
  })();

  /* ---------- the same chat, three requests ----------
     Built when the step opens, because it depends on the first step: a reader
     who talked to Laura goes back to Laura; a reader who declined goes back to
     the friend who asked for a second opinion. */
  (function(){
    var box=document.getElementById("msgs2"); if(!box) return;
    var dec=box.closest(".dec"), sec=dec.closest("section"), reps=document.getElementById("reps2"), real=document.getElementById("realc"), built=false;
    var REAL=["Of course. Sending it now from my work address.","Sure. I’ll send a link to an online editor, or we can do it live.","Please do. Ask for me by name."];
    var LAURA={ who:"Laura", name:"Laura Mitchell", ini:"LM", cls:"her",
      pre:[["sys","Two days later · after a 30-minute video call"],["her","Great news, the team really liked you!"],
           ["her",'One last step before the offer: a short skills task. I’m attaching it.<div class="file"><u>ZIP</u>Norbridge-skills-task.zip</div>'],
           ["her","It should take about 20 minutes. The client would love to have it by tomorrow, so the sooner the better 🙂"]],
      Q:[{b:"Ask for an email from her company address", q:"Could you send the details from your Norbridge email address?", a:"Our mail is being moved to a new system this week. Let’s keep it here for now 🙂"},
         {b:"Ask to do the task without installing anything", q:"Could I do the task in a shared document or on a call, without installing anything?", a:"Sorry, the client uses its own test app and it has to be installed. That’s their process, I can’t change it."},
         {b:"Say you will call her office to confirm", q:"I’ll call your office on the number from your website, to confirm the role.", a:"I work remotely, so there’s no office line. And the client is deciding tomorrow."}],
      fb:"Laura refused all three requests, each time politely. A real recruiter agrees to all three. The second one matters most: she cannot give you the task without the file, because the file is the reason she wrote." };
    var DAN={ who:"Daniel", name:"Daniel Reed", ini:"DR", cls:"dr", team:true,
      bk:"The same chat, one step back", lede:"Back to the chat with Daniel, before he runs the file.",
      q:"This time, suggest what he could ask her first. Send each of the three suggestions under the chat. Laura’s answer comes back through Daniel, and what a real recruiter says to the same request appears on the right.",
      pre:[["sys","Thursday"],["her",'Now she’s sent a skills task, a small app to install, 20 minutes. I’m at the office and was going to run it now, on this laptop. Looks fine to you?']],
      Q:[{b:"Suggest he asks for an email from her company address", s:"An email from her company address", q:"Before you run it, maybe ask her to send the details from her company email address?", a:"Asked. She says their mail is being moved to a new system this week, and to keep it in the chat."},
         {b:"Suggest he asks to do the task without installing anything", s:"The task without installing anything", q:"Could you ask if you can do the task on a call or in a shared doc, without installing anything?", a:"She says the client uses its own test app and it has to be installed. That’s their process, apparently."},
         {b:"Suggest he says he will call her office", s:"A call to her office to confirm", q:"I’d tell her you’ll call their office on the number from the website, just to confirm the role.", a:"She says she works remotely, so there’s no office line. And that the client decides tomorrow."}],
      fb:"Laura refused all three requests that Daniel sent, each time politely. A real recruiter agrees to all three. The second one matters most: she cannot give him the task without the file, because the file is the reason she wrote." };
    var BACK={ who:"Laura", name:"Laura Mitchell", ini:"LM", cls:"her", Q:LAURA.Q, fb:LAURA.fb,
      bk:"Before you open the file", lede:"You write to Laura again, before you open the file Daniel sent.",
      q:"Send her each of the three requests under the chat. Her answer appears in the chat, and what a real recruiter says to the same request appears on the right.",
      pre:[["sys","Thursday"],["me","Hi Laura, I\u2019ve thought about it again. Is the role still open?"],
           ["her","Of course! So glad you changed your mind 🙂"],
           ["her",'Here is the task, it takes about 20 minutes. The client would love to have it by tomorrow.<div class="file"><u>ZIP</u>Norbridge-skills-task.zip</div>']] };
    function build(){
      if(built) return; built=true;
      var e=window.__expo||{}, c=e.chat||{}, T = c.fomo ? BACK : c.first==="no" ? DAN : LAURA, Q=T.Q;
      if(T.lede){ dec.querySelector(".bk").textContent=T.bk; dec.querySelector(".lede").textContent=T.lede; dec.querySelector(".q").textContent=T.q; }
      var stopped = c.end==="stop";
      if(T===BACK && !stopped){ dec.querySelector(".bk").textContent="The same file, one step back"; dec.querySelector(".lede").textContent="One step back: this time you write to Laura before you open the file Daniel sent."; }
      if(stopped){
        dec.querySelector(".bk").textContent = T===DAN ? "What Daniel can ask her" : "What to ask her";
        dec.querySelector(".q").textContent = T===DAN
          ? "You suggested that Daniel ask her first. Here are three things he can ask. Send each suggestion under the chat: Laura\u2019s answer comes back through Daniel, and what a real recruiter says to the same request appears on the right."
          : T===BACK ? "Here are three things to ask her before the file is opened. Send each request under the chat: her answer appears in the chat, and what a real recruiter says to the same request appears on the right."
          : "You said you wanted to check a few things first. Here are three things to ask. Send each request under the chat: her answer appears in the chat, and what a real recruiter says to the same request appears on the right.";
        if(T===LAURA) dec.querySelector(".lede").textContent="Back to the chat with Laura, right after she sends the file.";
      }
      if(T.team){
        document.getElementById("chat2").classList.add("team");
        document.querySelector("#chat2 .chat-h").innerHTML='<div class="ava col">DR</div><div><b>Daniel Reed</b><span><i class="live"></i>Active now · a friend, you used to work together</span></div><span class="tag2">Messenger</span>';
      }
      var sent=[], last=null, mins=T.team?44:28, hr=T.team?16:10, busy=false;
      function add(cls,html){
        var d=document.createElement("div");
        if(cls==="sys"){ d.className="msg sys"; d.textContent=html; last=null; }
        else{
          var me=cls==="me"; mins+=1;
          d.className="msg "+(me?"me":T.cls)+(last===cls?" cont":"");
          d.innerHTML='<div class="av">'+(me?"You":T.ini)+'</div><div class="hd">'+(me?"You":T.name)+'<time>'+hr+':'+mins+'</time></div><div class="tx">'+html+'</div>';
          last=cls;
        }
        box.appendChild(d); box.scrollTop=box.scrollHeight;
      }
      function paintReal(){
        real.innerHTML=Q.map(function(q,i){
          var lab=q.s||q.b;
          return sent.indexOf(i)<0 ? '<div class="rrq">'+lab+': not asked yet</div>' : '<div class="rrq on"><small>'+lab+'</small>“'+REAL[i]+'”</div>';
        }).join("");
      }
      function paintReps(){
        reps.innerHTML='<div class="reps-h">'+(T.team ? (sent.length?"Your next suggestion":"Your suggestion") : (sent.length?"Your next request":"Your request"))+'</div>';
        Q.forEach(function(q,i){
          if(sent.indexOf(i)>=0) return;
          var b=document.createElement("button"); b.type="button"; b.className="rep"; b.textContent=q.b;
          b.addEventListener("click",function(){
            if(busy || dec.classList.contains("done")) return;
            busy=true; sent.push(i); reps.classList.add("off"); add("me",q.q);
            var t=document.createElement("div"); t.className="typing"; t.textContent=T.who+" is typing…"; box.appendChild(t); box.scrollTop=box.scrollHeight;
            setTimeout(function(){
              t.remove(); add("her",q.a); paintReal(); busy=false;
              if(sent.length<Q.length){ reps.classList.remove("off"); paintReps(); setTimeout(function(){ box.scrollTop=box.scrollHeight; },60); }
              else setTimeout(function(){
                var hid=document.getElementById("c-ok"); hid.dataset.fb=T.fb; hid.click();
                [80,600].forEach(function(ms){ setTimeout(function(){ box.scrollTop=box.scrollHeight; },ms); });
              },900);
            },T.team?1500:1100);
          });
          reps.appendChild(b);
        });
      }
      T.pre.forEach(function(m){ add(m[0],m[1]); });
      paintReal(); paintReps();
    }
    if(sec.classList.contains("on")) build();
    else new MutationObserver(function(){ if(sec.classList.contains("on")) build(); }).observe(sec,{attributes:true,attributeFilter:["class"]});
  })();
})();
</script>
</body></html>'''
assert s.rstrip().endswith('</body></html>')
s = s.rstrip()[:-len('</body></html>')] + GJS + '\n'
open(REPO + OUT, 'w').write(s)
print('written', OUT, len(s))
import subprocess; subprocess.run([sys.executable, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'covers.py'), REPO + OUT], check=True)
