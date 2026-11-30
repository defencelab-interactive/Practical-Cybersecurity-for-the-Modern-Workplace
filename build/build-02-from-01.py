#!/usr/bin/env python3
"""Builds preview/02-social-engineering.html from the course 1 file.
The engine, the styles, Edda and the stage are course 1's and are not touched.
Only the content of the steps and the content functions are replaced."""
import re, sys
REPO = '/home/claude/defencelab-interactive/practical-cybersecurity-for-the-modern-workplace/'
s = open(REPO + 'courses/01-security-basics.html').read()

def cut(s, a, b, new, keep_b=True):
    i = s.index(a); j = s.index(b, i)
    assert s.count(a) == 1, a
    return s[:i] + new + (s[j:] if keep_b else s[j + len(b):])

def one(s, a, b):
    assert s.count(a) == 1, (a, s.count(a))
    return s.replace(a, b)

# ---------- head ----------
s = one(s, '<title>Defence Lab &middot; Two-Step Login: Why a Password Alone Is Not Enough</title>',
        "<title>Defence Lab &middot; Phone Scams at Work: When &ldquo;IT&rdquo; Calls You</title>")

# ---------- rail ----------
s = one(s, '<h2 class="rt">How a breach unfolds</h2>', '<h2 class="rt">The phone call</h2>')
s = cut(s, '<p class="rd">', '</p>',
        '<p class="rd">How a stranger builds a convincing call from a public profile, and what stops it.')

