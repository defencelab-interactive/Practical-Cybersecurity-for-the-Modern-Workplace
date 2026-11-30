#!/usr/bin/env python3
"""Builds course 4 (one password on many sites) from the course 1 file.
Engine, styles and the stage are course 1's. Edda does not narrate here: there
is no single real case to carry the course, so her own page is removed and she
appears only on the last page. Way in: guess the next password."""
import sys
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

s = one(s, '<title>Defence Lab &middot; How a Breach Unfolds</title>',
        '<title>Defence Lab &middot; One Password on Many Sites</title>')
if OUT.startswith('preview/'):
    s = s.replace('href="../preview/icons/edda-', 'href="icons/edda-')
s = one(s, '<h2 class="rt">How a breach unfolds</h2>', '<h2 class="rt">One password, many sites</h2>')
s = cut(s, '<p class="rd">', '</p>',
        '<p class="rd">What a leak from one forgotten site opens, and the two passwords to change first.')

CSS = r'''
/* ===== course 4: one password on many sites ===== */
@media(min-width:720px){ #gate h1{white-space:nowrap;max-width:none;font-size:clamp(28px,2.7vw,38px)} }
@media(min-width:1100px){ #gate:not(.done) .gr{align-self:center;padding-top:0} }
html.staged #gate:not(.done) .gr{align-self:center;padding-top:0}
html.staged .gate h1{font-size:34px;margin-bottom:10px}
html.staged .gate .sub{font-size:15.5px;line-height:1.5;margin-bottom:14px}
html.staged .gate .ask{margin-bottom:10px}
html.staged .gate .tag{margin-bottom:12px}
#gate .cue{display:none}
#g-opts .opt{font-family:var(--mono);font-size:15px;letter-spacing:.01em}
.vnote{display:none;font-size:11.5px;color:var(--tf);margin-top:9px;max-width:400px}
@media(min-width:1100px){ .gate .vnote{display:block} }
#gate.done .vnote{display:none}

/* the leaked list */
.qv.vleak{background:linear-gradient(#fff,#F5F7F5);border:0;border-radius:12px;color:var(--ink);
 box-shadow:0 16px 30px rgba(0,0,0,.36);overflow:hidden}
.gate .qv.vleak{max-width:400px}
.vlk-h{display:flex;justify-content:space-between;gap:10px;padding:9px 14px;background:#EEF1EE;border-bottom:1px solid var(--line);
 font-family:var(--mono);font-size:11.5px;color:var(--ink-m)}
.vlk-r{display:grid;grid-template-columns:1fr auto;gap:12px;padding:8px 14px;border-top:1px solid #EEF1EE;
 font-family:var(--mono);font-size:12px;color:#8A938E;white-space:nowrap}
.vlk-r span{overflow:hidden;text-overflow:ellipsis}
.vlk-r.me{background:#F9EFD6;color:var(--ink);box-shadow:inset 3px 0 0 #D9A94B;font-weight:600}
.vlk-f{padding:8px 14px 10px;border-top:1px dashed #D8C28E;font-size:12.5px;color:var(--ink-m)}

/* cards on the question pages */
.qv.vcard{background:linear-gradient(#fff,#F5F7F5);border:0;border-radius:14px;color:var(--ink);
 padding:14px 15px 13px;box-shadow:0 16px 30px rgba(0,0,0,.34)}
.scene.two .qv.vcard{max-width:330px}
.vcard svg{display:block;width:100%;height:auto}
.vcard .vcap{margin-top:9px;padding-top:8px;border-top:1px dashed #D8C28E;font-size:13px;color:var(--ink-m)}
.vsso-h{display:flex;align-items:center;gap:8px;font-weight:600;font-size:14.5px;margin-bottom:10px}
.vsso-h b{width:15px;height:15px;border-radius:4px;background:var(--ac);display:block}
.vsso-f{border:1px solid var(--line);border-radius:7px;padding:8px 10px;font-size:13px;color:var(--ink-m);margin-bottom:7px;background:#fff}
.vsso-f.pw{letter-spacing:.2em;color:var(--ink)}
.vsso-g{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:10px}
.vsso-g span{border:1px solid var(--line);border-radius:7px;padding:6px 8px;font-size:12px;color:var(--ink-m);background:#fff}
.vsso-l{font-family:var(--mono);font-size:9px;letter-spacing:.12em;text-transform:uppercase;color:var(--ink-f);margin-top:11px}
.scene.two:not(.edda) .cola .mine{font-size:18px;line-height:1.55}
html.staged .scene.two:not(.edda) .cola .mine{font-size:17.5px}

/* the last page */
.yrow .yl{white-space:nowrap}
html.staged .recap{padding-top:18px}
html.staged .redo{margin-top:14px;padding-top:12px}
'''
s = one(s, '</style>\n</head><body>', CSS + '</style>\n</head><body>')

