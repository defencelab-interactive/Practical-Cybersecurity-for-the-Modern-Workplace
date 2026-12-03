# Defence Lab — Course Catalogue & Learning Paths

## Overview

Cybersecurity awareness training for non-technical employees. Two content formats:

- **Courses** — 10-12 slides, 6-8 min. Story-driven, interactive, practice-oriented.
- **Security Bytes** — 4-5 slides, 2-3 min. One specific action, step-by-step, no theory.

Courses build understanding. Bytes build habits. Both work independently. Both stack into learning paths.

**Total library:** 24 items (12 courses + 12 bytes), ~100 min combined. **All 24 built.**

---

## Courses

Each course follows a consistent structure: story → content with interactive elements → quiz → action → summary with personal action plan.

### 🟢 General Awareness

| # | Course | Hook | AI Buddy | Time |
|---|---|---|---|---|
| 1 | **Security Basics: Why One Setting Matters** | One missing setting cost a company $2.4B. What are the basics that actually prevent this? | — | ~7 min |
| 2 | **Social Engineering: the Phone Call** | The reader builds a call from a public profile, then gets that call. What stops it is ringing back on a number you already had. | 🎭 Role-play: AI plays social engineer | ~7 min |
| 3 | **Physical Security: Desks, Screens, Printers** | A photographer, an unlocked screen, and a $50K fine. Physical security for the modern office. | 📸 Upload desk photo → AI spots risks | ~6 min |

### 🔑 Authentication

| # | Course | Hook | AI Buddy | Time |
|---|---|---|---|---|
| 4 | **Reused Passwords, and Why MFA Stops Them** | One reused password, then account after account. Covers both passwords and MFA — the old Course 5 is folded in here. | 🔐 Describe your pattern → AI tests strength | ~7 min | **Built** |

### 🎣 Phishing & Social Engineering

| # | Course | Hook | AI Buddy | Time |
|---|---|---|---|---|
| 6 | **Phishing: Spot, Check, Report** | Phishing is the #1 attack vector — involved in 90%+ of breaches. Learn to spot it, check it, report it. | 📨 Paste email → AI analyzes + 🎭 BEC role-play | ~8 min |

### 💻 Device Security

| # | Course | Hook | AI Buddy | Time |
|---|---|---|---|---|
| 7 | **Laptop Security: What a Lost Laptop Gives Away** | The reader finds a laptop on a train and looks inside to return it; then the laptop is theirs and somebody else finds it (two switches: screen lock, disk encryption); then three checks on their real laptop (Windows or Mac) and a personal report. No narrator, invented example. | — | ~6 min |
| 8 | **Phone Security: What Your Apps Are Allowed to See** | The reader installs a scanner app and answers five permission requests, then sees what the app can take; sorts one phone's microphone list (eight apps, four with no reason to listen); counts the same list on their own phone (iPhone or Android) and gets a report. No narrator, invented apps. Charging and a lost phone are not in this course. | — | ~6 min |

### 🌐 Online Presence

| # | Course | Hook | AI Buddy | Time |
|---|---|---|---|---|
| 9 | **Fake Job Offers: What to Ask a Recruiter Before Opening a File** | A recruiter writes on a professional network; the reader answers her in a chat with 13 paths (talk to her, advise a friend who got the same offer, or decline and then ask the friend for the file). Edda tells the CoinsPaid case. Then three requests to send the recruiter, with a real recruiter's answers beside hers, and a summary that follows the path taken. What public posts give away is covered in courses 2 and 3. | — | ~6 min |

### 🤖 AI Security

| # | Course | Hook | AI Buddy | Time |
|---|---|---|---|---|
| 10 | **What You Paste Into AI Tools** | Six things people paste, and where the line actually is. Then what comes back, and who answers for it. | 📨 Paste prompt → billboard test + anonymized version | ~6 min | **Built** |

### 📂 Data Protection

| # | Course | Hook | AI Buddy | Time |
|---|---|---|---|---|
| 11 | **What Counts as Confidential** | One file, three places it went this week, three different exposures. Then the PSNI spreadsheet. | 🏋️ Describe a file → AI classifies with reasoning | ~5 min | **Built** |
| 12 | **File Sharing: Links, Folders and Old Access** | Set the sharing on a real file yourself, then the Microsoft link that opened a whole storage account for three years. | 📨 Describe sharing setup → AI checks | ~5 min | **Built** |

### 🚨 Incident Response

| # | Course | Hook | AI Buddy | Time |
|---|---|---|---|---|
| 13 | **After a Security Incident: Disconnect, Report, Write It Down** | Order the first four actions yourself, then the reason most of the damage happens while nobody has said anything. | 🏋️ Describe incident → AI coaches the four steps | ~5 min | **Built** |

**Total: 12 courses, ~87 min**

### What the mechanics are for

Reviewed on 13 November against the research rather than by taste. 71 interactive spots, 16
mechanics — but **quiz (20), predict (16), checklist (12) and experience (10) are 82% of them**, so
the question of whether the mechanics earn their place is mostly a question about four forms.

Two findings set the rules:

**Prequestions help only what they asked about.** [St. Hilaire, Chan & Ahn, *Psychonomic Bulletin &
Review* 31 (2024)](https://par.nsf.gov/servlets/purl/10511812), 97 effect sizes and ~7,900
participants: **g = 0.54** on the material that was prequestioned, **g = 0.04** — nothing — on
everything else in the same lesson. And **guessing (g = 0.65) beats a prequestion you merely read
(0.22)**. So an opening question must be about the thing the node most needs the reader to keep,
and it has to be answered rather than skimmed. A warm-up question is wasted.

**Errors help, under conditions.** [Metcalfe, *Learning from Errors*, Annual Review of Psychology
68 (2017)](https://www.columbia.edu/cu/psychology/metcalfe/PDFs/Learning%20from%20errorsAnnual%20ReviewMetcalfe2016.pdf):
errorful generation followed by corrective feedback beats error-free study. But the wrong options
must be **related** to the target, the guess must be **somewhat informed**, the feedback must carry
the correct answer (saying "wrong" does almost nothing), and — the one that changed the engine —
**an error made confidently is corrected more durably than a hesitant one.**

What that produced:

- **Every quiz and predict now asks how sure you were before it reveals.** Sure / Fairly sure /
  Guessing, and the feedback opens by naming what happened: *"You were sure, and it was wrong —
  which is the useful kind."* The constant `XPW={sure:3,pretty:2,guess:1}` had sat declared and
  unread in all twelve courses; it was the trace of this feature, and it is now deleted because the
  feature exists.
- **`myths` was rebuilt on the `scan` pattern.** It had three statements, all false, under a
  paragraph that said so — nothing to decide, and a list of presented falsehoods, which is the form
  Metcalfe warns can hurt rather than help. It now mixes true statements in next to their closest
  false neighbours, so the reader discriminates instead of recognising.
- **`scan` and `order` were already the right shape** and are the models to copy: per-item
  verdicts, per-item explanations including for the items that are fine, and a closing note that
  names the principle rather than the score.
- **Giveaways are the same bug as a quiz tell.** A body that states the answer immediately above
  the question turns a guess (0.65) into a read-through (0.22).

Still open: all 36 quiz and predict spots give **one shared explanation**, not one per wrong
option. They clear Metcalfe's bar — the correct answer and a reason are always there — but byte 6b
and the `order` mechanic explain each wrong choice separately, and that is the better form.

### Naming rule

A title names its subject in words the reader would use. Two failures to watch for, both caught
late in review rather than at writing time:

- **A pronoun doing the work.** “How People Get Talked Into It” and “Who Else Can Open This” both
  passed a first read and name nothing — *it* and *this* are whatever you already assumed. Both
  were replaced with the objects the course is actually about.
- **The rail label repeating the heading.** “A news photo / A password published in a news photo”
  spends two lines saying one thing. The rail label is the topic or the moment (`Hawaii, 2017`,
  `Folders`, `Months later`); the heading is the claim. A label that is a shorter copy of the
  heading is wasted.

Headings state their subject rather than trailing it. “The part people only discover afterwards”
became “Losing the phone means losing your authenticator”. If a heading could sit above three
different sections, it is not a heading yet.

Watch the set, not the single title: five of eleven courses opened with “What…”, which is why
courses 2 and 12 took noun-phrase names instead.

Four more, each found in a later pass over the whole set:

- **“Your” has to mean the reader’s own thing.** Course 2’s rail said `Your public profile` above a
  spot showing *someone else’s* profile. Now `What is already public`.
- **A heading does not argue with itself, and does not carry a score.** Byte 9a closed with
  “*N* of 8 matched — but the count is not the point”. The score moved to a small label above;
  the heading became *What the Cut pile adds up to*.
- **A count in a heading must match the sections under it.** Byte 4b’s “Two decisions people get
  wrong” had three `h3`s beneath it; the third was a caveat about work accounts, so it was
  promoted to its own `h2`. Same family as the quiz tell: never hand the reader a count that is
  wrong.
- **The landing card is a heading too, and must not claim more than the page.** Byte 2a’s card said
  “Saves and prints” when the saving is browser-local and the page itself tells you to photograph
  the card; course 1’s card said *reused* password when the course says plainly that how the
  password was obtained was never made public.

#### A title travels alone

The rule above all the others, and the one the library failed for longest. Everything here is
launched on its own — an LMS shows the title string in a list, with no section heading above it and
nothing either side of it. So the title has to carry its own subject. “The First Four Actions” and
“Tools Worth Knowing About” read perfectly well under *Incident Response* and *General Awareness*,
and mean nothing at all in a flat list of modules. Seventeen of the twenty-four titles were
rewritten on 13 Nov for this.

Three things settled the form:

- **Keep the phrase, add the subject, where the phrase is worth keeping.** *Working in Public: the
  Café, the Train and the Airport.* Rewrite into one self-contained phrase where that comes out
  better: *Your Home Network* → *Securing Your Home WiFi*; *Link Inspector* → *Check Where a Link
  Really Goes*. Neither form is the house style; the choice is per title.
- **The word *security* goes in only where the title is otherwise ambiguous.** *Spotting a Phishing
  Email* needs no help. *Tools Worth Knowing About* did, and became *Security Tools Worth Knowing
  About*. Twenty-four titles that all say “security” read as noise.
- **The eyebrow is the second carrier of the domain, and it has one form.** Courses already had
  `Course 4 · Passwords & MFA`; the bytes were a mix of `Security Byte · Device Security` and
  `Security Byte 7f`, and a bare number tells a standalone reader nothing. All now read
  `Byte 7f · Device Security`.

When a title changes, the landing-page blurb usually has to change with it, because the blurb was
written to complete the old title and will now repeat the new one. Eight of them did.

**No numbering reaches the learner.** The same rule, carried through: if every item is launched on
its own and there is no order to work through, then “Course 7” and “Byte 13a” promise a sequence
that does not exist, and a learner who gets Byte 13a on its own is left wondering what the other
twelve were. The eyebrows read `Course · Device Security` and `Byte · Device Security`, the landing
cards show only `Course` or `Byte` beside the time, and the landing note that existed purely to
explain the numbering scheme now says instead that each item stands on its own.

The numbers stay in two places, both of them ours and neither of them learner-facing: the filenames
(`bytes/13a-first-moves.html`), because the URLs are deployed and may already be linked, and the
tables in this document, where `4b` is how we refer to an item in conversation.

### Why the order is STOP · REPORT · DOCUMENT

The original plan called Byte 13a “STOP · DOCUMENT · REPORT”. Course 13 puts reporting second
instead, and the byte follows it. The reason is in the sources: CISA sequences containment first
and says to move through the first steps in order, and the NCSC’s point is that the costly thing
is the delay before anyone is told — “the stigma of clicking can prevent people reporting it, which
then delays the incident response.” Documenting first is the version that feels responsible and
spends the minutes that matter. The course says in its sources note that this differs from some
published mnemonics.

### Quiz-writing rule

**The correct answer must not be the longest option.** Length is a tell: a reader who knows nothing
can score above chance by picking the fullest-looking answer, and every question that rewards that
is measuring reading tactics instead of the thing the course taught. It creeps in because the
correct answer is the one you are trying to be accurate about, so it accumulates qualifiers while
the distractors stay stubs.

The fix is usually not to pad the distractors. It is to move the nuance into the feedback, where
it belongs anyway, and make each distractor specific enough to be a real option. A measured pass
over the 33 questions found the correct answer longest in 30% of them; after rewriting it is 9%,
with correct answers now marginally shorter on average than wrong ones (46 vs 47 characters).

Check it by measurement, not by eye: `build/optlen2.py` renders every question and reports the
gap. Watch the distractors for contradictions afterwards — shortening one answer here created a
distractor that the feedback directly denied.

### Opening mechanics used so far

No two courses open the same way. Spot types built to date:

| Course | Opening | Mechanic |
|---|---|---|
| 1 | Story — how a breach unfolds | narrative + `predict` |
| 2 | The attacker's side of the call | narrative + `predict` |
| 3 | Audit your own desk right now | `audit` |
| 4 | One forum password, then the cascade | narrative + `quiz` |
| 6 | Two emails, one is fake | `compare` |
| 7 | A found laptop on a train | simulation, then checks on the reader's own laptop |
| 8 | Install an app in a hurry and answer its permission requests | simulated phone, then a settings list, then the reader's own phone |
| 9 | Answer a recruiter in a chat | branching chat with the reader's own thoughts shown beside it |
| 10 | Sort six things into fine / not mine | `sort` |
| 11 | Follow one file through three places | `trace` |
| 12 | Set the sharing yourself, then see what each choice permits | `share` |
| 13 | Drag the first four actions into sequence | `order` |

Other spot types available mid-course: `quiz`, `predict`, `experience`, `checklist`, `takeaways`, `slider`, `flags`, `scan`.

### Accuracy rule

Every factual claim is sourced before it is written, not after. A claim that cannot be shown with a quote is either cut or labelled as a composed scenario in the text itself. Each course carries a **Sources and what is not sourced** block in its end card. The register of what was checked, what needs human confirmation and what is uncertain lives in `FACT-CHECK.md`.

### Course structure (per course)

| Element | Quantity | Purpose |
|---|---|---|
| Story slide | 1 | Emotional anchor — real incident, real consequences |
| Early win | 1 | Quick action or recognition in the first 2-3 slides — immediate sense of progress |
| Content slides | 4-6 | Core concepts with expandable accordions for depth |
| Quizzes | 1-2 | Formative — wager mechanic (Sure ×3 / Pretty sure ×2 / Guessing ×1) with remediation links |
| Interactive | 0-2 | Spot the Threat, Drag to Classify, Timeline, Spot the Risk, Spot the Leak, Phishing or Legit |
| Reflection | 1 | Generation-effect prompt (count, name, time yourself — not yes/no) |
| Breather | 1 | Animated scene — cognitive reset, visual metaphor |
| Action | 1-2 | Concrete task: "do this now" or "add to my action plan" (saved tasks shown on summary card) |
| Summary | 1 | Key takeaways + personal action plan auto-filled from saved tasks + link to paired Security Byte |

### Interactive mechanics across the library

| Mechanic | Courses | Skill |
|---|---|---|
| Spot the Threat | Course 4 (phishing email) | Identify red flags in a suspicious email |
| Spot the Risk | Course 7 (LinkedIn post) | Identify information leakage in social media |
| Spot the Leak | Course 8 (AI prompts) | Classify prompts as safe or data-leaking |
| Phishing or Legit? | Course 4 (messages) | Sort real vs. fake messages |
| Drag to Classify | Course 9 (data items) | Apply 4-level classification framework |
| Timeline | Courses 1, 7 | Walk through an attack step by step |
| Wager Quiz | All courses | Metacognitive calibration + retrieval practice |

### Optional advanced content

Six courses include a **"Want to know more?"** expandable section for technically curious learners. These are clearly marked as optional and don't affect course completion.

| Course | Advanced topic |
|---|---|
| 2 | How password cracking works (hash tables, rainbow tables) |
| 3 | How passkeys work under the hood (WebAuthn/FIDO2) |
| 4 | How email spoofing works (SPF/DKIM/DMARC) |
| 5 | How full-disk encryption works (AES-256) |
| 8 | How LLMs handle your data (token prediction, enterprise vs. public) |
| 9 | Zero trust architecture basics |

---

## Security Bytes

A Byte earns its place if it is a **tool or an artefact people come back to**. A one-off
instruction, or a retelling of its own course, does not — that was the lesson of the retired
breach-check Byte, and the list below was rebuilt on it.

**A Byte may not depend on the reader coming back to it.** People open a module once, often
through an LMS, in whatever browser is to hand, and then leave. Anything whose value only pays
off on a return visit — a list you build up, a profile you fill in over time — is worth nothing to
them. In-session state (ticks that keep your place while you work down a list) is fine; promises
that the page will remember are not. Whatever is worth keeping leaves as **print or PDF**.
Byte 4b lost its “add your own accounts” field, its tick boxes and its progress bar to this rule —
none of them did anything a reader would miss once the return visit stopped being the premise.
Printing is not the escape hatch either: `window.print()` can be refused by an LMS iframe sandbox
and then does nothing at all, so no Byte offers it as the way its content leaves.

The line between the two is whether the mark is *live* or *remembered*, and bytes 7b and 8b were
brought onto the right side of it on 13 Nov:

- **7b** had tick boxes on three router settings, saved to storage. Ticking a reference list is not
  an interaction — it changes nothing on the page — so the boxes became plain numbered markers and
  the storage went. The page's own note that “nothing is stored” became true for the first time.
- **8b** lost the three prep tick boxes and the “0 of 3 set up” counter for the same reason, but
  **kept** the marker on the emergency list: when the phone is already gone you are working down an
  ordered list under stress, and marking where you are is the point. Its persistence still had to
  go, and not merely as dead weight — *in a real emergency, last month's ticks would make you skip
  a step you had not done.* A remembered mark on an emergency list is a bug.

2a is the one Byte that still stores, because the card it builds is the deliverable, it says on the
page that the saving is browser-local, and it tells you to photograph the card.

**A push is not a publication.** On 12 Nov the Pages deployment for a pushed commit failed with a
502 from GitHub's own deployment API — the build succeeded and the artifact was produced, but the
deployment never happened, so the CDN kept serving the previous version for twenty minutes while
git looked perfectly healthy. GitHub's status page reported no incident. Re-running the failed job
alone sat in the queue and never recovered; an empty commit, which starts a clean build and deploy,
fixed it in under two minutes.

After any push, check the deployed page rather than the build status: fetch the live URL and look
for something only the new version contains. The tell when this goes wrong is the live page showing
old content while the repository holds the new — compare against `raw.githubusercontent.com` to
separate a delivery failure from a code problem.

**A merge of three lists is still a list.** Byte 7f was planned as “laptop settings, cafés and travel
in one reference” — which is the shape that got twelve bytes retired in the first place. Rebuilt as a
diagnostic: six things that are true while you work in public, pick the two that expose you most,
then the ranking. The content is the correction rather than the advice, and the three topics the
old bytes covered are named only to put them in proportion, with pointers to where each is handled
properly.

**Show a number only where it can be computed, and keep estimates off the chart.** Byte 4a reports
entropy in bits rather than crack time, because bits are a property of how the phrase was generated
while time depends on the defender’s hashing and the attacker’s hardware. The 512-word list is a
power of two on purpose: nine bits can be taken from `crypto.getRandomValues` with no modulo bias,
so “nine bits per word” is exact rather than approximate.

A first draft put a human-chosen password on the comparison chart at “14 bits” — a figure I estimated
and then displayed beside two exact ones, where the juxtaposition made it read as measured. It now
sits in prose with its assumptions stated and no bar.

**Do not hand the reader a way to count the answers.** Byte 11b opened with “two of them are not
personal data; the other six are”, which lets anyone score well by tallying rather than thinking —
the same family of defect as the correct answer being the longest option. Reworded to say that most
are personal data without giving the split, and the two explanations that said “one of only two on
this list” were trimmed for the same reason.

**A detector must say what it cannot detect.** Byte 10a finds shapes — an email looks like an
email, an amount looks like an amount — and has no way to know that a surname is a client or that
one sentence identifies the only person on a team of three. A tool like that is dangerous when it
reads as a filter, because someone will paste the “cleaned” text trusting it. So the limits get
their own panel, not a footnote, and the hard class is handed back to the reader: names are marked
by clicking, not guessed.

Clicking through all twelve bytes on 13 Nov showed the rule had only ever been applied to 10a, and
that two other detectors were quietly failing it:

- **A clean result is not a verdict.** 6b read an address and said the address was built the
  ordinary way — true, and a reader takes it as "safe". A broken-into site, a lookalike registered
  this morning and a real Dropbox link hosting the lure all pass a clean read. It now has the same
  panel 10a has.
- **Never say "nothing points at you" about something you cannot see.** 7b told anyone whose
  network is called `Kovalenko` or `Olena` that nothing in the name pointed at them — a name on its
  own being the single most common thing a home network is called. It now names what it recognises
  and hands the rest back.
- **A detector that ships with a list will be judged on the list.** 7b's router-brand regex ended
  in `\b`, which cannot match a brand followed straight by digits, so `NETGEAR57`, `Linksys00231`
  and `Orbi22` — the exact shape of a factory SSID — came back clean while `TP-Link_A4F2` was
  caught. An inconsistent detector teaches worse than no detector.
- **Test it with the thing it exists to catch.** 10a is a byte about not pasting sensitive data
  into AI, and an IBAN went straight through: the all-digit rule never saw it because it starts
  with letters.
- **Good copy can be unreachable.** 6b's explanation of `javascript:` and `data:` links was written
  and correct, and a check one line below it threw first, so no reader ever saw it. Every branch
  worth writing is worth clicking once.

**Interactions must move what they claim to move.** The order mechanic first worked by tapping
rows to assign them a number — the number appeared and the row stayed where it was, which reads as
broken. It now reorders for real: pointer drag by a handle (works with a mouse and with touch,
`touch-action:none` on the handle only, so the page still scrolls everywhere else), plus up/down
arrows that do the same thing for anyone who does not try dragging and for keyboard users. If an
instruction says tap, drag or move, the thing has to visibly do it.

**Width:** one column for every Byte — `max-width:1000px`, 36px side padding — and no per-element
`max-width:Nch` on block prose. A reading-measure cap on paragraphs while the cards beside them run
the full column is what made the old bytes look ragged down the right edge. The one exception is
Byte 1b, whose filterable tool grid is a different layout and stays wider.

**Storage:** `window.storage` exists only inside the Defence Lab host. Standalone pages must fall
back to `localStorage`, wrapped, and work with neither. Every Byte that stores anything gets a
reload test before it ships.

**Numbering:** a Byte carries the number of the course it pairs with, plus a letter — Byte 6b
belongs with Course 6. Files follow the same scheme (`bytes/06b-link-inspector.html`).

| # | Byte | What it is | Time | Pairs with | Status |
|---|---|---|---|---|---|
| 1b | **Security Tools Worth Knowing About** | Filterable rundown of security tools by OS, browser and phone | ~4 min | Course 1 | Built |
| 2a | **Who to Check With Before You Act** | Three questions about where you work, then a card naming who confirms what. The card is the deliverable: you photograph it. | ~3 min | Course 2 | Built |
| 4a | **Build a Passphrase** | Generator: `crypto.getRandomValues` over a 512-word list, so each word is exactly 9 bits. Strength in bits, never crack time. | ~2 min | Course 4 | Built |
| 4b | **Turn On MFA** | Your accounts in the order that matters, each with the company's own term for the setting and a link where one was confirmed. A reference, not a worklist — no ticks, nothing stored. | ~3 min | Course 4 | Built |
| 6b | **Check Where a Link Really Goes** | Paste a URL and see where it really goes — domain, @ trick, punycode, lookalikes. Runs in the browser. | ~3 min | Course 6 | Built |
| 7b | **Securing Your Home WiFi** | Paste your WiFi name and see what it gives away (surname, address, router model, ISP default), then three router settings | ~2 min | Course 7 | Built |
| 7f | **Working in Public: the Café, the Train and the Airport** | Pick the two exposures that matter most out of six, then see the honest ranking. Corrects the usual misallocation — the screen and the voice beat the WiFi *(replaces the old 7a, 7c, 7e)* | ~3 min | Courses 7–8 | Built |
| 8b | **When Your Phone Goes Missing** | Two tabs: the three settings that only work beforehand, and the lock→notify→passwords→wipe order for when it is gone | ~2 min | Course 8 | Built |
| 9a | **What Your Public Profile Gives Away** | Sort a made-up profile into keep / trim / cut, then see that the cut pile is three ordinary professional facts that assemble into a script *(replaces the old 9b, 9c)* | ~3 min | Course 9 | Built |
| 10a | **Anonymise an AI Prompt** | Paste a prompt: emails, phones, amounts, dates, IDs and internal hostnames are marked automatically; names and companies you click yourself, because no pattern gets those right. Runs entirely in the browser. | ~2 min | Course 10 | Built |
| 11b | **Is This Personal Data?** | Eight examples to sort. Built on the GDPR definition with sources per answer — swap the definition if a client works to another regime. | ~2 min | Course 11 | Built |
| 13a | **The First Four Actions After a Security Incident** | Pick the situation — clicked a link, machine misbehaving, device gone, sent to the wrong person, money moved — and see what the same four steps mean in that one. | ~2 min | Course 13 | Built |

**Total Security Bytes: 12 items, all built**

### Retired

**Course 5 — MFA: The Second Step.** Dropped. Course 4 already carries both halves: a reused
password is the problem and the second factor is the answer, and splitting them made two thin courses
out of one argument. The practical half moved to Byte 4b. Its old hook, “MFA blocks 99% of automated
attacks”, was not reused — it is a vendor figure about a specific attack class and a specific period,
and it gets quoted as if it were a general fact.

| Byte | Why it was dropped |
|---|---|
| Check If You've Been Breached | A single instruction to visit one external site. Nothing to return to. |
| Spot a Social Engineering Attempt | Five tactics and three examples — which is what Course 2 does, in more depth. |
| Safe Browsing: Three Rules | What was still live in it is done better by Byte 6b, *Check Where a Link Really Goes*. |
| Your Company's Security Policy | A template that says "ask your own company". Nothing of ours in it. |
| The Clean Desk Checklist | Course 3 closes it in its own checklist. |
| Secure Printing | Same — Course 3 covers it where it is relevant. |
| The 5-Second Email Check | That is Course 6, entire. |
| How to Report a Phishing Email | One paragraph, already a checklist item in Course 6. |
| USB Drives: Don't Plug and Pray | Course 2 covers baiting, including the keyboard-emulation detail in a deep dive. |
| App Permission Cleanup | A one-off instruction with nothing to come back for. |
| Spot a Deepfake Call | Moved into a deep dive in Course 6. |
| Classify This: Quick Exercise | Course 11 will carry the sorting exercise itself. |


## Learning Paths

### Full Path: Practical Cybersecurity

The complete curriculum. Recommended deployment: one item per 1-2 weeks over 6 months, or one item per month over 12 months.

**Sequence:**

| Week | Type | # | Item | Group | Time |
|---|---|---|---|---|---|
| 1 | Course | 1 | How a Breach Unfolds | General | 6 min |
| 2 | Byte | 1b | Security Tools Worth Knowing About | General | 4 min |
| 3 | Course | 2 | Social Engineering: the Phone Call, the Door and the USB Stick | General | 7 min |
| 4 | Byte | 2a | Who to Check With Before You Act | General | 3 min |
| 5 | Course | 3 | What a Visitor Can Read on Your Desk | General | 4 min |
| 6 | Course | 4 | Reused Passwords, and Why MFA Stops Them | Auth | 7 min |
| 7 | Byte | 4a | Build a Passphrase | Auth | 2 min |
| 8 | Byte | 4b | Turn On MFA | Auth | 3 min |
| 9 | Course | 6 | Why Phishing Works, and What Stops It | Phishing | 7 min |
| 10 | Byte | 6b | Check Where a Link Really Goes | Phishing | 3 min |
| 11 | Course | 7 | Laptop Security: Updates, Extensions and Public WiFi | Devices | 5 min |
| 12 | Byte | 7b | Securing Your Home WiFi | Devices | 2 min |
| 13 | Byte | 7f | Working Away From the Office | Devices | 3 min |
| 14 | Course | 8 | Phone Security: Permissions, Charging and a Lost Phone | Devices | 5 min |
| 15 | Byte | 8b | When Your Phone Goes Missing | Devices | 2 min |
| 16 | Course | 9 | What You Post About Work, and Who Is Reading It | Online | 5 min |
| 17 | Byte | 9a | Clean Up What's Public About You | Online | 3 min |
| 18 | Course | 10 | What You Paste Into AI Tools | AI | 6 min |
| 19 | Byte | 10a | Anonymise an AI Prompt | AI | 2 min |
| 20 | Course | 11 | What Counts as Confidential | Data | 5 min |
| 21 | Byte | 11b | Is This Personal Data? | Data | 2 min |
| 22 | Course | 12 | File Sharing: Links, Folders and Old Access | Data | 5 min |
| 23 | Course | 13 | After a Security Incident: Disconnect, Report, Write It Down | Incident | 5 min |
| 24 | Byte | 13a | The First Four Actions After a Security Incident | Incident | 2 min |

**Total: 24 items, ~99 min.** One per week is 24 weeks; one per fortnight is about 11 months.

Pattern: Course → paired Byte → next Course → paired Byte. The course builds understanding, the Byte locks in the action. General Awareness comes first — it sets the foundation for everything else.

---

### Role-Based Paths

Each path selects the most relevant courses and bytes for a specific role. Items are ordered by priority.

#### Finance & Accounting
| Type | Item | Why |
|---|---|---|
| Course | Security Basics: Why One Setting Matters | Foundation — sets the stakes |
| Course | Social Engineering: the Phone Call, the Door and the USB Stick | Social engineering — finance is a common pretexting target |
| Course | Phishing: Spot, Check, Report | Phishing + BEC — #1 risk for finance |
| Byte | The 5-Second Email Check | Daily habit for email-heavy role |
| Byte | Turn On MFA | Action step — MFA on the accounts that hold money first |
| Course | Incident Response: First 30 Minutes | Incident response — wire fraud recovery |
| Byte | STOP · DOCUMENT · REPORT Card | Emergency reference |
| **Total** | **5 courses + 3 bytes** | **~40 min** |

#### Marketing & Communications
| Type | Item | Why |
|---|---|---|
| Course | Social Media: What You're Really Sharing | Social media = attack surface for marketing |
| Byte | LinkedIn Privacy in 2 Minutes | Action step |
| Course | AI Tools: Safe Use at Work | AI tools used daily for content |
| Byte | How to Anonymize an AI Prompt | Practical skill |
| Course | Phishing: Spot, Check, Report | Phishing — universal risk |
| Byte | The 5-Second Email Check | Daily habit |
| Course | Data Classification: Four Levels | Customer data handling |
| **Total** | **4 courses + 3 bytes** | **~33 min** |

#### Engineering & IT
| Type | Item | Why |
|---|---|---|
| Course | Passwords & Passphrases | Credential hygiene |
| Byte | Turn On MFA | Action step — includes passkeys and hardware keys |
| Course | AI Tools: Safe Use at Work | Shadow AI, code in prompts |
| Byte | How to Anonymize an AI Prompt | Daily skill for developers |
| Course | Laptop Security Settings | Device security |
| Course | Incident Response: First 30 Minutes | Incident reporting for technical staff |
| **Total** | **5 courses + 2 bytes** | **~37 min** |

#### Executives & Leadership
| Type | Item | Why |
|---|---|---|
| Course | Security Basics: Why One Setting Matters | Business impact framing |
| Course | AI Tools: Safe Use at Work | Deepfakes target executives |
| Byte | Spot a Deepfake Call | Specific defense for exec-targeted attacks |
| Course | Social Media: What You're Really Sharing | Public profile = attack surface |
| Byte | LinkedIn Privacy in 2 Minutes | Action step |
| Course | Incident Response: First 30 Minutes | Executives are in the escalation path |
| Byte | Travel Security Checklist | Frequent travel = frequent exposure |
| **Total** | **4 courses + 3 bytes** | **~33 min** |

#### New Hire Onboarding
| Type | Item | Why |
|---|---|---|
| Byte | Your Company's Security Policy | Day 1: know where to look |
| Byte | Create a Passphrase in 60 Seconds | Day 1: set up credentials securely |
| Byte | Turn On MFA | Day 1: enable MFA, in the order the byte gives |
| Byte | The 5-Second Email Check | Day 1: immediate phishing defense |
| Byte | The Clean Desk Checklist | Day 1: physical security from the start |
| Course | Security Basics: Why One Setting Matters | Week 1: understand why this matters |
| Course | Social Engineering: the Phone Call, the Door and the USB Stick | Week 1: recognize social engineering |
| Course | Physical Security: Desks, Screens, Printers | Week 1: physical security habits |
| Course | Phishing: Spot, Check, Report | Week 2: phishing recognition |
| Course | Incident Response: First 30 Minutes | Week 2: know what to do if something happens |
| **Total** | **5 courses + 5 bytes** | **~47 min** |

---

### Event-Triggered Assignments

Assign specific content automatically based on real events or simulation results.

| Trigger | Assign | Time |
|---|---|---|
| Failed phishing simulation | Byte: The 5-Second Email Check + Course: Phishing: Spot, Check, Report | 10 min |
| Reported phishing (positive behavior) | Thank-you message only | 0 min |
| Lost or stolen device | Byte: What to Do When You Lose Your Phone | 2 min |
| Data sharing incident | Course: File Sharing: Links, Folders and Old Access + Byte: Is This PII? | 8 min |
| AI policy violation | Course: AI Tools: Safe Use at Work + Byte: How to Anonymize a Prompt | 9 min |
| New employee starts | Onboarding path (above) | 30 min |
| Pre-business travel | Byte: Travel Security Checklist | 2 min |
| Repeat offender (2+ simulation failures) | Full path starting from the relevant course | Varies |

---

### Seasonal Calendar (12-month drip)

One item per month, aligned with seasonal risk patterns.

| Month | Item | Type | Timing rationale |
|---|---|---|---|
| Jan | Course: Security Basics: Why One Setting Matters | Course | New year, fresh start |
| Jan | Byte: Check If You've Been Breached | Byte | Immediate action after foundation |
| Feb | Course: Social Engineering: the Phone Call, the Door and the USB Stick | Course | Social engineering awareness |
| Mar | Course: Phishing: Spot, Check, Report | Course | Tax season = peak phishing |
| Mar | Byte: The 5-Second Email Check | Byte | Daily habit reinforcement |
| Apr | Course: Physical Security: Desks, Screens, Printers | Course | Spring cleaning — physical + digital |
| May | Course: AI Tools: Safe Use at Work | Course | Align with AI policy rollouts |
| May | Byte: How to Anonymize an AI Prompt | Byte | Summer intern onboarding |
| Jun | Course: Passwords & Passphrases | Course | Credential hygiene mid-year |
| Jul | Byte: Travel Security Checklist | Byte | Summer travel peak |
| Aug | Course: Laptop Security Settings + Your Phone | Course | Pre-vacation device check |
| Sep | Course: Social Media: What You're Really Sharing | Course | Back-to-work social audit |
| Oct | Byte: LinkedIn Privacy in 2 Minutes | Byte | EU Cybersecurity Month |
| Nov | Course: Incident Response: First 30 Minutes | Course | Year-end incident prep |
| Dec | Byte: STOP · DOCUMENT · REPORT Card | Byte | Holiday skeleton crew |

**Total: 9 courses + 6 bytes = ~75 min spread over 12 months (~6 min/month)**

---

## NIS2 / DORA Compliance Mapping

For EU organizations subject to NIS2 Directive Article 21(2) or DORA requirements.

| Requirement | Defence Lab coverage |
|---|---|
| NIS2 Art. 21(2)(a) — Risk analysis and security policies | Course 1 (Foundation), Course 11 (Data Classification: Four Levels) |
| NIS2 Art. 21(2)(b) — Incident handling | Course 13 (Incident Response: First 30 Minutes), Byte 13a (STOP/DOC/REPORT) |
| NIS2 Art. 21(2)(d) — Supply chain security | Course 12 (File Sharing: Links, Folders and Old Access) |
| NIS2 Art. 21(2)(g) — Basic cyber hygiene and training | All courses — especially General Awareness group (1-3) |
| NIS2 Art. 21(2)(g) — Phishing awareness | Course 6 (Phishing: Spot, Check, Report), Byte 6a (5-Second Email Check), Byte 6c (Report Phishing) |
| NIS2 Art. 21(2)(g) — Access control / credentials | Course 4 (passwords and MFA), Bytes 4a and 4b |
| NIS2 Art. 21(2)(j) — Cryptography and encryption | Course 7 (Laptop Security Settings) |
| DORA Art. 13.6 — ICT security awareness | All courses, role-based paths |
| DORA Art. 13.6 — Digital operational resilience training | Course 13, Course 1 |
| NIS2 Art. 20 — Management body training | Executive path |
| ISO 27001 Clause 7.2 — Role-based competence | Role-based learning paths |
| GDPR Art. 39.1(b) — Staff awareness | Courses 11-12 (Data Protection), Byte 11b (Is This PII?) |

---

## LMS Metadata Tags (per item)

Each item ships with the following tags for LMS filtering and automation:

| Tag category | Values |
|---|---|
| **Format** | `course` · `bite` |
| **Topic** | `passwords` · `mfa` · `phishing` · `devices` · `social-media` · `ai-security` · `data-protection` · `incident-response` · `privacy` · `travel` · `policy` |
| **Compliance** | `nis2` · `dora` · `iso27001` · `gdpr` · `pci-dss` · `hipaa` |
| **Role** | `all` · `finance` · `engineering` · `marketing` · `hr` · `executive` · `new-hire` |
| **Trigger** | `onboarding` · `refresher` · `incident-response` · `simulation-failure` · `seasonal` · `policy-change` |
| **Difficulty** | `foundational` · `intermediate` |

---

## Technical Specs

| Property | Value |
|---|---|
| Format | Self-contained HTML files |
| Hosting | Cloudflare Pages (or any static host) |
| State | localStorage (progress, action plan, XP) |
| LMS integration | LMS test is the compliance gate; courses are learning resources |
| Assessment | Quizzes inside courses are formative (learning checkpoints). LMS test is summative (compliance gate). |
| Accessibility | Keyboard navigation, ARIA labels, `prefers-reduced-motion` support, minimum contrast ratios |
| Languages | English (additional languages on request) |
| Device support | Desktop + mobile responsive |

---

## Appendix: Content Examples

### Example Course — "Phishing: Spot, Check, Report" (Course 6, ~8 min)

**S01 · Story (dark background)**
> Tag: TRUE STORY
> Title: The Friday Afternoon Email
>
> It's 4:47 PM on a Friday. Tom, an accountant, gets an email from his CEO asking for a $280,000 wire transfer. The email looks right — correct name, proper format, familiar signature. It even references a board meeting Tom presented at earlier that week.
>
> Tom hesitates. But the CEO is traveling, the timing makes sense, and he doesn't want to bother her. He processes the transfer at 4:52 PM.
>
> *Monday morning, the CEO knows nothing about any transfer. The money is gone.*

**S02 · Early win**
> Micro-check: Hover over any link in your inbox right now. See the real URL at the bottom of the screen? You just did the #1 phishing check. (+2 XP)

**S03 · Content — Four triggers**
> Almost every phishing message uses at least one of these:
> - ⏰ Urgency — "Your account will be closed in 24 hours"
> - 👔 Authority — "This is from the CEO"
> - 😨 Fear — "Suspicious activity on your account"
> - 🎁 Curiosity — "You have an unclaimed package"
>
> *Expandable accordions with examples for each.*

**S04 · Content — Types of phishing**
> Email, SMS (smishing), voice (vishing), QR codes (quishing).
> *One accordion per type, real-world examples.*

**S05 · Quiz (wager mechanic)**
> You get an email: "Your company email password expires today. Click here to renew or lose access by 5 PM." What trigger is this using?
>
> A) **Urgency + fear — act now or face consequences** ✅
> B) Authority — it claims to be from a powerful person
> C) Curiosity — it makes you want to know more
> D) Reward — it promises something valuable to you
>
> *Wager: Sure ×3 / Pretty sure ×2 / Guessing ×1*
> *Wrong answer shows: "📎 Missed this? Review S03 (Four triggers)."*