# ---------- styles ----------
CSS = r'''
/* ===== course 2: the phone call ===== */
#g-opts .opt[hidden]{display:none}
.pk{appearance:none;text-align:left;width:100%;cursor:pointer;font:inherit;font-size:15px;
 background:#fff;border:1.5px solid var(--line);border-radius:11px;padding:13px 15px;
 color:var(--ink);display:flex;align-items:flex-start;gap:11px;line-height:1.4;
 transition:border-color .16s,background .16s,box-shadow .16s}
.pk:hover{border-color:var(--acd);box-shadow:0 2px 10px rgba(0,0,0,.14)}
.pk:focus-visible{outline:2px solid var(--ac);outline-offset:2px}
.pk .mk{width:17px;height:17px;border-radius:5px;border:1.5px solid #CBD2CD;flex:none;margin-top:2px;
 display:grid;place-items:center;font-size:11px;color:#fff;line-height:1}
.pk.sel{border-color:var(--gd);background:#F9F1E2}
.pk.sel .mk{background:var(--gd);border-color:var(--gd)}
.pk.full:not(.sel){background:#F2F4F2;color:#98A09A;border-color:#E9ECE9;cursor:default;box-shadow:none}
#gate.done .pk{pointer-events:none}
#gate.done .pk:not(.sel){background:#F2F4F2;color:#98A09A;border-color:#E9ECE9}
.pkcount{font-family:var(--mono);font-size:10px;letter-spacing:.13em;text-transform:uppercase;
 color:var(--tf);margin:12px 0 0}
.mkcall{appearance:none;cursor:pointer;font:inherit;font-size:15.5px;width:100%;margin-top:12px;
 display:flex;justify-content:space-between;align-items:center;gap:12px;text-align:left;
 padding:14px 18px;border-radius:11px;border:1px solid rgba(52,183,125,.55);
 background:rgba(52,183,125,.16);color:var(--tw);transition:background .16s,opacity .16s}
.mkcall i{font-style:normal;color:var(--ac)}
.mkcall:hover{background:rgba(52,183,125,.26)}
.mkcall:disabled{opacity:.42;cursor:default;background:rgba(237,239,236,.05);border-color:var(--ln)}
#gate.done .mkcall,#gate.done .pkcount{display:none}
@media(min-width:720px){ #g-opts{display:grid;grid-template-columns:1fr 1fr;gap:10px} }

/* the profile the caller reads */
.qv.vprofile{background:linear-gradient(#fff,#F5F7F5);border:0;border-radius:14px;color:var(--ink);
 padding:15px 16px 13px;box-shadow:0 16px 30px rgba(0,0,0,.34);font-size:13.5px;line-height:1.4}
.gate .qv.vprofile{max-width:372px}
.vpr-h{display:flex;gap:11px;align-items:center;margin-bottom:9px}
.vpr-av{width:42px;height:42px;border-radius:50%;background:var(--blue);color:#fff;display:grid;
 place-items:center;font-weight:600;font-size:15px;flex:none}
.vpr-n{font-weight:600;font-size:15.5px}
.vpr-r{color:var(--ink-m);font-size:13px}
.vpr-m{display:flex;gap:6px;flex-wrap:wrap;color:var(--ink-m);font-size:12.5px;margin-bottom:4px}
.vpr-p{border-top:1px solid var(--line);padding:8px 0 7px}
.vpr-p small{display:block;font-family:var(--mono);font-size:9px;letter-spacing:.12em;text-transform:uppercase;
 color:var(--ink-f);margin-bottom:2px}
.vprofile [data-d]{border-radius:5px;padding:1px 4px;margin:0 -4px;transition:background .2s,box-shadow .2s}
.vprofile [data-d].on{background:#F9EFD6;box-shadow:0 0 0 1.5px #D9A94B}

/* the call that came out of it */
.callscript{margin:2px 0 14px;display:grid;gap:7px}
.callscript p{background:rgba(237,239,236,.07);border:1px solid var(--ln);border-radius:12px 12px 12px 3px;
 padding:9px 13px;font-size:16px !important;line-height:1.42;color:var(--tw) !important;max-width:none}
.callscript p.fix{color:var(--tm) !important}
.callscript p.weak{border-style:dashed;color:var(--tm) !important}
.callscript p+p{margin-top:0 !important}
html.staged .callscript p{font-size:15.5px !important;padding:7px 12px}

/* the caller is in a hurry */
.qv.vtimer{background:linear-gradient(#fff,#F5F7F5);border:0;border-radius:14px;color:var(--ink);
 padding:15px 17px 14px;box-shadow:0 16px 30px rgba(0,0,0,.34)}
.scene.two .qv.vtimer{max-width:290px}
.vtm-h{display:flex;align-items:center;gap:8px;font-size:13.5px;font-weight:600}
.vtm-h i{width:8px;height:8px;border-radius:50%;background:var(--rd);flex:none;animation:qvpulse 1.8s ease-in-out infinite}
.vtm-n{font-family:var(--disp);font-weight:600;font-size:50px;line-height:1.05;margin:10px 0 2px;color:#B5862A}
.vtm-l{font-size:13px;color:var(--ink-m)}
.vtm-q{margin-top:11px;padding-top:10px;border-top:1px dashed #D8C28E;font-size:13.5px;line-height:1.4}

/* the same thing in the work chat */
.qv.vchat{background:linear-gradient(#fff,#F5F7F5);border:0;border-radius:14px;color:var(--ink);
 box-shadow:0 16px 30px rgba(0,0,0,.34);overflow:hidden}
.scene.two .qv.vchat{max-width:350px}
.vch-top{display:flex;align-items:center;gap:8px;padding:10px 14px;border-bottom:1px solid var(--line);
 font-size:13.5px;font-weight:600}
.vch-top i{width:8px;height:8px;border-radius:50%;background:var(--ac);flex:none}
.vch-top span{margin-left:auto;font-weight:400;color:var(--ink-f);font-size:12px}
.vch-m{display:flex;gap:10px;padding:13px 14px 15px}
.vch-av{width:34px;height:34px;border-radius:8px;background:#7B6FAE;color:#fff;display:grid;place-items:center;
 font-weight:600;font-size:13px;flex:none}
.vch-b b{font-size:13.5px;font-weight:600}
.vch-b em{font-style:normal;color:var(--ink-f);font-size:11.5px;margin-left:6px}
.vch-b p{font-size:13.5px;line-height:1.45;margin-top:3px;color:var(--ink)}
.vch-in{margin:0 14px 13px;border:1px solid var(--line);border-radius:9px;padding:8px 11px;color:var(--ink-f);font-size:12.5px}

/* the last page: the call again, with the reader's reply in it */
.ycall{display:grid;gap:7px;margin:4px 0 12px}
.ycall .who{font-family:var(--mono);font-size:9.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--tf)}
.ycall p{font-size:14.5px;line-height:1.45;color:var(--tw)}
.ycall .him{background:rgba(237,239,236,.07);border:1px solid var(--ln);border-radius:12px 12px 12px 3px;padding:9px 13px}
.ycall .me{background:rgba(52,183,125,.13);border:1px solid rgba(52,183,125,.45);border-radius:12px 12px 3px 12px;
 padding:9px 13px;margin-left:34px}
.ycall .me.sug{background:rgba(217,169,75,.1);border-color:rgba(217,169,75,.5)}
.yrow .yl{white-space:nowrap}
html.staged .ycall p{font-size:13.5px}
html.staged .ycall{gap:5px;margin-bottom:8px}
html.staged .ycall .him,html.staged .ycall .me{padding:7px 11px}
#gate.done .vprofile{display:none}
@media(min-width:720px){ #gate h1{white-space:nowrap;max-width:none;font-size:clamp(28px,2.7vw,38px)} }
@media(min-width:1100px){ #gate:not(.done) .gr{align-self:center;padding-top:0} }
html.staged #gate:not(.done) .gr{align-self:center;padding-top:0}
.vpr-cap{font-family:var(--mono);font-size:9px;letter-spacing:.12em;text-transform:uppercase;color:var(--ink-f);margin:-3px 0 10px;padding-bottom:8px;border-bottom:1px solid var(--line)}
html.staged .gate h1{font-size:34px;margin-bottom:10px}
html.staged .gate .sub{font-size:15.5px;line-height:1.5}
html.staged .gate .tag{margin-bottom:12px}
.qv.vprofile.inline{display:block;max-width:none;margin:0 0 18px;box-shadow:0 8px 18px rgba(0,0,0,.3)}
#gate.done .vprofile.inline{display:none}
#gate .cue{display:none}
.scene.two.edda.told .sit{display:none}
html.staged .pk{padding:10px 13px;font-size:14.5px}
html.staged #g-opts{gap:8px}
html.staged .gate .sub{margin-bottom:14px}
html.staged .gate .ask{margin-bottom:10px}
html.staged .mkcall{margin-top:9px;padding:11px 16px}
html.staged .pkcount{margin-top:8px}
html.staged #g-pay .fb{font-size:16.5px}
html.staged .callscript{gap:5px;margin-bottom:10px}
html.staged .recap{padding-top:18px}
html.staged .redo{margin-top:14px;padding-top:12px}
'''
s = one(s, '</style>\n</head><body>', CSS + '</style>\n</head><body>')