GATE = r'''<!-- ENTRANCE -->
  <!-- The way in here is a guess: one of a person's passwords has leaked, and
       the reader picks what to try on her email. The person is invented and
       the page says so. -->
  <section class="gate step" id="gate" data-mood="rgba(237,239,236,.08)">
    <div class="gl">
      <div class="tag">Passwords: one for many sites</div>
      <h1>One of her passwords has leaked.</h1>
      <p class="sub">Years ago Amara signed up to a gardening forum. The forum was hacked, and its list of emails and passwords is now passed around online. An attacker has the list and wants to get into her email account.</p>
      <p class="ask">Which password would you try first on her email?</p>
    <div class="opts" id="g-opts">
      <button class="opt" data-ok="1" data-fb="The same one, unchanged. Attackers do not guess by hand: a program takes every email and password pair in a leaked list and tries it on hundreds of other sites. It opens every account where she used that password again."><span class="mk"></span>Tulip-Garden#19</button>
      <button class="opt" data-fb="Swapping one word is a good second guess, and a program tries it within seconds. The first try is always the leaked password itself, unchanged, and it opens every account where she used it again."><span class="mk"></span>Tulip-Email#19</button>
      <button class="opt" data-fb="Raising the number is a good second guess, and a program tries it within seconds. The first try is always the leaked password itself, unchanged, and it opens every account where she used it again."><span class="mk"></span>Tulip-Garden#20</button>
      <button class="opt" data-fb="A name is worth trying later, but there is no need to guess yet. The first try is always the leaked password itself, unchanged, and it opens every account where she used it again."><span class="mk"></span>Amara-Okafor#19</button>
    </div>
    </div>
    <div class="gr">
      <div class="qv vleak" aria-hidden="true">
        <div class="vlk-h"><span>forum_users.txt</span><span>48,112 lines</span></div>
        <div class="vlk-r"><span>a.silva@postbox.example</span><span>Benfica-1904!</span></div>
        <div class="vlk-r"><span>j.novak@mailhaus.example</span><span>novak.qwerty7</span></div>
        <div class="vlk-r me"><span>amara.okafor@mailbox.example</span><span>Tulip-Garden#19</span></div>
        <div class="vlk-r"><span>li.wei@inbox.example</span><span>Dragonfruit88</span></div>
        <div class="vlk-r"><span>s.haddad@postbox.example</span><span>Beirut!2Cedars</span></div>
        <div class="vlk-f">Her line in the stolen list: the email she signed up with, and her password.</div>
      </div>
      <div class="vnote">An invented example. The people, the forum and the addresses are not real.</div>
    <div class="pay" id="g-pay">
      <span class="vt" id="g-vt">That's right, the same one first</span>
      <p class="fb"></p>
      <div class="cue"><i>&darr;</i> Keep going</div>
    </div>
    </div>
  </section>

  '''
# the gate, and Edda's own page after it, are both replaced: she does not narrate here
s = cut(s, '<!-- ENTRANCE -->', '<!-- 1 -->', GATE)