**S06 · Breather (dark, animated)**
> Scene: "The Inbox" — five emails appear one by one. Four are normal. One has subtle differences — misspelled domain, urgent subject, generic greeting. Cursor hovers, reveals the flags, clicks "Report."
>
> *Caption: "It sat between four normal emails. The only differences were small."*

**S07 · Interactive — Spot the Threat**
> A phishing email mockup. Learner clicks suspicious elements:
> 1. `arnazon.com` — spoofed domain
> 2. "URGENT + IMMEDIATELY" — pressure
> 3. "Dear Valued Customer" — generic greeting
> 4. "24 hours" — artificial deadline
> 5. `amaz0n-verify.net` — fake URL
> 6. "Amazon Security Division" — fake department
>
> *Score: Found X / 6. "Show what I missed" button.*

**S08 · Interactive — Phishing or Legit? (drag to classify)**
> Six messages — drag each to ✅ Legitimate or ❌ Phishing.
> Feedback per drop explains the key signals.

**S09 · Content — What to do**
> 1. Pause — don't click, don't reply
> 2. Verify through a different channel
> 3. Report it
>
> *Expandable: "If you already clicked" — change password, disconnect, tell IT.*

**S10 · Reflection**
> "Open your inbox right now. Pick one email and list 3 things that prove it's legitimate — sender address, specific details, link destination."