# ---------- the gate ----------
GATE = r'''<!-- ENTRANCE -->
  <!-- Course 1 opens with a question about the reader. This one opens with the
       reader on the other side: they build the call first, and then it comes
       to them. Two hidden options carry the result into the course 1 engine,
       which is left as it is. -->
  <section class="gate step" id="gate" data-mood="rgba(237,239,236,.08)">
    <div class="gl">
      <div class="tag">Social engineering: the phone call</div>
      <h1>For one minute, you are the attacker.</h1>
      <p class="sub">Many attacks on companies start with a phone call to an ordinary employee. Your target is a company called Meridian Logistics. Your plan is to ring someone in its finance team, say you are from IT, and get them to sign in on a fake page. Before you ring, you look up the team's manager online.</p>
      <p class="ask">Pick three details from his profile that would make you sound like a colleague.</p>
    <div class="opts" id="g-opts">
      <button type="button" class="pk" data-d="role"><span class="mk"></span>His job title and employer</button>
      <button type="button" class="pk" data-d="tool"><span class="mk"></span>The tool his team just got</button>
      <button type="button" class="pk" data-d="priya"><span class="mk"></span>The IT colleague he thanked</button>
      <button type="button" class="pk" data-d="berlin"><span class="mk"></span>The dates he is travelling</button>
      <button type="button" class="pk" data-d="city"><span class="mk"></span>The city where he is based</button>
      <button type="button" class="pk" data-d="conn"><span class="mk"></span>His number of connections</button>
      <button type="button" class="opt" id="g-ok" data-ok="1" hidden tabindex="-1"><span class="mk"></span></button>
      <button type="button" class="opt" id="g-no" hidden tabindex="-1"><span class="mk"></span></button>
    </div>
      <div class="pkcount" id="pkcount">0 of 3 picked</div>
      <button type="button" class="mkcall" id="mkcall" disabled><span>Make the call</span><i>&rarr;</i></button>
    </div>
    <div class="gr">
      <div class="qv vprofile" aria-hidden="true">
        <div class="vpr-cap">Public profile &middot; anyone can open it</div>
        <div class="vpr-h">
          <div class="vpr-av">KM</div>
          <div>
            <div class="vpr-n">Kofi Mensah</div>
            <div class="vpr-r"><span data-d="role">Financial Controller &middot; Meridian Logistics</span></div>
          </div>
        </div>
        <div class="vpr-m"><span data-d="city">Rotterdam area</span><span>&middot;</span><span data-d="conn">1,240 connections</span></div>
        <div class="vpr-p"><small>Post</small><span data-d="tool">Our new Concur expenses rollout is finally live.</span></div>
        <div class="vpr-p"><small>Post</small><span data-d="priya">Huge thanks to Priya Raman in IT for her patience.</span></div>
        <div class="vpr-p"><small>Post</small><span data-d="berlin">Off to the Logistics Finance Summit in Berlin, 14&ndash;16 October.</span></div>
      </div>
    <div class="pay" id="g-pay">
      <span class="vt" id="g-vt">The call you built</span>
      <div class="callscript" id="g-script"></div>
      <p class="fb"></p>
      <div class="cue"><i>&darr;</i> Keep going</div>
    </div>
    </div>
  </section>

  '''
