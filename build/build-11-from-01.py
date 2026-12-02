#!/usr/bin/env python3
"""Builds course 11 (what else is inside the file you send) from the course 1 file.

  0. A spreadsheet for a hotel. The reader hides or deletes columns and a
     second sheet, sends the file, and sees what the hotel can open in it.
  1. Edda introduces herself, tied to the file that was just sent.
  2. One question about the reader's own habit; Edda tells the PSNI case.
  3. A Word proposal for a client. Nothing is marked: the earlier price and a
     manager's note are only visible under Review, All Markup.
  4. A summary made of what the reader did; Edda says how to check a file.
The companies and the people are invented. The case is real (FACT-CHECK).
"""
import sys, os
REPO = '/home/claude/defencelab-interactive/practical-cybersecurity-for-the-modern-workplace/'
OUT = sys.argv[1] if len(sys.argv) > 1 else 'preview/11-data-classification.html'
s = open(REPO + 'courses/01-security-basics.html').read()

def cut(s, a, b, new):
    assert s.count(a) == 1, a
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]

def one(s, a, b):
    assert s.count(a) == 1, (a, s.count(a))
    return s.replace(a, b)

TITLE = 'Handling Data: What Else Is Inside the File You Send'
s = one(s, '<title>Defence Lab &middot; Two-Step Login: Why a Password Alone Is Not Enough</title>',
        '<title>Defence Lab &middot; ' + TITLE + '</title>')
if OUT.startswith('preview/'):
    s = s.replace('href="../preview/icons/edda-', 'href="icons/edda-')