STEPS = r'''<!-- 1 -->
  <section class="scene step two" data-stage="Your work login" data-mood="rgba(78,124,168,.17)">
    <div class="dec" data-k="s1" data-poll="1">
      <div class="colq">
        <div class="beat"><i></i><span class="bk">Your work login</span></div>
        <p class="lede">Think of the password you type to sign in at work.</p>
        <p class="q">Is the same password, or a close variation of it, used anywhere else?</p>
        <div class="pollnote">No right answer &middot; whichever is true for you</div>
        <div class="opts">
        <button class="opt" data-c="only"><span class="mk"></span>No, I use it for work and nowhere else</button>
        <button class="opt" data-c="few"><span class="mk"></span>Yes, on one or two personal accounts</button>
        <button class="opt" data-c="many"><span class="mk"></span>Yes, it is my usual password everywhere</button>
        <button class="opt" data-c="unsure"><span class="mk"></span>I am not sure, I would have to think</button>
      </div>
      </div>
      <div class="cola">
        <div class="qv vcard" aria-hidden="true">
          <div class="vsso-h"><b></b>Sign in to work</div>
          <div class="vsso-f">you@yourcompany.com</div>
          <div class="vsso-f pw">&bull;&bull;&bull;&bull;&bull;&bull;&bull;&bull;&bull;&bull;</div>
          <div class="vsso-l">This one sign-in opens</div>
          <div class="vsso-g"><span>Email</span><span>Files</span><span>Payroll</span><span>Chat</span></div>
        </div>
        <div class="pay">
          <span class="vt note">What that means for you</span>
          <p class="mine" id="s1-mine"></p>
        </div>
      </div>
    </div>
  </section>

  <!-- 2 -->
  <section class="scene step two" data-stage="How you keep them" data-mood="rgba(237,239,236,.045)">
    <div class="dec" data-k="s2" data-poll="1">
      <div class="colq">
        <div class="beat"><i></i><span class="bk">How you keep them</span></div>
        <p class="lede">You probably have dozens of accounts by now.</p>
        <p class="q">How do you keep track of the passwords today?</p>
        <div class="pollnote">No right answer &middot; whichever is true for you</div>
        <div class="opts">
        <button class="opt" data-c="head"><span class="mk"></span>In my head, so I keep them similar</button>
        <button class="opt" data-c="manager"><span class="mk"></span>In a password manager that fills them in</button>
        <button class="opt" data-c="browser"><span class="mk"></span>In my browser, which remembers them</button>
        <button class="opt" data-c="paper"><span class="mk"></span>In a notes file or written on paper</button>
      </div>
      </div>
      <div class="cola">
        <div class="qv vcard" aria-hidden="true">
          <div class="vsso-h"><b></b>Create your account</div>
          <div class="vsso-f">you@mailbox.example</div>
          <div class="vsso-f" style="border-style:dashed;border-color:#D9A94B;color:#B5862A;text-align:center;font-weight:700;font-size:17px">?</div>
          <div class="vcap">One more site asks you for a new password</div>
        </div>
        <div class="pay">
          <span class="vt note">What that means for you</span>
          <p class="mine" id="s2-mine"></p>
        </div>
      </div>
    </div>
  </section>

  <!-- 3: what the first open account is used for -->
  <section class="scene step two" data-stage="After the first account" data-mood="rgba(224,87,79,.15)">
    <div class="dec" data-k="s5" data-noconf="1">
      <div class="colq">
        <div class="beat"><i></i><span class="bk">After the first account</span></div>
        <p class="lede">The leaked password opened Amara's personal email.</p>
        <p class="sit">The attacker is now reading her inbox. He still does not know the passwords of her bank, her shops or her work sign-in.</p>
        <p class="q">What is his quickest way into those?</p>
      <div class="opts">
        <button class="opt" data-fb="Old messages may hold a password or two, but searching takes time and usually finds little. It is quicker to press &quot;Forgot password&quot; on each site, because every reset link is sent to the inbox he is already reading."><span class="mk"></span>Search her old messages for passwords</button>
        <button class="opt" data-ok="1" data-fb="That's right. He does not need those passwords at all. Each site sends its reset link to her email, and he is the one reading it, so he sets a new password on the bank, the shops and the work portal one after another."><span class="mk"></span>Press &ldquo;Forgot password&rdquo; on each site</button>
        <button class="opt" data-fb="Writing to her contacts as her is what often comes later, and it needs somebody to believe the message. It is quicker to press &quot;Forgot password&quot; on each site, because every reset link is sent to the inbox he is already reading."><span class="mk"></span>Write to her contacts asking for help</button>
      </div>
      </div>
      <div class="cola">
        <div class="qv vcard" aria-hidden="true">
          <svg viewBox="0 0 300 176" role="presentation" font-family="sans-serif">
            <g fill="none" stroke="#C3CAC5" stroke-width="2"><path d="M70 38h44M150 58v26M150 84H60v18M150 84v18M150 84h90v18"/></g>
            <rect x="8" y="20" width="62" height="36" rx="8" fill="#FBEBEA" stroke="#E0574F"/><text x="39" y="42.500" text-anchor="middle" font-size="11" font-weight="600" fill="#9B2F28">Forum</text>
            <rect x="114" y="18" width="72" height="40" rx="8" fill="#FBEBEA" stroke="#E0574F" stroke-width="1.600"/><text x="150" y="42.500" text-anchor="middle" font-size="12" font-weight="700" fill="#9B2F28">Email</text>
            <text x="92" y="31" text-anchor="middle" font-size="8.500" fill="#8A938E">same</text><text x="92" y="50" text-anchor="middle" font-size="8.500" fill="#8A938E">password</text>
            <g><rect x="24" y="102" width="72" height="38" rx="8" fill="#fff" stroke="#D9A94B" stroke-dasharray="5 4"/><text x="60" y="125.500" text-anchor="middle" font-size="11.500" font-weight="600" fill="#1A1A1A">Bank</text></g>
            <g><rect x="114" y="102" width="72" height="38" rx="8" fill="#fff" stroke="#D9A94B" stroke-dasharray="5 4"/><text x="150" y="125.500" text-anchor="middle" font-size="11.500" font-weight="600" fill="#1A1A1A">Shops</text></g>
            <g><rect x="204" y="102" width="72" height="38" rx="8" fill="#fff" stroke="#D9A94B" stroke-dasharray="5 4"/><text x="240" y="125.500" text-anchor="middle" font-size="11.500" font-weight="600" fill="#1A1A1A">Work</text></g>
            <text x="150" y="164" text-anchor="middle" font-size="10.500" fill="#8A938E">Different passwords, not known to him</text>
          </svg>
        </div>
      <div class="pay">
        <span class="vt">The reset links go to her email</span>
        <p class="fb">That's right. He does not need those passwords at all. Each site sends its reset link to her email, and he is the one reading it, so he sets a new password on the bank, the shops and the work portal one after another.</p>
      </div>
      </div>
    </div>
  </section>

  <section class="scene step set two" data-stage="What stops it" data-mood="rgba(52,183,125,.17)">
    <div class="dec" data-k="s4">
      <div class="colq">
        <div class="beat"><i></i><span class="bk">What stops it</span></div>
        <p class="lede">Go back to the start of that chain.</p>
        <p class="q">Which one change would have stopped all of it?</p>
        <div class="opts">
        <button class="opt" data-fb="It is a different password on her email. A longer password on the forum would have leaked in the same list, because the whole list was stolen. With a different password on her email, the leaked one opens the forum and nothing else."><span class="mk"></span>A longer password on the garden forum</button>
        <button class="opt" data-ok="1" data-fb="With a different password on her email, the leaked one opens a gardening forum and nothing else. The attacker never reaches the inbox, so he never gets the reset links for her bank, her shops or her work sign-in."><span class="mk"></span>A different password on her own email</button>
        <button class="opt" data-fb="It is a different password on her email. Changing passwords on a schedule does not help when the new one follows the old pattern, and a leaked password can be used the same day. With a different password on her email, the leaked one opens the forum and nothing else."><span class="mk"></span>Changing every password each 90 days</button>
        <button class="opt" data-fb="It is a different password on her email. Deleting the account later does not take her line out of a list that was already stolen. With a different password on her email, the leaked one opens the forum and nothing else."><span class="mk"></span>Deleting the forum account she forgot</button>
      </div>
        <div class="cklist">
    <p class="sit">Now your own accounts. There are two things to do.</p>

    <div class="ck">
      <div class="ckh">
        <input type="checkbox" class="cb" id="c1">
        <label class="ckt" for="c1">Give work and your main email their own passwords</label>
        <button class="tg" aria-expanded="false" data-d="h1"><span class="cv">&rsaquo;</span> How</button>
      </div>
      <div class="how" id="h1" hidden>
        <p>These two open everything else: the work sign-in opens every work system, and your email can reset the rest.</p>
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
        <p>Nobody remembers forty different passwords, and with a manager you do not have to.</p>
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
      <div class="cola">
        <div class="qv vtiles" aria-hidden="true">
          <div class="vt-t"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21V11M12 11c0-4 3-7 7-7 0 4-3 7-7 7zM12 14c0-3-2.500-5-6-5 0 3 2.500 5 6 5z"/></svg><span>Forum</span></div>
          <div class="vt-t"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg><span>Email</span></div>
          <div class="vt-t"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10 12 4l9 6M5 10v8M9.500 10v8M14.500 10v8M19 10v8M3 20h18"/></svg><span>Bank</span></div>
          <div class="vt-t"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/></svg><span>Work</span></div>
        </div>
        <div class="pay">
        <span class="vt">A different password on her email</span>
        <p class="fb">With a different password on her email, the leaked one opens a gardening forum and nothing else. The attacker never reaches the inbox, so he never gets the reset links for her bank, her shops or her work sign-in.</p>
      </div>
      </div>
    </div>
  </section>

  <!-- recap. Edda has not appeared in this course until now: there is no real
       case for her to tell. She is on her branch here and says where to start. -->
  <section class="recap step" data-mood="rgba(52,183,125,.14)">
    <div class="yours" id="yours" hidden>
      <div class="yh">Your passwords</div>
      <div class="yrow" id="y-work"><span class="yl">Your work password</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-keep"><span class="yl">How you keep them</span><span class="yv">&mdash;</span></div>
      <div class="yrow" id="y-plan"><span class="yl">Your to-do list</span><span class="yv">&mdash;</span></div>
    </div>

    <div class="redo">
      <button type="button" class="again" id="restart">Start again from the top</button>
      <p class="redot">All questions open again and your answers are cleared.</p>
    </div>
  </section>
'''.replace('.500', '.5').replace('.600', '.6')
s = cut(s, '<!-- 1 -->', '</main>', STEPS)