s = cut(s, '<!-- ENTRANCE -->', '<!-- 2: hers', GATE)

# ---------- Edda's own page ----------
s = one(s, 'I am Edda. You answer each question first, and then I show you what the same situation led to at a real American company.',
        'I am Edda. You have just built a call the way a real caller does. After each question I show you how a call like yours went at Twitter.')

# ---------- the steps ----------
STEPS = r'''<!-- 1 -->
  <section class="scene step two edda" data-stage="You pick up" data-mood="rgba(78,124,168,.17)">
    <div class="dec" data-k="s1" data-poll="1">
      <div class="colq">
        <div class="beat"><i></i><span class="bk">You pick up</span></div>
        <p class="lede">Now you are on the other end of that call.</p>
        <p class="sit">The caller knows your name, your team and the tool you started using this month. He says he is from IT and needs you to sign in on a page he is sending.</p>
        <p class="q">What would you most likely do?</p>
        <div class="pollnote">No right answer &middot; whichever is true for you</div>
        <div class="opts">
        <button class="opt" data-c="signin"><span class="mk"></span>Sign in, because he clearly knows our setup</button>
        <button class="opt" data-c="test"><span class="mk"></span>Ask him something only real IT would know</button>
        <button class="opt" data-c="cid"><span class="mk"></span>Check whether his number looks like an internal one</button>
        <button class="opt" data-c="back"><span class="mk"></span>Hang up and ring IT on a number I have</button>
      </div>
      </div>
      <div class="cola">
        <div class="qv vphone" aria-hidden="true">
          <div class="vp-body">
            <div class="vp-av">IT</div>
            <div class="vp-name">Daniel &middot; IT</div>
            <div class="vp-sub">incoming call &middot; internal</div>
            <div class="vp-end"></div>
          </div>
        </div>
      </div>
      <div class="pay">
        <span class="vt note">What that means for you</span>
        <p class="mine" id="s1-mine"></p>
      </div>
    </div>
  </section>

  <!-- 2 -->
  <section class="scene step two edda" data-stage="Saying you will call back" data-mood="rgba(237,239,236,.045)">
    <div class="dec" data-k="s2" data-poll="1">
      <div class="colq">
        <div class="beat"><i></i><span class="bk">Saying you will call back</span></div>
        <p class="lede">The caller is still on the line, and now he is in a hurry.</p>
        <p class="sit">He says the fix has to be done in the next ten minutes, and that your manager already knows about it.</p>
        <p class="q">Where you work, how easy is it to say &ldquo;I will call you back&rdquo;?</p>
        <div class="pollnote">No right answer &middot; whichever is true for you</div>
        <div class="opts">
        <button class="opt" data-c="easy"><span class="mk"></span>Easy, people here do that all the time</button>
        <button class="opt" data-c="awkward"><span class="mk"></span>Possible, but it would feel rude to him</button>
        <button class="opt" data-c="hard"><span class="mk"></span>Hard, I would probably just do it</button>
      </div>
      </div>
      <div class="cola">
        <div class="qv vtimer" aria-hidden="true">
          <div class="vtm-h"><i></i>Daniel &middot; IT, on the line</div>
          <div class="vtm-n">10 min</div>
          <div class="vtm-l">is how long he says you have</div>
          <div class="vtm-q">&ldquo;Your manager knows. Let&rsquo;s get it done now.&rdquo;</div>
        </div>
      </div>
      <div class="pay">
        <span class="vt note">What usually happens</span>
        <p>Most people find it awkward, and callers rely on that. Almost every trick on a call needs you to decide before you hang up, which is why the caller is always in a hurry.</p>
      </div>
    </div>
  </section>

  <!-- 3: the same move in another channel, and nothing on the page hints at it -->
  <section class="scene step two" data-stage="The same thing in chat" data-mood="rgba(224,87,79,.15)">
    <div class="dec" data-k="s5" data-noconf="1">
      <div class="colq">
        <div class="beat"><i></i><span class="bk">The same thing in chat</span></div>
        <p class="lede">A week later a message arrives in the work chat.</p>
        <p class="sit">It is from Priya Raman in IT, with her name and her photo. She writes that Daniel from her team will ring you in five minutes about your login, and asks you to do what he says.</p>
        <p class="q">What do you do before he rings?</p>
      <div class="opts">
        <button class="opt" data-fb="A reply in the same chat goes to whoever is using Priya's account. If her account was taken over, the person who answers &quot;yes, it is me&quot; is the caller. Ring her on the number in the staff directory, because that is a channel he does not control."><span class="mk"></span>Reply in the chat and ask if it is her</button>
        <button class="opt" data-ok="1" data-fb="That's right. The message and the call both came to you, so neither of them can vouch for the other. A number you look up yourself reaches the real Priya, and it takes her ten seconds to say whether she sent it."><span class="mk"></span>Ring Priya on the number in the directory</button>
        <button class="opt" data-fb="The message is the caller's own introduction. Accounts in a work chat get taken over like any other account, and &quot;please do what he says&quot; is what a caller would send first. Ring Priya on the number in the staff directory before you do anything he asks."><span class="mk"></span>Wait for the call, since Priya vouched for him</button>
      </div>
      </div>
      <div class="cola">
        <div class="qv vchat" aria-hidden="true">
          <div class="vch-top"><i></i>Priya Raman<span>IT</span></div>
          <div class="vch-m">
            <div class="vch-av">PR</div>
            <div class="vch-b"><b>Priya Raman</b><em>14:02</em>
              <p>Hi! Daniel from my team will ring you in 5 min about your login. Please do what he says, I am in a meeting till 3.</p>
            </div>
          </div>
          <div class="vch-in">Message Priya Raman</div>
        </div>
      <div class="pay">
        <span class="vt">Ring her on a number you looked up</span>
        <p class="fb">That's right. The message and the call both came to you, so neither of them can vouch for the other. A number you look up yourself reaches the real Priya, and it takes her ten seconds to say whether she sent it.</p>
      </div>
      </div>
    </div>
  </section>

  <section class="scene step set two" data-stage="Your own rule" data-mood="rgba(52,183,125,.17)">
    <div class="dec" data-k="s4">
      <div class="colq">
        <div class="beat"><i></i><span class="bk">Your own rule</span></div>
        <p class="lede">Not every request needs a call back.</p>
        <p class="q">A caller asks you for four things. Which one can you give without checking first?</p>
        <div class="opts">
        <button class="opt" data-fb="It is the main office number, which is already on the company website. A code that arrives on your phone is the second step on your own account, and nobody in IT ever needs you to read it out."><span class="mk"></span>The code that just arrived on my phone</button>
        <button class="opt" data-fb="It is the main office number, which is already on the company website. The name of the person who approves invoices tells a caller whom to imitate on the next call, so it needs a check first."><span class="mk"></span>The name of who approves our invoices</button>
        <button class="opt" data-fb="It is the main office number, which is already on the company website. Knowing that your manager is away tells a caller when nobody can confirm a request made in her name."><span class="mk"></span>Whether my manager is away this week</button>
        <button class="opt" data-ok="1" data-fb="The main number is already on the company website, so giving it changes nothing. The other three are what a caller collects for the next call: a code opens your account, an approver's name tells him whom to imitate, and an absence tells him when."><span class="mk"></span>The main phone number of our office</button>
      </div>
        <div class="cklist">
    <p class="sit">Money, access and passwords always need a call back. There are two things to set up, and each takes a few minutes.</p>

    <div class="ck">
      <div class="ckh">
        <input type="checkbox" class="cb" id="c1">
        <label class="ckt" for="c1">Save the IT help desk number in your phone</label>
        <button class="tg" aria-expanded="false" data-d="h1"><span class="cv">&rsaquo;</span> How</button>
      </div>
      <div class="how" id="h1" hidden>
        <p>A call back only works with a number you already had. If you have to ask the caller for the number, he gives you his own.</p>
        <ol>
          <li>Find the help desk number on the intranet or on your staff card, and not in an email or a chat message</li>
          <li>Save it in your phone under a name you will recognise</li>
          <li>Add your bank's number from the back of your card while you are there</li>
        </ol>
        <div class="inf">If your company has no single number for IT, tell your manager. That is a gap in the process, and it is not yours to solve alone.</div>
      </div>
    </div>

    <div class="ck">
      <div class="ckh">
        <input type="checkbox" class="cb" id="c5">
        <label class="ckt" for="c5">Agree who confirms requests about money or access</label>
        <button class="tg" aria-expanded="false" data-d="h5"><span class="cv">&rsaquo;</span> How</button>
      </div>
      <div class="how" id="h5" hidden>
        <p>The middle of a hurried call is the wrong moment to work out whom to ask. One named person and one channel, agreed in advance, keep the pause short.</p>
        <ol>
          <li>Ask your manager who confirms an unusual request about payments, access or passwords</li>
          <li>Agree how you reach that person: a call or a question in person, and not a reply to the same message</li>
        </ol>
        <div class="inf">It should not be the chief executive. People do not ring the chief executive to check a request, and callers know that.</div>
      </div>
    </div>

    </div>
      </div>
      <div class="cola">
        <div class="qv vtiles" aria-hidden="true">
          <div class="vt-t"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M9.5 10h5M9.5 13.5h3"/></svg><span>Code</span></div>
          <div class="vt-t"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="3.6"/><path d="M4.5 20a7.5 7.5 0 0 1 15 0"/></svg><span>Approver</span></div>
          <div class="vt-t"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg><span>Away</span></div>
          <div class="vt-t"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M5 21V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v16M3 21h18M9.5 7.5h1M13.5 7.5h1M9.5 11.5h1M13.5 11.5h1M10.5 21v-4h3v4"/></svg><span>Office number</span></div>
        </div>
        <div class="pay">
        <span class="vt">The main office number</span>
        <p class="fb">The main number is already on the company website, so giving it changes nothing. The other three are what a caller collects for the next call: a code opens your account, an approver's name tells him whom to imitate, and an absence tells him when.</p>
      </div>
      </div>
    </div>
  </section>

  <!-- recap: the reader's own call comes back, with their reply in it. Edda is
       already on her branch here and says where to start. The flight from the
       answers box belongs to course 1 and is not repeated. -->
  <section class="recap step" data-mood="rgba(52,183,125,.14)">
    <div class="yours" id="yours" hidden>
      <div class="yh">The call you built, and your answer to it</div>
      <div class="ycall" id="y-call"></div>
      <div class="yrow" id="y-back"><span class="yl">Ringing back</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-plan"><span class="yl">Your to-do list</span><span class="yv">&mdash;</span></div>
    </div>

    <div class="redo">
      <button type="button" class="again" id="restart">Start again from the top</button>
      <p class="redot">All questions open again and your answers are cleared.</p>
    </div>
  </section>
'''
s = cut(s, '<!-- 1 -->', '</main>', STEPS)

