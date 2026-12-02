#!/usr/bin/env python3
"""Builds course 11 (what else is inside the file you send) from the course 1 file.

  0. A colleague's spreadsheet for a hotel. On the screen: two columns and a
     lunch count. Inside: a hidden sheet and the rows cached by the summary
     table. The reader sends it and sees what the hotel can pull out of it.
  1. The PSNI case, done by hand: the reader unhides the sheet in a
     reconstruction of the published file.
  2. A Word proposal for a client: the earlier price and a manager's note are
     only visible under Review, All Markup.
  3. A summary made of what the reader did. No narrator in this course.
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

/* two screens side by side */
.duo{display:grid;gap:14px;width:100%}
@media(min-width:900px){ .duo{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:22px;align-items:stretch} }
.duo-c{display:flex;flex-direction:column;min-width:0}
.done .duo{align-items:start}
.duo-c>.x11{flex:1}
.duo-l{font-family:var(--mono);font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--gd);margin-bottom:7px}
.duo-r{flex:1;display:flex;flex-direction:column;gap:10px;min-width:0}
.duo-r>.x11{flex:0 1 auto}
.duo-n{font-size:14.5px;line-height:1.42;color:var(--tm);text-wrap:pretty}
.duo-n.bad{color:#F2B8B3}.duo-n.good{color:#9FE0BF}
.x11-msg{background:rgba(237,239,236,.07);border:1px solid var(--ln);border-radius:14px 14px 14px 4px;padding:13px 16px}
.x11-msg .who{display:flex;gap:9px;align-items:center;margin-bottom:7px}
.x11-msg .who u{text-decoration:none;width:28px;height:28px;border-radius:50%;background:#3B6E8F;color:#fff;font-size:11.5px;font-weight:700;display:grid;place-items:center}
.x11-msg .who b{font-size:14.5px;color:var(--tw)}
.x11-msg .who span{font-size:12px;color:var(--tf)}
.x11-msg p{font-size:16px;line-height:1.45;color:var(--tw);margin:0 0 6px}
.x11-msg p:last-child{margin-bottom:0}
.x11-t th span{display:block;padding:4px 6px}
.x11-t th.nar,.x11-t td.nar{width:14px;min-width:14px;padding:0}
.x11-t td.pv{background:#EAF3EC;padding:0}
.x11-t td.pvh{background:#CFE5D5;font-weight:700}
.x11-t td.pvt{font-weight:700;border-top:2px solid #1D7044}
.x11-t td.b{font-weight:700}
.x11-t td.pv button{appearance:none;font:inherit;line-height:inherit;color:inherit;background:none;border:0;width:100%;display:block;text-align:left;padding:4px 8px;margin:0;cursor:pointer}
.x11-t td.pv button i{font-style:normal;font-size:9px;color:#51616A}
.x11-t td.pv button:hover{background:#D7E9DD}
.x11-t i.bar{display:inline-block;width:52px;height:8px;border-radius:4px;background:#C98F8A;vertical-align:middle}
.x11-menu button:disabled{color:#9AA7AE;cursor:default;background:none}
.x11-how{display:flex;gap:6px;flex-wrap:wrap;padding:7px 10px;background:#FFF4F3;border-bottom:1px solid #F0CFCB}
.x11-how button{appearance:none;font:inherit;font-size:12px;color:#7E241D;background:#fff;border:1px solid #E3B4AF;border-radius:20px;padding:3px 10px;cursor:pointer}
.x11-how button.on{background:#B03A31;border-color:#B03A31;color:#fff}
.x11-how button:disabled{cursor:default}
.x11-dlg{position:absolute;inset:0;z-index:7;background:rgba(20,28,32,.45);display:grid;place-items:center;padding:14px}
.x11-dlg[hidden]{display:none}
.x11-dbox{background:#fff;border-radius:12px;box-shadow:0 14px 30px rgba(0,0,0,.35);padding:14px 16px;width:min(100%,420px);display:grid;gap:8px}
.x11-dbox>b{font-size:14.5px}
.x11-dbox .row{display:grid;grid-template-columns:auto 1fr auto;gap:4px 10px;align-items:center;font-size:13px;border-top:1px solid #E3E7EA;padding-top:7px}
.x11-dbox .row span{font-weight:600;color:#26323A}
.x11-dbox .row em{font-style:normal;color:#51616A}
.x11-dbox .row.bad em{color:#B03A31}
.x11-dbox .row button,.x11-dbox .x11-act{appearance:none;font:inherit;color:#26323A;font-size:12.5px;background:#fff;border:1px solid #B9C5CB;border-radius:7px;padding:4px 10px;cursor:pointer}
.x11-dbox .x11-act{justify-self:end}
.x11-show{appearance:none;font:inherit;font-size:14.5px;color:var(--tw);background:rgba(237,239,236,.08);border:1px solid var(--ln);border-radius:10px;padding:9px 14px;cursor:pointer;align-self:flex-start}
.x11-show:hover{background:rgba(237,239,236,.14)}
.x11>.x11-pg{flex:1}
.x11-pgw{flex:1;display:flex}
.x11-pgw>.x11-pg{flex:1}
.x11.locked .x11-f{display:none}
html.staged .x11-t td.pv{padding:0}
html.staged .x11-t td.pv button{padding:3px 7px}
html.staged .x11-t th span{padding:3px 5px}
html.staged #gate.done h1,html.staged #gate.done .vnote,html.staged .dec.done .vnote{display:none}
html.staged .done .x11-h{padding:5px 12px}
html.staged .done .x11-how{padding:5px 8px;gap:4px}
html.staged .done .x11-how button{font-size:11px;padding:2px 8px}
html.staged .done .x11-tabs{min-height:24px}
html.staged .done .x11-tab{padding:2px 10px;font-size:11.5px}
html.staged .x11-seg button,html.staged .x11-act{font-size:11.5px;padding:3px 8px}
html.staged .x11-rb{gap:6px}
html.staged .x11-msg p{font-size:14.5px}
html.staged .duo-n{font-size:13px}
html.staged .duo-l{margin-bottom:5px}
html.staged .x11-msg{padding:10px 14px}
html.staged .done .duo-n{font-size:12.5px;line-height:1.35}
html.staged .recap .yrow .yv{font-size:15px;line-height:1.38}
'''
s = one(s, '</style>\n</head><body>', CSS + '</style>\n</head><body>')

BODY = r'''<!-- ENTRANCE -->
  <!-- 0. A file somebody else made. -->
  <section class="gate step" id="gate" data-mood="rgba(52,140,96,.15)">
      <div class="tag">Handling data &middot; a file somebody else made</div>
      <h1>A colleague asks you to send his file to a hotel.</h1>
      <p class="sub">Ben Foster organised Friday's training day at the Marlow Park Hotel. He is leaving for the airport and asks you to send the list. Do with the file what you would do at work, then press Send.</p>
      <div class="duo" id="sh1">
        <div class="duo-c">
          <div class="duo-l">Your screen</div>
          <div class="x11" data-win>
            <div class="x11-h"><u>X</u><b>Training day.xlsx</b><button type="button" class="x11-undo" data-file>File &#9662;</button><button type="button" class="x11-undo" data-undo disabled style="margin-left:0">&#8630; Undo</button></div>
            <div class="x11-g" data-g></div>
            <div class="x11-tabs" data-tabs></div>
            <div class="x11-f"><small>To: Claire Dawson, Marlow Park Hotel</small><button type="button" class="sendb" data-send>Send the file <span>&rarr;</span></button></div>
            <div class="x11-menu" data-menu></div>
            <div class="x11-dlg" data-dlg hidden></div>
          </div>
        </div>
        <div class="duo-c">
          <div class="duo-l" data-rl>Message from Ben Foster</div>
          <div class="duo-r" data-right></div>
        </div>
      </div>
      <div class="vnote">An invented example. The hotel, the company and the people are not real.</div>
      <div class="opts hid" id="g-opts"><button type="button" class="opt" id="g-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button><button type="button" class="opt" id="g-no" tabindex="-1"><span class="mk"></span></button></div>
      <div class="pay" id="g-pay">
        <span class="vt" id="g-vt">What went with the file</span>
        <p class="fb"></p>
        <div class="cue"><i>&darr;</i> Keep going</div>
      </div>
  </section>

  <!-- 1. The real case, done by hand. -->
  <section class="scene step two brd" data-stage="A real case" data-mood="rgba(224,87,79,.10)">
    <div class="dec" data-k="case" data-noconf="1">
        <div class="beat"><i></i><span class="bk">A real case</span></div>
        <p class="lede">A police service published a file like Ben's on a public website.</p>
        <p class="q">The Police Service of Northern Ireland was asked how many officers it has at each rank. Its staff built the answer in a spreadsheet and published the file. Check it yourself.</p>
        <div class="duo" id="ps1">
          <div class="duo-c">
            <div class="duo-l">The published file</div>
            <div class="x11" data-win>
              <div class="x11-h"><u>X</u><b>Officers by rank.xlsx</b></div>
              <div class="x11-g" data-g></div>
              <div class="x11-tabs" data-tabs></div>
              <div class="x11-menu" data-menu></div>
            </div>
          </div>
          <div class="duo-c">
            <div class="duo-l" data-rl>What is known</div>
            <div class="duo-r" data-right></div>
          </div>
        </div>
        <div class="vnote">The case is real. The window is a reconstruction, and the numbers in it are invented.</div>
        <div class="opts hid"><button type="button" class="opt" id="case-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button><button type="button" class="opt" id="case-no" tabindex="-1"><span class="mk"></span></button></div>
        <div class="pay">
          <span class="vt" id="case-vt">How it was missed</span>
          <p class="fb"></p>
        </div>
    </div>
  </section>

  <!-- 2. A proposal for a client. Nothing is marked. -->
  <section class="scene step two brd" data-stage="A proposal for a client" data-mood="rgba(43,87,154,.12)">
    <div class="dec" data-k="f2" data-noconf="1">
        <div class="beat"><i></i><span class="bk">Now a document</span></div>
        <p class="lede">A client asks for your proposal as a Word file.</p>
        <p class="q">Your manager Owen Clarke edited it yesterday, and on the screen it looks finished. Check it your way, then press Send.</p>
        <div class="duo" id="dc1">
          <div class="duo-c">
            <div class="duo-l">Your screen</div>
            <div class="x11" data-win>
              <div class="x11-h"><u class="w">W</u><b>Proposal - Northgate Dental.docx</b></div>
              <div class="x11-rt" data-rt><button type="button" class="on" data-tab="home">Home</button><button type="button" data-tab="ins">Insert</button><button type="button" data-tab="rev">Review</button></div>
              <div class="x11-rb" data-rb></div>
              <div class="x11-pgw" data-pg></div>
              <div class="x11-f"><small>To: Helen Ward, Northgate Dental</small><button type="button" class="sendb" data-send>Send the file <span>&rarr;</span></button></div>
            </div>
          </div>
          <div class="duo-c">
            <div class="duo-l" data-rl>Message from Helen Ward</div>
            <div class="duo-r" data-right></div>
          </div>
        </div>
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
      <div class="yrow" id="y-f1"><span class="yl">Ben's file for the hotel</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-case"><span class="yl">The police file</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-f2"><span class="yl">The proposal for the client</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-do"><span class="yl">Three checks before you send</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-new"><span class="yl">The surest way</span><span class="yv">&mdash;</span></div>
    </div>

    <div class="redo">
      <button type="button" class="again" id="restart">Start again from the top</button>
      <p class="redot">Everything opens again and your answers are cleared.</p>
    </div>
  </section>
'''
s = cut(s, '<!-- ENTRANCE -->', '</main>', BODY)

s = one(s, 'var EXP={ work:"unknown", dwell:null, plan:{} };',
        'var EXP={ work:"unknown", dwell:null, plan:{}, f1:null, f2:null, psni:null };\n  window.__eddaAsked=true;')

YOURS = r'''window.__showYours=function(){
    var box=document.getElementById("yours"); if(!box) return;
    box.hidden=false;
    function row(id,state,text){
      var r=document.getElementById(id); if(!r) return;
      r.className="yrow"+(state?" "+state:"");
      r.querySelector(".yv").textContent=text; r.hidden=false;
    }
    function list(a){ return a.length<2 ? a.join("") : a.slice(0,-1).join(", ")+" and "+a[a.length-1]; }
    var a=EXP.f1||{left:[]}, b=EXP.f2||{left:[]}, c=EXP.psni||{found:false};
    row("y-f1", a.left.length?"open":"held", a.left.length
      ? "Sent with "+list(a.left)+" still inside."
      : (a.newf ? "You sent a new file with the visible cells only." : "Sent with the names and the lunch count, and nothing else."));
    row("y-case", c.found?"held":"unsure", c.found ? "You found the hidden sheet yourself." : "The course showed you the hidden sheet.");
    row("y-f2", b.left.length?"open":"held", b.left.length ? "Sent with "+list(b.left)+" still in the file." : "Sent with the final text only.");
    row("y-do","", "Spreadsheet: right-click a sheet tab and look for Unhide. Summary table: double-click its total. Word document: open Review, then All Markup.");
    row("y-new","", "Paste only what was asked for into a new, empty file. On Windows, Word and Excel can check a file for you: File, Info, Check for Issues, Inspect Document.");
    box.classList.remove("said"); void box.offsetWidth; box.classList.add("said");
  };
  '''
s = cut(s, 'window.__showYours=function(){', 'var tpl=document.getElementById("bldg-tpl")', YOURS)
s = cut(s, 'var TALE={', 'var introSlot=', 'var TALE={};\n  ')

PROMPTS = r'''var PROMPTS=[
   "Has this happened for real?",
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
  function finish(ok,no,vt,clean,fb,label){
    var hid=$(clean?ok:no); hid.dataset.fb=fb; hid.click();
    var v=$(vt); if(v){ v.textContent=label; v.classList.remove("miss"); }
  }
  var L="ABCDEFG";
  /* a plain sheet: first row is the header row */
  function grid(rows,o){
    o=o||{};
    var h='<table class="x11-t"><tr><th class="rn"></th>'+rows[0].map(function(c,i){ return '<th'+(o.lk?' class="lk"':'')+'><span>'+L[i]+"</span></th>"; }).join("")+"</tr>";
    rows.forEach(function(r,ri){ h+='<tr'+(ri?"":' class="hd"')+'><td class="rn">'+(ri+1)+"</td>"+r.map(function(c){ return "<td"+(o.lk?' class="lk"':'')+">"+(c==="#"?'<i class="bar"></i>':esc(c))+"</td>"; }).join("")+"</tr>"; });
    if(o.more) h+='<tr><td class="rn">'+(rows.length+1)+'</td><td class="more'+(o.lk?" lk":"")+'" colspan="'+rows[0].length+'">'+o.more+"</td></tr>";
    return h+"</table>";
  }
  function menuAt(win,menu,anchor,items,up){
    menu.innerHTML=items.map(function(it){ return '<button type="button" data-do="'+it[0]+'"'+(it[2]?" disabled":"")+">"+it[1]+"</button>"; }).join("");
    menu.classList.add("on");
    var a=anchor.getBoundingClientRect(), w=win.getBoundingClientRect();
    menu.style.left=Math.max(6,Math.min(a.left-w.left, w.width-menu.offsetWidth-6))+"px";
    menu.style.top=Math.max(4,(up ? a.top-w.top-menu.offsetHeight-4 : a.bottom-w.top+2))+"px";
  }

  var PEOPLE=[["Amy Carter","Vegetarian"],["Ben Foster","Standard"],["Chloe Marsh","Standard"],["David Nolan","Vegan"],["Emma Price","No fish"],["Frank Sutton","Standard"]];
  var PIV=[["Standard","3"],["Vegetarian","1"],["Vegan","1"],["No fish","1"],["Total","6"]];
  var FULL=[["Name","Job title","Salary","Home address","Lunch"],
    ["Amy Carter","Account manager","£41,500","14 Mill Lane","Vegetarian"],
    ["Ben Foster","Head of sales","£68,000","3 Station Road","Standard"],
    ["Chloe Marsh","Sales assistant","£27,300","27 Elm Close","Standard"],
    ["David Nolan","Account manager","£44,000","8 Church Street","Vegan"],
    ["Emma Price","Designer","£38,200","51 Park Avenue","No fish"],
    ["Frank Sutton","Warehouse lead","£35,900","6 Bridge Court","Standard"]];
  function friday(pivot,live){
    var h='<table class="x11-t"><tr><th class="rn"></th>'+[0,1,2,3,4].map(function(i){ return "<th"+(i===2?' class="nar"':"")+"><span>"+L[i]+"</span></th>"; }).join("")+"</tr>";
    for(var r=0;r<7;r++){
      var p = r===0 ? ["Lunch","People"] : (PIV[r-1]||["",""]);
      var pc = pivot ? (r===0?"pv pvh":(r===5?"pv pvt":"pv")) : (r===0||r===5?"b":"");
      var cell=function(t){ if(!t) return "<td></td>"; return '<td class="'+pc+'">'+(pivot&&live?'<button type="button" data-pv="1">'+esc(t)+(r===0&&t==="Lunch"?" <i>&#9662;</i>":"")+"</button>":esc(t))+"</td>"; };
      h+='<tr'+(r?"":' class="hd"')+'><td class="rn">'+(r+1)+"</td><td>"+(r?esc(PEOPLE[r-1][0]):"Name")+"</td><td>"+(r?esc(PEOPLE[r-1][1]):"Lunch")+'</td><td class="nar"></td>'+cell(p[0])+cell(p[1])+"</tr>";
    }
    return h+"</table>";
  }

  /* ---------- 0: Ben's file ---------- */
  (function(){
    var root=$("sh1"); if(!root) return;
    var win=root.querySelector("[data-win]"), g=win.querySelector("[data-g]"), tabs=win.querySelector("[data-tabs]"), menu=win.querySelector("[data-menu]"),
        dlg=win.querySelector("[data-dlg]"), undo=win.querySelector("[data-undo]"), right=root.querySelector("[data-right]"), rl=root.querySelector("[data-rl]");
    var st={s2:"hid", pivot:true, detail:false, newf:false}, tab="fri", hist=[], locked=false;
    function snap(){ hist.push(JSON.stringify([st,tab])); }
    function closeMenu(){ menu.classList.remove("on"); menu.innerHTML=""; }
    function draw(){
      if(tab==="s2") g.innerHTML=grid(FULL,{more:"and 36 more rows, one for each person in the company"});
      else if(tab==="det") g.innerHTML=grid(FULL);
      else g.innerHTML=friday(st.pivot && !st.newf, true);
      var t='<button type="button" class="x11-tab'+(tab==="fri"?" on":"")+'" data-t="fri">Friday</button>';
      if(!st.newf){
        if(st.s2==="show") t+='<button type="button" class="x11-tab'+(tab==="s2"?" on":"")+'" data-t="s2">HR export</button>';
        if(st.detail) t+='<button type="button" class="x11-tab'+(tab==="det"?" on":"")+'" data-t="det">Sheet2</button>';
      }
      tabs.innerHTML=t;
      undo.disabled=!hist.length;
      win.querySelector(".x11-h b").textContent=st.newf?"Book1.xlsx":"Training day.xlsx";
    }
    function message(){
      right.innerHTML='<div class="x11-msg"><div class="who"><u>BF</u><b>Ben Foster</b><span>16:42</span></div>'
        +'<p>Could you send the training day file to Claire at the hotel for me? I have to leave for the airport.</p><p>It is ready: the names for the badges and the lunch count for the kitchen. Thank you!</p></div>'
        +'<p class="duo-n">Ben’s file is open on the left. The window works like a real spreadsheet: the sheet tab, the cells and the File menu can all be pressed.</p>';
    }
    function tabMenu(b){
      var k=b.dataset.t, items=[];
      if(k==="fri") items=[["unhide","Unhide…",st.s2!=="hid"],["x","Rename"],["x","Delete",true]];
      else items=[["hide:"+k,"Hide"],["del:"+k,"Delete"]];
      menuAt(win,menu,b,items,true);
    }
    function inspect(){
      var hidn=st.s2==="hid", piv=st.pivot;
      dlg.hidden=false;
      dlg.innerHTML='<div class="x11-dbox"><b>Document Inspector</b>'
        +'<div class="row'+(hidn?" bad":"")+'"><span>Hidden worksheets</span><em>'+(hidn?"1 found":"none found")+"</em>"+(hidn?'<button type="button" data-do="del:s2">Remove all</button>':"")+"</div>"
        +'<div class="row'+(piv?" bad":"")+'"><span>PivotTables</span><em>'+(piv?"1 found. It may hold data that is not shown on the sheet. Cannot be removed here.":"none found")+"</em></div>"
        +'<div class="row"><span>Comments</span><em>none found</em></div>'
        +'<button type="button" class="x11-act" data-do="closedlg">Close</button></div>';
    }
    function act(d){
      var p=d.split(":");
      if(d==="x"){ closeMenu(); return; }
      if(d==="closedlg"){ dlg.hidden=true; return; }
      if(d==="inspect"){ closeMenu(); inspect(); return; }
      snap();
      if(d==="unhide"){ st.s2="show"; tab="s2"; }
      else if(p[0]==="hide"){ if(p[1]==="s2") st.s2="hid"; tab="fri"; }
      else if(p[0]==="del"){ if(p[1]==="s2") st.s2="del"; else st.detail=false; tab="fri"; }
      else if(d==="details"){ st.detail=true; tab="det"; }
      else if(d==="values"){ st.pivot=false; }
      else if(d==="newf"){ st.newf=true; tab="fri"; }
      closeMenu(); draw(); if(!dlg.hidden) inspect();
    }
    win.addEventListener("contextmenu",function(e){
      if(locked) return;
      var b=e.target.closest("[data-t]"); if(b){ e.preventDefault(); tabMenu(b); return; }
      var c=e.target.closest("[data-pv]"); if(c){ e.preventDefault(); c.click(); }
    });
    win.addEventListener("click",function(e){
      if(locked) return;
      var b=e.target.closest("button"); if(!b){ closeMenu(); return; }
      if(b.dataset["do"]){ act(b.dataset["do"]); return; }
      if(b.dataset.t){ if(b.dataset.t===tab){ tabMenu(b); } else { tab=b.dataset.t; closeMenu(); draw(); } return; }
      if(b.dataset.pv){ menuAt(win,menu,b,[["details","Show details"],["values","Paste as values"],["x","Refresh"]]); return; }
      if(b.hasAttribute("data-file")){ menuAt(win,menu,b,[["inspect","Inspect document"],["newf","New file with the visible cells only",st.newf]]); return; }
      if(b===undo){ var u=hist.pop(); if(u){ u=JSON.parse(u); st=u[0]; tab=u[1]; closeMenu(); draw(); } return; }
      if(b.hasAttribute("data-send")) send();
    });
    document.addEventListener("keydown",function(e){ if(e.key==="Escape"){ closeMenu(); if(dlg) dlg.hidden=true; } });
    function send(){
      locked=true; closeMenu(); dlg.hidden=true; win.classList.add("locked"); tab="fri"; draw();
      g.innerHTML=friday(st.pivot && !st.newf, false);
      var hr=!st.newf && st.s2!=="del", cache=!st.newf && st.pivot, det=!st.newf && st.detail;
      var views=[], left=[];
      if(hr){ views.push({k:"hr", tab:"HR export", how:st.s2==="hid"?"Right-click a tab, Unhide":"The second sheet", cap:"The company staff list: 42 people with job title, salary and home address.", html:grid(FULL,{lk:1,more:"and 36 more rows"})}); left.push(st.s2==="hid"?"a hidden sheet with the whole staff list":"a sheet with the whole staff list"); }
      if(cache){ views.push({k:"pv", tab:"Sheet2", how:"Double-click the total", cap:"Excel keeps a copy of the rows a summary table was built from. A double-click on the total opens them: six people with salary and home address.", html:grid(FULL,{lk:1})}); left.push("the full rows behind the lunch count"); }
      else if(det){ views.push({k:"det", tab:"Sheet2", how:"The sheet from Show details", cap:"Show details made a new sheet with six full rows, and it stayed in the file.", html:grid(FULL,{lk:1})}); left.push("a sheet with six full rows"); }
      rl.textContent="Claire’s screen at the hotel";
      function show(i){
        var v=views[i];
        right.innerHTML='<div class="x11"><div class="x11-h"><u>X</u><b>'+(st.newf?"Book1.xlsx":"Training day.xlsx")+'</b></div>'
          +(views.length?'<div class="x11-how">'+views.map(function(w,j){ return '<button type="button" data-v="'+j+'"'+(j===i?' class="on"':"")+">"+(j+1)+". "+w.how+"</button>"; }).join("")+"</div>":"")
          +'<div class="x11-g">'+(v?v.html:friday(false,false))+"</div>"
          +'<div class="x11-tabs"><button type="button" class="x11-tab'+(v?"":" on")+'" disabled>Friday</button>'+views.map(function(w,j){ return '<button type="button" class="x11-tab lk" data-v="'+j+'">'+w.tab+"</button>"; }).filter(function(x,j,a){ return views.findIndex(function(w){ return w.tab===views[j].tab; })===j; }).join("")+"</div></div>"
          +'<p class="duo-n'+(v?" bad":" good")+'">'+(v?v.cap:"Claire can open the names and the lunch count, and nothing else."+(st.newf?" You sent a new file, so nothing from Ben’s file came with it.":""))+"</p>";
      }
      right.onclick=function(e){ var b=e.target.closest("[data-v]"); if(b) show(+b.dataset.v); };
      show(0);
      E.f1={left:left, newf:st.newf};
      var fb = !left.length ? (st.newf ? "A new file holds only what you put into it. Ben’s file also held a hidden staff list and the full rows behind the lunch count, and both stayed with you."
                                       : "Claire got the names and the lunch count. The staff list and the rows behind the lunch count are no longer in the file.")
        : (left.length===1 && det && !cache) ? "Show details put six full rows on a new sheet, and that sheet went with the file. After a check like this, delete the sheet it made."
        : "On your screen the file showed two columns and a lunch count. It also held "+join(left)+". Check a file before you send it, also when somebody else made it.";
      finish("g-ok","g-no","g-vt",!left.length,fb,left.length?"What went with the file":"What you kept back");
    }
    message(); draw();
  })();

  /* ---------- 1: the police file ---------- */
  (function(){
    var root=$("ps1"); if(!root) return;
    var win=root.querySelector("[data-win]"), g=win.querySelector("[data-g]"), tabs=win.querySelector("[data-tabs]"), menu=win.querySelector("[data-menu]"),
        right=root.querySelector("[data-right]"), rl=root.querySelector("[data-rl]");
    var SUM=[["Rank","Officers"],["Constable","4,870"],["Sergeant","1,010"],["Inspector","340"],["Chief Inspector","85"],["Superintendent","50"]];
    var EXPR=[["Surname","Initials","Rank","Role","Location"],["#","#","Constable","#","#"],["#","#","Sergeant","#","#"],["#","#","Constable","#","#"],["#","#","Inspector","#","#"],["#","#","Constable","#","#"]];
    var found=false, done=false, tab="sum";
    function closeMenu(){ menu.classList.remove("on"); menu.innerHTML=""; }
    function draw(){
      g.innerHTML = tab==="exp" ? grid(EXPR,{lk:1,more:"and 9,478 more rows, one for each officer and member of staff"}) : grid(SUM);
      tabs.innerHTML='<button type="button" class="x11-tab'+(tab==="sum"?" on":"")+'" data-t="sum">By rank</button>'+(done?'<button type="button" class="x11-tab lk'+(tab==="exp"?" on":"")+'" data-t="exp">Export</button>':"");
    }
    function facts(){
      right.innerHTML = !done
        ? '<ul class="wl"><li class="nb">The question came from a member of the public.</li><li class="nb">The file went online on a public website at 14:31.</li><li class="nb">On the screen it shows one sheet with five numbers.</li></ul><button type="button" class="x11-show" data-showme>Show me what else was in it</button>'
        : '<ul class="wl"><li><b>9,483 people.</b> The sheet lists the surname, initials, rank and role of every officer and member of staff.</li><li><b>About three hours online.</b> The service assumed that armed groups, who attack police officers there, had the list.</li><li><b>What it cost.</b> One officer left for a lower-paid job outside the police. Another spent over £1,000 on cameras and lighting at home. The regulator fined the service £750,000.</li></ul>';
    }
    function reveal(byReader){
      if(done) return; done=true; found=byReader; tab="exp"; closeMenu(); draw();
      rl.textContent="What was in the file"; facts();
      E.psni={found:found};
      finish("case-ok","case-no","case-vt",found,
        (found?"You found it with one right-click. ":"It takes one right-click on the sheet tab, then Unhide. ")
        +"Staff exported the data from the HR system, built the answer on new sheets and deleted the sheets they could see. The export stayed in the file. The file was checked before it was published, and nobody noticed.",
        "How it was missed");
    }
    win.addEventListener("contextmenu",function(e){ var b=e.target.closest("[data-t]"); if(b && !done){ e.preventDefault(); menuAt(win,menu,b,[["unhide","Unhide…"],["x","Rename"],["x","Delete",true]],true); } });
    win.addEventListener("click",function(e){
      var b=e.target.closest("button"); if(!b){ closeMenu(); return; }
      if(b.dataset["do"]==="unhide"){ reveal(true); return; }
      if(b.dataset["do"]){ closeMenu(); return; }
      if(b.dataset.t){ if(done){ tab=b.dataset.t; draw(); } else menuAt(win,menu,b,[["unhide","Unhide…"],["x","Rename"],["x","Delete",true]],true); }
    });
    right.addEventListener("click",function(e){ if(e.target.closest("[data-showme]")) reveal(false); });
    draw(); facts();
  })();

  /* ---------- 2: the document ---------- */
  (function(){
    var root=$("dc1"); if(!root) return;
    var win=root.querySelector("[data-win]"), rt=win.querySelector("[data-rt]"), rb=win.querySelector("[data-rb]"), pg=win.querySelector("[data-pg]"),
        right=root.querySelector("[data-right]"), rl=root.querySelector("[data-rl]");
    var rtab="home", view="none", tracked=true, comment=true, locked=false;
    function page(t,c,red){
      return '<div class="x11-pg'+(c?" mk":"")+'"><div class="x11-sheet"><h4>Proposal for Northgate Dental</h4>'
        +"<p>Website support and hosting for 12 months, starting on 1 February.</p>"
        +"<p>Monthly fee: "+(t?"<del>€3,100</del> <ins>€3,400</ins>":"€3,400")+". "+(t?"<del>The first month is free of charge.</del> ":"")+"The fee covers hosting, security updates and up to ten hours of changes a month.</p></div>"
        +(c?'<div class="x11-cm"><b>Owen Clarke · comment</b>Raised the fee from 3,100. If they push back, we can go back to 3,100.</div>':"")+"</div>";
    }
    function draw(){
      rt.querySelectorAll("button").forEach(function(b){ b.classList.toggle("on", b.dataset.tab===rtab); });
      rb.innerHTML = rtab==="home" ? '<span class="fk">Calibri</span><span class="fk">11</span><span class="fk"><b>B</b></span><span class="fk"><i>I</i></span><span class="fk"><u>U</u></span><span class="fk">Styles</span>'
        : rtab==="ins" ? '<span class="fk">Table</span><span class="fk">Picture</span><span class="fk">Link</span><span class="fk">Header</span><span class="fk">Page number</span>'
        : '<span class="x11-seg"><button type="button" data-view="none"'+(view==="none"?' class="on"':'')+'>No Markup</button><button type="button" data-view="all"'+(view==="all"?' class="on"':'')+'>All Markup</button></span>'
          +'<button type="button" class="x11-act" data-acc'+(tracked?"":" disabled")+'>Accept all changes</button><button type="button" class="x11-act" data-delc'+(comment?"":" disabled")+'>Delete comments</button>';
      var mk=view==="all";
      pg.innerHTML=page(mk&&tracked, mk&&comment);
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
      locked=true; win.classList.add("locked"); view="none"; draw();
      var left=[]; if(tracked) left.push("the earlier price"); if(comment) left.push("your manager’s note");
      rl.textContent="Helen’s screen at Northgate Dental";
      right.innerHTML='<div class="x11"><div class="x11-h"><u class="w">W</u><b>Proposal - Northgate Dental.docx</b></div>'
        +(left.length?'<div class="x11-how"><button type="button" class="on" disabled>Review, then All Markup</button></div>':"")
        +page(tracked,comment)+"</div>"
        +'<p class="duo-n'+(left.length?" bad":" good")+'">'+(left.length
          ? (tracked?"Word kept the earlier price and the free first month as tracked changes. ":"")+(comment?"Owen’s comment was sent with the file.":"")
          : "Helen’s copy holds the final text only: no earlier wording and no notes.")+"</p>";
      E.f2={left:left};
      var fb = !left.length ? "The client got the final text. You accepted the changes and deleted the comment, so the earlier price and Owen’s note are no longer in the file."
        : "The proposal looked finished because the view was set to No Markup. The file still held "+join(left)+", and the client can now read how low your company would go. Before a document leaves, accept the changes and delete the comments.";
      finish("f2-ok","f2-no","f2-vt",!left.length,fb,left.length?"What went with the file":"What you kept back");
    }
    right.innerHTML='<div class="x11-msg"><div class="who"><u>HW</u><b>Helen Ward</b><span>09:15</span></div>'
      +"<p>Thank you for the call yesterday. Could you send the proposal as a Word file? We would like to write our comments into it.</p></div>"
      +'<p class="duo-n">The proposal is open on the left. The window works like a real one: its tabs and buttons can be pressed.</p>';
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