**S11 · Action**
> ⚡ Set up your email's phishing report button.
> - [ ] Find the "Report phishing" button in your email
> - [ ] Know your IT security team's email
> - [ ] Check that your email shows full sender addresses
>
> *📌 "Add to my action plan" (shows on your summary card)*

**S12 · Summary**
> Takeaways:
> 1. Phishing uses urgency, authority, fear, and curiosity
> 2. Check sender, check link, verify through a different channel
> 3. AI makes phishing look perfect — grammar is no longer a signal
>
> Your action plan: *(auto-filled)*
>
> *Want just the action step? → "The 5-Second Email Check" (2 min)*

---

### Example Quick Action — "The 5-Second Email Check" (Quick action 8, ~2 min)

**S01 · Hook**
> 90% of cyberattacks start with an email. Three checks, five seconds, before you click anything.

**S02 · How — The 3 checks (visual)**
> **1. Check the sender**
> Display name can say anything. Tap/click to see the real address.
> *Visual: "Amazon Security" → actual address `security@arnazon.com` (rn ≠ m)*
>
> **2. Check the link**
> Desktop: hover without clicking. Phone: long-press.
> *Visual: link text says "amazon.com/verify" → real URL is `amaz0n-secure.net/login`*
>
> **3. Check the tone**
> Generic greeting + artificial deadline + threat = red flag.
> *Visual: "Dear Customer, verify within 24 hours or your account will be closed"*

