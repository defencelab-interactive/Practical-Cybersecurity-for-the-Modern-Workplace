#!/usr/bin/env python3
"""Builds course 7 (a lost laptop) from the course 1 file.

Three parts, none of them a quiz:
  1. The reader finds a laptop on a train and looks inside it to learn whose it
     is, with a good reason to look. Nothing on it asks who they are.
  2. The same seat, and now the laptop is theirs. Two switches, then somebody
     less kind picks it up. They run it until nothing is lost.
  3. Three checks on their real laptop while the course waits, and a report.
No narrator. The person and the company in the example are invented.
"""
import sys, os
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
        '<title>Defence Lab &middot; Laptop Security: What a Lost Laptop Gives Away</title>')
if OUT.startswith('preview/'):
    s = s.replace('href="../preview/icons/edda-', 'href="icons/edda-')
s = one(s, '<h2 class="rt">How a breach unfolds</h2>', '<h2 class="rt">A lost laptop</h2>')
s = cut(s, '<p class="rd">', '</p>',
        '<p class="rd">What somebody finds on a laptop left on a train, and three things to check on your own.')

CSS = r'''
/* ===== course 7: a lost laptop ===== */
.opts.hid{display:none !important}
#gate.on{display:flex;flex-direction:column}
@media(min-width:1100px){ .scene.brd.on .dec{display:block} }
#gate .cue{display:none}
#gate h1{max-width:none;margin-bottom:14px}
@media(min-width:720px){ #gate h1{white-space:nowrap;font-size:clamp(28px,2.7vw,38px)} }
#gate .sub{max-width:none;margin-bottom:18px;text-wrap:pretty}
@media(min-width:1100px){ #gate .sub{font-size:20px;line-height:1.45} }
.scene.brd .lede{max-width:none;margin-bottom:10px;text-wrap:pretty}
.scene.brd .q{max-width:none;margin-bottom:18px;text-wrap:pretty}
.scene.brd .pay,#g-pay{margin-top:18px}
.scene.brd .pay p,#g-pay p{font-size:17px;max-width:none;text-wrap:pretty}
.vnote{font-size:11.5px;color:var(--tf);margin-top:10px}
#gate.done .vnote{display:none}

/* part 1: the found laptop */
.found{display:grid;gap:16px;width:100%;align-self:stretch}
.found>*{min-width:0}
.found .lap{align-self:start}

.win{min-width:0;overflow-wrap:anywhere}
.knowbtn{margin-top:12px}
@media(max-width:560px){ .dock{padding:4px 6px;justify-content:space-around;gap:0} .dock::after,.dock::before{display:none} .tsearch{display:none} .app{padding:4px 14px 6px} }
@media(min-width:900px){ .found{grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:22px;align-items:stretch} }
.lap{background:#1B2329;border-radius:14px 14px 6px 6px;padding:10px 10px 0;box-shadow:0 16px 32px rgba(0,0,0,.4);position:relative}
.lap::after{content:"";display:block;height:12px;margin:0 -22px;background:linear-gradient(#3A444B,#232B31);border-radius:0 0 12px 12px}
.scr{background:#E9EEF0;border-radius:6px;min-height:236px;display:grid;color:var(--ink);overflow:hidden}
.scr.shut{background:#0E1418;place-items:center}
.lid{appearance:none;cursor:pointer;font:inherit;font-size:16px;font-weight:600;color:#E9EEF0;background:rgba(52,183,125,.18);
 border:1px solid rgba(52,183,125,.6);border-radius:11px;padding:13px 22px}
.lid:hover{background:rgba(52,183,125,.3)}
.desk{display:flex;flex-direction:column;min-height:236px;background:linear-gradient(135deg,#27557F,#3A8796 60%,#6DB3A2)}
.wall{flex:1;display:flex;padding:8px 10px 7px;min-height:0;min-width:0}
.dock{display:flex;justify-content:center;align-items:center;gap:4px;background:rgba(236,241,243,.94);padding:4px 64px 4px 10px;position:relative;min-width:0}
.dock::before{content:"";width:16px;height:16px;margin-right:6px;flex:none;background:
 linear-gradient(#2F6FB0,#2F6FB0) 0 0/7px 7px no-repeat,linear-gradient(#2F6FB0,#2F6FB0) 9px 0/7px 7px no-repeat,
 linear-gradient(#2F6FB0,#2F6FB0) 0 9px/7px 7px no-repeat,linear-gradient(#2F6FB0,#2F6FB0) 9px 9px/7px 7px no-repeat}
.dock::after{content:"08:52";position:absolute;right:10px;top:50%;transform:translateY(-50%);font-size:11px;color:#44525A}
.app{appearance:none;cursor:pointer;font:inherit;font-size:12px;font-weight:600;background:transparent;color:var(--ink);border:0;border-radius:6px;
 padding:4px 8px 6px;display:flex;gap:6px;align-items:center;position:relative;white-space:nowrap}
.app svg{width:21px;height:21px;flex:none;display:block}
.tsearch{font-size:11px;color:#6A777E;background:#fff;border-radius:20px;padding:4px 34px 4px 10px;margin-right:6px;white-space:nowrap}
.app:hover{background:rgba(255,255,255,.7)}
.app.cur{background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.18)}
.app.vis::before{content:"";position:absolute;left:50%;bottom:0;width:14px;height:2.5px;margin-left:-7px;border-radius:2px;background:#9AA7AE}
.app.cur::before{background:#2F6FB0}
.app.vis::after{content:"\2713";position:absolute;right:0;top:-2px;width:12px;height:12px;border-radius:50%;background:#1F6A41;color:#fff;font-size:8px;display:grid;place-items:center}
.wc{margin-left:auto;display:flex;gap:11px;font-size:11px;color:#6A777E;flex:none;padding-left:8px;align-items:center}
.wbar .sp+.wc{margin-left:0}
.win{flex:1;min-width:0;display:flex;flex-direction:column;padding:12px 14px;font-size:13.5px;line-height:1.45}
.win.app-w{border-radius:7px;box-shadow:0 6px 18px rgba(0,0,0,.4);overflow:hidden}
.win h4{font-size:14.5px;font-weight:600;margin:0 0 8px;padding-bottom:7px;border-bottom:1px solid #D7DEE1}
.win ul{list-style:none;margin:0;padding:0;display:grid;gap:5px}
.win li{background:#fff;border:1px solid #D7DEE1;border-radius:7px;padding:6px 9px}
.win li b{font-weight:600}
.win .hello{color:#fff;font-size:14.5px;margin:auto;text-align:center;max-width:340px;text-shadow:0 1px 3px rgba(0,0,0,.4)}
.win mark{background:#F9EFD6;color:inherit;border-radius:3px;padding:0 3px;box-shadow:0 0 0 1px #D9A94B}
.seen{background:rgba(237,239,236,.06);border:1px solid var(--ln);border-radius:14px;padding:14px 16px;display:flex;flex-direction:column}
.seen-h{font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--gd);margin-bottom:9px}
.seen ul{list-style:none;margin:0;padding:0;display:grid;gap:7px}
.seen li{font-size:15px;line-height:1.4;color:var(--tn);padding-left:20px;position:relative}
.seen li::before{content:"";position:absolute;left:2px;top:.5em;width:8px;height:8px;border-radius:50%;background:var(--gd)}
.seen li.todo2{color:var(--tf)} .seen li.todo2::before{background:none;border:1.5px solid var(--tf);width:7px;height:7px}
.seen li b{color:var(--tw);font-weight:500}
.seen li small{display:block;font-size:13px;color:#E7C06F;margin-top:1px}
.knowbtn{appearance:none;cursor:pointer;font:inherit;font-size:15.5px;margin-top:auto;display:flex;justify-content:space-between;align-items:center;gap:12px;
 padding:12px 16px;border-radius:11px;border:1px solid rgba(52,183,125,.55);background:rgba(52,183,125,.16);color:var(--tw)}
.knowbtn i{font-style:normal;color:var(--ac)}
.knowbtn:hover{background:rgba(52,183,125,.26)}
.knowbtn[hidden]{display:none}
#gate.done .knowbtn{display:none}
#gate.done .app{pointer-events:none}


/* app windows drawn like the real things */
.win.app-w{padding:0;display:flex;flex-direction:column;background:#fff;font-size:12.5px;line-height:1.35}
.wbar{display:flex;gap:8px;align-items:center;padding:7px 10px;background:#F1F4F5;border-bottom:1px solid #D7DEE1;font-size:12px;color:#44525A;white-space:nowrap;overflow:hidden}
.wbar b{color:var(--ink);font-weight:600}
.wbar .sp{margin-left:auto;overflow:hidden;text-overflow:ellipsis}
.mrow{display:grid;grid-template-columns:22px 104px 1fr auto;gap:8px;align-items:center;padding:6px 10px;border-bottom:1px solid #EDF0F1}
.mrow i{width:22px;height:22px;border-radius:50%;font-style:normal;font-size:11px;font-weight:700;color:#fff;display:grid;place-items:center}
.mrow b{font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mrow span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:#44525A;min-width:0}
.mrow span em{font-style:normal;color:var(--ink);font-weight:500}
.mrow time{font-size:11px;color:#7A878E}
.mrow.un b,.mrow.un span em{font-weight:700}
.frow{display:grid;grid-template-columns:18px 1fr 78px 54px;gap:8px;align-items:center;padding:5px 10px;border-bottom:1px solid #EDF0F1}
.frow.hd{font-size:11px;color:#7A878E;padding:4px 10px;background:#FAFBFB}
.frow u{text-decoration:none;width:16px;height:18px;border-radius:2px;font-size:8px;font-weight:700;color:#fff;display:grid;place-items:center}
.frow b{font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.frow span{font-size:11.5px;color:#7A878E;white-space:nowrap}
.tabs{display:flex;align-items:center;gap:2px;padding-right:10px !important;background:#DDE3E6;padding:5px 6px 0}
.tabs>span:not(.wc){font-size:11.5px;padding:4px 10px;border-radius:6px 6px 0 0;color:#44525A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:40%}
.tabs>span.cur{background:#fff;color:var(--ink);font-weight:600}
.addr{display:flex;gap:6px;align-items:center;margin:5px 8px;padding:3px 10px;border-radius:20px;background:#F1F4F5;font-size:11.5px;color:#44525A;white-space:nowrap;overflow:hidden}
.hrh{display:flex;gap:12px;align-items:center;background:#1F4E79;color:#fff;padding:5px 10px;font-size:11.5px;white-space:nowrap;overflow:hidden}
.hrh b{font-weight:700;font-size:12.5px} .hrh span{opacity:.75} .hrh span.cur{opacity:1;border-bottom:2px solid #fff}
.hrb{display:grid;grid-template-columns:auto 1fr;gap:10px;padding:8px 10px;align-items:start}
.hrb .av{width:38px;height:38px;border-radius:50%;background:#C9D8E6;color:#1F4E79;font-weight:700;display:grid;place-items:center;font-size:14px}
.hrb dl{margin:0;display:grid;grid-template-columns:auto 1fr;gap:2px 10px;font-size:12px}
.hrb dt{color:#7A878E;white-space:nowrap} .hrb dd{margin:0;font-weight:500;min-width:0}
.pwd{margin-top:auto;padding:4px 10px;background:#FFF8E5;border-top:1px solid #EAD9A8;font-size:11.5px;color:#6A5518;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
@media(max-width:560px){ .mrow{grid-template-columns:22px 74px 1fr} .mrow time{display:none} .frow{grid-template-columns:18px 1fr 54px} .frow span:nth-of-type(1){display:none} .hrh span:nth-of-type(n+3){display:none} }
html.staged .win.app-w{font-size:12px;padding:0}

/* part 2: now it is yours */
.swrow{display:grid;gap:10px;margin:0 0 14px}
@media(min-width:720px){ .swrow{grid-template-columns:1fr 1fr auto;align-items:stretch} }
.sw{appearance:none;cursor:pointer;font:inherit;text-align:left;background:linear-gradient(#fff,#F6F8F6);color:var(--ink);border:2px solid #E4E7E3;
 border-radius:13px;padding:12px 16px;display:flex;gap:13px;align-items:center;box-shadow:0 8px 18px rgba(0,0,0,.24)}
.sw .tg2{flex:none;width:44px;height:25px;border-radius:20px;background:#C9D0CB;position:relative;transition:background .18s}
.sw .tg2::after{content:"";position:absolute;top:3px;left:3px;width:19px;height:19px;border-radius:50%;background:#fff;transition:left .18s;box-shadow:0 1px 3px rgba(0,0,0,.3)}
.sw.on .tg2{background:#2EAD6B}
.sw.on .tg2::after{left:22px}
.sw b{display:block;font-size:15.5px;font-weight:600}
.sw span{display:block;font-size:13px;color:var(--ink-m)}
.sw.on{border-color:#2EAD6B}
.runbtn{appearance:none;cursor:pointer;font:inherit;font-size:15.5px;display:inline-flex;align-items:center;justify-content:space-between;gap:12px;
 padding:12px 18px;border-radius:11px;border:1px solid rgba(52,183,125,.55);background:rgba(52,183,125,.16);color:var(--tw)}
.runbtn i{font-style:normal;color:var(--ac)}
.runbtn:hover{background:rgba(52,183,125,.26)}
.runbtn:disabled{opacity:.42;cursor:default}
.dec.done .runbtn{display:none}
.dec.done .sw{pointer-events:none}
.moves{display:grid;gap:10px}
@media(min-width:720px){ .moves{grid-template-columns:1fr 1fr} }
.mv{background:rgba(237,239,236,.06);border:1.5px solid var(--ln);border-radius:13px;padding:13px 16px;min-height:112px;transition:border-color .25s,background .25s}
.mv small{display:block;font-family:var(--mono);font-size:10px;letter-spacing:.13em;text-transform:uppercase;color:var(--tf);margin-bottom:5px}
.mv b{display:block;font-size:16.5px;font-weight:500;color:var(--tw);margin-bottom:5px}
.mv p{font-size:15px;line-height:1.45;color:var(--tm)}
.mv.lost{border-color:rgba(224,87,79,.7);background:rgba(224,87,79,.1)} .mv.lost p{color:#F3B3AE}
.mv.kept{border-color:rgba(52,183,125,.7);background:rgba(52,183,125,.1)} .mv.kept p{color:#A7E3C4}
.blog{margin-top:14px;font-size:16.5px;line-height:1.5;color:var(--tn);min-height:1.5em;text-wrap:pretty}
.blog b{color:var(--tw);font-weight:500}
.dec.done .blog,.dec.done .showbtn{display:none}
.showbtn{appearance:none;cursor:pointer;font:inherit;font-size:14.5px;margin-top:10px;padding:8px 16px;border-radius:10px;border:1px dashed var(--ln);background:none;color:var(--tn)}
.showbtn:hover{border-color:var(--ac);color:var(--tw)}
.showbtn[hidden]{display:none}

/* part 3: the checks */
.trk{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 16px}
.trk span{font-family:var(--mono);font-size:10.5px;letter-spacing:.11em;text-transform:uppercase;border:1px solid var(--ln);border-radius:20px;
 padding:5px 12px;color:var(--tf);display:flex;align-items:center;gap:7px}
.trk span i{width:7px;height:7px;border-radius:50%;background:currentColor;opacity:.5}
.trk span.now{color:var(--tw);border-color:rgba(237,239,236,.5)}
.trk span.good{color:#6FD6A4;border-color:rgba(52,183,125,.6)} .trk span.good i{opacity:1}
.trk span.bad{color:#F08A82;border-color:rgba(224,87,79,.6)} .trk span.bad i{opacity:1}
.trk span.soft{color:#E7C06F;border-color:rgba(217,169,75,.6)} .trk span.soft i{opacity:1}
.chk{display:grid;gap:16px}
.chk-why{font-size:17px;line-height:1.5;color:var(--tn);margin:0 0 14px;text-wrap:pretty}
.todo{background:linear-gradient(#fff,#F6F8F6);color:var(--ink);border-radius:14px;padding:14px 18px 14px;box-shadow:0 10px 22px rgba(0,0,0,.28)}
.todo-h{display:flex;justify-content:space-between;gap:10px;align-items:center;font-family:var(--mono);font-size:10px;letter-spacing:.13em;
 text-transform:uppercase;color:var(--ink-f);margin-bottom:9px;flex-wrap:wrap}
.todo-h b{font-weight:500;color:#1F6A41;display:flex;align-items:center;gap:6px}
.todo-h b::before{content:"";width:7px;height:7px;border-radius:50%;background:#2EAD6B;animation:qvpulse 1.8s ease-in-out infinite}
.ospick{display:flex;gap:5px;align-items:center}
.ospick>span{font-family:var(--body);font-size:14px;letter-spacing:0;text-transform:none;color:var(--ink);font-weight:600;margin-right:4px}
.ospick button{appearance:none;cursor:pointer;font:inherit;font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;
 background:#fff;border:1.5px solid #B9C4BD;border-radius:20px;padding:6px 16px;color:var(--ink);font-size:11.5px;font-weight:600}
.ospick button.cur{background:#1F6A41;border-color:#1F6A41;color:#fff}
.todo ol{margin:0;padding:0;list-style:none;display:grid;gap:10px;counter-reset:st}
@media(min-width:900px){ .todo ol{grid-template-columns:repeat(3,1fr);gap:0} .todo li+li{border-left:1px solid var(--line);padding-left:18px;margin-left:18px} }
.todo li{font-size:15px;line-height:1.42;counter-increment:st;display:flex;gap:10px;align-items:flex-start}
.todo li::before{content:counter(st);flex:none;width:24px;height:24px;border-radius:50%;background:#E2F4EA;color:#1F6A41;font-weight:700;font-size:13px;display:grid;place-items:center;margin-top:-1px}
.todo li em{font-style:normal;font-weight:600}
.chk-q{font-size:16.5px;font-weight:500;color:var(--tw);margin:0 0 10px}
.res{display:grid;gap:8px}
@media(min-width:900px){ .res{grid-template-columns:repeat(4,1fr);gap:10px} .res .rs.lite{grid-column:1/-1;justify-self:start} .res .rs:not(.lite){min-height:66px;display:flex;align-items:center} }
.rs{appearance:none;cursor:pointer;font:inherit;font-size:15px;text-align:left;line-height:1.35;background:#fff;color:var(--ink);
 border:1.5px solid var(--line);border-radius:11px;padding:11px 14px;transition:border-color .16s,background .16s}
.rs:hover{border-color:var(--acd)}
.rs.sel{border-color:var(--gd);background:#F9F1E2}
.rs.lite{background:rgba(237,239,236,.1);border:1.5px solid rgba(237,239,236,.45);color:var(--tw);font-size:14.5px;padding:9px 16px}
.rs.lite:hover{border-color:var(--ac);background:rgba(237,239,236,.16)}
.dec.done .rs:not(.sel){display:none}
.dec.done .rs.sel{pointer-events:none;min-height:0 !important;max-width:560px}
.dec.done .res{grid-template-columns:1fr}
.dec.done .chk-q,.dec.done .todo-h b,.dec.done .ospick{display:none}
.yrow .yl{white-space:nowrap}
.yrow .yv{text-wrap:pretty}

html.staged .gate h1{font-size:32px;margin-bottom:8px}
html.staged .gate .tag{margin-bottom:8px}
html.staged #gate .sub{font-size:16.5px;line-height:1.42;margin-bottom:12px}
html.staged .scr,html.staged .desk{min-height:258px}
html.staged #gate.done .scr,html.staged #gate.done .desk{min-height:204px}
html.staged .win.app-w{font-size:13.5px}
html.staged .mrow,html.staged .frow{padding-top:7px;padding-bottom:7px}
html.staged #gate.done .mrow,html.staged #gate.done .frow{padding-top:4px;padding-bottom:4px}
html.staged #gate.done .wall{padding-top:6px;padding-bottom:5px}
html.staged .win{font-size:13px;padding:10px 12px}
html.staged #gate.done .sub{display:none}

html.staged #gate.done .seen li{font-size:13.5px}
html.staged .seen li{font-size:14px}
html.staged .scene.brd.told .lede,html.staged .scene.brd .lede{font-size:25px;line-height:1.22;margin-bottom:8px}
html.staged .scene.brd .q{font-size:16.5px;margin-bottom:12px}
html.staged .sw{padding:9px 14px}
html.staged .dec[data-k="r2"].done .q{display:none}
html.staged .mv{min-height:96px;padding:10px 14px}
html.staged .mv p{font-size:14px}
html.staged .blog{font-size:15.5px;margin-top:10px}
html.staged .trk{margin-bottom:10px}
html.staged .chk{gap:12px}
html.staged .chk-why{font-size:15.5px;line-height:1.45;margin-bottom:10px}
html.staged .todo{padding:11px 16px 12px}
html.staged .todo li{font-size:14px}
html.staged .rs{padding:8px 13px;font-size:14px}
html.staged .res .rs:not(.lite){min-height:54px}
html.staged .rs.lite{padding:6px 13px;font-size:13px}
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
            <p class="chk-q" data-f="ask">What do you see there?</p>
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
  <!-- Part 1. The reader has a decent reason to look inside somebody else's
       laptop, and finds that nothing stops them. -->
  <section class="gate step" id="gate" data-mood="rgba(78,124,168,.15)">
      <div class="tag">Laptop security</div>
      <h1>Somebody left a laptop on the train.</h1>
      <p class="sub">It is on the seat next to you, the train is empty, and there is no name on it. To give it back you need three things: the owner&rsquo;s name, the company, and a phone number. Look inside until you have all three.</p>
      <div class="found">
        <div class="lap"><div class="scr shut" id="scr"><button type="button" class="lid" id="lid">Open the lid</button></div></div>
        <div class="seen">
          <div class="seen-h">What you need to give it back</div>
          <ul id="seenlist"></ul>
          <button type="button" class="knowbtn" id="knowbtn" hidden><span>I have all three</span><i>&rarr;</i></button>
        </div>
      </div>
      <div class="vnote">An invented example. Ana Ribeiro, Kestrel Freight and Linden Bank are not real.</div>
      <div class="opts hid" id="g-opts"><button type="button" class="opt" id="g-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button></div>
      <div class="pay" id="g-pay">
        <span class="vt" id="g-vt">What just happened</span>
        <p class="fb"></p>
        <div class="cue"><i>&darr;</i> Keep going</div>
      </div>
  </section>

  <!-- 1 -->
  <!-- Part 2. The same seat. The laptop is the reader's, and the next person
       to pick it up wants what is on it. -->
  <section class="scene step two brd" data-stage="Now it is yours" data-mood="rgba(224,87,79,.13)">
    <div class="dec" data-k="r2" data-noconf="1">
        <div class="beat"><i></i><span class="bk">Now it is yours</span></div>
        <p class="lede">Now imagine the laptop is yours, and the person who finds it does not plan to give it back.</p>
        <p class="q">You looked inside to find the owner. He looks inside to take what he can use: your email, your files, your saved passwords. Set the two switches the way you think protects you, then press &ldquo;Leave it on the train&rdquo; and watch what he does.</p>
        <div class="swrow">
          <button type="button" class="sw" data-s="lock" aria-pressed="false"><span class="tg2"></span><div><b>The screen locks by itself</b><span>After a few minutes it asks for your password</span></div></button>
          <button type="button" class="sw" data-s="enc" aria-pressed="false"><span class="tg2"></span><div><b>The disk is encrypted</b><span>The files cannot be read without your sign-in</span></div></button>
          <button type="button" class="runbtn" id="leavebtn"><span>Leave it on the train</span><i>&rarr;</i></button>
        </div>
        <div class="moves">
          <div class="mv" id="mv1"><small>His first move</small><b>He opens the lid</b><p>Not tried yet.</p></div>
          <div class="mv" id="mv2"><small>His second move</small><b>He takes the disk out and plugs it into his own computer</b><p>Not tried yet.</p></div>
        </div>
        <div class="blog" id="log2" aria-live="polite">Both switches are off, the way they were on the laptop you found. Change them or leave them, then let him try.</div>
        <button type="button" class="showbtn" id="showbtn" hidden>Show me what stops him</button>
        <div class="opts hid"><button type="button" class="opt" id="r-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button><button type="button" class="opt" id="r-no" tabindex="-1"><span class="mk"></span></button></div>
        <div class="pay">
          <span class="vt" id="r-vt">What stopped him</span>
          <p class="fb"></p>
        </div>
    </div>
  </section>
''' + scene('k1', 'Screen lock', 'rgba(78,124,168,.17)') + scene('k2', 'Disk encryption', 'rgba(237,239,236,.05)') + scene('k3', 'Who to tell', 'rgba(52,183,125,.17)') + r'''
  <section class="recap step" data-mood="rgba(52,183,125,.14)">
    <div class="yours" id="yours" hidden>
      <div class="yh">Your laptop today</div>
      <div class="yrow" id="y-lock"><span class="yl">Screen lock</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-enc"><span class="yl">Disk encryption</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-rep"><span class="yl">Who to tell</span><span class="yv">&mdash;</span></div>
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
        'var EXP={ work:"unknown", dwell:null, plan:{}, found:null, mine:null, chk:{} };\n  window.__eddaAsked=true;')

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
    [["lock","y-lock"],["enc","y-enc"],["rep","y-rep"]].forEach(function(p){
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
   "Now imagine the laptop is yours",
   "Now check your real laptop",
   "Second check: the disk",
   "Third check: who to tell",
   "See the report on your laptop"
  ];
  '''
