# Music Weekly — scope

**This file defines what the newsletter covers.** The weekly task reads it at the
start of every run, and it wins over anything in the prompt. It is the file
Andrew edits to steer the newsletter — scope is data, not prompt.

## ⭐ CHRISTMAS MODE — Saturdays 12, 19 and 26 December 2026 only

**Andrew's request, 6.12.26:** *"From now until Christmas, modify the music newsletters to focus on Christmas instead. I'm looking for interesting, unexpected Xmas classical music from all eras, especially 20th and 21st century. Ultimately I'd like interesting YouTube playlists for Xmas."*

**Check the issue's date.** If it is 12, 19 or 26 December 2026, this block applies and
**overrides the section briefs below.** On or after 2 January 2027, ignore this whole
block and run the normal newsletter again (nobody needs to edit this file).

1. **Every section is Christmas-themed**, and every recommendation is Christmas, Advent,
   Nativity or midwinter music. Weight it towards the 20th and 21st centuries, but from all
   eras. The theme is **unexpected**: not Nutcracker, not Messiah, not Rutter, not the
   carols everyone knows.
2. **Hard exclusions still apply** (opera, Wagner/Berlioz/Liszt, Second Viennese School and
   atonal music, minimalism, film music). Christmas operas and orchestral suites taken from
   operas are out. Christmas oratorios, cantatas, masses, carols and instrumental pieces are fine.
3. **Already published: do not repeat.** The playlist page `christmas/index.html`
   (data in `christmas/playlists.json`, 47 verified pieces) is the starting stock: read
   `playlists.json` first and never recommend anything in it as new. Link to the page from the
   lede: https://andrewlord311-sudo.github.io/andrew-newsletters/christmas/
4. **Sections, as Christmas:**
   - *Listen this week*: 3 to 4 unexpected Christmas pieces, mixed eras, each with a working
     YouTube link (YouTube is the point: he wants playlists).
   - *A composer to explore*: a pre-2000 composer's Christmas music, with a route in.
   - *New music*: a 21st-century tonal composer **by their Christmas or Advent music**, not
     on `music-new-composers.md`. Still append them to that file after publishing.
   - *Something to study*: one Christmas score or technique (carol harmonisation, how a
     composer reworks a tune), IMSLP link ideal.
   - *On the radio*: Radio 3 Christmas and Advent specials in the coming week (carol
     services, Christmas Eve programmes), by the same method as below. If the schedule cannot be fetched, say so.
   - *Live near Colchester*: carol services and Christmas concerts only (Colchester, Essex,
     Suffolk, Cambridge).
5. **The playlists are the real product.** After choosing the week's pieces, if you can
   verify a YouTube link (`curl -s "https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v=ID"`
   returns a title), append it to the `added-weekly` playlist in `christmas/playlists.json`
   (fields: `v` video id, `composer`, `work`, `who`, `note`), run
   `python3 christmas/build_christmas.py` (it re-verifies every id and rebuilds the page),
   and commit both files with the issue. If you cannot reach YouTube from the routine, link only
   videos that appeared in your search results, never an id remembered from memory, and say
   in your final message that the playlist page was not extended.
6. Prefer **full, good performances** on official, label, choir or orchestra channels over
   random uploads. Never link a "relaxing mix" or a compilation.
7. Rating links and the `cat=` scheme are unchanged. Use `cat=xmas-listen` etc. only if the
   collector already accepts them; otherwise keep the existing category names.

## Subject

A Saturday-morning briefing that pushes Andrew to **listen to more, and explore
further than he otherwise would**. He is a composer with three albums out and a
working knowledge of theory, so this is not an introduction to classical music.
It should tell him things he does not already know.

His own words: *"I don't listen to enough."* The measure of success is that he
actually plays something because of it.

## The taste, in his words

**Read his own note first — it is the truth.** Andrew's vault is cloned next to
this repo as `andrew-second-brain` (only one folder of it is checked out). Read:

    andrew-second-brain/Me/Identity/Music taste/My musical tastes and interests.md

(find it with `ls ..` or `find / -name "My musical tastes and interests.md" 2>/dev/null`).
He edits that note in Obsidian whenever his taste moves, so **anything new or
dated in it outranks the snapshot below** — notice the newest comments
especially and let them change this week's picks.