**S03 · Do it — Practice**
> Try it now. Open your inbox. Pick any email with a link.
> - [ ] Check the sender's full address
> - [ ] Hover/long-press one link — see where it goes
> - [ ] Spot the tone: is there urgency or pressure?
>
> (+2 XP)

**S04 · Done**
> That's the 5-second check. Sender, link, tone.
> Do it once consciously and it becomes automatic.
>
> *Want the full story behind this? → "Phishing: Spot, Check, Report" (8 min)*

---

## AI Buddy — Personalized Practice Blocks

Optional AI-powered practice blocks in select courses. Each appears after the main content, before the summary. Explicit opt-in with disclosure.

**Opt-in UI:**
> 🤖 **Practice with AI** *(optional)*
> This exercise uses AI to give you personalized feedback. No data is stored or shared.
> [Try it] · [Skip]

**Technical stack:** Cloudflare Pages (HTML) → Cloudflare Worker (API proxy, holds key) → Claude API. No storage, no database. Image and text sent, analyzed, response returned, nothing persisted.

---

### By format

#### 📨 Text analysis — "paste it, I'll check it"

Student pastes real content from their work. AI analyzes and gives specific, actionable feedback.

| Course | Prompt to student | What AI does |
|---|---|---|
| **Phishing: Spot, Check, Report** | "Paste a suspicious email (or any email) — I'll check it" | Analyzes sender address, URLs, tone, triggers. Flags what's suspicious and why. If clean — explains what made it trustworthy. |
| **Social Media: What You're Really Sharing** | "Paste a LinkedIn post or describe a photo you're about to share" | Shows what an attacker would extract: software names, travel plans, org structure, location data. Suggests a safer version. |
| **AI Tools: Safe Use at Work** | "Paste your last AI prompt — I'll run the billboard test" | Checks for client names, internal data, credentials, project details. Returns an anonymized version of the same prompt that gets the same result without the exposure. |
| **File Sharing: Links, Folders and Old Access** | "Describe how you just shared a file — who, what platform, what settings" | Checks: is the sharing method appropriate for the classification level? Flags "anyone with the link" on confidential data, missing expiry dates, folder inheritance risks. |