# ---------- content functions in the engine ----------
s = one(s, 'var EXP={ work:"unknown", dwell:null, plan:{} };',
        'var EXP={ work:"unknown", dwell:null, plan:{}, call:null, back:null, picks:[], script:[] };\n  window.__eddaAsked=true;')

READ = r'''function readPoll(k,label,opt){
    var c=opt && opt.dataset ? opt.dataset.c : null;
    if(k==="s1"){
      EXP.call=c||"signin";
      var SAID={
        signin:["open","You said you would sign in. <b>That is what the caller is counting on.</b> He knows your setup because your company and your colleagues published it, and not because he works there."],
        test:["unsure","You said you would test him with a question. <b>A prepared caller passes more of those than you expect</b>, and when he cannot answer he says the system is down and he will check."],
        cid:["unsure","You said you would check his number. <b>The number on your screen can be forged</b> to show any name or extension, so a number that looks internal does not prove who is ringing."],
        back:["held","You said you would hang up and ring IT yourself. <b>That is the one move he cannot follow</b>, because the number you already have reaches the real IT team."]
      };
      var m=document.getElementById("s1-mine"), v=SAID[EXP.call];
      if(m && v){ m.innerHTML=v[1]; m.dataset.state=v[0]; }
    }
    if(k==="s2"){ EXP.back=c||"awkward"; }
  }
  '''
