# andrew-newsletters

Five weekly HTML newsletters, published to GitHub Pages and emailed by Google
Apps Script: **PDPT Watch** and **What's On** to Laura on Mondays, **Puzzle
Weekly** to Andrew on Fridays, **Music Weekly** to Andrew on Saturdays, and
**GitHub Weekly** (new picks of open-source projects, with a safety line for each)
to Andrew on Thursdays. GitHub Weekly's scope is `scope/github.md`; it reads
Andrew's whole-range interests note from his vault, and its routine starts at
04:20 UTC on Thursdays.

**Christmas 2026 (added 6.12.26):** Music Weekly runs in "Christmas mode" for the issues of
12, 19 and 26 December (a dated block at the top of `scope/music.md`; it expires itself). The
YouTube playlists live in `christmas/` (`playlists.json` is the data, `build_christmas.py`
verifies every video id and builds `christmas/index.html`, served at
`/andrew-newsletters/christmas/`).

## Two rules that break things silently

**1. The CSS is email-safe on purpose.** Every colour is hardcoded. There are no
CSS custom properties (`var(--x)`), no `@media` queries, and no gradients. Gmail
and Outlook strip all three, which flattens the design and can stop links
rendering as links. Do **not** "improve" the CSS by reintroducing them — the
page looking fine in a browser proves nothing about how it arrives in an inbox.

**2. `scope/*.md` is data, not prompt.** `scope/pdpt.md`, `scope/whatson.md`,
`scope/puzzles.md`, `scope/music.md` and `scope/github.md` define what each newsletter covers, including reader requests
Laura has made. They are what Andrew edits to steer the content. If a scope file
conflicts with a generation prompt, **the scope file wins.**

Also keep the `.feedback` block above each footer — that's how Laura asks for
scope changes.

## Who generates these

Since 10.8.26, **Claude cloud routines** (Mon 04:00 and 04:30 UTC, Fri 04:00 UTC,
Sat 04:00 UTC). They run in the cloud precisely because this laptop is asleep at
that hour — the previous local scheduled tasks never fired on time, and the
Apps Script emailer would send the *previous* week's issue. The local tasks
still exist but are disabled.

The emailers send **whatever is live on GitHub Pages at the moment they
fetch**. So generating a file without pushing it is a total failure, not a
partial one.

### When things actually happen — measured 7.9.26

The "07:00-08:00 Europe/London" this section used to claim for the emailers is
**wrong**, and it mattered: it made a real race look impossible.

**Publish times are solid** — median of the last four scheduled runs of each,
from git, in UTC:

| Newsletter | Routine starts | Lands | Takes |
|---|---|---|---|
| PDPT Watch | Mon 04:00 | **04:10-04:18** | 10-18 min |
| What's On | Mon 04:30 | **04:35-04:37** | 5-7 min |
| Puzzle Weekly | Fri 04:00 | **04:09-04:19** | 9-19 min |
| Music Weekly | Sat 04:00 | **04:14-04:17** | 14-17 min |

**The emailers fetch between 04:12:49 and 04:36:38 UTC.** That is bounded, not
guessed: on 7.9.26 PDPT (published 04:12:49) went out, and What's On
(published 04:36:38) was held back as stale, so the fetch happened between the
two.

**Trigger, read off the Apps Script UI 7.9.26 and then fixed.** The What's On
emailer lives in a standalone project called **Events Newsletter** at
script.google.com — the function is `sendWeeklyWhatsOn` (the *file* is named
`send-whatson-newsletter.gs`, the function is not). That project holds
**exactly one trigger**; PDPT Watch is a separate project with its own.

**The trigger times are in the project's timezone, shown as GMT+01:00 — not
UTC.** That is the fact everything turned on, and missing it is why this took
three weeks to explain.

| | Trigger window (BST) | = in UTC | What's On publishes | Result |
|---|---|---|---|---|
| Until 7.9.26 | 4am–5am | **03:00–04:00** | 04:36 | **always** before the publish |
| Fixed 7.9.26 | **7am–8am** | **06:00–07:00** | 04:36 | always after, 1h24m clear |

So it was never intermittent and never a coin toss: a 4am BST trigger could
not once have seen a fresh page. Every What's On send since that trigger was
set was either last week's issue (three times, before the guard) or a
hold-back (7.9.26, after it).

**7am–8am also survives the clocks going back** — the offset becomes
GMT+00:00 in winter, making the window 07:00–08:00 UTC, still hours clear.

