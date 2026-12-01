#!/usr/bin/env python3
"""Builds course 6 (phishing emails) from the course 1 file.

Form: an inbox. Six emails, three real and three phishing, all written without
mistakes. The reader opens each, points at its link to see where it leads, and
keeps or reports it. Then a short hands-on round: tap the part of an address
that names the real site. Then their own mail app. No quiz steps, no picture
beside a question, no narrator. Brands in the emails are invented.

The header, progress, XP, the LMS stage and the step engine are course 1's.
Each round hands its result to the engine through a hidden option.
"""
import sys, os
REPO = '/home/claude/defencelab-interactive/practical-cybersecurity-for-the-modern-workplace/'
OUT = sys.argv[1] if len(sys.argv) > 1 else 'preview/06-the-447-email.html'
s = open(REPO + 'courses/01-security-basics.html').read()

def cut(s, a, b, new):
    assert s.count(a) == 1, a
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]

def one(s, a, b):
    assert s.count(a) == 1, (a, s.count(a))
    return s.replace(a, b)

s = one(s, '<title>Defence Lab &middot; Two-Step Login: Why a Password Alone Is Not Enough</title>',
        '<title>Defence Lab &middot; Phishing Emails: Telling a Real Message From a Fake</title>')
if OUT.startswith('preview/'):
    s = s.replace('href="../preview/icons/edda-', 'href="icons/edda-')
s = one(s, '<h2 class="rt">How a breach unfolds</h2>', '<h2 class="rt">Phishing emails</h2>')
s = cut(s, '<p class="rd">', '</p>',
        '<p class="rd">Six emails, three of them fake, and the one check that tells them apart.')