s = cut(s, 'function readPoll(k,label){', 'window.__expo=EXP;', READ)
s = one(s, 'readPoll(dec.dataset.k, (opt.textContent||"").replace(/[\\u2713\\u2715]/g,"").trim());',
        'readPoll(dec.dataset.k, (opt.textContent||"").replace(/[\\u2713\\u2715]/g,"").trim(), opt);')

YOURS = r'''window.__showYours=function(){
    var box=document.getElementById("yours"); if(!box) return;
    if(!EXP.script.length && !EXP.call) return;
    box.hidden=false;
    var call=document.getElementById("y-call");
    if(call){
      var h='<div class="who">You, as the caller</div><p class="him">'+EXP.script.join(" ")+'</p>';
      h+='<div class="who">You, picking up</div>';
      if(EXP.call==="back")
        h+='<p class="me">&ldquo;I will hang up and ring IT on the number I have.&rdquo;</p>';
      else{
        var did = EXP.call==="signin" ? "You said you would sign in." :
                  EXP.call==="test" ? "You said you would test him with a question." :
                  EXP.call==="cid" ? "You said you would check his number." :
                  "You did not answer this one.";
        h+='<p class="me sug">'+did+' The reply that ends this call is: &ldquo;I will ring IT back on the number I have.&rdquo;</p>';
      }
      call.innerHTML=h;
    }
    function row(id,state,text){
      var r=document.getElementById(id); if(!r) return;
      r.className="yrow"+(state?" "+state:"");
      r.querySelector(".yv").textContent=text; r.hidden=false;
    }
    if(EXP.back==="easy") row("y-back","held","You said it is easy where you work, so do it every time.");
    else if(EXP.back==="awkward") row("y-back","unsure","You said it would feel rude. A real colleague will wait.");
    else if(EXP.back==="hard") row("y-back","open","You said you would probably just do it, so it needs a rule.");
    else document.getElementById("y-back").hidden=true;
    var c1=!!EXP.plan.c1, c5=!!EXP.plan.c5;
    row("y-plan", c1?"held":"",
      (c1 && c5) ? "You chose both: saving the IT help desk number, and agreeing who confirms requests." :
      c1 ? "You chose to save the IT help desk number. Agreeing who confirms requests is still to do." :
      c5 ? "You chose to agree who confirms requests. Saving the IT help desk number is still to do." :
      "Both are still to do: saving the IT help desk number, and agreeing who confirms requests.");
    box.classList.remove("said"); void box.offsetWidth; box.classList.add("said");
  };
  '''
