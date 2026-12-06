#!/usr/bin/env python3
"""Build christmas/index.html from playlists.json.

Checks every video id against YouTube's oEmbed endpoint first (a missing or
embed-blocked video fails the build), then writes a page with, for each
playlist, a one-tap 'Play all' link (YouTube's watch_videos temporary playlist)
and the individual tracks.

  python3 christmas/build_christmas.py [--no-check]
"""
import html, json, sys, urllib.request, urllib.error, os
here = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(here, "playlists.json")))
check = "--no-check" not in sys.argv
bad = []
if check:
    seen = {}
    for pl in data["playlists"]:
        for t in pl["tracks"]:
            v = t["v"]
            if v in seen: continue
            u = "https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v=" + v
            try:
                seen[v] = json.load(urllib.request.urlopen(u, timeout=20))["title"]
            except urllib.error.HTTPError as e:
                bad.append((v, e.code))
            except Exception as e:
                bad.append((v, str(e)))
    if bad:
        print("BAD videos:", bad); sys.exit(1)
    print("all", len(seen), "videos verified")

e = html.escape
parts = []
total_tracks = sum(len(p["tracks"]) for p in data["playlists"] if p["tracks"])
for pl in [x for x in data["playlists"] if x["tracks"]]:
    ids = ",".join(dict.fromkeys(t["v"] for t in pl["tracks"]))
    rows = []
    for i, t in enumerate(pl["tracks"], 1):
        who = (" &middot; " + e(t["who"])) if t.get("who") else ""
        rows.append(
          '<li><a class="trk" href="https://www.youtube.com/watch?v=%s"><span class="n">%d</span>'
          '<span class="tx"><b>%s</b> &mdash; %s<span class="who">%s</span>'
          '<span class="note">%s</span></span></a></li>'
          % (t["v"], i, e(t["composer"]), e(t["work"]), who, e(t["note"])))
    parts.append(
      '<section id="%s"><h2>%s</h2><p class="bl">%s</p>'
      '<p><a class="play" href="https://www.youtube.com/watch_videos?video_ids=%s">&#9654; Play all %d on YouTube</a></p>'
      '<ol>%s</ol></section>'
      % (e(pl["id"]), e(pl["title"]), e(pl["blurb"]), ids, len(pl["tracks"]), "".join(rows)))

page = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Christmas music, unexpected: playlists</title>
<style>
body{margin:0;background:#F4F1EA;color:#251C20;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;line-height:1.55;font-size:17px}
.wrap{max-width:720px;margin:0 auto}
header{background:#5E2233;color:#FBF7F0;padding:2.4rem 1.5rem 1.8rem;text-align:center}
header .k{color:#E4B95E;font-size:.75rem;letter-spacing:.22em;text-transform:uppercase;font-weight:700;margin:0 0 .5rem}
header h1{font-family:Georgia,serif;font-weight:400;font-size:2rem;margin:0 0 .5rem}
header p{color:#D7B9A6;margin:0}
main{padding:1.5rem 1.25rem 3rem}
.intro{background:#fff;border:1px solid #E3D8C8;border-left:4px solid #E4B95E;padding:1rem 1.2rem;margin:0 0 1.5rem;font-size:.95rem}
nav{margin:0 0 1.5rem;font-size:.95rem}
nav a{display:inline-block;margin:0 .6rem .4rem 0;color:#5E2233}
h2{font-family:Georgia,serif;font-weight:400;color:#5E2233;border-bottom:2px solid #E8DCCB;padding-bottom:.35rem;margin:2.2rem 0 .4rem}
.bl{color:#4A3B41;margin:.3rem 0 .9rem}
a.play{display:inline-block;background:#5E2233;color:#FBF7F0;text-decoration:none;font-weight:700;padding:.75rem 1.2rem;border-radius:8px}
ol{list-style:none;margin:1rem 0 0;padding:0}
li{margin:0 0 .5rem}
a.trk{display:flex;gap:.8rem;background:#fff;border:1px solid #E3D8C8;border-radius:8px;padding:.7rem .9rem;text-decoration:none;color:#251C20}
.n{color:#8A6B34;font-weight:700;min-width:1.4rem}
.who{color:#7A6A70;font-size:.88rem}
.note{display:block;color:#4A3B41;font-size:.92rem;margin-top:.15rem}
footer{color:#7A6A70;font-size:.85rem;margin-top:2.5rem}
</style></head><body><div class="wrap">
<header><p class="k">Music Weekly &middot; Christmas</p><h1>Christmas music, unexpected</h1>
<p>%(n)d pieces in %(p)d playlists &middot; updated %(u)s</p></header>
<main>
<div class="intro"><b>How to use this.</b> &ldquo;Play all&rdquo; opens the whole playlist in YouTube. It is a temporary playlist, so if YouTube offers a <i>Save playlist</i> button, tap it to keep it in your own library. Each track below also opens on its own. No opera, no atonal music, no minimalism and no film music: your list of exclusions still applies.</div>
<nav>%(nav)s</nav>
%(body)s
<footer>Every link was checked on the date above. The weekly Music Weekly issues up to Boxing Day pick from this theme and will add to it.</footer>
</main></div></body></html>
""" % {"n": total_tracks, "p": len([x for x in data["playlists"] if x["tracks"]]), "u": data["updated"],
       "nav": " ".join('<a href="#%s">%s</a>' % (e(p["id"]), e(p["title"])) for p in data["playlists"] if p["tracks"]),
       "body": "\n".join(parts)}
open(os.path.join(here, "index.html"), "w").write(page)
print("wrote", os.path.join(here, "index.html"), total_tracks, "tracks")