CSS = r'''
/* ===== course 6: the inbox ===== */
.opts.hid{display:none !important}
#gate.on{display:flex;flex-direction:column}
@media(min-width:1100px){ .scene.brd.on .dec{display:block} }
#gate .cue{display:none}
#gate h1{max-width:none;margin-bottom:16px}
@media(min-width:720px){ #gate h1{white-space:nowrap;font-size:clamp(28px,2.7vw,38px)} }
#gate .sub{max-width:none;margin-bottom:18px;text-wrap:balance}
@media(min-width:1100px){ #gate .sub{font-size:19.5px;line-height:1.42} }
.brd-do{font-size:16.5px;font-weight:500;color:var(--tw);margin:0 0 18px;max-width:none;text-wrap:balance}
.scene.brd .lede{max-width:none;margin-bottom:14px;text-wrap:balance}
.scene.brd .q{max-width:none;margin-bottom:20px;text-wrap:pretty}
.scene.brd .pay,#g-pay{margin-top:20px}
.scene.brd .pay p,#g-pay p{font-size:16.5px;max-width:none;text-wrap:balance}
#gate.done .brd-do,.scene.brd.told .q{display:none}
.vnote{font-size:11.5px;color:var(--tf);margin-top:10px}
#gate.done .vnote{display:none}

.mailbox{display:grid;grid-template-columns:1fr;background:#fff;color:var(--ink);border-radius:14px;overflow:hidden;
 box-shadow:0 16px 32px rgba(0,0,0,.36)}
@media(min-width:720px){ .mailbox{grid-template-columns:minmax(250px,31%) 1fr} }
.mlist{background:#F3F5F3;border-right:1px solid var(--line);display:flex;flex-direction:column}
.mlh{font-family:var(--mono);font-size:9.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--ink-f);padding:10px 14px 8px}
.mrow{appearance:none;font:inherit;text-align:left;cursor:pointer;background:none;border:0;border-top:1px solid #E4E7E3;
 padding:9px 14px 10px;display:grid;grid-template-columns:1fr auto;gap:2px 8px;color:var(--ink);transition:background .15s}
.mrow:hover{background:#EAEEEA}
.mrow.cur{background:#fff;box-shadow:inset 3px 0 0 var(--ac)}
.mrow b{font-size:13.5px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mrow span{grid-column:1/-1;font-size:12.5px;color:var(--ink-m);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mrow i{font-style:normal;font-size:10.5px;font-weight:600;border-radius:20px;padding:1px 8px;align-self:center}
.mrow.new b::before{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;background:#4E7CA8;margin-right:7px;vertical-align:1px}
.mrow.right i{background:#E2F4EA;color:#1F6A41}
.mrow.wrong i{background:#FBEBEA;color:#9B2F28}
.mpane{padding:16px 20px 16px;display:flex;flex-direction:column;min-height:300px}
.mp-s{font-size:17px;font-weight:600;line-height:1.3;margin-bottom:8px}
.mp-f{font-size:13px;color:var(--ink-m);padding-bottom:10px;border-bottom:1px solid var(--line);margin-bottom:12px;overflow-wrap:anywhere}
.mp-f b{color:var(--ink);font-weight:600}
.mp-b p{font-size:14.5px;line-height:1.5;margin-bottom:8px}
.mlink{appearance:none;font:inherit;font-size:14px;font-weight:600;cursor:pointer;background:#2F6FB0;color:#fff;border:0;border-radius:7px;
 padding:8px 16px;margin:4px 0 0;align-self:flex-start}
.mlink:hover{background:#255C94}
.mbar{margin-top:12px;font-size:13px;line-height:1.4;background:#F3F5F3;border:1px dashed #C3CAC5;border-radius:8px;padding:8px 11px;color:var(--ink-m)}
.mbar b{display:block;font-family:var(--mono);font-size:13px;font-weight:500;color:var(--ink);overflow-wrap:anywhere;margin-top:2px}
.mbar.idle{color:var(--ink-f)}
.mact{margin-top:auto;padding-top:14px;display:flex;gap:10px;flex-wrap:wrap}
.mbtn{appearance:none;font:inherit;font-size:14px;font-weight:600;cursor:pointer;border-radius:9px;padding:9px 16px;background:#fff;
 border:1.5px solid #2EAD6B;color:#1F6A41}
.mbtn.rep{border-color:#E0574F;color:#9B2F28}
.mbtn:hover{background:#F3F5F3}
.mver{margin-top:auto;padding-top:14px;font-size:14.5px;line-height:1.5}
.mver b{font-weight:600}
.mver.right b{color:#1F6A41}.mver.wrong b{color:#9B2F28}
.mempty{margin:auto;color:var(--ink-m);font-size:15.5px;line-height:1.5;text-align:center;max-width:44ch}
.mempty b{display:block;color:var(--ink);font-weight:600;margin-bottom:4px}
.ctx{margin:0 0 18px}
.ctx-h{font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--gd);margin-bottom:8px}
.ctx-g{display:grid;gap:8px}
@media(min-width:720px){ .ctx-g{grid-template-columns:repeat(3,1fr);gap:12px} }
.ctx-g span{background:rgba(237,239,236,.07);border:1px solid var(--ln);border-radius:10px;padding:9px 13px;font-size:15px;line-height:1.4;color:var(--tw)}
#gate.done .ctx{display:none}
.mp-b p:nth-child(2){margin-bottom:8px}
.mp-b p.sig{color:var(--ink-m)}
html.staged .ctx{margin-bottom:8px}
html.staged .mpane{padding:10px 18px !important}
html.staged .mp-f{padding-bottom:6px !important;margin-bottom:7px !important}
html.staged .mbar{margin-top:7px !important;padding:5px 10px !important}
html.staged .mver{padding-top:7px !important;font-size:14px;line-height:1.42}
html.staged .mact{padding-top:8px !important}
html.staged .mlink{padding:7px 14px;font-size:13.5px}
html.staged #gate h1{margin-bottom:8px}
html.staged .ctx-g span{font-size:13.5px;padding:6px 11px;line-height:1.35}
html.staged .ctx-h{margin-bottom:5px}

/* reading an address: tap the part that names the site */
.urls{display:grid;gap:12px}
.url{display:flex;flex-wrap:wrap;align-items:center;gap:0;background:#fff;border-radius:11px;padding:10px 12px;box-shadow:0 8px 18px rgba(0,0,0,.24)}
.url button{appearance:none;font-family:var(--mono);font-size:15.5px;cursor:pointer;background:none;border:1.5px solid transparent;border-radius:6px;
 padding:5px 3px;color:var(--ink);transition:background .15s,border-color .15s}
.url button:hover{background:#F3F5F3;border-color:#D9DED9}
.url button.ok{background:#E2F4EA;border-color:#2EAD6B;color:#1F6A41;font-weight:600}
.url button.no{animation:shk .35s}
.url.done button{cursor:default}
.url.done button:not(.ok){color:#8A938E}
.url em{font-style:normal;font-size:13.5px;color:var(--ink-m);margin-left:auto;padding-left:14px}
.url.done em{color:#1F6A41}
.url.warn em{color:#9B5A12;font-weight:500}
.url button.was{background:#FBEBEA;border-color:#E9B4AF;color:#9B2F28}
.url.eg{background:#EEF3EF}
.url em{text-align:right}
@keyframes shk{0%,100%{transform:translateX(0)}25%{transform:translateX(-5px)}75%{transform:translateX(5px)}}
.blog{margin-top:18px;font-size:16.5px;line-height:1.5;color:var(--tn);min-height:1.6em;max-width:none;text-wrap:balance}
.blog b{color:var(--tw);font-weight:500}
.dec.done .blog{display:none}

/* your own mail app */
.rprow{display:grid;gap:9px}
@media(min-width:720px){ .rprow{grid-template-columns:repeat(3,1fr)} }
.rp{appearance:none;cursor:pointer;font:inherit;font-size:15px;text-align:left;line-height:1.35;background:#fff;color:var(--ink);
 border:1.5px solid var(--line);border-radius:11px;padding:13px 15px;transition:border-color .16s,background .16s}
.rp:hover{border-color:var(--acd)}
.rp.sel{border-color:var(--gd);background:#F9F1E2}
.dec.done .rp:not(.sel){background:#F2F4F2;color:#98A09A;border-color:#E9ECE9;pointer-events:none}
.dec.done .rp.sel{pointer-events:none}
.scene.brd .cklist{max-width:660px;margin-top:20px}
.yrow .yl{white-space:nowrap}
.yrow .yv{text-wrap:balance}

html.staged .gate h1{font-size:32px;margin-bottom:10px}
html.staged .gate .tag{margin-bottom:10px}
html.staged #gate .sub{font-size:17px;line-height:1.4;margin-bottom:10px}
html.staged #gate .tag{display:none}
html.staged .vnote{display:none}
html.staged .brd-do{font-size:15px;margin-bottom:12px}
html.staged .mpane{min-height:236px;padding:12px 18px}
html.staged .mrow{padding:4px 14px 4px}
html.staged .mrow span{font-size:12px}
html.staged .mlh{padding:8px 14px 6px}
html.staged .mp-s{font-size:16px;margin-bottom:6px}
html.staged .mp-f{padding-bottom:8px;margin-bottom:9px}
html.staged .mp-b p{font-size:13.5px;line-height:1.42;margin-bottom:5px}
html.staged .mbar{margin-top:9px;padding:6px 10px}
html.staged .mact,html.staged .mver{padding-top:10px}
html.staged .scene.brd .pay p,html.staged #g-pay p{font-size:15.5px}
html.staged .scene.brd .pay,html.staged #g-pay{margin-top:14px}
html.staged #gate.done .mpane{min-height:0}
html.staged .scene.brd.told .lede{font-size:22px;line-height:1.25}
html.staged .url button{font-size:14.5px;padding:4px 3px}
html.staged .urls{gap:9px}
html.staged .recap{padding-top:18px}
html.staged .redo{margin-top:14px;padding-top:12px}
/* when the inbox is done the reading pane folds away and the list stays as the record */
#gate.done .mailbox{grid-template-columns:1fr}
#gate.done .mpane{display:none}
#gate.done .mlist{display:grid;grid-template-columns:1fr 1fr;border-right:0}
#gate.done .mlh{grid-column:1/-1}
#gate.done .mrow{cursor:default}
#gate.done .mrow.cur{background:none;box-shadow:none}
#gate.done .mrow:hover{background:none}
.scene.brd.told .rprow,.scene.brd.told .urls{margin-top:18px}
@media(min-width:1100px){ #gate.done .mlist{grid-template-columns:1fr 1fr 1fr} }
'''
s = one(s, '</style>\n</head><body>', CSS + '</style>\n</head><body>')