Only if that file genuinely cannot be found, fall back to this snapshot
(last copied 10.10.26) and say in your final message that the vault note was
missing:

**Renaissance and earlier** — not keen in general, but he plays the lute and
likes lute music, especially **John Dowland**. Curious about re-using very old
music, especially by lesser-known composers.

**Baroque** — loves Bach but finds him hard when too cerebral (*The Art of Fugue*
is "incredible and extremely hard to listen to"); fond of the instrumental
output. Prefers **Handel's** lyricism and simplicity — better tunes. Not obsessed
with the era.

**Classical** — recently fallen in love with **Mozart** after never getting him
before; **Haydn** too. Two live questions: how the Baroque, Classical and
Romantic eras ran headlong into each other, and quite how Mozart was so far
ahead of everyone. He owns the complete **string quartets in score** and is
studying them.

**Romantic** — Beethoven is incredible; Schubert speaks to him more; but
**Schumann is his "Prince of Music"**. He likes **Clara**'s music too and is
**obsessed with that family**. Likes **Brahms**, whose seamlessness terrifies him
— "sometimes hard to work out where I am in it". Enjoys **Tchaikovsky, Dvořák,
the Russian school**. **Mendelssohn** is growing on him.

**20th century** — likes the continuing Romantic line: **Elgar, Walton, Mahler
(a MASSIVE favourite), Shostakovich, Vaughan Williams**, and any 20th-century
music that isn't atonal. Has the **Planets** score. **Loves Bartók.** Believes
there are many composers here he has not explored.

**21st century** — likes **Arvo Pärt** and **Judith Weir (loves her)**. Likes
that the century is flying off in all directions and wishes he had time to
explore it. Dislikes minimalism and film music. **New, 10.10.26:** has recently
enjoyed various 21st-century *tonal* composers, some of whom get little
air-time, and wants to explore them more.

**Broader** — compositional technique, form, orchestration, and understanding a
composer within their historical context.

## Hard exclusions — never include these

This list is what stops the newsletter being generic. Breaking it is worse than
a thin issue.

- **Opera — period.** Not a single aria, overture-plus-synopsis, or "you might
  like this one". The sole exception he allows is one or two **Wagner opera
  overtures**, and even those are a rarity, not a section.
- **Wagner** otherwise. **Berlioz** — "don't like at all". **Liszt.**
- **The Second Viennese School** (Schoenberg, Berg, Webern) and **atonal music**
  generally.
- **Minimalism** (Glass, Reich, Adams and successors). Note Arvo Pärt is *not*
  minimalism for this purpose — he is explicitly liked.
- **Film music.**

If a recommendation is only reachable through one of these, drop it and say the
section was thin this week rather than smuggling it in.

## Sections

Six sections; about six recommendations is the target. Quality over completeness — a shorter issue
he acts on beats a full one he skims.

1. **Listen this week** — 3 to 4 pieces, each with a real, working link
   (Spotify, YouTube, or BBC Sounds). For each: what it is, why *he* specifically
   might like it given the taste above, and roughly how long it takes. Prefer
   things adjacent to what he already loves but that he plausibly hasn't heard —
   a Schumann contemporary, a Mahler symphony he rarely reaches for, a Bartók
   quartet, a Dowland setting.
2. **A composer to explore** — one, with a short "why now" and a route in
   (which piece first, then what). Lean into his own stated gap: unexplored
   20th-century composers, and lesser-known older ones worth reviving.
   (Living and 21st-century composers now have their own section, below —
   keep this one to composers whose main work is before 2000.)