s = cut(s, 'var PROMPTS=[', 'function show(i){', PROMPTS)
s = one(s, '{sel:"#g-opts", side:"side", t:"Pick one. The page then shows what actually happens"}',
        '{sel:"#no-such-thing", side:"up", t:""}')

GJS = r'''<script>
/* Course 7: a lost laptop. */
(function(){
  if(window.__SHELL) return;
  var E=window.__expo||{}; E.chk=E.chk||{};
  var I={
    docs:'<path d="M2 6.5A1.5 1.5 0 0 1 3.5 5h5l2 2.2H20.5A1.5 1.5 0 0 1 22 8.7V10H2z" fill="#E0A224"/><rect x="2" y="8.6" width="20" height="11.4" rx="1.6" fill="#F5C445"/>',
    mail:'<rect x="2" y="4.5" width="20" height="15" rx="2.4" fill="#2F7FD6"/><path d="m4.5 8 7.5 5.2L19.5 8" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
    web:'<circle cx="12" cy="12" r="10" fill="#1E9A8A"/><path d="M2.5 12h19M12 2.3c3.6 3.2 3.6 16.2 0 19.4M12 2.3c-3.6 3.2-3.6 16.2 0 19.4" fill="none" stroke="#fff" stroke-width="1.5"/>'
  };
  function ic(k){ return '<svg viewBox="0 0 24 24" aria-hidden="true">'+I[k]+'</svg>'; }

  /* ---------- part 1 ---------- */
  (function(){
    var scr=document.getElementById("scr"), list=document.getElementById("seenlist"), know=document.getElementById("knowbtn"),
        gate=document.getElementById("gate"); if(!scr) return;
    var APPS={
      docs:{name:"File Explorer", need:"The owner’s name", got:"Ana Ribeiro", also:"From the folder path. In the folder: payroll for 214 people and her passport scan.",
        html:'<div class="wbar"><b>Documents</b><span class="sp">This PC &rsaquo; Users &rsaquo; <mark>Ana Ribeiro</mark> &rsaquo; Documents</span><span class="wc"><span>&#8212;</span><span>&#9744;</span><span>&#10005;</span></span></div>'+
          '<div class="frow hd"><span></span><span>Name</span><span>Date modified</span><span>Size</span></div>'+
          '<div class="frow"><u style="background:#1E7B45">X</u><b>Payroll-November.xlsx</b><span>Today 08:40</span><span>1.2 MB</span></div>'+
          '<div class="frow"><u style="background:#1E7B45">X</u><b>Customers-full-list.xlsx</b><span>Yesterday</span><span>2.8 MB</span></div>'+
          '<div class="frow"><u style="background:#C0392B">PDF</u><b>Passport-scan.pdf</b><span>12 October</span><span>640 KB</span></div>'+
          '<div class="frow"><u style="background:#2B5797">W</u><b>Morrow-Lind-contract-draft.docx</b><span>3 November</span><span>88 KB</span></div>'},
      mail:{name:"Mail", need:"The company", got:"Kestrel Freight", also:"From her work inbox. Next to it: a contract price and a bank alert.",
        html:'<div class="wbar"><b>Inbox</b><span>2 unread</span><span class="sp">a.ribeiro@<mark>kestrelfreight</mark>.example</span><span class="wc"><span>&#8212;</span><span>&#9744;</span><span>&#10005;</span></span></div>'+
          '<div class="mrow un"><i style="background:#2F6FB0">P</i><b>Payroll Team</b><span><em>November run approved</em> &middot; 214 employees, file attached</span><time>09:12</time></div>'+
          '<div class="mrow un"><i style="background:#8A5A9E">M</i><b>Morrow &amp; Lind</b><span><em>Re: Contract renewal</em> &middot; our final price for next year is</span><time>08:47</time></div>'+
          '<div class="mrow"><i style="background:#2E8B6B">L</i><b>Linden Bank</b><span><em>Security alert</em> &middot; a new device signed in to your account</span><time>Mon</time></div>'+
          '<div class="mrow"><i style="background:#B9772B">I</i><b>IT Help Desk</b><span><em>Your password expires in 5 days</em> &middot; change it before Friday</span><time>Mon</time></div>'},
      web:{name:"Browser", need:"A phone number", got:"07700 900142", also:"From her HR profile, already signed in. Next to it: payslips and a saved bank password.",
        html:'<div class="tabs"><span class="cur">My profile &middot; Kestrel People</span><span>Linden Bank &middot; Sign in</span><span class="wc"><span>&#8212;</span><span>&#9744;</span><span>&#10005;</span></span></div>'+
          '<div class="addr">&#128274; people.kestrelfreight.example/me</div>'+
          '<div class="hrh"><b>Kestrel People</b><span>Home</span><span class="cur">My profile</span><span>Payslips</span><span>Time off</span></div>'+
          '<div class="hrb"><div class="av">AR</div><dl><dt>Department</dt><dd>Finance &middot; Payroll</dd><dt>Mobile</dt><dd><mark>07700 900142</mark></dd><dt>Salary paid to</dt><dd>Linden Bank &middot;&middot;&middot;&middot; 4417</dd><dt>Latest payslip</dt><dd>November &middot; View PDF</dd></dl></div>'+
          '<div class="pwd">Saved passwords: Linden Bank, Kestrel Mail and 12 more</div>'}
    };
    var seen=[], opened=false;
    function paintSeen(){
      list.innerHTML=["docs","mail","web"].map(function(k){
        var a=APPS[k];
        return seen.indexOf(k)<0 ? '<li class="todo2">'+a.need+'</li>' : '<li><b>'+a.need+': '+a.got+'</b><small>'+a.also+'</small></li>';
      }).join("");
      know.hidden=seen.length<3;
    }
    paintSeen();
    function show(k){
      if(gate.classList.contains("done")) return;
      if(seen.indexOf(k)<0) seen.push(k);
      scr.querySelectorAll(".app").forEach(function(a){ a.classList.toggle("cur",a.dataset.a===k); if(seen.indexOf(a.dataset.a)>=0) a.classList.add("vis"); });
      var w=scr.querySelector(".win"); w.className="win app-w"; w.innerHTML=APPS[k].html;
      paintSeen();
    }
    document.getElementById("lid").addEventListener("click",function(){
      opened=true; scr.classList.remove("shut");
      scr.innerHTML='<div class="desk"><div class="wall"><div class="win"><p class="hello">The desktop is open. Nothing asked you for a password. Click the three icons in the taskbar below.</p></div></div><div class="dock"><span class="tsearch">Search</span>'+["docs","mail","web"].map(function(k){
        return '<button type="button" class="app" data-a="'+k+'" title="'+APPS[k].name+'" aria-label="'+APPS[k].name+'">'+ic(k)+'</button>'; }).join("")+'</div></div>';
      scr.querySelectorAll(".app").forEach(function(a){ a.addEventListener("click",function(){ show(a.dataset.a); }); });
      paintSeen();
    });
    know.addEventListener("click",function(){
      if(gate.classList.contains("done")) return;
      E.found={seen:seen.slice()};
      var fb="You have what you need: Ana Ribeiro, Kestrel Freight, 07700 900142. To get those three things you went through her documents folder, her work inbox and her HR profile. Next to them were a payroll file with 214 people\u2019s salaries and bank accounts, a scan of her passport, her payslips, and a saved password to her bank. You only wanted to give the laptop back, and nothing on it asked who you were.";
      var hid=document.getElementById("g-ok"); hid.dataset.fb=fb; hid.click();
    });
  })();

  /* ---------- part 2 ---------- */
  (function(){
    var btn=document.getElementById("leavebtn"); if(!btn) return;
    var dec=btn.closest(".dec"), log=document.getElementById("log2"), m1=document.getElementById("mv1"), m2=document.getElementById("mv2");
    var on={lock:false,enc:false}, tries=0, busy=false;
    dec.querySelectorAll(".sw").forEach(function(sw){
      sw.addEventListener("click",function(){
        if(busy || dec.classList.contains("done")) return;
        var k=sw.dataset.s; on[k]=!on[k]; sw.classList.toggle("on",on[k]); sw.setAttribute("aria-pressed",String(on[k]));
        [m1,m2].forEach(function(m){ m.className="mv"; m.querySelector("p").textContent="Not tried yet."; });
        log.textContent="Press “Leave it on the train” to see what he gets with the switches set like this.";
      });
    });
    function setMv(m,cls,t){ m.className="mv "+cls; m.querySelector("p").textContent=t; }
    var showb=document.getElementById("showbtn"), shown=false;
    showb.addEventListener("click",function(){
      if(busy || dec.classList.contains("done")) return;
      shown=true; on.lock=on.enc=true;
      dec.querySelectorAll(".sw").forEach(function(sw){ sw.classList.add("on"); sw.setAttribute("aria-pressed","true"); });
      run();
    });
    btn.addEventListener("click",function(){ run(); });
    function run(){
      if(busy || dec.classList.contains("done")) return;
      busy=true; btn.disabled=true; showb.hidden=true; if(!shown) tries++;
      [m1,m2].forEach(function(m){ m.className="mv"; m.querySelector("p").textContent="…"; });
      log.textContent="He picks the laptop up from the seat and takes it home.";
      setTimeout(function(){
        if(on.lock) setMv(m1,"kept","The screen asks for a password. He tries a few and gives up.");
        else setMv(m1,"lost", on.enc ? "The desktop opens. You were still signed in, so the disk is unlocked and he reads everything."
                                    : "The desktop opens. Your email, your files and your saved sign-ins are in front of him.");
      },1100);
      setTimeout(function(){
        if(on.enc && !on.lock) setMv(m2,"lost","He does not need to. The laptop is open in front of him, and he copies the files straight from it.");
        else if(on.enc) setMv(m2,"kept","His computer shows the disk as unreadable. Without your sign-in the files are scrambled.");
        else setMv(m2,"lost", on.lock ? "Every file opens on his computer. The password screen was on the laptop, not on the disk."
                                     : "Every file opens on his computer, and he no longer needs the laptop at all.");
      },2400);
      setTimeout(function(){
        busy=false; btn.disabled=false;
        if(on.lock && on.enc){
          E.mine={tries:tries};
          var hid=document.getElementById((tries===1&&!shown)?"r-ok":"r-no");
          hid.dataset.fb=(shown?"The course switched both on for you. ":"")+"With both on he has a laptop he can sell, and nothing of yours. The two switches stop two different moves: the lock stops the lid, and encryption stops the disk. Either one alone leaves the other way in."+((tries>1&&!shown)?" It took you "+tries+" tries to see that, which is how most people learn it.":"");
          hid.click();
          var vt=document.getElementById("r-vt"); if(vt){ vt.textContent="Both switches, together"; vt.classList.remove("miss"); }
          return;
        }
        log.innerHTML = (!on.lock && !on.enc) ? "<b>He has everything, exactly as you had on the laptop you found.</b> Turn on what you think would have stopped him, and leave the laptop again."
          : (on.lock && !on.enc) ? "<b>The password screen held him up for ten minutes.</b> Then he took the disk out, and the disk has no password screen. Change the switches and leave the laptop again."
          : "<b>Encryption did not help here, because the laptop was open.</b> It protects a laptop that is locked or switched off. Change the switches and leave the laptop again.";
        showb.hidden=false;
      },3300);
    }
  })();

  /* ---------- part 3 ---------- */
  var CHECKS=[
   {id:"lock", k:"k1", pill:"Screen lock", beat:"Check 1 of 3",
    q:"Does your laptop ask for your password after you walk away?",
    why:"This is the first switch from the train, on your real laptop. The setting to look for covers every time you forget to lock the screen yourself.",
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
      later:"Then do this one first when you are back at your laptop. It takes under a minute."}},
   {id:"enc", k:"k2", pill:"Disk encryption", beat:"Check 2 of 3",
    q:"Is the disk inside your laptop encrypted?",
    why:"This is the second switch from the train. Without it, the password screen protects the laptop and not the files: the disk can be taken out and read on another computer.",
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
   {id:"rep", k:"k3", pill:"Who to tell", beat:"Check 3 of 3", noos:1, ask:"Which of these is true for you?",
    q:"If your laptop went missing tonight, who would you tell, and how?",
    why:"IT can sign your laptop out of everything and wipe it from a distance, but only after somebody tells them. The hours between losing it and reporting it are the ones that count.",
    steps:{
      win:["Find how your company wants a lost laptop reported: a help desk number, or a page on the intranet.","Ask yourself whether you could reach it <em>without the laptop</em>, from your phone, at ten in the evening.","If not, save the number in your phone now."]},
    res:{
      win:[["good","The number is saved in my phone"],["bad","I know where it is, but only on my laptop"],["managed","There is a page I can open from my phone"],["lost","I do not know who I would tell"]]},
    say:{
      good:"Then you can report it from the station platform, before you are even home. Report it the same evening: nobody is blamed for losing a laptop, and every hour of delay is an hour it stays signed in.",
      bad:"Then the laptop takes the answer with it. Open the intranet now, find the help desk number, and save it in your phone under a name you will recognise.",
      managed:"That works, as long as the page opens from your phone without the laptop. Try it once now, so that you know it does.",
      lost:"Ask your manager or IT today how a lost laptop is reported, and save the number in your phone. If nobody knows, that is a gap in the process, and it is worth saying so.",
      later:"Then find it the next time you are on the intranet, and save the number in your phone."}}
  ];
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
    rep:{good:["held","The number to report a loss is in your phone.",null],
         bad:["open","The number is only on the laptop you would have lost.","Save the help desk number in your phone."],
         managed:["held","There is a page you can open from your phone.",null],
         lost:["open","You do not know who you would tell.","Ask how a lost laptop is reported, and save the number."],
         later:["unsure","Not checked yet.","Find how a lost laptop is reported."]}
  };
  var STATE={good:"good",managed:"good",bad:"bad",lost:"soft",later:"soft"};
  var os=/Mac|iPhone|iPad/.test(navigator.platform||"") ? "mac" : "win";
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
      var o=c.noos?"win":os;
      f("beat").textContent=c.beat; f("q").textContent=c.q; f("why").textContent=c.why;
      if(c.ask) f("ask").textContent=c.ask;
      var head=f("os");
      if(c.noos) head.textContent="Do this now";
      else{
        head.innerHTML='<span class="ospick"><span>My laptop is a</span><button type="button" data-o="win"'+(os==="win"?' class="cur"':'')+'>Windows</button><button type="button" data-o="mac"'+(os==="mac"?' class="cur"':'')+'>Mac</button></span>';
        head.querySelectorAll("button").forEach(function(b){ b.addEventListener("click",function(){ os=b.dataset.o; E.os=os; fill(); }); });
      }
      f("steps").innerHTML=c.steps[o].map(function(x){ return "<li><span>"+x+"</span></li>"; }).join("");
      var res=f("res"); res.innerHTML="";
      c.res[o].concat([["later","I cannot check this right now"]]).forEach(function(r){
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
  fill();
})();
</script>
</body></html>'''
assert s.rstrip().endswith('</body></html>')
s = s.rstrip()[:-len('</body></html>')] + GJS + '\n'
open(REPO + OUT, 'w').write(s)
print('written', OUT, len(s))
import subprocess; subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'covers.py'), REPO + OUT], check=True)