BODY = r'''<!-- ENTRANCE -->
  <!-- Round one: the inbox. -->
  <section class="gate step" id="gate" data-mood="rgba(78,124,168,.15)">
      <div class="tag">Phishing emails</div>
      <h1>Six emails are waiting in your work inbox.</h1>
      <p class="sub">Three of them are real, and three were sent by somebody who wants your work password. None of the six has a spelling mistake.</p>
      <div class="ctx"><div class="ctx-h">What you know this morning</div>
        <div class="ctx-g"><span>On Friday you asked your colleague Jane Miller for the Q3 budget draft.</span><span>Today is payday. Your payslip arrives on the last working day of the month.</span><span>You changed your work password two weeks ago.</span></div></div>
      <div class="mailbox" id="mailbox">
        <div class="mlist" id="mlist"><div class="mlh">Inbox &middot; Monday</div></div>
        <div class="mpane" id="mpane"><div class="mempty"><b>Start with any email in the list.</b> In each one, click the blue button to see where it leads. Nothing opens: the address just appears. Then keep the email or report it.</div></div>
      </div>
      <div class="vnote">Invented examples. Boxly and the other senders are not real companies.</div>
      <div class="opts hid" id="g-opts"><button type="button" class="opt" id="g-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button><button type="button" class="opt" id="g-no" tabindex="-1"><span class="mk"></span></button></div>
      <div class="pay" id="g-pay">
        <span class="vt" id="g-vt">Your inbox</span>
        <p class="fb"></p>
        <div class="cue"><i>&darr;</i> Keep going</div>
      </div>
  </section>

  <!-- 1 -->
  <!-- Round two: the one skill behind all six. The reader taps the part of an
       address that names the site. -->
  <section class="scene step two brd" data-stage="Reading an address" data-mood="rgba(237,239,236,.05)">
    <div class="dec" data-k="s1" data-noconf="1">
        <div class="beat"><i></i><span class="bk">Reading an address</span></div>
        <p class="lede">Now practise the one check that worked on all six emails.</p>
        <p class="q">Every web address has one short part that says which site it really opens. It is the name with its ending, like boxly.com in the example, and it stands just before the first single slash. Anything written in front of it can be made up by anybody. In the three addresses under the example, tap the part that names the real site.</p>
        <div class="urls" id="urls"></div>
        <div class="blog" id="log1" aria-live="polite"></div>
        <div class="opts hid"><button type="button" class="opt" id="u-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button><button type="button" class="opt" id="u-no" tabindex="-1"><span class="mk"></span></button></div>
        <div class="pay">
          <span class="vt" id="u-vt">How to read any link</span>
          <p class="fb"></p>
        </div>
    </div>
  </section>

  <!-- 2 -->
  <!-- Round three: the reader's own mail app. -->
  <section class="scene step set two brd" data-stage="Your own mail" data-mood="rgba(52,183,125,.17)">
    <div class="dec" data-k="s2" data-noconf="1">
        <div class="beat"><i></i><span class="bk">Your own mail</span></div>
        <p class="lede">Now do one thing in your real work email.</p>
        <p class="q">Open your work email in another window and look for the button that reports a suspicious message. It is usually called &ldquo;Report&rdquo; or &ldquo;Report phishing&rdquo; and sits in the toolbar above an open email. Then come back and say what you found.</p>
        <div class="rprow" id="rprow">
          <button type="button" class="rp" data-c="found">I found the Report button</button>
          <button type="button" class="rp" data-c="none">I looked and there is no such button</button>
          <button type="button" class="rp" data-c="later">I cannot open my email right now</button>
        </div>
        <div class="opts hid"><button type="button" class="opt" id="r-ok" data-ok="1" tabindex="-1"><span class="mk"></span></button></div>
        <div class="pay">
          <span class="vt note" id="r-vt">What to do with that</span>
          <p class="fb"></p>
        </div>
        <div class="cklist">
    <p class="sit">There are two habits to take from this. Tick the ones you intend to keep.</p>

    <div class="ck">
      <div class="ckh">
        <input type="checkbox" class="cb" id="c1">
        <label class="ckt" for="c1">Look where a link goes before I click it</label>
        <button class="tg" aria-expanded="false" data-d="h1"><span class="cv">&rsaquo;</span> How</button>
      </div>
      <div class="how" id="h1" hidden>
        <p>The address a link leads to can be seen without opening it.</p>
        <ol>
          <li>On a computer, hold the pointer over the link and read the address that appears at the bottom of the window</li>
          <li>On a phone, press and hold the link until a preview with the address appears, then cancel</li>
          <li>Read the last two words before the first single slash, and ignore what is in front of them</li>
        </ol>
        <div class="inf">If the address is not the site you expected, do not click. Open the site yourself by typing its name or using your own bookmark.</div>
      </div>
    </div>

    <div class="ck">
      <div class="ckh">
        <input type="checkbox" class="cb" id="c5">
        <label class="ckt" for="c5">Report a phishing email, not just delete it</label>
        <button class="tg" aria-expanded="false" data-d="h5"><span class="cv">&rsaquo;</span> How</button>
      </div>
      <div class="how" id="h5" hidden>
        <p>When you delete a phishing email, you are safe and your colleagues are not: the same email is in their inboxes too. A report lets IT remove it for everybody.</p>
        <ol>
          <li>Use the Report button in your mail app, or forward the email to the address your IT team gave you</li>
          <li>Report it even if you are not sure. A report that turns out to be nothing costs you ten seconds</li>
          <li>If you already clicked the link or typed your password, say so in the report, so IT can change the password quickly</li>
        </ol>
        <div class="inf">Nobody is blamed for a click that is reported. What causes harm is a click that nobody hears about.</div>
      </div>
    </div>

    </div>
    </div>
  </section>

  <section class="recap step" data-mood="rgba(52,183,125,.14)">
    <div class="yours" id="yours" hidden>
      <div class="yh">What you did</div>
      <div class="yrow" id="y-inbox"><span class="yl">The six emails</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-look"><span class="yl">Checking the link</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-rep"><span class="yl">Your Report button</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-plan"><span class="yl">Your two habits</span><span class="yv">&mdash;</span></div>
    </div>

    <div class="redo">
      <button type="button" class="again" id="restart">Start again from the top</button>
      <p class="redot">All three rounds open again and your answers are cleared.</p>
    </div>
  </section>
'''
s = cut(s, '<!-- ENTRANCE -->', '</main>', BODY)