**PDPT Watch is a separate project, and its trigger is 6am–7am** (read off
7.9.26). That is **05:00–06:00 UTC**, against a 04:10–04:18 publish — so it
has always fired after its own content landed, by at least 42 minutes. That
is why it has no history of stale sends while What's On has three: it was
never exposed, and What's On always was.

**All four, as they now stand:**

| Newsletter | Publishes (UTC) | Trigger (local) | = UTC | Margin |
|---|---|---|---|---|
| PDPT Watch | 04:10–04:18 | 6am–7am | 05:00–06:00 | ≥42 min |
| What's On | 04:35–04:37 | 7am–8am | 06:00–07:00 | ≥1h23m |
| Puzzle Weekly | 04:09–04:19 | *unread* | — | — |
| Music Weekly | 04:14–04:17 | *unread* | — | — |

⚠️ **Puzzle Weekly and Music Weekly triggers are still unread.** Both go to
Andrew rather than Laura, so a stale send is cheap — but the same guard is in
both, and if either is set before ~05:00 UTC it will start holding back
instead of sending. Worth reading off at some point.

**PDPT's 42 minutes is adequate but the thinnest of the two known.** Its
routine is the most variable of the four (10–18 minutes from a 04:00 start),
so a run that took much longer than usual would eat into it. Moving it to
7am–8am alongside What's On would make both comfortable and identical; not
urgent.

### The guard, and why it still matters

The `isThisWeeksIssue` guard in every `send-*.gs` was added 17.8.26, after
What's On had forwarded a stale issue to Laura **three times**. On 7.9.26 it
did its job properly: Laura got *no* What's On rather than last week's, and
Andrew got "held back, looked stale". **That is the guard working, not
failing** — and it is what turned an invisible wrong-send into a visible
symptom with enough evidence attached to finally diagnose the cause.

Now that the trigger is fixed the guard should never fire again. **Keep it
anyway.** It costs nothing, it is the only thing standing between a future
schedule change and Laura's inbox, and it has already paid for itself once.

**A lesson worth keeping, since it cost three weeks:** the 17.8.26 write-up
reasoned that both newsletters published "over an hour before the 7am send
window", concluded the race was impossible, and closed the failure mode
instead of the cause. Every step of that was sound except the premise — the
send window was never 7am, and nobody had read the trigger. **When a
conclusion depends on a time, a path or a schedule, go and look at it rather
than citing the documentation.** The documentation here was written by the
same people who were wrong.

## Network egress — READ THIS BEFORE RESEARCHING

**Status: WORKING as of 1.9.26** — fixed, after being blocked 26.8–1.9.26.

The fix was the **cloud environment's own "Network access" setting**, changed
from *Trusted* (package managers only) to *Full*. That is a different control
from claude.ai → Settings → Capabilities → Domain allowlist, which does **not**
govern routine sandboxes — setting that to "Allow all domains" on 28.8.26
changed nothing and cost a week of degraded issues. To change it: open the
routine → edit → click the environment name below the Instructions box → hover
it → settings icon → Network access. All the routines share one environment, so
one change covers them all.

Keep the probe below anyway. It is cheap, it catches a silent regression, and
during the outage the routines could not tell that their own output was
degraded.

This section is data, not prompt — same convention as `scope/*.md`. If the
block returns, edit this section and every routine changes behaviour at once.
Do not edit the routines' prompts for this.

### What each run must do

**Probe exactly once, before any research:**

```
WebFetch https://example.com   (prompt: "what does this page say")
```

- **Succeeds** → the expected result. Research normally, opening pages to
  verify facts. No need to comment on it.
- **`EGRESS_BLOCKED`** → the block has returned and this section is out of
  date. Say so prominently in your final summary, and treat the rest of the run
  as **degraded mode**. Do not call `WebFetch` again this run — not on another
  domain, not "just to check one". Every retry burns a minute of a
  deadline-bound run and fails identically; past runs wasted half their time
  this way.

**Not every fetch failure is an egress problem.** `www.bbc.co.uk` pages refuse
automated fetching and return *"Claude Code is unable to fetch"* — a different
error from `EGRESS_BLOCKED`, and true even when egress is perfectly healthy.
That is precisely why `scope/music.md` routes the radio section through the
`rms.api.bbc.co.uk` JSON endpoint via `curl`, which does work. Judge egress by
the `example.com` probe, not by a site that blocks bots.