#### 📸 Image analysis — "upload a photo, I'll spot the risks"

Student uploads a photo. AI uses vision to identify security issues.

| Course | Prompt to student | What AI does |
|---|---|---|
| **Physical Security: Desks, Screens, Printers** | "Take a photo of your desk right now — I'll spot what an attacker would see" | Identifies: visible passwords on sticky notes, unlocked screens, sensitive documents left out, badge visible, whiteboard content, monitor angled toward foot traffic. Gives a risk score and specific fixes. |
| **Social Media: What You're Really Sharing** | "Upload a team photo before you post it" | Flags: visible whiteboards, software on screens, badge details, office layout clues, anything that reveals internal tools or projects. Alternative to text analysis — same course, learner chooses format. |

#### 🎭 Role-play — "I'll pretend to be the attacker"

AI plays a character. Student responds in real time. AI gives feedback on their decisions.

| Course | Scenario | What AI does |
|---|---|---|
| **Social Engineering: the Phone Call, the Door and the USB Stick** | "You get a call from IT support asking for your credentials to fix a critical issue" | AI plays the social engineer — uses urgency, authority, technical jargon. Adapts based on student's responses. If student gives info → explains what went wrong. If student resists → confirms correct instinct and shows what the attacker would try next. |
| **Phishing: Spot, Check, Report** | "Your CEO messages you on Teams asking for a quick favor" | AI plays a BEC attacker. Escalates pressure if student pushes back. Tests whether student verifies through a separate channel. |