s = cut(s, 'window.__showYours=function(){', 'var tpl=document.getElementById("bldg-tpl")', YOURS)

CONF = r'''var CONF_LINE={
    sure:   {ok:'<b>You were sure, and you were right.</b> ',
             no:'<b>You were sure, and it is a different one.</b> '},
    pretty: {ok:'<b>You were fairly sure, and you were right.</b> ',
             no:'<b>You were fairly sure, and it is a different one.</b> '},
    guess:  {ok:'<b>It was a guess, and it was right.</b> Read why, so that next time it is not a guess. ',
             no:'<b>It was a guess, and it is a different one.</b> '}
  };
  '''
s = cut(s, 'var CONF_LINE={', 'function confBlock', CONF)

TALE = r'''var TALE={
   /* She does not name the year. A reader in 2027 hears a date from years ago
      as old news, and the call itself has not changed. */
   2:{w:"The same call, at Twitter",
      c:["What happened next?"],
      p:["A call like the one you built reached employees of <b>Twitter</b> while they were working from home. Problems with the company VPN had been common since everybody went home, and the caller said he was from the IT help desk and was ringing to fix one. He had looked up their names and job titles beforehand.",
         "He talked them through a fix and asked them to sign in on a page that looked exactly like the company sign-in. He rang several people, and some of them signed in. That gave him their usernames and passwords."]},
   3:{w:"Twitter, after the calls",
      c:["What did they do with the logins?","What did it take?"],
      p:["Compare your answer with theirs. The employees who signed in did not ring IT back first. The caller sounded like a colleague fixing a problem they really had, and it was quicker to do what he said.",
         "With those logins the callers reached the internal tools that Twitter staff use to manage accounts. They <b>targeted about 130 accounts and took over 45</b>, among them Barack Obama, Elon Musk, Bill Gates and Apple, and used them to post a bitcoin scam that took in about $118,000.",
         "They wrote no malware and broke into no system. A teenager from Florida was charged with organising it. What it took was a phone, details that anybody could look up, and the patience to ring one employee after another until somebody helped."]},
   /* The last page is about the reader. The box shows their call and their
      reply; she says what to do first and does not repeat the box. */
   6:{w:"Where to start today",
      get c(){ var e=window.__expo||{}; return (e.back==="hard"||e.back==="awkward") ? ["And if it feels rude?"] : []; },
      get p(){
        var e=window.__expo||{plan:{}}, plan=e.plan||{};
        var act=
          (plan.c1 && plan.c5) ? "Start with the number, because it takes a minute: find the IT help desk number on the intranet and save it in your phone before you close this page. Then ask your manager this week who confirms requests about money or access." :
          plan.c1 ? "Save the IT help desk number now, before you close this page, and take it from the intranet or your staff card. The question to your manager about who confirms unusual requests can wait until you next talk." :
          plan.c5 ? "Ask your manager this week who confirms requests about money or access, and how you reach that person. Then save the IT help desk number in your phone, because a call back needs a number you already had." :
          "Start with one number. Find the IT help desk number on the intranet and save it in your phone before you close this page, because a call back only works with a number you already had.";
        var rude=
          e.back==="hard" ? "You do not have to be braver on your own. Ask your manager to say it to the whole team: anybody may ring back before acting on a request about money, access or passwords, and nobody is blamed for the delay." :
          e.back==="awkward" ? "A real colleague answers \"sure, ring me back\" and waits two minutes. A caller who argues with that, or says there is no time, has told you what you needed to know." : null;
        return rude ? [act,rude] : [act];
      }}
  };
  '''
s = cut(s, 'var TALE={', 'var introSlot=', TALE)

PROMPTS = r'''var PROMPTS=[
   "Meet Edda, your guide",
   "Now the call comes to you",
   "The caller starts to hurry you",
   "The same thing in the work chat",
   "Which requests need a call back",
   "See your call and your answers"
  ];
  '''