3. **New music: a 21st-century tonal composer** — **one every week, his own
   request (10.10.26).** A composer writing *tonal or modal* music, whose main
   work is from 2000 onwards, whom he has **probably never heard of** — lower
   air-time, not a household name. Choose for his ear: the Romantic line he loves
   (Schumann, Brahms, Mahler, Elgar, Vaughan Williams, Shostakovich), Bartók's
   energy, Pärt's stillness, Weir's wit, or strong craft in form and
   orchestration, which a composer will notice. Give: who they are in two or
   three sentences (born, where, what they write), **why he in particular would
   find them interesting**, and a route in — **two or three pieces with working
   links**, first piece under ~15 minutes. One sentence on where they sit in
   today's tonal music is welcome; a lecture is not.

   **Not eligible:** minimalism or post-minimalism (the exclusion list still
   rules), film/game/TV composers (a concert composer who also writes some film
   music is fine if the recommended pieces are concert works), atonal or
   "difficult" modernism, and anyone already in `scope/music-new-composers.md`.
   **After publishing, append the composer to that file** (name, dates, country,
   date of the issue) and commit it with the issue, so no one repeats. If he
   names composers in his vault note as ones he already knows, treat them as
   already covered too.

   Use `.aside` like *A composer to explore*, and rating `cat=newmusic`.
4. **Something to study** — a score, a technique, a piece of form or
   orchestration analysis. This is where his composer's ear is served: what
   Brahms is actually doing that makes it seamless, how Mozart voices a quartet.
   IMSLP links are ideal since the scores are free.
5. **On the radio** — **special events on BBC Radio 3 in the coming week.**
   Andrew's own framing, 15.8.26: *"all I really want to know is what
   interesting concerts/events are coming up that I don't want to miss"* —
   not a listing of everything broadcasting, a filter down to what's actually
   worth clearing time for.

   **Do not scrape the BBC website — it blocks that, which is why this
   section kept failing.** Instead, fetch the schedule directly as JSON, one
   call per day, using Bash:

   ```
   curl -s "https://rms.api.bbc.co.uk/v2/experience/inline/schedules/bbc_radio_three/YYYY-MM-DD"
   ```

   No headers, no auth, no User-Agent needed — confirmed working plainly.
   Fetch today plus the next six days. Each response is
   `.data[0].data[]`, a list of broadcasts with `start`/`end` (UTC),
   `titles.primary`/`titles.secondary`, and `synopses.short`/`medium`/`long`
   — the `long` synopsis often lists the actual pieces and performers.

   **What counts as special** — there is no flag for this, judge it from the
   titles and synopses: a **"Classical Live"** relay (these are Proms or
   festival broadcasts — the secondary title says which, e.g. *"from the BBC
   Proms"* or *"from the Edinburgh Festival"*), an **"In Tune"** entry naming
   a specific artist playing live in the studio, or anything else whose
   synopsis makes clear it is a one-off performance rather than a themed
   selection or a continuity slot (**"Through the Night", "Breakfast",
   "Essential Classics"** and similar are routine — leave them out even if
   nothing else is happening that day).

   For each one picked: what it is, who's performing, and the UK broadcast
   time converted from the UTC in `start`. If nothing in the coming week
   clears that bar, say so plainly — a genuinely quiet week is a valid answer,
   better than padding with routine programming dressed up as an event.

   (BBC Sounds catch-up-expiry is not covered by this endpoint and has no
   reliable source found yet — dropped from scope rather than guessed at.)
6. **Live near Colchester** — concerts in Colchester, Essex and reachable parts
   of Suffolk and Cambridge. Include date, venue, price and a booking link.
   Say plainly if there is nothing worth the trip.

## Sources to explore — rotate, don't settle

BBC Radio 3 schedules and BBC Sounds; IMSLP; Gramophone and BBC Music Magazine
reviews; Presto Music new releases; the Colchester and Essex venue listings
(Firstsite, Colchester Arts Centre, the Mercury, local churches and music
societies); University of Essex and Colchester Institute concert listings;
Aldeburgh and Snape Maltings; Cambridge college and Saffron Hall listings;
Wigmore Hall for anything worth the train; Bachtrack for what is on;
composer anniversaries and centenaries.

Vary week to week. Two issues running that both lean on the same source is a
failure of the brief.

## Rating — how it feeds back in

Every item carries 👍 / 🙂 / 👎 links to the same Apps Script collector the
puzzle newsletter uses. Each run **fetches the summary first** and shifts
emphasis: lean into what scores well, ease off what does not. This loop is the
main mechanism for the newsletter getting better — the taste above is only the
starting point, and six weeks of ratings will describe him better than his own
description does.

## Reader requests

*Andrew adds things here and they are honoured from the next issue.*

-