s = one(s, 'var EXP={ work:"unknown", dwell:null, plan:{} };',
        'var EXP={ work:"unknown", dwell:null, plan:{}, pw:null, keep:null };\n  window.__eddaAsked=true;')

READ = r'''function readPoll(k,label,opt){
    var c=opt && opt.dataset ? opt.dataset.c : null;
    function put(id,v){ var m=document.getElementById(id); if(m && v){ m.innerHTML=v[1]; m.dataset.state=v[0]; } }
    if(k==="s1"){
      EXP.pw=c||"unsure";
      put("s1-mine",{
        only:["held","You said it is used only at work. <b>A leak from another site cannot open your work account</b>, because the password in that leak is a different one."],
        few:["open","You said it is also on one or two personal accounts. <b>A leak from either of them is a leak of your work password</b>, and nobody will tell you when it happens."],
        many:["open","You said it is your usual password. <b>A leak from any site you have ever signed up to is a leak of your work password</b>, and nobody will tell you when it happens."],
        unsure:["unsure","You said you are not sure. <b>Treat it as shared until you have checked</b>, because one forgotten site is enough."]
      }[EXP.pw]);
    }
    if(k==="s2"){
      EXP.keep=c||"head";
      put("s2-mine",{
        head:["open","You said you keep them in your head. <b>That is why they end up similar</b>: nobody can remember forty different passwords, so one pattern gets used again and again."],
        manager:["held","You said a password manager. <b>Then every account can have its own password</b>, and the only one you have to remember is the one for the manager itself."],
        browser:["unsure","You said your browser. <b>That works like a password manager</b>, as long as the browser account itself has a password you use nowhere else."],
        paper:["unsure","You said a file or paper. <b>It lets every password be different, which is the main thing</b>, but whoever finds the file has all of them at once."]
      }[EXP.keep]);
    }
  }
  '''