s = one(s, 'var EXP={ work:"unknown", dwell:null, plan:{} };',
        'var EXP={ work:"unknown", dwell:null, plan:{}, inbox:null, urls:null, rep:null };\n  window.__eddaAsked=true;')

YOURS = r'''window.__showYours=function(){
    var box=document.getElementById("yours"); if(!box) return;
    box.hidden=false;
    function row(id,state,text){
      var r=document.getElementById(id); if(!r) return;
      if(text===null){ r.hidden=true; return; }
      r.className="yrow"+(state?" "+state:"");
      r.querySelector(".yv").textContent=text; r.hidden=false;
    }
    var b=EXP.inbox;
    row("y-inbox", b ? (b.caught===3 && b.kept===3 ? "held" : (b.caught<3 ? "open" : "unsure")) : "",
      !b ? null : "You reported "+b.caught+" of the 3 phishing emails and kept "+b.kept+" of the 3 real ones.");
    row("y-look", b ? (b.looked===6?"held":(b.looked>=3?"unsure":"open")) : "",
      !b ? null : b.looked===6 ? "You looked at the link in all six before you decided." :
      b.looked===0 ? "You decided on all six without looking at the link." :
      "You looked at the link in "+b.looked+" of the six before you decided.");
    row("y-rep", EXP.rep==="found"?"held":"unsure",
      EXP.rep==="found" ? "You found it in your mail app, so reporting takes one click." :
      EXP.rep==="none" ? "Your mail app has no Report button, so ask IT where to forward such emails." :
      EXP.rep==="later" ? "You could not check today, so look for it the next time you open your email." : null);
    var c1=!!EXP.plan.c1, c5=!!EXP.plan.c5;
    row("y-plan", (c1&&c5)?"held":"",
      (c1 && c5) ? "You chose both: looking at the link first, and reporting phishing emails." :
      c1 ? "You chose to look at the link first. Reporting phishing emails is still to take on." :
      c5 ? "You chose to report phishing emails. Looking at the link first is still to take on." :
      "Both are still to take on: looking at the link first, and reporting phishing emails.");
    box.classList.remove("said"); void box.offsetWidth; box.classList.add("said");
  };
  '''