s = one(s, '<h2 class="rt">How a breach unfolds</h2>', '<h2 class="rt">What else is in the file</h2>')
s = cut(s, '<p class="rd">', '</p>',
        '<p class="rd">A spreadsheet and a document to send outside your company. What they still hold besides what is on the screen, and how to check.')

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
/* ===== course 11: the spreadsheet and the document ===== */
.x11{overflow:hidden;background:#fff;color:var(--ink);border-radius:14px;box-shadow:0 12px 26px rgba(0,0,0,.34);display:flex;flex-direction:column;position:relative;min-width:0}
.x11-h{display:flex;gap:10px;align-items:center;padding:8px 14px;border-bottom:1px solid #E3E7EA}
.x11-h u{text-decoration:none;width:24px;height:24px;border-radius:6px;background:#1D7044;display:grid;place-items:center;color:#fff;font-weight:700;font-size:13px;flex:none}
.x11-h u.w{background:#2B579A}
.x11-h b{font-size:14px;font-weight:700;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.x11-h em{font-style:normal;font-size:12px;color:#B03A31;font-weight:600;white-space:nowrap}
.x11-undo{appearance:none;margin-left:auto;font:inherit;font-size:12.5px;color:#26323A;background:#F1F4F5;border:1px solid #C9D3D8;border-radius:8px;padding:4px 10px;cursor:pointer;flex:none}
.x11-undo:disabled{opacity:.45;cursor:default}
.x11-g{overflow-x:auto;flex:1}
.x11-t{border-collapse:collapse;width:100%;font-size:13px;line-height:1.25}
.x11-t th,.x11-t td{border:1px solid #DDE3E6;padding:4px 8px;text-align:left;white-space:nowrap}
.x11-t th{background:#F1F4F5;color:#51616A;font-weight:600;font-size:12px;text-align:center;padding:0}
.x11-t th.rn,.x11-t td.rn{width:26px;text-align:center;color:#7A878E;background:#F1F4F5;font-size:11px;padding:4px 0}
.x11-t th button{appearance:none;font:inherit;color:inherit;background:none;border:0;width:100%;padding:4px 6px;cursor:pointer;display:flex;gap:5px;justify-content:center;align-items:center}
.x11-t th button i{font-style:normal;font-size:9px;color:#7A878E}
.x11-t th button:hover,.x11-t th.open button{background:#D7E9DD;color:#1D7044}
.x11-t th.gap{width:7px;min-width:7px;background:#1D7044;padding:0}
.x11-t th.gap button{padding:0;height:22px;color:#fff;font-size:9px}
.x11-t td.gapc{padding:0;background:#E7F1EA;border-left:2px solid #1D7044;border-right:2px solid #1D7044}
.x11-t tr.hd td{font-weight:700;background:#FAFBFB}
.x11-t .lk{background:#FBE3E1 !important;color:#7E241D}
.x11-t th.lk{box-shadow:inset 0 -3px 0 #D2493F}
.x11-t th.lk small{display:block;font-size:9.5px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;padding:0 4px 2px}
.x11-t td.more{color:#7A878E;font-style:italic}
.x11-tabs{display:flex;align-items:stretch;gap:2px;padding:0 10px;background:#F1F4F5;border-top:1px solid #DDE3E6;min-height:30px}
.x11-tab{appearance:none;font:inherit;font-size:12.5px;color:#51616A;background:none;border:0;border-top:3px solid transparent;padding:4px 12px;cursor:pointer}
.x11-tab.on{background:#fff;color:#1D7044;font-weight:700;border-top-color:#1D7044}
.x11-tab.lk{background:#FBE3E1;color:#7E241D;border-top-color:#D2493F;font-weight:700}
.x11-car{appearance:none;font:inherit;font-size:10px;color:#51616A;background:none;border:0;padding:0 8px 0 2px;margin-left:-6px;cursor:pointer}
.x11-car:hover{color:#1D7044}
.x11-menu{position:absolute;z-index:6;background:#fff;border:1px solid #C9D3D8;border-radius:10px;box-shadow:0 10px 24px rgba(0,0,0,.28);padding:5px;display:none;min-width:150px}
.x11-menu.on{display:block}
.x11-menu button{appearance:none;display:block;width:100%;text-align:left;font:inherit;font-size:13.5px;color:#26323A;background:none;border:0;border-radius:7px;padding:7px 10px;cursor:pointer}
.x11-menu button:hover,.x11-menu button:focus-visible{background:#E0EEF9;outline:none}
.x11-f{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:8px 14px 10px;border-top:1px solid #E3E7EA}
.x11-f small{font-size:12.5px;color:#51616A}
.x11.locked .sendb,.x11.locked .x11-undo{display:none}
.x11.locked th button{cursor:default;pointer-events:none}
.x11.locked th button i{display:none}
/* the document */
.x11-rt{display:flex;gap:2px;padding:0 10px;border-bottom:1px solid #DDE3E6;background:#F6F8F9}
.x11-rt button{appearance:none;font:inherit;font-size:12.5px;color:#51616A;background:none;border:0;border-bottom:3px solid transparent;padding:5px 12px;cursor:pointer}
.x11-rt button.on{color:#2B579A;font-weight:700;border-bottom-color:#2B579A}
.x11-rb{display:flex;gap:8px;align-items:center;flex-wrap:wrap;padding:6px 12px;background:#F6F8F9;border-bottom:1px solid #DDE3E6;min-height:40px}
.x11-rb .fk{font-size:12.5px;color:#51616A;border:1px solid #D5DCE0;border-radius:6px;padding:3px 9px;background:#fff}
.x11-rb label{font-size:12px;color:#51616A}
.x11-seg{display:inline-flex;border:1px solid #B9C5CB;border-radius:7px;overflow:hidden}
.x11-seg button,.x11-act{appearance:none;font:inherit;font-size:12.5px;color:#26323A;background:#fff;border:0;padding:4px 10px;cursor:pointer}
.x11-seg button.on{background:#2B579A;color:#fff}
.x11-act{border:1px solid #B9C5CB;border-radius:7px}
.x11-act:hover{background:#E0EEF9}
.x11-act:disabled{opacity:.45;cursor:default;background:#fff}
.x11-pg{flex:1;display:grid;grid-template-columns:minmax(0,1fr);gap:12px;padding:14px 18px;background:#E9EDEF}
.x11-pg.mk{grid-template-columns:minmax(0,1fr) minmax(0,.5fr)}
.x11-sheet{background:#fff;border:1px solid #D5DCE0;padding:14px 18px;font-family:Georgia,"Times New Roman",serif;font-size:15px;line-height:1.55;color:#1B2428}
.x11-sheet h4{font-family:inherit;font-size:17px;margin:0 0 6px;color:#1B2428}
.x11-sheet p{margin:0 0 6px}
.x11-sheet del{color:#B03A31;text-decoration:line-through}
.x11-sheet ins{color:#B03A31;text-decoration:underline}
.x11-cm{align-self:start;background:#FFF6D9;border:1px solid #E6CF85;border-left:4px solid #D9A94B;border-radius:6px;padding:8px 10px;font-size:13px;line-height:1.4;color:#3F3410}
.x11-cm b{display:block;font-size:11.5px;color:#6A5518;margin-bottom:2px}
.x11.locked .x11-rt,.x11.locked .x11-rb{display:none}
.side10 .how{font-size:13.5px;color:var(--tm)}

html.staged .x11-t{font-size:12px}
html.staged .x11-t th,html.staged .x11-t td{padding:3px 7px}
html.staged .x11-t th{padding:0}
html.staged .x11-t th button{padding:3px 5px}
html.staged .x11-sheet{font-size:13.5px;line-height:1.5;padding:10px 14px}
html.staged .x11-sheet h4{font-size:15.5px}
html.staged .x11-pg{padding:10px 14px}
html.staged .x11-cm{font-size:12px}
html.staged .x11-f{padding:5px 14px 7px}
html.staged .x11-f .sendb{padding:7px 18px}
html.staged .scene.brd .vnote{margin-top:5px}
html.staged .x11-sheet p{margin-bottom:3px}
html.staged .x11-rb{min-height:34px;padding:4px 12px}
html.staged .done .x11-t{font-size:11.5px}
html.staged .done .x11-h{display:flex}
html.staged .done .x11-f{display:none}
html.staged .done .x11-sheet{font-size:12.5px;padding:8px 12px}
'''
s = one(s, '</style>\n</head><body>', CSS + '</style>\n</head><body>')

SHEET = '''      <div class="pw" id="sh1">
        <div class="x11">
          <div class="x11-h"><u>X</u><b data-ttl>Training day.xlsx</b><button type="button" class="x11-undo" data-undo disabled>&#8630; Undo</button></div>
          <div class="x11-g" data-g></div>
          <div class="x11-tabs" data-tabs></div>
          <div class="x11-f"><small>To: Claire Dawson, Marlow Park Hotel</small><button type="button" class="sendb" data-send>Send the file <span>&rarr;</span></button></div>
          <div class="x11-menu" data-menu></div>
        </div>
        <div class="side10" id="side1"></div>
      </div>'''

DOC = '''      <div class="pw" id="dc1">
        <div class="x11">
          <div class="x11-h"><u class="w">W</u><b data-ttl>Proposal - Northgate Dental.docx</b></div>
          <div class="x11-rt" data-rt><button type="button" class="on" data-tab="home">Home</button><button type="button" data-tab="ins">Insert</button><button type="button" data-tab="rev">Review</button></div>
          <div class="x11-rb" data-rb></div>
          <div class="x11-pg" data-pg></div>
          <div class="x11-f"><small>To: Helen Ward, Northgate Dental</small><button type="button" class="sendb" data-send>Send the file <span>&rarr;</span></button></div>
        </div>
        <div class="side10" id="side2"></div>
      </div>'''

GATE = r'''<!-- ENTRANCE -->
  <!-- 0. A spreadsheet for a hotel. -->
  <section class="gate step" id="gate" data-mood="rgba(52,140,96,.15)">
      <div class="tag">Handling data &middot; part 1, a spreadsheet</div>
      <h1>A hotel asks you for the list of who is coming on Friday.</h1>
      <p class="sub">Your team has a training day at the Marlow Park Hotel. The hotel needs each person's name for the badges and their lunch choice. You made this file from the company staff list. Get it ready, then send it.</p>
''' + SHEET + r'''
      <div class="vnote">An invented example. The hotel, the company and the people are not real.</div>
      <div class="opts hid" id="g-opts"><button type="button" class="opt" id="g-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button><button type="button" class="opt" id="g-no" tabindex="-1"><span class="mk"></span></button></div>
      <div class="pay" id="g-pay">
        <span class="vt" id="g-vt">What went with the file</span>
        <p class="fb"></p>
        <div class="cue"><i>&darr;</i> Keep going</div>
      </div>
  </section>

'''
s = cut(s, '<!-- ENTRANCE -->', '<!-- 2: hers', GATE)

s = one(s, 'I am Edda. You answer each question first, and then I show you what the same situation led to at a real American company.',
        'I am Edda. You have just sent a file to someone outside your company, and seen what she could open in it. On the next pages I tell you about a police service that published a spreadsheet like yours: what was still inside it, and what that cost the people named in it.')

STEPS = r'''<!-- 1 -->
  <section class="scene step two edda" data-stage="Your own habit" data-mood="rgba(52,140,96,.17)">
    <div class="dec" data-k="s1" data-poll="1">
      <div class="colq">
        <div class="beat"><i></i><span class="bk">Your own habit</span></div>
        <p class="lede">Most files that leave a company were made from another file.</p>
        <p class="sit">Think of the last time you sent a spreadsheet or a document to someone outside your company.</p>
        <p class="q">What did you do with the file before you sent it?</p>
        <div class="pollnote">No right answer &middot; whichever is true for you</div>
        <div class="opts">
        <button class="opt" data-c="asis"><span class="mk"></span>I sent the file I had been working in, as it was</button>
        <button class="opt" data-c="clean"><span class="mk"></span>I hid or deleted the parts they did not need</button>
        <button class="opt" data-c="newf"><span class="mk"></span>I copied what they needed into a new, empty file</button>
        <button class="opt" data-c="never"><span class="mk"></span>I do not send files to people outside my company</button>
      </div>
      </div>
      <div class="cola">
        <div class="qv vcard" aria-hidden="true">
          <svg viewBox="0 0 300 150" role="presentation">
            <rect x="30" y="12" width="240" height="126" rx="10" fill="#FCFCFB" stroke="#C8CEC9"/>
            <rect x="30" y="12" width="240" height="22" rx="10" fill="#1D7044"/><rect x="30" y="24" width="240" height="10" fill="#1D7044"/>
            <g stroke="#DDE3E6"><path d="M30 56h240M30 76h240M30 96h240M110 34v82M190 34v82"/></g>
            <g fill="#9AA7AE"><rect x="42" y="42" width="50" height="7" rx="3"/><rect x="122" y="42" width="44" height="7" rx="3"/><rect x="202" y="42" width="52" height="7" rx="3"/><rect x="42" y="62" width="40" height="7" rx="3"/><rect x="122" y="62" width="54" height="7" rx="3"/><rect x="202" y="62" width="36" height="7" rx="3"/><rect x="42" y="82" width="56" height="7" rx="3"/><rect x="122" y="82" width="38" height="7" rx="3"/><rect x="202" y="82" width="48" height="7" rx="3"/></g>
            <rect x="30" y="116" width="240" height="22" fill="#F1F4F5"/><rect x="30" y="128" width="240" height="10" rx="10" fill="#F1F4F5"/>
            <rect x="40" y="116" width="58" height="18" fill="#fff" stroke="#1D7044"/><rect x="50" y="122" width="38" height="6" rx="3" fill="#1D7044"/>
            <rect x="102" y="116" width="58" height="18" fill="none" stroke="#C8CEC9" stroke-dasharray="4 3"/><text x="131" y="129" text-anchor="middle" font-size="10" fill="#7A878E">?</text>
          </svg>
          <div class="vcap">A file before it leaves the company</div>
        </div>
      </div>
      <div class="pay">
        <span class="vt note">What that means for you</span>
        <p class="mine" id="s1-mine"></p>
      </div>
    </div>
  </section>

  <!-- 3. A proposal for a client. Nothing is marked. -->
  <section class="scene step two brd" data-stage="A proposal for a client" data-mood="rgba(43,87,154,.12)">
    <div class="dec" data-k="f2" data-noconf="1">
        <div class="beat"><i></i><span class="bk">Part 2 &middot; nothing is marked</span></div>
        <p class="lede">Now a document. On the screen it looks finished.</p>
        <p class="q">A client asked for your proposal as a Word file, so that her office can comment on it. Your manager Owen Clarke edited it yesterday. Check the file the way you think is right, then send it.</p>
''' + DOC + r'''
        <div class="vnote">An invented example. Northgate Dental, Helen Ward and Owen Clarke are not real.</div>
        <div class="opts hid"><button type="button" class="opt" id="f2-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button><button type="button" class="opt" id="f2-no" tabindex="-1"><span class="mk"></span></button></div>
        <div class="pay">
          <span class="vt" id="f2-vt">What went with the file</span>
          <p class="fb"></p>
        </div>
    </div>
  </section>

  <section class="recap step" data-mood="rgba(52,183,125,.14)">
    <div class="yours" id="yours" hidden>
      <div class="yh">Before a file leaves your company</div>
      <div class="yrow" id="y-f1"><span class="yl">The list for the hotel</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-habit"><span class="yl">How you send files</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-f2"><span class="yl">The proposal for the client</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-do"><span class="yl">How to check a file</span><span class="yv">&mdash;</span></div>
    </div>

    <div class="redo">
      <button type="button" class="again" id="restart">Start again from the top</button>
      <p class="redot">Everything opens again and your answers are cleared.</p>
    </div>
  </section>
'''
s = cut(s, '<!-- 1 -->', '</main>', STEPS)

s = one(s, 'var EXP={ work:"unknown", dwell:null, plan:{} };',
        'var EXP={ work:"unknown", dwell:null, plan:{}, f1:null, f2:null, habit:null };\n  window.__eddaAsked=true;')

READ = r'''function readPoll(k,label,opt){
    var c=opt && opt.dataset ? opt.dataset.c : null;
    if(k==="s1"){
      EXP.habit=c||"asis";
      var SAID={
        asis:["open","You said you sent the file you had been working in. <b>A working file usually holds more than the part you were asked for:</b> other sheets, earlier text, notes from colleagues."],
        clean:["unsure","You said you hid or deleted the extra parts. <b>Deleting takes them out of the file. Hiding does not:</b> the person who receives the file can show them again."],
        newf:["held","You said you copied what they needed into a new file. <b>A new file holds only what you put into it,</b> so there is nothing left in it to find."],
        never:["held","You said you do not send files outside. <b>The same applies inside the company:</b> a file sent to another team or saved in a shared folder also carries its hidden parts."]
      };
      var m=document.getElementById("s1-mine"), v=SAID[EXP.habit];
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
    var a=EXP.f1||{left:[],hid:0}, b=EXP.f2||{left:[]}, h=EXP.habit||"asis";
    row("y-f1", a.left.length?"open":"held", a.left.length
      ? "Sent with "+(a.left.length===1?"one thing":a.left.length+" things")+" the hotel did not ask for"+(a.hid?". What you hid, the hotel could show again.":".")
      : "Sent with the names and the lunch choices, and nothing else.");
    row("y-habit", h==="asis"?"open":h==="clean"?"unsure":"held",
      h==="asis" ? "You send the file you worked in. It usually holds more than you were asked for." :
      h==="clean" ? "You hide or delete the extra parts. Only deleting takes them out of the file." :
      h==="newf" ? "You copy what is needed into a new file. Nothing else can travel with it." :
      "You do not send files outside. Files shared inside the company carry hidden parts too.");
    row("y-f2", b.left.length?"open":"held", b.left.length
      ? "Sent with "+list(b.left)+" still in the file."
      : "Sent with the final text only.");
    row("y-do","", "Spreadsheet: right-click a sheet tab. If Unhide can be pressed, there is a hidden sheet. Word document: open Review and switch the view to All Markup.");
    box.classList.remove("said"); void box.offsetWidth; box.classList.add("said");
  };
  '''
s = cut(s, 'window.__showYours=function(){', 'var tpl=document.getElementById("bldg-tpl")', YOURS)

TALE = r'''var TALE={
   /* She does not name the year. Facts: FACT-CHECK, PSNI rows. */
   2:{w:"The same kind of file, published",
      c:["What was still in the file?","What did it cost?"],
      p:["The <b>Police Service of Northern Ireland</b> was asked a public question: how many officers it has at each rank. Staff exported the data from the HR system into a spreadsheet, and built the answer on new sheets in the same file.",
         "Before the file went out, they deleted the working sheets they could see. The sheet with the original export was still in the file, and nobody who checked it noticed. It listed the surname, initials, rank and role of all 9,483 officers and staff, and the file was published on a public website.",
         "It was online for about three hours. Police officers there can be attacked for the job they do, and the service assumed that armed groups had the list. One officer left for a lower-paid job outside the police, and another spent over £1,000 on cameras and lighting at home. The regulator fined the service £750,000."]},
   4:{w:"Where to start today",
      c:[],
      get p(){
        var e=window.__expo||{}, h=e.habit;
        return [ h==="newf" ? "You already copy what is needed into a new file. Keep doing it: a new file holds only what you put into it."
               : "The surest way takes about a minute. Open an empty file and copy in only what the other person asked for. A new file holds only what you put into it.",
                 "On Windows, Word and Excel can also check a file for you: open File, then Info, then Check for Issues, then Inspect Document." ];
      }}
  };
  '''
s = cut(s, 'var TALE={', 'var introSlot=', TALE)

PROMPTS = r'''var PROMPTS=[
   "Has this happened at a real organisation?",
   "What do you do before you send a file?",
   "Now a document for a client",
   "See your summary"
  ];
  '''
s = cut(s, 'var PROMPTS=[', 'function show(i){', PROMPTS)
s = one(s, '{sel:"#g-opts", side:"side", t:"Pick one. The page then shows what actually happens"}',
        '{sel:"#no-such-thing", side:"up", t:""}')

GJS = r'''<script>
/* Course 11: what else is inside the file you send. */
(function(){
  if(window.__SHELL) return;
  var E=window.__expo||{};
  function $(id){ return document.getElementById(id); }
  function esc(t){ return String(t).replace(/&/g,"&amp;").replace(/</g,"&lt;"); }
  function join(a){ return a.length<2 ? a.join("") : a.slice(0,-1).join(", ")+" and "+a[a.length-1]; }
  function finish(ok,no,vt,clean,fb){
    var hid=$(clean?ok:no); hid.dataset.fb=fb; hid.click();
    var v=$(vt); if(v){ v.textContent=clean?"What you kept back":"What went with the file"; v.classList.remove("miss"); }
  }

  /* ---------- part 1: the spreadsheet ---------- */
  (function(){
    var root=$("sh1"); if(!root) return;
    var win=root.querySelector(".x11"), g=root.querySelector("[data-g]"), tabs=root.querySelector("[data-tabs]"),
        menu=root.querySelector("[data-menu]"), undo=root.querySelector("[data-undo]"), side=$("side1"), ttl=root.querySelector("[data-ttl]");
    var COLS=[
      {k:"name",h:"Name",need:1,what:"the names"},
      {k:"lunch",h:"Lunch",need:1,what:"the lunch choices"},
      {k:"mobile",h:"Mobile",name:"Personal mobile numbers",short:"personal mobile numbers"},
      {k:"addr",h:"Home address",name:"Home addresses",short:"home addresses"},
      {k:"dob",h:"Date of birth",name:"Dates of birth",short:"dates of birth"}];
    var ROWS=[
      ["Amy Carter","Vegetarian","07700 900142","14 Mill Lane","12 Mar 1988"],
      ["Ben Foster","Standard","07700 900387","3 Station Road","30 Sep 1979"],
      ["Chloe Marsh","Standard","07700 900615","27 Elm Close","4 Jan 1994"],
      ["David Nolan","Vegan","07700 900058","8 Church Street","19 Jul 1985"],
      ["Emma Price","No fish","07700 900931","51 Park Avenue","23 Nov 1991"],
      ["Frank Sutton","Standard","07700 900274","6 Bridge Court","7 May 1972"]];
    var STAFF=[["Name","Job title","Salary","Date of birth"],
      ["Amy Carter","Account manager","£41,500","12 Mar 1988"],
      ["Ben Foster","Head of sales","£68,000","30 Sep 1979"],
      ["Chloe Marsh","Sales assistant","£27,300","4 Jan 1994"],
      ["David Nolan","Account manager","£44,000","19 Jul 1985"],
      ["Emma Price","Designer","£38,200","23 Nov 1991"]];
    var st={name:"show",lunch:"show",mobile:"show",addr:"show",dob:"show",s2:"show"}, tab="fri", hist=[], locked=false;
    var L="ABCDEFG";
    function closeMenu(){ menu.classList.remove("on"); menu.innerHTML=""; root.querySelectorAll("th.open").forEach(function(t){ t.classList.remove("open"); }); }
    function set(k,v){ hist.push([k,st[k]]); st[k]=v; if(k==="s2" && v!=="show") tab="fri"; closeMenu(); draw(); }
    function drawFri(){
      var h='<table class="x11-t"><tr><th class="rn"></th>', n=0, vis=[];
      COLS.forEach(function(c,i){
        if(st[c.k]==="del") return;
        var letter=L[n++];
        if(st[c.k]==="hid" && !locked){ h+='<th class="gap"><button type="button" data-un="'+c.k+'" title="Column '+letter+' is hidden. Press to show it again" aria-label="Column '+letter+' is hidden. Press to show it again">&#8942;</button></th>'; vis.push([i,"gap"]); return; }
        var lk = locked && !c.need;
        h+='<th data-k="'+c.k+'"'+(lk?' class="lk"':'')+'><button type="button" data-col="'+c.k+'" aria-label="Column '+letter+', '+c.h+'">'+letter+' <i>&#9662;</i></button>'+(lk && st[c.k]==="hid"?"<small>was hidden</small>":"")+'</th>';
        vis.push([i, lk?"lk":""]);
      });
      h+="</tr>";
      [COLS.map(function(c){ return c.h; })].concat(ROWS).forEach(function(r,ri){
        h+='<tr'+(ri?"":' class="hd"')+'><td class="rn">'+(ri+1)+"</td>";
        vis.forEach(function(v){ h+= v[1]==="gap" ? '<td class="gapc"></td>' : '<td'+(v[1]?' class="lk"':'')+'>'+esc(r[v[0]])+"</td>"; });
        h+="</tr>";
      });
      g.innerHTML=h+"</table>";
    }
    function drawStaff(){
      var h='<table class="x11-t"><tr><th class="rn"></th>';
      STAFF[0].forEach(function(c,i){ h+='<th><button type="button" disabled style="cursor:default">'+L[i]+"</button></th>"; });
      h+="</tr>";
      STAFF.forEach(function(r,ri){ h+='<tr'+(ri?"":' class="hd"')+'><td class="rn">'+(ri+1)+"</td>"+r.map(function(c){ return "<td>"+esc(c)+"</td>"; }).join("")+"</tr>"; });
      h+='<tr><td class="rn">7</td><td class="more" colspan="4">and 37 more rows, one for each person in the company</td></tr>';
      g.innerHTML=h+"</table>";
    }
    function draw(){
      if(tab==="s2" && !locked) drawStaff(); else drawFri();
      var t='<button type="button" class="x11-tab'+(tab==="fri"?" on":"")+'" data-t="fri">Friday</button>';
      if(locked){ if(st.s2!=="del") t+='<button type="button" class="x11-tab lk" disabled>Staff list'+(st.s2==="hid"?" (was hidden)":"")+"</button>"; }
      else if(st.s2==="show") t+='<button type="button" class="x11-tab'+(tab==="s2"?" on":"")+'" data-t="s2">Staff list</button><button type="button" class="x11-car" data-sheet="s2" aria-label="Options for the sheet Staff list">&#9662;</button>';
      tabs.innerHTML=t;
      undo.disabled=!hist.length;
      if(!locked) side.innerHTML='<div class="side10-h">Part 1 · a spreadsheet</div><p>The file has two sheets. Open both with the tabs at the bottom.</p><p>Press a column letter, or the arrow next to a sheet tab, to hide or delete it. Undo brings back your last step.</p>';
    }
    function openMenu(anchor,items,up){
      closeMenu();
      menu.innerHTML=items.map(function(it){ return '<button type="button" data-do="'+it[0]+'">'+it[1]+"</button>"; }).join("");
      menu.classList.add("on");
      var a=anchor.getBoundingClientRect(), w=win.getBoundingClientRect();
      var left=Math.min(a.left-w.left, w.width-menu.offsetWidth-6);
      menu.style.left=Math.max(6,left)+"px";
      menu.style.top=(up ? a.top-w.top-menu.offsetHeight-4 : a.bottom-w.top+2)+"px";
      var th=anchor.closest("th"); if(th) th.classList.add("open");
      var f=menu.querySelector("button"); if(f) f.focus();
    }
    win.addEventListener("click",function(e){
      if(locked) return;
      var b=e.target.closest("button"); if(!b){ closeMenu(); return; }
      if(b.dataset.col){ openMenu(b,[["hid:"+b.dataset.col,"Hide column"],["del:"+b.dataset.col,"Delete column"]]); return; }
      if(b.dataset.sheet){ openMenu(b,[["hid:s2","Hide sheet"],["del:s2","Delete sheet"]],true); return; }
      if(b.dataset.un){ set(b.dataset.un,"show"); return; }
      if(b.dataset.t){ tab=b.dataset.t; closeMenu(); draw(); return; }
      if(b.dataset["do"]){ var p=b.dataset["do"].split(":"); set(p[1],p[0]); return; }
      if(b===undo){ var u=hist.pop(); if(u){ st[u[0]]=u[1]; closeMenu(); draw(); } return; }
      if(b.hasAttribute("data-send")) send();
    });
    document.addEventListener("keydown",function(e){ if(e.key==="Escape") closeMenu(); });
    function send(){
      locked=true; closeMenu(); win.classList.add("locked"); tab="fri";
      var shown=[], hidden=[], gone=[];
      COLS.forEach(function(c){
        if(c.need){ if(st[c.k]!=="show") gone.push(c.what); return; }
        if(st[c.k]==="show") shown.push(c); else if(st[c.k]==="hid") hidden.push(c);
      });
      var s2=st.s2, left=shown.concat(hidden).map(function(c){ return c.short; });
      if(s2!=="del") left.push("the whole staff list");
      var anyHid=hidden.length>0 || s2==="hid";
      ttl.insertAdjacentHTML("afterend","<em>as Claire at the hotel can open it</em>");
      draw();
      var h='<div class="side10-h">'+(left.length?"What the hotel can open in your file":"Nothing extra went with it")+'</div><ul class="wl">';
      if(shown.length) h+="<li><b>"+join(shown.map(function(c){ return c.name; })).replace(/, ([A-Z])/g,function(m,x){ return ", "+x.toLowerCase(); }).replace(/ and ([A-Z])/,function(m,x){ return " and "+x.toLowerCase(); })+".</b> Left in the sheet. The hotel asked for names and lunch choices.</li>";
      if(hidden.length) h+="<li><b>"+join(hidden.map(function(c){ return c.name; })).replace(/, ([A-Z])/g,function(m,x){ return ", "+x.toLowerCase(); }).replace(/ and ([A-Z])/,function(m,x){ return " and "+x.toLowerCase(); })+".</b> You hid "+(hidden.length===1?"the column":"the columns")+". Claire selects the columns on both sides, right-clicks and presses Unhide.</li>";
      if(s2==="show") h+="<li><b>The whole staff list.</b> 42 people with salary and date of birth, on the second sheet.</li>";
      if(s2==="hid") h+="<li><b>The whole staff list.</b> You hid the sheet. Claire right-clicks a sheet tab and presses Unhide: 42 people with salary and date of birth.</li>";
      if(!left.length) h+='<li class="ok">Claire can open six names and six lunch choices, and nothing else.</li>';
      if(gone.length) h+='<li class="nb">You took out '+join(gone)+", which the hotel asked for. She will have to write back.</li>";
      side.innerHTML=h+"</ul>";
      E.f1={left:left, hid:anyHid?1:0};
      var fb = !left.length ? "The hotel got what it asked for. You deleted the rest, so it is no longer in the file."
        : anyHid ? "Hiding a column or a sheet changes only what your screen shows. The data stays in the file, and anyone who receives it can show it again. To take something out, delete it."
        : "The file was made from the staff list, and parts of that list were still in it. Before a file goes out, delete every column and every sheet the other person did not ask for.";
      if(gone.length && !left.length) fb+=" You also took out "+join(gone)+", which she needs.";
      finish("g-ok","g-no","g-vt",!left.length,fb);
    }
    draw();
  })();

  /* ---------- part 2: the document ---------- */
  (function(){
    var root=$("dc1"); if(!root) return;
    var win=root.querySelector(".x11"), rt=root.querySelector("[data-rt]"), rb=root.querySelector("[data-rb]"), pg=root.querySelector("[data-pg]"),
        side=$("side2"), ttl=root.querySelector("[data-ttl]");
    var rtab="home", view="none", tracked=true, comment=true, locked=false;
    function draw(){
      rt.querySelectorAll("button").forEach(function(b){ b.classList.toggle("on", b.dataset.tab===rtab); });
      rb.innerHTML = rtab==="home" ? '<span class="fk">Calibri</span><span class="fk">11</span><span class="fk"><b>B</b></span><span class="fk"><i>I</i></span><span class="fk"><u>U</u></span><span class="fk">Styles</span>'
        : rtab==="ins" ? '<span class="fk">Table</span><span class="fk">Picture</span><span class="fk">Link</span><span class="fk">Header</span><span class="fk">Page number</span>'
        : '<label>Show:</label><span class="x11-seg"><button type="button" data-view="none"'+(view==="none"?' class="on"':'')+'>No Markup</button><button type="button" data-view="all"'+(view==="all"?' class="on"':'')+'>All Markup</button></span>'
          +'<button type="button" class="x11-act" data-acc'+(tracked?"":" disabled")+'>Accept all changes</button><button type="button" class="x11-act" data-delc'+(comment?"":" disabled")+'>Delete all comments</button>';
      var mk=view==="all", t=mk&&tracked, c=mk&&comment;
      pg.className="x11-pg"+(c?" mk":"");
      pg.innerHTML='<div class="x11-sheet"><h4>Proposal for Northgate Dental</h4>'
        +"<p>Website support and hosting for 12 months, starting on 1 February.</p>"
        +"<p>Monthly fee: "+(t?"<del>€3,100</del> <ins>€3,400</ins>":"€3,400")+". "+(t?"<del>The first month is free of charge.</del> ":"")+"The fee covers hosting, security updates and up to ten hours of changes a month.</p>"
        +"</div>"
        +(c?'<div class="x11-cm"><b>Owen Clarke · comment</b>Raised the fee from 3,100. If they push back, we can go back to 3,100.</div>':"");
      if(!locked) side.innerHTML='<div class="side10-h">Part 2 · a document</div><p>The proposal looks ready. Before it goes to the client, find out whether the file still keeps anything from yesterday’s editing.</p><p>Nothing is marked this time. The window works like a real one: look through its tabs.</p>';
    }
    win.addEventListener("click",function(e){
      if(locked) return;
      var b=e.target.closest("button"); if(!b) return;
      if(b.dataset.tab){ rtab=b.dataset.tab; draw(); return; }
      if(b.dataset.view){ view=b.dataset.view; draw(); return; }
      if(b.hasAttribute("data-acc")){ tracked=false; draw(); return; }
      if(b.hasAttribute("data-delc")){ comment=false; draw(); return; }
      if(b.hasAttribute("data-send")) send();
    });
    function send(){
      locked=true; win.classList.add("locked"); view="all";
      ttl.insertAdjacentHTML("afterend","<em>as the client can open it</em>");
      draw();
      var left=[]; if(tracked) left.push("the earlier price"); if(comment) left.push("your manager’s note");
      var h='<div class="side10-h">'+(left.length?"What the client can read in your file":"Nothing extra went with it")+'</div><ul class="wl">';
      if(tracked) h+="<li><b>The earlier price and the free first month.</b> Word kept both as tracked changes. The client opens Review and switches the view to All Markup.</li>";
      if(comment) h+="<li><b>Owen’s note.</b> It says your company would go back to €3,100 if she pushes. Comments are sent with the file.</li>";
      if(!left.length) h+='<li class="ok">The client’s copy holds the final text only: no earlier wording and no notes.</li>';
      side.innerHTML=h+"</ul>";
      E.f2={left:left};
      var fb = !left.length ? "The client got the final text. You accepted the changes and deleted the comment, so the earlier price and Owen’s note are no longer in the file."
        : "The proposal looked finished because the view was set to No Markup. The file still held "+join(left)+", and the client can now read how low your company would go. Before a document leaves, accept the changes and delete the comments.";
      finish("f2-ok","f2-no","f2-vt",!left.length,fb);
    }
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