#### 🏋️ Coaching — "describe your situation, I'll walk you through it"

Student describes a real or hypothetical scenario. AI guides them through the correct response framework.

| Course | Prompt to student | What AI does |
|---|---|---|
| **Incident Response: First 30 Minutes** | "Describe something that happened (or invent a scenario) — I'll coach you through the response" | Walks through STOP/DOCUMENT/REPORT for their specific case. What to stop doing, what to document (with specific questions), who to call and what to say. Adapts to incident type. |
| **Data Classification: Four Levels** | "Describe a file or dataset you work with — I'll help you classify it" | Asks clarifying questions (who has access? is there PII? is it under regulation?). Returns classification level (Public/Internal/Confidential/Restricted) with reasoning. |

#### 🔐 Strength check — "show me your pattern, I'll test it"

Student describes their approach (not actual credentials). AI evaluates and improves.

| Course | Prompt to student | What AI does |
|---|---|---|
| **Passwords & Passphrases** | "Describe your password pattern — don't type a real password, just the pattern (e.g. 'word + number + symbol')" | Estimates crack time for the pattern. Explains why it's strong or weak. Generates 3 passphrase alternatives following the course's method. Shows the math comparison. |

---

### Summary: AI Buddy coverage

| Course | Format | AI Block |
|---|---|---|
| Security Basics: Why One Setting Matters | — | No AI block (foundational, no grey-zone skill) |
| **Social Engineering: the Phone Call, the Door and the USB Stick** | 🎭 Role-play | AI plays social engineer, student responds |
| **Physical Security: Desks, Screens, Printers** | 📸 Image | Upload desk photo, AI spots risks |
| **Passwords & Passphrases** | 🔐 Strength check | Describe pattern, AI estimates crack time |
| **Phishing: Spot, Check, Report** | 📨 Text + 🎭 Role-play | Paste email for analysis, or BEC role-play |
| Laptop Security Settings | — | No AI block (checklist-based) |
| Phone Security Settings | — | No AI block (checklist-based) |
| **Social Media: What You're Really Sharing** | 📨 Text + 📸 Image | Paste post or upload photo for attacker-view analysis |
| **AI Tools: Safe Use at Work** | 📨 Text | Paste prompt, get billboard test + anonymized version |
| **Data Classification: Four Levels** | 🏋️ Coaching | Describe a file, AI classifies it with reasoning |
| **File Sharing: Links, Folders and Old Access** | 📨 Text | Describe sharing setup, AI checks appropriateness |
| **Incident Response: First 30 Minutes** | 🏋️ Coaching | Describe incident, AI walks through STOP/DOC/REPORT |