s = cut(s, 'function readPoll(k,label){', 'window.__expo=EXP;', READ)
s = one(s, 'readPoll(dec.dataset.k, (opt.textContent||"").replace(/[\\u2713\\u2715]/g,"").trim());',
        'readPoll(dec.dataset.k, (opt.textContent||"").replace(/[\\u2713\\u2715]/g,"").trim(), opt);')

YOURS = r'''window.__showYours=function(){
    var box=document.getElementById("yours"); if(!box) return;
    if(!EXP.pw && !EXP.keep) return;
    box.hidden=false;
    function row(id,state,text){
      var r=document.getElementById(id); if(!r) return;
      if(text===null){ r.hidden=true; return; }
      r.className="yrow"+(state?" "+state:"");
      r.querySelector(".yv").textContent=text; r.hidden=false;
    }
    row("y-work", EXP.pw==="only"?"held":(EXP.pw==="unsure"?"unsure":"open"),
      EXP.pw==="only" ? "It is used only at work, so a leak elsewhere cannot open it." :
      EXP.pw==="few" ? "It is also on one or two personal accounts, so a leak there opens work." :
      EXP.pw==="many" ? "It is your usual password, so a leak from any site opens work." :
      EXP.pw==="unsure" ? "You were not sure where else it is used, so check it today." : null);
    row("y-keep", EXP.keep==="manager"?"held":(EXP.keep==="head"?"open":"unsure"),
      EXP.keep==="head" ? "You keep them in your head, which is why they are similar." :
      EXP.keep==="manager" ? "You use a password manager, so each account can have its own." :
      EXP.keep==="browser" ? "Your browser keeps them, so the browser account needs its own password." :
      EXP.keep==="paper" ? "They are in a file or on paper, so they can differ, but the file holds them all." : null);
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

TALE = r'''var TALE={
   /* She has one line of introduction here, because the reader has not met
      her in this course. */
   5:{w:"Edda · where to start today",
      get c(){ var e=window.__expo||{}; return (e.pw==="few"||e.pw==="many"||e.pw==="unsure") ? ["And my work password?"] : []; },
      get p(){
        var e=window.__expo||{plan:{}}, plan=e.plan||{};
        var act=
          (plan.c1 && plan.c5) ? "Start with your main personal email, because it can reset almost everything else: change its password to one you use nowhere else before you close this page. Then do the same for your work sign-in, and set up the password manager this week." :
          plan.c1 ? "Start now, with your main personal email: change its password to one you use nowhere else. Then do the same for your work sign-in. The password manager can wait until the weekend." :
          plan.c5 ? "Set up the password manager your company allows, and let it create the next password you need. Then use it to replace two passwords first: your main email and your work sign-in." :
          "Start with one password. Change the one on your main personal email to something you use nowhere else, because that email can reset almost everything else you have.";
        var work=
          (e.pw==="few"||e.pw==="many") ? "Change it today, the way your company tells you to, and do not use the new one anywhere else. You cannot know which other site will leak, or when." :
          e.pw==="unsure" ? "Think of where else you have typed it. If there is even one site, change the work password today." : null;
        return work ? [act,work] : [act];
      }}
  };
  '''
s = cut(s, 'var TALE={', 'var introSlot=', TALE)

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

PROMPTS = r'''var PROMPTS=[
   "Now your own work password",
   "How you keep your passwords",
   "What he does once the email is open",
   "What would have stopped it",
   "See your answers"
  ];
  '''
s = cut(s, 'var PROMPTS=[', 'function show(i){', PROMPTS)
s = one(s, 'Not quite, it is the second step', 'Not quite, the same one comes first')
s = one(s, 'Pick one. The page then shows what actually happens', 'Pick the one you would try first')

open(REPO + OUT, 'w').write(s)
print('written', OUT, len(s))
