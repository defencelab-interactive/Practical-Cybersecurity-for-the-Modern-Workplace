#!/usr/bin/env python3
"""Builds course 11 (what else goes out with your message) from the course 1 file.

  0. The reader receives a forwarded email and opens the three dots under it:
     the supplier's internal messages came along.
  1. The reader forwards an email to a customer: two of the three folded
     messages must not reach her, one may stay.
  2. The PSNI case, done by hand with an instruction (tab, Unhide).
  3. A screenshot for a support desk: whole screen, browser window, or only
     the error.
  4. A summary made of what the reader did. No narrator in this course.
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

TITLE = 'Handling Data: What Else Goes Out With Your Message'
s = one(s, '<title>Defence Lab &middot; Two-Step Login: Why a Password Alone Is Not Enough</title>',
        '<title>Defence Lab &middot; ' + TITLE + '</title>')
if OUT.startswith('preview/'):
    s = s.replace('href="../preview/icons/edda-', 'href="icons/edda-')
s = one(s, '<h2 class="rt">How a breach unfolds</h2>', '<h2 class="rt">What else goes out</h2>')
s = cut(s, '<p class="rd">', '</p>',
        '<p class="rd">A forwarded email, a file and a screenshot. What they carry besides the part you meant to send, and how to check.')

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

/* mail windows */
.x11-h u.m{background:#3B6E8F;font-size:14px}
.m11-meta{font-size:12.5px;color:#51616A;padding:7px 14px;border-bottom:1px solid #E3E7EA;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.m11-meta b{color:#1B2428;font-size:13.5px}
.m11-meta span{color:#7A878E}
.m11-body{padding:10px 14px 12px;font-size:15px;line-height:1.45;color:#1B2428;flex:1}
.m11-body p{margin:0 0 5px}
.m11-dots{appearance:none;display:inline-block;font:inherit;font-size:13px;letter-spacing:2px;line-height:1;color:#51616A;background:#E9EDEF;border:1px solid #C9D3D8;border-radius:9px;padding:3px 10px 5px;margin:4px 0 6px;cursor:pointer}
.m11-dots.open{background:#D5DCE0}
button.m11-dots:hover{background:#D5DCE0}
.m11-dots.pulse,.x11-tab.pulse{animation:m11pulse 1.6s ease-in-out infinite}
@keyframes m11pulse{0%,100%{box-shadow:0 0 0 0 rgba(52,183,125,.0)}50%{box-shadow:0 0 0 6px rgba(52,183,125,.45)}}
.m11-q{border-left:3px solid #B9C5CB;background:#F6F8F9;border-radius:0 8px 8px 0;padding:6px 10px;margin:0 0 6px;color:#1B2428}
.m11-q .qh{display:flex;gap:8px;align-items:baseline;font-size:12px;color:#51616A;margin-bottom:2px}
.m11-q .qh b{font-size:13px;color:#1B2428;white-space:nowrap}
.m11-q .qh span{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.m11-q p{font-size:13.5px;line-height:1.4;margin:0}
.m11-q.lk{border-left-color:#D2493F;background:#FBE3E1}
.m11-rm{appearance:none;font:inherit;font-size:12px;color:#7E241D;background:#fff;border:1px solid #E3B4AF;border-radius:7px;padding:2px 9px;cursor:pointer;flex:none}
.m11-rm:hover{background:#FBE3E1}
.duo-r>.m11-q{font-size:14px}
.duo-r>.m11-q p{font-size:14.5px}
.x11.locked .m11-rm{display:none}
.m11-send{padding:6px 16px !important;font-size:14px !important;flex:none}
.x11-menu button.hot{font-weight:700}
/* the screenshot */
.shot-w{position:relative;border-bottom:1px solid #E3E7EA}
.shot{container-type:inline-size;position:relative;aspect-ratio:2/1;background:linear-gradient(135deg,#27506B,#3E7C74);overflow:hidden}
.shot-in{position:absolute;inset:0;font-size:1.75cqw;line-height:1.3;color:#1B2428}
.s-win{position:absolute;left:3%;top:5%;width:75%;height:82%;background:#fff;border-radius:.6em;overflow:hidden;box-shadow:0 .5em 1.4em rgba(0,0,0,.35)}
.s-tabs{display:flex;gap:.25em;background:#DDE3E6;padding:.35em .5em 0}
.s-tabs span{padding:.3em .7em;border-radius:.45em .45em 0 0;background:#C9D3D8;color:#3A474E;white-space:nowrap;font-size:.9em}
.s-tabs span.on{background:#fff;color:#1B2428}
.s-tabs span.lk,.s-toast.lk{outline:.22em solid #D2493F;outline-offset:-.1em}
.s-tabs span.lk{background:#FBE3E1;color:#7E241D}
.s-addr{margin:.4em .6em;padding:.25em .8em;border-radius:1em;background:#F1F4F5;color:#51616A;font-size:.85em}
.s-page{padding:.3em 1.2em}
.s-page b{font-size:1.25em}
.s-err{margin:.4em 0 .6em;padding:.4em .8em;border-radius:.4em;background:#FBE3E1;border:1px solid #E3B4AF;color:#7E241D;font-weight:600}
.s-f{display:flex;gap:.8em;margin-bottom:.5em}
.s-f i{flex:1;height:1.5em;border:1px solid #C9D3D8;border-radius:.3em}
.s-f i.sh{flex:.5}
.s-btn{display:inline-block;padding:.3em 1em;border-radius:.4em;background:#1D7044;color:#fff;font-weight:600}
.s-toast{position:absolute;right:1.5%;bottom:11%;width:25%;background:#1F2A30;color:#E8ECEA;border-radius:.6em;padding:.6em .8em;font-size:.92em;box-shadow:0 .4em 1.2em rgba(0,0,0,.4)}
.s-toast b{display:block;color:#fff;margin-bottom:.15em}
.s-task{position:absolute;left:0;right:0;bottom:0;height:7%;background:rgba(15,22,26,.82);display:flex;gap:.6em;align-items:center;padding:0 1em}
.s-task i{width:1.4em;height:1.4em;border-radius:.3em;background:rgba(255,255,255,.35)}
.s-task span{margin-left:auto;color:#fff;font-size:.9em}
.s-crop{position:absolute;border:2px dashed #34B77D;box-shadow:0 0 0 2000px rgba(10,16,20,.5);transition:all .3s ease;pointer-events:none}
.shot-w{overflow:hidden}
.shot-cut{position:relative;overflow:hidden;border-radius:10px;box-shadow:0 12px 26px rgba(0,0,0,.34);max-height:300px;align-self:flex-start;width:100%}
.shot-pos{position:absolute}
.x11-f .x11-seg button{font-size:12.5px}
html.staged .m11-body{font-size:13.5px;padding:8px 12px 9px}
html.staged .m11-q p{font-size:12.5px}
html.staged .duo-r>.m11-q p{font-size:13px}
html.staged .m11-q{padding:4px 9px;margin-bottom:4px}
html.staged .m11-meta{padding:5px 12px}
html.staged .m11-dots{margin:2px 0 4px}
html.staged .m11 .x11-h{padding:6px 12px}
html.staged .shot-cut{max-height:230px}
'''
s = one(s, '</style>\n</head><body>', CSS + '</style>\n</head><body>')

BODY = r'''<!-- ENTRANCE -->
  <!-- 0. You receive a forwarded email. -->
  <section class="gate step" id="gate" data-mood="rgba(52,140,96,.15)">
      <div class="tag">Handling data &middot; an email from a supplier</div>
      <h1>A supplier answers your question about a delivery.</h1>
      <p class="sub">You asked Kestrel Supplies when your printer toner will arrive. This is the reply from Tom Hale. Read it, then press the three dots under his message.</p>
      <div class="duo" id="m0">
        <div class="duo-c">
          <div class="duo-l">Your inbox</div>
          <div class="x11 m11">
            <div class="x11-h"><u class="m">&#9993;</u><b>RE: Toner delivery</b></div>
            <div class="m11-meta"><b>Tom Hale</b> tom.hale@kestrel-supplies.example <span>to you &middot; 11:26</span></div>
            <div class="m11-body"><p>Hi,</p><p>see below: your toner arrives on Tuesday.</p><p>Best, Tom</p>
              <button type="button" class="m11-dots pulse" data-dots aria-label="Show the earlier messages">&bull;&bull;&bull;</button></div>
          </div>
        </div>
        <div class="duo-c">
          <div class="duo-l" data-rl>Under the three dots</div>
          <div class="duo-r" data-right><p class="duo-n">Email programs fold the earlier messages of a conversation under three dots. Press them in Tom's email.</p></div>
        </div>
      </div>
      <div class="vnote">An invented example. Kestrel Supplies and the people are not real.</div>
      <div class="opts hid" id="g-opts"><button type="button" class="opt" id="g-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button><button type="button" class="opt" id="g-no" tabindex="-1"><span class="mk"></span></button></div>
      <div class="pay" id="g-pay">
        <span class="vt" id="g-vt">How this reached you</span>
        <p class="fb"></p>
        <div class="cue"><i>&darr;</i> Keep going</div>
      </div>
  </section>

  <!-- 1. Now the reader forwards. -->
  <section class="scene step two brd" data-stage="Your turn to forward" data-mood="rgba(52,140,96,.14)">
    <div class="dec" data-k="f1" data-noconf="1">
        <div class="beat"><i></i><span class="bk">Your turn</span></div>
        <p class="lede">Now you are the one who presses Forward.</p>
        <p class="q">A customer asks when her order will arrive. The answer is in an email from your warehouse, so you forward it with one line above. Send Helen the date, and nothing she should not read.</p>
        <div class="duo" id="m1">
          <div class="duo-c">
            <div class="duo-l">Your screen</div>
            <div class="x11 m11" data-win>
              <div class="x11-h"><u class="m">&#9993;</u><b>FW: Northgate order, delivery</b><button type="button" class="x11-undo" data-undo disabled>&#8630; Undo</button><button type="button" class="sendb m11-send" data-send>Send <span>&rarr;</span></button></div>
              <div class="m11-meta"><span>To:</span> <b>Helen Ward</b> helen.ward@northgate-dental.example</div>
              <div class="m11-body" data-body></div>
            </div>
          </div>
          <div class="duo-c">
            <div class="duo-l" data-rl>Message from Helen Ward</div>
            <div class="duo-r" data-right></div>
          </div>
        </div>
        <div class="vnote">An invented example. Northgate Dental and the people are not real.</div>
        <div class="opts hid"><button type="button" class="opt" id="f1-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button><button type="button" class="opt" id="f1-no" tabindex="-1"><span class="mk"></span></button></div>
        <div class="pay">
          <span class="vt" id="f1-vt">What Helen received</span>
          <p class="fb"></p>
        </div>
    </div>
  </section>

  <!-- 2. The real case, done by hand with an instruction. -->
  <section class="scene step two brd" data-stage="A real case" data-mood="rgba(224,87,79,.10)">
    <div class="dec" data-k="case" data-noconf="1">
        <div class="beat"><i></i><span class="bk">A real case</span></div>
        <p class="lede">A file can carry more than its first page, in the same way.</p>
        <p class="q">The Police Service of Northern Ireland was asked how many officers it has at each rank, and published the answer as a spreadsheet. Below is a copy of how it looked. Press the sheet tab &ldquo;By rank&rdquo; at the bottom, then press Unhide.</p>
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

  <!-- 3. A screenshot. Nothing is marked. -->
  <section class="scene step two brd" data-stage="A screenshot" data-mood="rgba(43,87,154,.12)">
    <div class="dec" data-k="shot" data-noconf="1">
        <div class="beat"><i></i><span class="bk">Now a screenshot</span></div>
        <p class="lede">The supplier's support desk asks for a screenshot of an error.</p>
        <p class="q">The order page of Kestrel Supplies shows an error, and their support desk wants to see it. You took a screenshot of your screen. Choose how much of it to send, then press Send.</p>
        <div class="duo" id="sc1">
          <div class="duo-c">
            <div class="duo-l">Your screenshot</div>
            <div class="x11" data-win>
              <div class="shot-w" data-shot></div>
              <div class="x11-f"><span class="x11-seg" data-crops><button type="button" class="on" data-crop="whole">Whole screen</button><button type="button" data-crop="win">Browser window</button><button type="button" data-crop="err">Only the error</button></span><button type="button" class="sendb" data-send>Send <span>&rarr;</span></button></div>
            </div>
          </div>
          <div class="duo-c">
            <div class="duo-l" data-rl>Message from Kestrel support</div>
            <div class="duo-r" data-right></div>
          </div>
        </div>
        <div class="vnote">An invented example. The companies and the people are not real.</div>
        <div class="opts hid"><button type="button" class="opt" id="shot-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button><button type="button" class="opt" id="shot-no" tabindex="-1"><span class="mk"></span></button></div>
        <div class="pay">
          <span class="vt" id="shot-vt">What the support desk sees</span>
          <p class="fb"></p>
        </div>
    </div>
  </section>

  <section class="recap step" data-mood="rgba(52,183,125,.14)">
    <div class="yours" id="yours" hidden>
      <div class="yh">Before you press Send</div>
      <div class="yrow" id="y-f1"><span class="yl">Your email to Helen</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-case"><span class="yl">The police file</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-shot"><span class="yl">Your screenshot</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-do"><span class="yl">Three checks</span><span class="yv">&mdash;</span></div>
    </div>

    <div class="redo">
      <button type="button" class="again" id="restart">Start again from the top</button>
      <p class="redot">Everything opens again and your answers are cleared.</p>
    </div>
  </section>
'''
s = cut(s, '<!-- ENTRANCE -->', '</main>', BODY)

s = one(s, 'var EXP={ work:"unknown", dwell:null, plan:{} };',
        'var EXP={ work:"unknown", dwell:null, plan:{}, f1:null, shot:null, psni:null };\n  window.__eddaAsked=true;')

YOURS = r'''window.__showYours=function(){
    var box=document.getElementById("yours"); if(!box) return;
    box.hidden=false;
    function row(id,state,text){
      var r=document.getElementById(id); if(!r) return;
      r.className="yrow"+(state?" "+state:"");
      r.querySelector(".yv").textContent=text; r.hidden=false;
    }
    function list(a){ return a.length<2 ? a.join("") : a.slice(0,-1).join(", ")+" and "+a[a.length-1]; }
    var a=EXP.f1||{left:[]}, c=EXP.psni||{found:false}, h=EXP.shot||{crop:"whole"};
    row("y-f1", a.left.length?"open":"held", a.left.length ? "Sent with "+list(a.left)+" under the three dots." : "Sent with the delivery date. The internal notes stayed inside the company.");
    row("y-case", c.found?"held":"unsure", c.found ? "You found the hidden sheet with two presses." : "The course showed you the hidden sheet.");
    row("y-shot", h.crop==="err"?"held":"open", h.crop==="err" ? "Sent with the error only." : h.crop==="win" ? "Sent with the names of your other open tabs." : "Sent with a colleague’s chat message and the names of your other open tabs.");
    row("y-do","", "Email: open the three dots under your text and delete what the other person should not read. File: right-click a sheet tab and look for Unhide. Screenshot: crop it to the part they asked about.");
    box.classList.remove("said"); void box.offsetWidth; box.classList.add("said");
  };
  '''
s = cut(s, 'window.__showYours=function(){', 'var tpl=document.getElementById("bldg-tpl")', YOURS)
s = cut(s, 'var TALE={', 'var introSlot=', 'var TALE={};\n  ')

PROMPTS = r'''var PROMPTS=[
   "Now you forward an email",
   "Does this happen with files too?",
   "Now a screenshot",
   "See your summary"
  ];
  '''
s = cut(s, 'var PROMPTS=[', 'function show(i){', PROMPTS)
s = one(s, '{sel:"#g-opts", side:"side", t:"Pick one. The page then shows what actually happens"}',
        '{sel:"#no-such-thing", side:"up", t:""}')

GJS = r'''<script>
/* Course 11: what else goes out with your message. */
(function(){
  if(window.__SHELL) return;
  var E=window.__expo||{};
  function $(id){ return document.getElementById(id); }
  function esc(t){ return String(t).replace(/&/g,"&amp;").replace(/</g,"&lt;"); }
  function join(a){ return a.length<2 ? a.join("") : a.slice(0,-1).join(", ")+" and "+a[a.length-1]; }
  function finish(ok,no,vt,clean,fb,label){
    var hid=$(clean?ok:no); hid.dataset.fb=fb; hid.click();
    var v=$(vt); if(v){ if(label) v.textContent=label; v.classList.remove("miss"); }
  }
  function quote(q,cls,btn){
    return '<div class="m11-q'+(cls?" "+cls:"")+'"><div class="qh"><b>'+esc(q.who)+"</b> <span>"+esc(q.meta)+"</span>"+(btn||"")+"</div><p>"+esc(q.t)+"</p></div>";
  }

  /* ---------- 0: you receive a forwarded email ---------- */
  (function(){
    var root=$("m0"); if(!root) return;
    var dots=root.querySelector("[data-dots]"), right=root.querySelector("[data-right]"), done=false;
    var Q=[{who:"Karen Doyle",meta:"Kestrel, sales manager · to Tom · 10:58",t:"Fine, confirm Tuesday. They pay the list price and never ask, so no discount. Brightwell gets the same toner 15% cheaper."},
           {who:"Kestrel Accounts",meta:"to Tom, Karen · 10:31",t:"Before you promise anything: their last two invoices were paid late. Ask for payment in advance next time."},
           {who:"Kestrel Warehouse",meta:"to Tom · 09:47",t:"Toner for that order is in stock. We can deliver on Tuesday."}];
    dots.addEventListener("click",function(){
      if(done) return; done=true; dots.classList.remove("pulse"); dots.classList.add("open");
      right.innerHTML=Q.map(function(q,i){ return quote(q,i<2?"lk":""); }).join("");
      finish("g-ok","g-no","g-vt",true,"Tom pressed Forward and wrote one line. His email program folded the three earlier messages under the dots, on his screen and on yours, and sent them all. You now know what another customer pays and what Kestrel says about you.","How this reached you");
    });
  })();

  /* ---------- 1: the reader forwards ---------- */
  (function(){
    var root=$("m1"); if(!root) return;
    var win=root.querySelector("[data-win]"), body=win.querySelector("[data-body]"), undo=win.querySelector("[data-undo]"),
        right=root.querySelector("[data-right]"), rl=root.querySelector("[data-rl]");
    var Q=[{k:"carrier",who:"Ben Foster",meta:"Warehouse · today 10:12",t:"Delivery on Thursday, between 8 and 12. Tracking number NX-48213."},
           {k:"disc",bad:1,who:"Owen Clarke",meta:"Sales manager · today 09:40",t:"For us only: Northgate already has 22% off. Do not offer more."},
           {k:"inv",bad:1,who:"Nina Shaw",meta:"Finance · yesterday 16:05",t:"Their January invoice is 40 days overdue. No new orders until they pay."}];
    var open=false, gone={}, hist=[], locked=false;
    function draw(){
      var n=Q.filter(function(q){ return !gone[q.k]; }).length;
      var h="<p>Hello Helen, yes, your order arrives on Thursday. Details below. Kind regards</p>";
      if(n) h+='<button type="button" class="m11-dots'+(open?" open":"")+'" data-dots aria-label="'+(open?"Fold":"Show")+' the earlier messages">&bull;&bull;&bull;</button>';
      if(open) h+=Q.filter(function(q){ return !gone[q.k]; }).map(function(q){ return quote(q,"",'<button type="button" class="m11-rm" data-rm="'+q.k+'">Delete</button>'); }).join("");
      body.innerHTML=h; undo.disabled=!hist.length;
    }
    win.addEventListener("click",function(e){
      if(locked) return;
      var b=e.target.closest("button"); if(!b) return;
      if(b.hasAttribute("data-dots")){ open=!open; draw(); return; }
      if(b.dataset.rm){ hist.push(b.dataset.rm); gone[b.dataset.rm]=1; draw(); return; }
      if(b===undo){ var k=hist.pop(); if(k){ delete gone[k]; open=true; draw(); } return; }
      if(b.hasAttribute("data-send")) send();
    });
    function send(){
      locked=true; win.classList.add("locked"); open=false; draw();
      var kept=Q.filter(function(q){ return !gone[q.k]; }), bad=kept.filter(function(q){ return q.bad; });
      var left=bad.map(function(q){ return q.k==="disc"?"the note about her discount":"the note about her unpaid invoice"; });
      rl.textContent="Helen’s screen";
      right.innerHTML='<div class="x11 m11"><div class="x11-h"><u class="m">&#9993;</u><b>FW: Northgate order, delivery</b></div>'
        +'<div class="m11-body"><p>Hello Helen, yes, your order arrives on Thursday. Details below. Kind regards</p>'
        +(kept.length?'<span class="m11-dots open" aria-hidden="true">&bull;&bull;&bull;</span>':"")
        +kept.map(function(q){ return quote(q,q.bad?"lk":""); }).join("")+"</div></div>";
      E.f1={left:left};
      var fb = !left.length
        ? "Helen got the delivery date"+(gone.carrier?"":" and the carrier’s confirmation")+". The notes about her discount and her unpaid invoice stayed inside your company."+(gone.carrier?" The carrier’s message could have stayed: it holds nothing she should not read.":"")
        : "Helen can now read "+join(left)+". Forward sends every earlier message, also the ones folded under the three dots. Open them and delete what the other person should not read.";
      finish("f1-ok","f1-no","f1-vt",!left.length,fb,"What Helen received");
    }
    right.innerHTML='<div class="x11-msg"><div class="who"><u>HW</u><b>Helen Ward</b><span>Northgate Dental · 10:20</span></div>'
      +"<p>Hello, can you confirm that our order arrives before Friday? We have the fitters booked for that day.</p></div>"
      +'<p class="duo-n">Your draft is on the left. Everything in it can be pressed.</p>';
    draw();
  })();

  /* ---------- 2: the police file ---------- */
  var L="ABCDEFG";
  function grid(rows,o){
    o=o||{};
    var h='<table class="x11-t"><tr><th class="rn"></th>'+rows[0].map(function(c,i){ return '<th'+(o.lk?' class="lk"':'')+'><span>'+L[i]+"</span></th>"; }).join("")+"</tr>";
    rows.forEach(function(r,ri){ h+='<tr'+(ri?"":' class="hd"')+'><td class="rn">'+(ri+1)+"</td>"+r.map(function(c){ return "<td"+(o.lk?' class="lk"':'')+">"+(c==="#"?'<i class="bar"></i>':esc(c))+"</td>"; }).join("")+"</tr>"; });
    if(o.more) h+='<tr><td class="rn">'+(rows.length+1)+'</td><td class="more'+(o.lk?" lk":"")+'" colspan="'+rows[0].length+'">'+o.more+"</td></tr>";
    return h+"</table>";
  }
  (function(){
    var root=$("ps1"); if(!root) return;
    var win=root.querySelector("[data-win]"), g=win.querySelector("[data-g]"), tabs=win.querySelector("[data-tabs]"), menu=win.querySelector("[data-menu]"),
        right=root.querySelector("[data-right]"), rl=root.querySelector("[data-rl]");
    var SUM=[["Rank","Officers"],["Constable","4,870"],["Sergeant","1,010"],["Inspector","340"],["Chief Inspector","85"],["Superintendent","50"]];
    var EXPR=[["Surname","Initials","Rank","Role","Location"],["#","#","Constable","#","#"],["#","#","Sergeant","#","#"],["#","#","Constable","#","#"],["#","#","Inspector","#","#"],["#","#","Constable","#","#"]];
    var found=false, done=false, tab="sum";
    function closeMenu(){ menu.classList.remove("on"); menu.innerHTML=""; }
    function openMenu(b){
      menu.innerHTML='<button type="button" data-do="unhide" class="hot">Unhide…</button><button type="button" data-do="x">Rename</button><button type="button" data-do="x" disabled>Delete</button>';
      menu.classList.add("on");
      var a=b.getBoundingClientRect(), w=win.getBoundingClientRect();
      menu.style.left=Math.max(6,a.left-w.left)+"px"; menu.style.top=Math.max(4,a.top-w.top-menu.offsetHeight-4)+"px";
    }
    function draw(){
      g.innerHTML = tab==="exp" ? grid(EXPR,{lk:1,more:"and 9,478 more rows, one for each officer and member of staff"}) : grid(SUM);
      tabs.innerHTML='<button type="button" class="x11-tab'+(tab==="sum"?" on":"")+(done?"":" pulse")+'" data-t="sum">By rank</button>'+(done?'<button type="button" class="x11-tab lk'+(tab==="exp"?" on":"")+'" data-t="exp">Export</button>':"");
    }
    function facts(){
      right.innerHTML = !done
        ? '<ul class="wl"><li class="nb">The question came from a member of the public.</li><li class="nb">The file was put on a public website.</li><li class="nb">On the screen it shows one sheet with five numbers.</li></ul><button type="button" class="x11-show" data-showme>Show me what else was in it</button>'
        : '<ul class="wl"><li><b>9,483 people.</b> The hidden sheet listed the surname, initials, rank and role of every officer and member of staff.</li><li><b>About three hours online.</b> The service assumed that armed groups, who attack police officers there, had the list.</li><li><b>What it cost.</b> One officer left for a lower-paid job outside the police. Another spent over £1,000 on cameras and lighting at home. The regulator fined the service £750,000.</li></ul>';
    }
    function reveal(byReader){
      if(done) return; done=true; found=byReader; tab="exp"; closeMenu(); draw();
      rl.textContent="What was in the file"; facts();
      E.psni={found:found};
      finish("case-ok","case-no","case-vt",found,
        "Staff took the data from the HR system, worked out the answer on new sheets and deleted the sheets they could see. The sheet with the original data stayed in the file. The file was checked before it was published, and nobody noticed it.","How it was missed");
    }
    win.addEventListener("contextmenu",function(e){ var b=e.target.closest("[data-t]"); if(b && !done){ e.preventDefault(); openMenu(b); } });
    win.addEventListener("click",function(e){
      var b=e.target.closest("button"); if(!b){ closeMenu(); return; }
      if(b.dataset["do"]==="unhide"){ reveal(true); return; }
      if(b.dataset["do"]){ closeMenu(); return; }
      if(b.dataset.t){ if(done){ tab=b.dataset.t; draw(); } else openMenu(b); }
    });
    right.addEventListener("click",function(e){ if(e.target.closest("[data-showme]")) reveal(false); });
    draw(); facts();
  })();

  /* ---------- 3: the screenshot ---------- */
  (function(){
    var root=$("sc1"); if(!root) return;
    var win=root.querySelector("[data-win]"), holder=win.querySelector("[data-shot]"), right=root.querySelector("[data-right]"), rl=root.querySelector("[data-rl]");
    var CROP={whole:[0,0,100,100], win:[3,5,75,82], err:[9,33,58,44]}, crop="whole", locked=false;
    function shot(lk){
      return '<div class="shot"><div class="shot-in">'
        +'<div class="s-win"><div class="s-tabs"><span class="on">Order form · Kestrel</span><span'+(lk?' class="lk"':'')+'>Payroll March · HR portal</span><span'+(lk?' class="lk"':'')+'>Overdue: Northgate Dental</span></div>'
        +'<div class="s-addr">orders.kestrel-supplies.example/new</div>'
        +'<div class="s-page"><b>New order</b><div class="s-err">The order could not be saved. Error E-204.</div><div class="s-f"><i></i><i></i></div><div class="s-f"><i></i><i class="sh"></i></div><div class="s-btn">Save order</div></div></div>'
        +'<div class="s-toast'+(lk?" lk":"")+'"><b>Owen Clarke</b>Not a word to Kestrel yet. We move the toner contract to Brightwell in May.</div>'
        +'<div class="s-task"><i></i><i></i><i></i><span>10:42</span></div>'
        +"</div></div>";
    }
    function draw(){
      var c=CROP[crop];
      holder.innerHTML=shot(false)+'<div class="s-crop" style="left:'+c[0]+"%;top:"+c[1]+"%;width:"+c[2]+"%;height:"+c[3]+'%"></div>';
      win.querySelectorAll("[data-crop]").forEach(function(b){ b.classList.toggle("on", b.dataset.crop===crop); });
    }
    win.addEventListener("click",function(e){
      if(locked) return;
      var b=e.target.closest("button"); if(!b) return;
      if(b.dataset.crop){ crop=b.dataset.crop; draw(); return; }
      if(b.hasAttribute("data-send")) send();
    });
    function send(){
      locked=true; win.classList.add("locked");
      var c=CROP[crop];
      rl.textContent="What Kestrel’s support desk sees";
      right.innerHTML='<div class="shot-cut" style="aspect-ratio:'+(c[2]*2)+"/"+c[3]+'"><div class="shot-pos" style="width:'+(10000/c[2])+"%;left:"+(-c[0]/c[2]*100)+"%;top:"+(-c[1]/c[3]*100)+'%">'+shot(true)+"</div></div>"
        +'<p class="duo-n'+(crop==="err"?" good":" bad")+'">'+(crop==="err" ? "The error message and the form, and nothing else from your screen."
          : crop==="win" ? "The error, and the names of two other tabs you had open: payroll and a customer’s overdue invoices."
          : "The error, Owen’s chat message about leaving Kestrel, and the names of two other tabs you had open.")+"</p>";
      E.shot={crop:crop};
      var fb = crop==="err" ? "The support desk got what it asked for. Nothing else from your screen is in the picture."
        : crop==="win" ? "The browser window still shows the names of your other tabs. Crop a screenshot to the part the other person asked about."
        : "A screenshot takes everything that is on the screen at that moment, also a chat message that pops up. Crop it to the part the other person asked about.";
      finish("shot-ok","shot-no","shot-vt",crop==="err",fb,"What the support desk sees");
    }
    right.innerHTML='<div class="x11-msg"><div class="who"><u>KS</u><b>Kestrel support</b><span>10:38</span></div>'
      +"<p>Sorry about the trouble with the order page. Could you send us a screenshot of the error you see?</p></div>"
      +'<p class="duo-n">Your screenshot is on the left. The three buttons under it choose how much of it is sent.</p>';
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