**9 out of 13 courses have AI blocks.** 4 don't need them (foundational or checklist-based).

**5 distinct formats:** text analysis, image analysis, role-play, coaching, strength check. No two consecutive courses use the same format — variety keeps engagement.

---

## Build status

Files are numbered by their catalogue number, not by the order they were built.
Format: all built items use the **scroll** engine — one continuous timeline of nodes,
each node gated by a spot (predict / quiz / experience / signature widget), followed by
a scene-2 checklist that assembles the learner's personal action plan.

| Catalogue # | Item | File | Status |
|---|---|---|---|
| Course 1 | Two-Step Login: Why a Password Alone Is Not Enough | `courses/01-security-basics.html` | Built as *How a Breach Unfolds*, ~6 min |
| Course 2 | Phone Scams at Work: When “IT” Calls You | `courses/02-social-engineering.html` | Rebuilt 30 Nov 2026 on the course 1 base, narrowed to the phone call, opens attacker-side. ~5 min |
| Course 3 | Your Desk and Screen: What Others Can Read and Photograph | `courses/03-physical-security.html` | Rebuilt 30 Nov 2026 on the course 1 base, narrowed to what can be read or photographed at a desk. ~5 min |
| Course 4 | Reused Passwords: How One Leak Opens Your Other Accounts | `courses/04-passwords-mfa.html` | Rebuilt 30 Nov 2026 as one board of accounts played three times; MFA moved to course 1. No narrator. ~5 min |
| Course 5 | MFA: The Second Step | — | **Dropped.** Course 4 covers passwords and the second step in one pass; splitting them would mean either removing MFA from Course 4 or repeating it. |
| Course 6 | Phishing Emails: Telling a Real Message From a Fake | `courses/06-the-447-email.html` | Rebuilt 1 Dec 2026 as an inbox of six emails, then reading an address, then the reader's own mail app. No narrator. ~6 min |
| Byte 1b | Security Tools Worth Knowing About | `bytes/01b-security-toolkit.html` | Built |
| Course 7 | Laptop Security: What a Lost Laptop Gives Away | `courses/07-laptop-security.html` | Rebuilt: found laptop, then yours, then three checks on the real laptop. ~6 min |
| Course 8 | Phone Security: What Your Apps Are Allowed to See | `courses/08-phone-security.html` | Rebuilt: scanner app with five permission requests, the microphone list, the reader's own phone. ~6 min |
| Course 9 | Fake Job Offers: What to Ask a Recruiter Before Opening a File | `courses/09-online-presence.html` | Rebuilt: branching chat with a recruiter (13 paths, all tested by `build/test-09-all-paths.py`), Edda with CoinsPaid, three requests. ~6 min |
| Course 10 | AI Tools at Work: What Is Safe to Paste | `courses/10-ai-tools.html` | Rebuilt: two messages to rewrite before sending (level 1 with the parts marked, level 2 with nothing marked), Edda with Samsung. The part about checking what the tool gives back was dropped. ~6 min |
| Course 11 | Handling Data: What Else Goes Out With Your Message | `courses/11-data-classification.html` | Rebuilt: a forwarded email seen as the recipient, then forwarded by the reader; the PSNI spreadsheet with a hidden sheet (real case, no narrator); a screenshot to crop. Two screens side by side on every page. ~6 min |
| Byte 2a | Who to Check With Before You Act | `bytes/02a-verification-card.html` | Built — adapts to org size; `ORG` block at the top lets a client pre-fill their own details |
| Byte 6b | Check Where a Link Really Goes | `bytes/06b-link-inspector.html` | Built |

Everything else in this catalogue is still to be produced.

### Opening variety

Courses should not all open with a true story — by the fifth one, learners anticipate the
scare and disengage. Openings rotate across: story, challenge / cold open, myth-buster,
self-audit, a single number, and "you are the attacker". No two consecutive courses in a
learning path use the same opening.

| Course | Opening used |
|---|---|
| 1 | Story — the $2.4B Change Healthcare breach |
| 2 | You are the attacker — pick the cheapest way in |
| 3 | Self-audit — look at the room you are in |
| 4 | Story — the domino effect |
| 6 | Challenge / cold open — two emails, pick the fake |
| 7 | A laptop found on a train: look inside to return it |
| 8 | A scanner app asks for five permissions before it scans one page |
| 9 | A recruiter writes with a good offer; the reader answers her |

### Length and optional depth

Courses target **~8 minutes at the base layer**, measured at 200 words per minute across body
text, feedback, widget explanations and checklist steps.

Detail that is genuinely useful but not needed to act on the material goes into a collapsed
`more` block inside a node — not a separate node, so the timeline and the progress bar stay
the same length either way. Two or three per course at most. The label states what is inside
("Why the login screen stops mattering") rather than inviting the reader onward, so it reads
as optional depth rather than a truncated base layer.

| Course | Base | With depth expanded |
|---|---|---|
| 1 | ~6 min | — |
| 2 | ~7 min | ~7.5 min |
| 3 | ~4 min | ~5 min |
| 4 | ~7 min | — |
| 6 | ~6 min | ~7 min |