s = cut(s, 'var PROMPTS=[', 'function show(i){', PROMPTS)

s = one(s, 'gVt.textContent="Not quite, it is the second step"; gVt.classList.add("miss");',
        'gVt.textContent=(window.__weak>1)?"The call you built, with two weak lines":"The call you built, with one weak line";')
s = one(s, 'Pick one. The page then shows what actually happens', 'Pick three, then make the call')

# ---------- the gate's own script ----------
GJS = r'''<script>
/* Course 2: the reader builds the call. Six details on a public profile, three
   to pick. Four of them carry a call and two do little, so the choice is real.
   The result goes into the engine through one of two hidden options. */
(function(){
  if(window.__SHELL) return;
  var LINES={
    role:  "You work with Kofi Mensah in finance, right?",
    tool:  "Some Concur logins broke after the rollout, and yours is on my list.",
    priya: "Priya Raman asked me to go through them today.",
    berlin:"Kofi wants it sorted before he is back from Berlin on the 16th.",
    city:  "I am calling from Rotterdam as well.",
    conn:  "I can see that Kofi knows a lot of people."
  };
  var WEAK={
    city:"The city is something any caller is expected to know, so it earns him no trust.",
    conn:"The number of connections gives him nothing to say on a call."
  };
  var ORDER=["role","tool","priya","berlin","city","conn"];
  var gate=document.getElementById("gate"); if(!gate) return;
  var pks=[].slice.call(gate.querySelectorAll(".pk"));
  var btn=document.getElementById("mkcall"), cnt=document.getElementById("pkcount");
  var picked=[];
  function paint(){
    pks.forEach(function(p){
      var on=picked.indexOf(p.dataset.d)>=0;
      p.classList.toggle("sel",on);
      p.classList.toggle("full",picked.length>=3);
      p.setAttribute("aria-pressed",String(on));
      p.querySelector(".mk").textContent=on?"✓":"";
    });
    gate.querySelectorAll(".vprofile [data-d]").forEach(function(r){
      r.classList.toggle("on",picked.indexOf(r.dataset.d)>=0);
    });
    if(cnt) cnt.textContent=picked.length+" of 3 picked";
    if(btn) btn.disabled=picked.length!==3;
  }
  pks.forEach(function(p){
    p.addEventListener("click",function(){
      if(gate.classList.contains("done")) return;
      var d=p.dataset.d, i=picked.indexOf(d);
      if(i>=0) picked.splice(i,1);
      else if(picked.length<3) picked.push(d);
      paint();
    });
  });
  if(btn) btn.addEventListener("click",function(){
    if(picked.length!==3 || gate.classList.contains("done")) return;
    var use=ORDER.filter(function(d){return picked.indexOf(d)>=0;});
    var weak=use.filter(function(d){return WEAK[d];});
    var first="Hi, it is Daniel from IT.", last="Please sign in on the page I am sending you.";
    var box=document.getElementById("g-script"), h='<p class="fix">'+first+'</p>';
    use.forEach(function(d){ h+='<p'+(WEAK[d]?' class="weak"':'')+'>'+LINES[d]+'</p>'; });
    h+='<p class="fix">'+last+'</p>';
    if(box) box.innerHTML=h;
    var E=window.__expo||{};
    E.picks=use.slice();
    E.script=[first].concat(use.map(function(d){return LINES[d];}),[last]);
    window.__weak=weak.length;
    var CARRY=" What carries a call is a colleague's name, a tool the team really uses and a reason it cannot wait.";
    var fb = weak.length===0
      ? "Every one of those lines does work on a call, and he posted all three himself. A colleague's name, a tool the team really uses and a reason it cannot wait make a stranger sound like IT."
      : (weak.length===2 ? "The city and the number of connections give him nothing that earns trust." : WEAK[weak[0]])+CARRY;
    var hid=document.getElementById(weak.length===0?"g-ok":"g-no");
    hid.dataset.fb=fb;
    hid.click();
  });
  /* On a phone the pictures of the wide layout are hidden, but this one is the
     thing being read, so it moves into the column above the choices. */
  var prof=gate.querySelector(".vprofile"), ask=gate.querySelector(".ask");
  if(prof && ask && window.matchMedia && window.matchMedia("(max-width:1099px)").matches){
    prof.classList.add("inline"); ask.parentNode.insertBefore(prof, ask);
  }
  paint();
})();
</script>
</body></html>'''
assert s.rstrip().endswith('</body></html>')
s = s.rstrip()[:-len('</body></html>')] + GJS + '\n'

open(REPO + 'courses/02-social-engineering.html', 'w').write(s)
print('written', len(s))