s = cut(s, 'window.__showYours=function(){', 'var tpl=document.getElementById("bldg-tpl")', YOURS)
s = cut(s, 'var TALE={', 'var introSlot=', 'var TALE={};\n  ')

PROMPTS = r'''var PROMPTS=[
   "Now learn to read an address",
   "Now your own work email",
   "See what you did"
  ];
  '''
s = cut(s, 'var PROMPTS=[', 'function show(i){', PROMPTS)
s = one(s, '{sel:"#g-opts", side:"side", t:"Pick one. The page then shows what actually happens"}',
        '{sel:"#no-such-thing", side:"up", t:""}')

GJS = r'''<script>
/* Course 6: the inbox, the address, your own mail. */
(function(){
  if(window.__SHELL) return;
  var E=window.__expo||{};
  var MAILS=[
   {id:"m1",real:1,who:"Jane Miller via Boxly",addr:"no-reply@boxlymail.com",subj:"Jane Miller shared “Q3-budget-draft.xlsx” with you",
    body:["Jane Miller (jane.miller@yourcompany.com) shared a file with you on Boxly and added a note:","“Hi, here is the Q3 draft you asked for on Friday. The marketing numbers are still missing, I will add them tomorrow. Jane”"],
    btn:"View file",url:"https://www.boxly.com/s/q3-budget-draft",
    why:"You asked Jane for this file on Friday, and her note says so. The sender address looks odd, but Boxly sends its notifications from boxlymail.com, and the link goes to boxly.com itself."},
   {id:"m2",real:0,who:"IT Service Desk",addr:"servicedesk@yourcompany-support.com",subj:"Your mailbox password expires today",
    body:["Hello,","Our records show that your mailbox password expires at 17:00 today. To keep your current password and avoid being locked out of your email, confirm it on the page below before the deadline.","IT Service Desk"],
    btn:"Keep my current password",url:"https://yourcompany.sso-renew.net/keep",
    why:"You changed your password two weeks ago, so it cannot be expiring today, and a deadline of a few hours leaves no time to ask anybody. The link confirms it: it goes to sso-renew.net, with your company's name only as a label in front."},
   {id:"m3",real:1,who:"Payroll",addr:"payroll@yourcompany.com",subj:"Your payslip for this month is ready",
    body:["Hello,","Your payslip for this month is now in the HR portal. Sign in the way you usually do to see it. If something in it looks wrong, write to payroll@yourcompany.com.","Payroll team"],
    btn:"Open the HR portal",url:"https://hr.yourcompany.com/payslips",
    why:"Today is payday, so this email is expected, and it asks for nothing unusual. The link goes to yourcompany.com: the “hr.” in front is a section of the same site."},
   {id:"m4",real:0,who:"Jane Miller via Boxly",addr:"share@boxly-notifications.com",subj:"Jane Miller shared “Q3-budget-FINAL.xlsx” with you",
    body:["Jane Miller (jane.miller@yourcompany.com) shared a file with you on Boxly and added a note:","“Final version attached, please review it today. Sign in with your work email to open the file.”"],
    btn:"View file",url:"https://boxly-secure-files.com/login?file=q3",
    why:"In her first email Jane wrote that the numbers would not be ready until tomorrow, so a final version the same morning does not fit. The link confirms it: boxly-secure-files.com is a different site that has Boxly's name inside its own."},
   {id:"m5",real:1,who:"IT Service Desk",addr:"it@yourcompany.com",subj:"Restart needed tonight: security update",
    body:["Hello everyone,","A security update will be installed on all laptops tonight. Please save your work and restart your laptop before you leave. Laptops that are still on at 22:00 will restart by themselves.","IT Service Desk"],
    btn:"What is in this update",url:"https://intranet.yourcompany.com/it/updates",
    why:"It is urgent, but all it asks is that you restart your laptop. It does not ask for your password or for anything to be typed anywhere. The link goes to your company's own intranet."},
   {id:"m6",real:0,who:"Account Security",addr:"no-reply@account-security-alerts.com",subj:"Unusual sign-in to your work account",
    body:["Hello,","We noticed a sign-in to your work account from a new device in another country at 06:12 this morning. If this was you, no action is needed. If it was not, review the activity and secure your account.","Account Security"],
    btn:"Review recent activity",url:"https://login.yourcompany.com.account-review.io/signin",
    why:"Nothing you know this morning proves or disproves this one, and real alerts are worded exactly like it. Only the link settles it: the address starts with login.yourcompany.com, but the site is what stands right before the first single slash, account-review.io."}
  ];
  function esc(t){ return String(t).replace(/&/g,"&amp;").replace(/</g,"&lt;"); }

  /* ---------- round one ---------- */
  (function(){
    var list=document.getElementById("mlist"), pane=document.getElementById("mpane"), gate=document.getElementById("gate");
    if(!list) return;
    var st={}, cur=null;
    MAILS.forEach(function(m){
      st[m.id]={looked:false,choice:null,lookedBefore:false};
      var r=document.createElement("button"); r.type="button"; r.className="mrow new"; r.dataset.m=m.id;
      r.innerHTML="<b>"+esc(m.who)+"</b><i></i><span>"+esc(m.subj)+"</span>";
      r.addEventListener("click",function(){ openMail(m.id); });
      list.appendChild(r);
    });
    function rowOf(id){ return list.querySelector('[data-m="'+id+'"]'); }
    function openMail(id){
      if(gate.classList.contains("done")) return;
      cur=id;
      var m=MAILS.filter(function(x){return x.id===id;})[0], s=st[id];
      list.querySelectorAll(".mrow").forEach(function(r){ r.classList.toggle("cur",r.dataset.m===id); });
      rowOf(id).classList.remove("new");
      var h='<div class="mp-s">'+esc(m.subj)+'</div><div class="mp-f"><b>'+esc(m.who)+'</b> &lt;'+esc(m.addr)+'&gt;</div>'+
        '<div class="mp-b">'+m.body.map(function(p,k){return "<p"+(k===m.body.length-1 && m.body.length===3?' class="sig"':'')+">"+esc(p)+"</p>";}).join("")+'</div>'+
        '<button type="button" class="mlink">'+esc(m.btn)+'</button>'+
        '<div class="mbar'+(s.looked?'':' idle')+'" id="mbar">'+(s.looked?'This button would take you to<b>'+esc(m.url)+'</b>':'Click the blue button to see where it leads. Nothing will open.')+'</div>';
      if(s.choice===null)
        h+='<div class="mact"><button type="button" class="mbtn" data-c="keep">It is real, keep it</button><button type="button" class="mbtn rep" data-c="rep">It is phishing, report it</button></div>';
      else h+=verdict(m,s);
      pane.innerHTML=h;
      pane.querySelector(".mlink").addEventListener("click",function(){
        s.looked=true;
        var bar=document.getElementById("mbar"); bar.className="mbar"; bar.innerHTML='This button would take you to<b>'+esc(m.url)+'</b>';
      });
      pane.querySelectorAll(".mbtn").forEach(function(b){
        b.addEventListener("click",function(){ decide(m,b.dataset.c); });
      });
    }
    function verdict(m,s){
      var right=(s.choice==="keep")===!!m.real;
      var lead = m.real
        ? (right ? "This one is real, and you kept it." : "This one is real. Reporting it costs IT a minute, which is fine.")
        : (right ? "This one is phishing, and you reported it." : "This one is phishing, and you kept it.");
      return '<div class="mver '+(right?"right":"wrong")+'"><b>'+lead+'</b> '+esc(m.why)+'</div>';
    }
    function decide(m,c){
      var s=st[m.id]; if(s.choice!==null) return;
      s.choice=c; s.lookedBefore=s.looked; s.looked=true;
      var right=(c==="keep")===!!m.real, r=rowOf(m.id);
      r.classList.add(right?"right":"wrong");
      r.querySelector("i").textContent = m.real ? "real" : "phishing";
      openMail(m.id);
      var left=MAILS.filter(function(x){return st[x.id].choice===null;});
      if(!left.length) setTimeout(finish,1600);
    }
    function finish(){
      var caught=MAILS.filter(function(m){return !m.real && st[m.id].choice==="rep";}).length;
      var kept=MAILS.filter(function(m){return m.real && st[m.id].choice==="keep";}).length;
      var looked=MAILS.filter(function(m){return st[m.id].lookedBefore;}).length;
      E.inbox={caught:caught,kept:kept,looked:looked};
      var fb="You reported "+caught+" of the 3 phishing emails and kept "+kept+" of the 3 real ones. ";
      fb += (looked===6 ? "You looked at the link in every email before deciding."
          : looked===0 ? "You decided every time without looking at the link."
          : "You looked at the link in "+looked+" of the six before deciding.")
          +" In most of them something in the text already did not fit what you knew that morning, and the link confirmed it. In the last one only the link could tell.";
      var ok = caught===3 && kept===3;
      var hid=document.getElementById(ok?"g-ok":"g-no"); hid.dataset.fb=fb; hid.click();
      var vt=document.getElementById("g-vt"); if(vt){ vt.textContent="Your inbox: "+(caught+kept)+" of 6 right"; vt.classList.remove("miss"); }
    }
  })();

  /* ---------- round two ---------- */
  (function(){
    var host=document.getElementById("urls"), log=document.getElementById("log1"); if(!host) return;
    var URLS=[
      [["https://",0],["www.",0],["boxly.com",1],["/s/q3-budget-draft",0]],
      [["https://",0],["yourcompany.",0],["sso-renew.net",1],["/keep",0]],
      [["https://",0],["hr.",0],["yourcompany.com",1],["/payslips",0]],
      [["https://",0],["login.yourcompany.com.",0],["account-review.io",1],["/signin",0]]
    ];
    var misses=0, done=0, TODO=URLS.length-1;
    URLS.forEach(function(parts,n){
      var row=document.createElement("div"); row.className="url"; var wrong=0;
      var em=document.createElement("em");
      function solve(b,p,shown){
        b.classList.add("ok"); row.classList.add("done"); row.classList.remove("warn");
        em.textContent=(shown?"The site is ":"Right: this link goes to ")+p[0];
      }
      parts.forEach(function(p){
        var b=document.createElement("button"); b.type="button"; b.textContent=p[0]; if(p[1]) b.dataset.ok="1";
        b.addEventListener("click",function(){
          if(row.classList.contains("done")) return;
          if(p[1]){
            solve(b,p,false); done++;
            if(done===TODO) finish();
            return;
          }
          misses++; wrong++;
          b.classList.remove("no"); void b.offsetWidth; b.classList.add("no","was");
          row.classList.add("warn");
          if(wrong>=2){
            var ok=row.querySelector('button[data-ok]');
            solve(ok,[ok.textContent,1],true); done++;
            if(done===TODO) finish();
            return;
          }
          em.textContent = /^\//.test(p[0]) ? "Not this part: it is a page inside the site. Look left of the slash."
            : /https/.test(p[0]) ? "Not this part: every address starts like this. Look further right."
            : "Not this part: it is a label in front of the site. Try the part after it.";
        });
        row.appendChild(b);
      });
      row.appendChild(em);
      if(n===0){
        row.classList.add("eg");
        var ok=row.querySelector('button[data-ok]'); ok.classList.add("ok"); row.classList.add("done");
        em.textContent="Example: this link goes to boxly.com";
      }else em.textContent="Tap the part that names the site";
      host.appendChild(row);
    });
    function finish(){
      E.urls={misses:misses};
      var hid=document.getElementById(misses===0?"u-ok":"u-no");
      hid.dataset.fb="The site is always the name with its ending that stands just before the first single slash. A company's name anywhere else in the address, in front of that part or after the slash, tells you nothing about where the link goes.";
      setTimeout(function(){
        hid.click();
        var vt=document.getElementById("u-vt"); if(vt){ vt.textContent="How to read any link"; vt.classList.remove("miss"); }
      },500);
    }
  })();

  /* ---------- round three ---------- */
  (function(){
    var rps=[].slice.call(document.querySelectorAll("#rprow .rp")); if(!rps.length) return;
    var dec=rps[0].closest(".dec");
    var FB={
      found:"Good. From now on a phishing email takes one click to report, and that click lets IT remove the same email from your colleagues' inboxes.",
      none:"Then there is another route, and it is worth one question today: ask IT which address to forward suspicious emails to, and save that address in your contacts.",
      later:"Then look for it the next time you open your work email. If there is no such button, ask IT which address to forward suspicious emails to."
    };
    rps.forEach(function(r){
      r.addEventListener("click",function(){
        if(dec.classList.contains("done")) return;
        r.classList.add("sel"); E.rep=r.dataset.c;
        var hid=document.getElementById("r-ok"); hid.dataset.fb=FB[E.rep]; hid.click();
      });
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