### Degraded mode rules (WebSearch only)

WebSearch returns real titles, URLs and snippets. That is enough for an honest,
thinner issue — and not enough for anything more.

1. **State only what a snippet actually supports** — a name, a date, an
   organisation, a URL. Never extrapolate a claim a snippet merely gestures at,
   and never reconstruct a detail you would normally confirm by opening a page.
2. **Link only to URLs that appeared verbatim in a search result.** Never
   assemble a plausible-looking URL by hand.
3. **Fewer well-sourced items beat a full issue.** A section you can't source
   from snippets gets an honest "nothing solid this week" note, not padding.
4. **Never invent** a fact, date, price, time, rule or statistic. Fabrication is
   the real risk this block creates, and it is far worse than a short issue.
5. **Tell Andrew, not the reader.** Finish with a PushNotification saying the
   issue was built in degraded mode and which sections suffered. Tooling notes
   do not belong in the newsletter itself.

### Knock-on effects, if degraded mode is ever in force again

- **All four** — the 👍/🙂/👎 ratings-summary endpoint is fetched with WebFetch,
  so it is unreachable. Expected; proceed without rating data rather than
  retrying or treating it as a blocker.
- **Music Weekly** — the `rms.api.bbc.co.uk` Radio 3 schedule endpoint goes
  through the same proxy, so "On the radio" cannot be compiled. Declare it thin.
  **Never** reconstruct broadcasts, times or performers from memory — a wrong
  time wastes his evening.
- **Puzzle Weekly** — you cannot open a puzzle page to read its rules. Include a
  puzzle only when both its play link and its actual rule wording appear in
  search results. Never infer a variant's rules from its name, and never invent
  a difficulty rating.

## Publishing

Pushing to `main` is all that's needed; Pages serves it. Always verify the push
actually landed rather than assuming:

```
git fetch origin && git diff --quiet origin/main -- pdpt.html && echo PUBLISHED_OK
```

### `git push` on its own does not work here — measured 26.9.26

The routine sandbox checks the repo out in **detached HEAD**, and the local
`main` ref stays pinned at whatever commit the clone was made from. So a bare
`git push` (or `git push -u origin main`) tries to push that *stale* ref and is
rejected:

```
! [rejected]  main -> main (a pushed branch tip is behind its remote counterpart)
```

The commit itself is fine — it sits directly on top of `origin/main`, nothing to
merge. Only the ref being pushed is wrong. **Push `HEAD` explicitly:**

```
git push origin HEAD:main
```

This matters more than it looks. `git push` failing is loud if you read the
output and completely silent if you don't, and a run that commits without
pushing means the emailer re-sends **last week's** issue — the exact failure this
file keeps warning about. Do not assume the push worked: run the
`PUBLISHED_OK` check above, every time.

## Music Weekly, specifically

Since 10.10.26 the Music Weekly routine also clones Andrew's vault repo
`andrew-second-brain`, sparse-checked-out to **only** `Me/Identity/Music taste/`,
and reads his taste note there directly — he edits it in Obsidian and the next
issue follows. `scope/music.md` keeps a dated snapshot as a fallback only. The
vault reaches GitHub via `vault-tools/sync-second-brain.py` on the Mac (every
6 h + on wake); if the Mac is off for days, the note on GitHub lags.

Section 3, *New music*, features one 21st-century tonal composer a week;
`scope/music-new-composers.md` is the no-repeat list the routine appends to.

That file contains a **hard exclusion list** — no opera at all, no Wagner
(bar one or two overtures), no Berlioz, no Liszt, no Second Viennese School or
atonal music, no minimalism, no film music. Those exclusions are what stop the
newsletter being generic. Breaking one is worse than shipping a thin issue.

<!-- key-docs:start -->
## Key docs (read these before re-deriving anything)
**Topic:** Andrew's weekly newsletters (PDPT Watch, What's On, Puzzle Weekly, Music Weekly, GitHub Weekly).

**Vault:** Second Brain (`andrewlord311-sudo/andrew-second-brain`). In the cloud, attach it with `add_repo` if it isn't in the session.
- `Claude Projects/Newsletters and monitors/Newsletters/Music newsletter.md`
- `Claude Projects/Newsletters and monitors/Newsletters/GitHub newsletter - initial view.md`
- Cross-project map: `Claude Projects/Project Index.md`

The repo's `scope/*.md` files are canonical, not the vault.
<!-- key-docs:end -->
