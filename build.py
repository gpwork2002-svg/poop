#!/usr/bin/env python3
"""Builds the static site into site/ from content/.

Run: python3 build.py
Pages use relative links so the site works from any folder or host.
Photo series and plates live in content/photographs.json; edit that, then rebuild.
"""
import json, html, os, shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")
DATA = json.load(open(os.path.join(ROOT, "content", "photographs.json"), encoding="utf-8"))
SERIES = DATA["series"]
LIB = json.load(open(os.path.join(ROOT, "content", "library.json"), encoding="utf-8"))
COLS = LIB["collections"]
FEAT = json.load(open(os.path.join(ROOT, "content", "featured.json"), encoding="utf-8"))["photos"]
OPENED = "2026-12-20"   # the odometer counts days since this date
UPDATED = "12/21/2026"
E = html.escape

NAV = [("Home", ""), ("Photographs", "photographs/"), ("Papers", "papers/"),
       ("Archive &amp; Chacruna", "archive/"), ("Commissions", "commissions/"), ("Field Notes", "field-notes/"),
       ("About Me", "about/"), ("My CV", "cv/"), ("Guestbook", "guestbook/"), ("Links", "links/"),
       ("Contact", "contact/")]

TICKER = ("*** Now: digitizing the Terence McKenna Archive *** January 2027: joining the Chacruna Institute video and media team "
          "*** In the darkroom: new wet plates this winter *** Say hello in the guestbook ***")


def page(path, title, body, active=None, ticker=TICKER, desc=None):
    depth = path.count("/")
    r = "../" * depth
    nav = "".join(
        f'<a class="btn" href="{r}{h}"{" aria-current=\"page\"" if n == active else ""}>{n}</a>' for n, h in NAV)
    full_title = "The Vaults of Gabriel Azzolini Paiva" if title is None else f"{title} | Gabriel Azzolini Paiva"
    d = desc or "Gabriel Azzolini Paiva: photographer, researcher and archivist in the San Francisco Bay Area, working on the history and culture of psychedelics."
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(full_title)}</title>
<meta name="description" content="{E(d)}">
<link rel="stylesheet" href="{r}style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="wrap"><div class="pg">
<header class="top"><a href="{r}"><p class="title">The Vaults of<br>Gabriel Azzolini Paiva</p></a>
<p>Photographs ~ Papers ~ The Archive ~ Est. 2026</p></header>
<div class="mq" aria-hidden="true"><span>{E(ticker)}</span></div>
<div class="cols">
<aside class="side"><h2>~ NAVIGATE ~</h2><nav aria-label="Main">{nav}</nav>
<div class="ctr">The vaults have been open<br><span class="odo" id="odo" data-since="{OPENED}">0001</span><small>days</small></div>
</aside>
<main id="main">{body}
<p class="foot"><a href="{r}guestbook/">Sign my Guestbook</a> | <a href="{r}contact/">Contact</a> | <a href="https://www.instagram.com/thegabrielpaiva/">Instagram</a><br>
<span>Last updated {UPDATED} · gabrielazzolinipaiva.com</span></p>
</main></div></div></div>
<script src="{r}site.js"></script>
</body>
</html>
"""
    dest = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "w", encoding="utf-8").write(doc)
    return r


def img(r, key, size=500):
    return f"{r}img/{key}-{size}.jpg"


def rel(path):
    return "../" * path.count("/")


def series_line(s):
    bits = [b for b in (s["years"], s["medium"]) if b]
    return ". ".join(b.rstrip(".") for b in bits) + ("." if bits else "")


def plate_label(s, i):
    return f"{s['name']} No. {i}"


# ---------------- home ----------------
def home():
    r = ""
    first = [("fury", 0), ("veil", 0), ("miasma", 0), ("tintype-portraits", 0)]
    byslug = {s["slug"]: s for s in SERIES}
    th = "".join(
        f'<a href="photographs/{sl}/1.html"><img class="th" src="{img(r, byslug[sl]["plates"][i]["img"])}" alt="{E(byslug[sl]["plates"][i]["alt"])}" loading="lazy"></a>'
        for sl, i in first)
    body = f"""<div class="welcome"><div><img class="bev" src="img/oscitation-1-500.jpg" alt="Tintype portrait of a person with long fair hair, mid-yawn"><p class="cap">Oscitation, 2024</p></div>
<div><h1>Welcome to my homepage!</h1>
<p><b>Gabriel Azzolini Paiva</b> is a photographer, researcher, and archivist based in the San Francisco Bay Area, where he grew up. His work centers on the history and culture of psychedelics, and on keeping that history alive as the field changes.</p>
<p>He digitizes Terence McKenna's journals, letters and photographs at the <a href="archive/">Terence McKenna Archive</a>, joins the Chacruna Institute's video and media team in January 2027, and has spent ten years in wet plate collodion, kallitype and large-format film. <a href="about/">Read more &gt;&gt;</a></p></div></div>
<hr class="hr">
<h2>Where I am now</h2>
<div class="now">
<a class="nowbox bev" href="archive/"><b>Terence McKenna Archive</b><span>Photography &amp; Digitization Intern, Lux Natura, San Francisco. Since December 2025.</span><span>Digitizing journals, letters, photographs and manuscripts from 1965 to 1999 for preservation and research.</span><em>Visit the archive room &gt;&gt;</em></a>
<a class="nowbox bev" href="https://chacruna.net/"><b>Chacruna Institute</b><span>Video and Media Support Intern, starting the week of January 18, 2027.</span><span>Joining the video and media team at the Chacruna Institute for Psychedelic Plant Medicines.</span><em>chacruna.net &gt;&gt;</em></a>
</div>
<hr class="hr">
<h2>What's New?</h2>
<ul class="news">
<li><b>12/2026</b> The Vaults are open! Photographs, papers and my CV.</li>
<li><b>01/2027</b> Joining the <a href="https://chacruna.net/">Chacruna Institute</a> video and media team.</li>
<li><b>2026</b> <a href="papers/">Communication as Catalyst</a>, my senior thesis on psilocybin therapy.</li>
<li><b>2024</b> <i>Entheogen</i>, solo show at the Martin Wong Gallery, SF State.</li>
<li><b>2024</b> <a href="papers/#writing">The Modern Alchemist</a>, on wet plate, for <i>Tools of Time</i>.</li>
</ul>
<hr class="hr">
<h2>The Photograph Vault</h2>
<p class="small">{len(SERIES)} series so far. <a href="photographs/">Enter the vault &gt;&gt;</a></p>
<div class="thumbs">{th}</div>
<div class="uc"><div><b>UNDER CONSTRUCTION:</b> the McKenna Archive room opens once the Archive gives the OK.</div></div>
<hr class="hr">
<div class="ring bev">This site is a member of the <b>Psychedelic History Webring</b> (coming soon)
<div class="row"><span class="btn">&lt;&lt; Prev</span><span class="btn">Random</span><a class="btn" href="links/">List Sites</a><span class="btn">Next &gt;&gt;</span></div></div>"""
    page("index.html", None, body, active="Home")


# ---------------- photographs ----------------
def photographs():
    p = "photographs/index.html"
    r = rel(p)
    jump = " | ".join(f'<a href="{s["slug"]}/">{E(s["name"])}</a>' for s in SERIES)
    rows = ""
    for s in SERIES:
        strip = "".join(
            f'<a href="{s["slug"]}/{i}.html"><img src="{img(r, pl["img"])}" alt="{E(pl["alt"])}" loading="lazy"></a>'
            for i, pl in enumerate(s["plates"][:5], 1))
        n = len(s["plates"])
        rows += (f'<tr><td class="nm"><a href="{s["slug"]}/">{E(s["name"])}</a><br>'
                 f'<span class="small">{E(series_line(s))}</span><br><span class="note">{n} plate{"s" if n != 1 else ""}</span></td>'
                 f'<td><div class="strip">{strip}<a class="small" href="{s["slug"]}/">enter &gt;&gt;</a></div></td></tr>')
    wall = "".join(
        f'<a href="featured/{n}.html"><img src="{feat_src(r, ref)}" alt="{E(feat_alt(ref))}" loading="lazy"></a>'
        for n, ref in enumerate(FEAT, 1))
    body = f"""<p class="crumb">You are here: <a href="{r}">Home</a> &gt; <b>Photographs</b></p>
<h1>The Photograph Vault</h1>
<p>A hand-picked wall up top. Below it, every series and collection, {sum(len(s["plates"]) for s in SERIES) + sum(len(c["items"]) for c in COLS)} photographs in all.</p>
<h2>Featured</h2>
<div class="wall">{wall}</div>
<hr class="hr">
<h2>Series</h2>
<p class="small">Jump to: {jump}</p>
<table class="ser bev">{rows}</table>
<hr class="hr">
<h2>More collections</h2>
<p>Everything else from the darkroom and the camera bag. <a href="library/">See them all on one page &gt;&gt;</a></p>
{lib_table(r, "library/")}"""
    page(p, "Photographs", body, active="Photographs",
         ticker="*** The Photograph Vault: click a series, then a plate ***")
    for k, s in enumerate(SERIES):
        series_page(s, k)
        for i in range(1, len(s["plates"]) + 1):
            plate_page(s, i)
    library()
    for n in range(1, len(FEAT) + 1):
        feat_page(n)


def feat_find(ref):
    for s in SERIES:
        if s["slug"] == ref[0]:
            return "s", s, s["plates"][ref[1] - 1]
    for c in COLS:
        if c["slug"] == ref[0]:
            return "c", c, c["items"][ref[1] - 1]
    raise KeyError(ref)


def feat_src(r, ref, big=False):
    kind, g, it = feat_find(ref)
    if kind == "s":
        return img(r, it["img"], 1000 if big else 500)
    return lth(r, it, "full" if big else "thumb")


def feat_alt(ref):
    kind, g, it = feat_find(ref)
    return it["alt"] if kind == "s" else lib_alt(g, ref[1])


def feat_name(ref):
    kind, g, it = feat_find(ref)
    return plate_label(g, ref[1]) if kind == "s" else f'{g["name"]} No. {ref[1]}'


def feat_link(r, ref):
    kind, g, it = feat_find(ref)
    base = f'{r}photographs/' + ("" if kind == "s" else "library/")
    return f'{base}{g["slug"]}/', g["name"], f'{base}{g["slug"]}/{ref[1]}.html'


def feat_page(i):
    p = f"photographs/featured/{i}.html"
    r = rel(p)
    n = len(FEAT)
    ref = FEAT[i - 1]
    pv, nx = (n if i == 1 else i - 1), (1 if i == n else i + 1)
    gurl, gname, purl = feat_link(r, ref)
    film = "".join(
        f'<a href="{j}.html"{" aria-current=\"true\"" if j == i else ""}><img src="{feat_src(r, q)}" alt="{E(feat_alt(q))}" loading="lazy"></a>'
        for j, q in enumerate(FEAT, 1))
    body = f"""<p class="crumb">You are here: <a href="{r}">Home</a> &gt; <a href="../">Photographs</a> &gt; <b>Featured {i}</b></p>
<div class="pnav"><a class="btn" id="prev" href="{pv}.html">&lt;&lt; Prev</a><span>Featured <b>{i}</b> of {n}</span><a class="btn" href="../">Back to the vault</a><a class="btn" id="next" href="{nx}.html">Next &gt;&gt;</a></div>
<div class="stage bev"><img src="{feat_src(r, ref, True)}" alt="{E(feat_alt(ref))}"></div>
<table class="meta bev">
<tr><th>Photograph</th><td>{E(feat_name(ref))}</td></tr>
<tr><th>From</th><td><a href="{gurl}">{E(gname)}</a> &nbsp;<span class="small">(<a href="{purl}">see it in its series</a>)</span></td></tr></table>
<hr class="hr">
<h2>More featured</h2>
<div class="film">{film}</div>
<p class="note" style="margin-top:8px">Tip: the left and right arrow keys move between photographs.</p>"""
    page(p, feat_name(ref), body, active="Photographs", ticker=f"*** Featured · {i} of {n} ***")


# ---------------- the full library ----------------
def lth(r, it, size="thumb"):
    return f'{r}img/lib/{size}/{it["id"]}.jpg'


def lib_alt(c, i):
    return f'{c["name"]}, photograph {i}'


def lib_table(r, base):
    rows = ""
    for c in COLS:
        n = len(c["items"])
        strip = "".join(f'<a href="{base}{c["slug"]}/{i}.html"><img src="{lth(r, it)}" alt="{E(lib_alt(c, i))}" loading="lazy"></a>'
                        for i, it in enumerate(c["items"][:5], 1))
        rows += (f'<tr><td class="nm"><a href="{base}{c["slug"]}/">{E(c["name"])}</a><br><span class="note">{n} photograph{"s" if n != 1 else ""}</span></td>'
                 f'<td><div class="strip">{strip}<a class="small" href="{base}{c["slug"]}/">enter &gt;&gt;</a></div></td></tr>')
    return f'<table class="ser bev">{rows}</table>'


def library():
    p = "photographs/library/index.html"
    r = rel(p)
    total = sum(len(c["items"]) for c in COLS)
    jump = " | ".join(f'<a href="{c["slug"]}/">{E(c["name"])}</a>' for c in COLS)
    body = f"""<p class="crumb">You are here: <a href="{r}">Home</a> &gt; <a href="../">Photographs</a> &gt; <b>The full library</b></p>
<h1>The Full Library</h1>
<p>{total} photographs in {len(COLS)} collections. For the finished series, go back to the <a href="../">featured series</a>.</p>
<p class="small">Jump to: {jump}</p>
{lib_table(r, "")}"""
    page(p, "The full library", body, active="Photographs",
         ticker=f"*** The full library: {total} photographs ***")
    for k, c in enumerate(COLS):
        lib_col(c, k)
        for i in range(1, len(c["items"]) + 1):
            lib_plate(c, i)


def lib_col(c, k):
    p = f"photographs/library/{c['slug']}/index.html"
    r = rel(p)
    th = "".join(f'<a href="{i}.html"><img class="th" src="{lth(r, it)}" alt="{E(lib_alt(c, i))}" loading="lazy"></a>'
                 for i, it in enumerate(c["items"], 1))
    nxt = COLS[(k + 1) % len(COLS)]
    body = f"""<p class="crumb">You are here: <a href="{r}">Home</a> &gt; <a href="../../">Photographs</a> &gt; <a href="../">Library</a> &gt; <b>{E(c["name"])}</b></p>
<h1>{E(c["name"])}</h1>
<p class="note">{len(c["items"])} photographs</p>
<div class="thumbs">{th}</div>
<p class="small" style="margin-top:14px"><a href="../">&lt;&lt; All collections</a> &nbsp;|&nbsp; Next: <a href="../{nxt["slug"]}/">{E(nxt["name"])} &gt;&gt;</a></p>"""
    page(p, c["name"], body, active="Photographs", ticker=f"*** {c['name']}: click any photograph to see it large ***")


def lib_plate(c, i):
    p = f"photographs/library/{c['slug']}/{i}.html"
    r = rel(p)
    items = c["items"]
    n = len(items)
    it = items[i - 1]
    pv, nx = (n if i == 1 else i - 1), (1 if i == n else i + 1)
    lo = max(1, min(i - 6, n - 12))
    film = "".join(
        f'<a href="{j}.html"{" aria-current=\"true\"" if j == i else ""}><img src="{lth(r, items[j-1])}" alt="{E(lib_alt(c, j))}" loading="lazy"></a>'
        for j in range(lo, min(n, lo + 12) + 1))
    body = f"""<p class="crumb">You are here: <a href="{r}">Home</a> &gt; <a href="../../">Photographs</a> &gt; <a href="../">Library</a> &gt; <a href="./">{E(c["name"])}</a> &gt; <b>No. {i}</b></p>
<div class="pnav"><a class="btn" id="prev" href="{pv}.html">&lt;&lt; Prev</a><span><b>{i}</b> of {n}</span><a class="btn" href="./">Back to collection</a><a class="btn" id="next" href="{nx}.html">Next &gt;&gt;</a></div>
<div class="stage bev"><img src="{lth(r, it, "full")}" alt="{E(lib_alt(c, i))}"></div>
<table class="meta bev">
<tr><th>Photograph</th><td>{E(c["name"])} No. {i}</td></tr>
<tr><th>Collection</th><td><a href="./">{E(c["name"])}</a></td></tr></table>
<hr class="hr">
<div class="film">{film}</div>
<p class="note" style="margin-top:8px">Tip: the left and right arrow keys move between photographs.</p>"""
    page(p, f'{c["name"]} No. {i}', body, active="Photographs", ticker=f"*** {c['name']} · {i} of {n} ***")


def series_bar(s, r):
    return " | ".join(
        f'<b>{E(x["name"])}</b>' if x is s else f'<a href="{r}photographs/{x["slug"]}/">{E(x["name"])}</a>'
        for x in SERIES)


def series_page(s, k):
    p = f"photographs/{s['slug']}/index.html"
    r = rel(p)
    th = "".join(
        f'<a href="{i}.html"><img class="th" src="{img(r, pl["img"])}" alt="{E(pl["alt"])}" loading="lazy"></a>'
        for i, pl in enumerate(s["plates"], 1))
    nxt = SERIES[(k + 1) % len(SERIES)]
    body = f"""<p class="crumb">You are here: <a href="{r}">Home</a> &gt; <a href="../">Photographs</a> &gt; <b>{E(s["name"])}</b></p>
<p class="small">Series: {series_bar(s, r)}</p>
<h1>{E(s["name"])}</h1>
<p>{E(series_line(s))}</p>
<div class="thumbs">{th}</div>
<p class="small" style="margin-top:14px"><a href="../">&lt;&lt; All series</a> &nbsp;|&nbsp; Next series: <a href="../{nxt["slug"]}/">{E(nxt["name"])} &gt;&gt;</a></p>"""
    page(p, s["name"], body, active="Photographs",
         ticker=f"*** {s['name']}: click any plate to see it large ***")


def plate_page(s, i):
    p = f"photographs/{s['slug']}/{i}.html"
    r = rel(p)
    n = len(s["plates"])
    pl = s["plates"][i - 1]
    pv, nx = (n if i == 1 else i - 1), (1 if i == n else i + 1)
    film = "".join(
        f'<a href="{j}.html"{" aria-current=\"true\"" if j == i else ""}><img src="{img(r, q["img"])}" alt="{E(q["alt"])}" loading="lazy"></a>'
        for j, q in enumerate(s["plates"], 1))
    navrow = (f'<div class="pnav"><a class="btn" id="prev" href="{pv}.html">&lt;&lt; Prev</a><span>Plate <b>{i}</b> of {n}</span>'
              f'<a class="btn" href="./">Back to series</a><a class="btn" id="next" href="{nx}.html">Next &gt;&gt;</a></div>') if n > 1 else \
             '<div class="pnav"><span>Plate <b>1</b> of 1</span><a class="btn" href="./">Back to series</a></div>'
    body = f"""<p class="crumb">You are here: <a href="{r}">Home</a> &gt; <a href="../">Photographs</a> &gt; <a href="./">{E(s["name"])}</a> &gt; <b>Plate {i}</b></p>
<p class="small">Series: {series_bar(s, r)}</p>
{navrow}
<div class="stage bev"><img src="{img(r, pl["img"], 1000)}" alt="{E(pl["alt"])}"></div>
<table class="meta bev">
<tr><th>Plate</th><td>{E(plate_label(s, i))}</td></tr>
<tr><th>Series</th><td><a href="./">{E(s["name"])}</a></td></tr>
<tr><th>Details</th><td>{E(series_line(s)) or "To come."}</td></tr>
<tr><th>Shows</th><td>{E(pl["alt"])}</td></tr></table>
<hr class="hr">
<h2>More from {E(s["name"])}</h2>
<div class="film">{film}</div>
<p class="note" style="margin-top:8px">Tip: the left and right arrow keys move between plates.</p>"""
    page(p, plate_label(s, i), body, active="Photographs",
         ticker=f"*** {s['name']} · plate {i} of {n} ***")


# ---------------- simple pages ----------------
def papers():
    body = """<p class="crumb">You are here: <a href="../">Home</a> &gt; <b>Papers</b></p>
<h1>Papers &amp; Writing</h1>
<p>Research on the history and culture of psychedelics, psilocybin-assisted therapy and the communication around it, pharmacology, and California policy. Papers completed at the California Institute of Integral Studies, 2025 to 2026.</p>
<div class="cv">
<h2>Senior thesis</h2>
<p><b>Communication as Catalyst: Exploring the Role of Motivational Interviewing and Integration in Psilocybin-Assisted Therapy for Treatment-Resistant Depression</b> <span class="when">2026 · critical narrative review, 16,000 words · advised by Dr. Anne Huffman</span></p>
<p>Proposes motivational interviewing as a communication framework that spans the preparation, dosing and integration phases of psilocybin-assisted therapy.</p>
<h2>Salvia divinorum and salvinorin A</h2>
<ul>
<li><b>The Speed of Fear: Pharmacokinetics and Ritual Scaffolding in the Salvia Experience.</b> <span class="when">Neuroscience of Psychedelics, December 2025</span></li>
<li><b>Divergent Experiences of Salvinorin A: A Literature Review of Pharmacology, Set, and Setting.</b> <span class="when">October 2025</span></li>
<li><b>Salvia divinorum and the Buccal Route of Administration.</b> <span class="when">Psychopharmacology, Spring 2026</span></li>
</ul>
<h2>Consciousness science and psychopharmacology</h2>
<ul>
<li><b>The Five-Minute Problem: Extended-State DMT as an Instrument for Consciousness Science.</b> <span class="when">Consciousness and the Brain, July 2026</span></li>
<li><b>Structure–Activity Relationships of Novel Substituted Tryptamines.</b> <span class="when">Psychopharmacology, 2026</span></li>
<li><b>Fractal Self-Similarity: Hermeticism, Mathematics, and Psychedelic Vision.</b> <span class="when">Sacred Geometry, 2026</span></li>
</ul>
<h2>Policy, ethics and structural critique</h2>
<ul>
<li><b>Toward a Framework for Responsible Psychedelic Policy in California: Distinguishing Genuine Practice from Commodified Exploitation.</b> <span class="when">April 2026</span></li>
<li><b>Responsibility Over Access: Structural Risks in the Western Integration of Psychedelic Therapies.</b> <span class="when">December 2025</span></li>
</ul>
<h2>Clinical and transpersonal</h2>
<ul>
<li><b>Targeting DMN Rigidity in the Treatment of Parentification: A Psilocybin Therapy Case Formulation.</b> <span class="when">December 2025</span></li>
<li><b>A Container of Grief: Meditation, After-Death Communication, and the Transpersonal Self.</b> <span class="when">April 2026</span></li>
<li><b>Breaking the Concrete: An Archetypal Analysis of Shadow and Growth.</b> <span class="when">December 2025</span></li>
</ul>
<h2 id="writing">Published writing</h2>
<ul>
<li><b>The Modern Alchemist: Reviving the Art of Wet Plate Photography.</b> <span class="when">Author and photographer, Tools of Time, Camera West, 2024</span></li>
<li><b>The Modern Alchemist: Kallitypes, Iron, Silver, and Sun.</b> <span class="when">Author and photographer, Tools of Time, Camera West, 2024</span></li>
</ul>
<p class="note">Full texts by request for now. Reading copies will be added here.</p>
</div>"""
    page("papers/index.html", "Papers", body, active="Papers")


def archive():
    body = """<p class="crumb">You are here: <a href="../">Home</a> &gt; <b>McKenna Archive</b></p>
<h1>Archive &amp; Media Work</h1>
<h2>The Terence McKenna Archive</h2>
<p><b>Photography &amp; Digitization Intern</b>, Lux Natura, San Francisco. December 2025 to now. Supervised by Klea McKenna.</p>
<p>I digitize fragile primary-source material from 1965 to 1999: journals, correspondence, vintage photographic prints and manuscripts. Each piece becomes an uncompressed preservation master and an access copy, so it can be kept and studied for years to come.</p>
<p>The work also covers careful handling, file structure, descriptive metadata and quality control, plus reconciling a donor accession against the master inventory and auditing the 458-item audio catalogue.</p>
<div class="uc"><div><b>UNDER CONSTRUCTION:</b> images from the archive will appear here only with the Archive's OK.</div></div>
<hr class="hr">
<h2>Chacruna Institute</h2>
<p><b>Video and Media Support Intern</b>, starting the week of January 18, 2027.</p>
<p>Joining the video and media team at the <a href="https://chacruna.net/">Chacruna Institute for Psychedelic Plant Medicines</a>.</p>"""
    page("archive/index.html", "Archive & Chacruna", body, active="Archive &amp; Chacruna")


def commissions():
    r = "../"
    th = "".join(f'<img class="th" src="{img(r, c["img"])}" alt="{E(c["alt"])}" loading="lazy">' for c in DATA["commercial"])
    body = f"""<p class="crumb">You are here: <a href="../">Home</a> &gt; <b>Commissions</b></p>
<h1>Commissions</h1>
<p>Product photography, portraits and commissions, in the studio or on film. For a project, <a href="../contact/">get in touch</a>.</p>
<div class="thumbs">{th}</div>"""
    page("commissions/index.html", "Commissions", body, active="Commissions")


def field_notes():
    body = """<p class="crumb">You are here: <a href="../">Home</a> &gt; <b>Field Notes</b></p>
<h1>Field Notes</h1>
<p>A running log from the darkroom, the archive and the reading desk.</p>
<table class="meta bev"><tr><th>12/2026</th><td><b>The vaults open.</b> Photographs, papers and my CV, all in one place. More plates are coming as the wet plate work picks back up this winter.</td></tr></table>"""
    page("field-notes/index.html", "Field Notes", body, active="Field Notes")


def about():
    body = """<p class="crumb">You are here: <a href="../">Home</a> &gt; <b>About Me</b></p>
<div class="welcome"><div><img class="bev" src="../img/portrait-500.jpg" alt="Portrait of Gabriel Azzolini Paiva, a tintype in warm sepia tones"></div><div>
<h1>About</h1>
<p>Gabriel Azzolini Paiva is a photographer, researcher, and archivist based in the San Francisco Bay Area, where he grew up. His work centers on the history and culture of psychedelics, and on keeping that history alive as the field changes.</p>
<p>At the Terence McKenna Archive, Gabriel digitizes and preserves Terence McKenna's journals, correspondence, photographs, and manuscripts from 1965 to 1999, making them available for research for years to come. In January 2027 he joins the Chacruna Institute as part of its video and media team.</p></div></div>
<p>Gabriel was part of the inaugural cohort of the B.S. in Psychedelic Studies at the California Institute of Integral Studies. His research has explored psilocybin-assisted therapy, the pharmacology and Mazatec ritual context of Salvia divinorum, and psychedelic policy in California. His senior thesis, "Communication as Catalyst," looked at how therapists talk with patients before, during, and after psilocybin therapy.</p>
<p>Before CIIS, Gabriel trained as a photographer, and he has spent ten years working in analog and historic processes, including wet plate collodion, kallitype, and large-format film. He earned an A.A. in Photography at Diablo Valley College, where two of his works were acquired into the permanent collection, and studied studio art at San Francisco State University, where his solo exhibition <i>Entheogen</i> showed at the Martin Wong Gallery in 2024. He has written about historic processes for Camera West's <i>Tools of Time</i>, and his photographs have appeared in <i>Float</i>, <i>Pepper</i>, <i>Olney</i>, and <i>Uncoiled</i>.</p>
<p>Gabriel believes art and culture are how ideas about consciousness reach people, and that the field's history deserves the same care as its science.</p>
<p class="small"><a href="../cv/">See the CV &gt;&gt;</a> &nbsp;|&nbsp; <a href="../contact/">Get in touch &gt;&gt;</a></p>"""
    page("about/index.html", "About", body, active="About Me")


def cv():
    body = """<p class="crumb">You are here: <a href="../">Home</a> &gt; <b>My CV</b></p>
<h1>Curriculum Vitae</h1>
<p class="small">San Francisco Bay Area · <span class="em-print"></span><a href="https://www.linkedin.com/in/gabriel-paiva-808b64243/">LinkedIn</a> · <a href="https://www.instagram.com/thegabrielpaiva/">Instagram</a> · <a href="gabriel-azzolini-paiva-cv.pdf">Download the CV (PDF)</a></p>
<div class="cv">
<h2>Education</h2>
<p><b>California Institute of Integral Studies</b>, B.S. Psychedelic Studies <span class="when">August 2026 · inaugural cohort</span><br>Senior thesis: "Communication as Catalyst," advised by Dr. Anne Huffman.</p>
<p><b>San Francisco State University</b>, B.A. coursework in Studio Art &amp; Art History <span class="when">2024 to 2025 · transferred to CIIS</span></p>
<p><b>Diablo Valley College</b>, A.A. Photography <span class="when">2022 to 2024</span></p>
<h2>Experience</h2>
<p><b>Chacruna Institute</b>, Video and Media Support Intern <span class="when">from January 2027</span><br>Supporting the video and media team at the Chacruna Institute for Psychedelic Plant Medicines.</p>
<p><b>Terence McKenna Archive (Lux Natura)</b>, Photography &amp; Digitization Intern <span class="when">December 2025 to now</span><br>Preservation digitization of journals, correspondence, prints and manuscripts, 1965 to 1999; metadata, handling and quality control; donor accession reconciliation; audio catalogue audit.</p>
<p><b>Camera West</b>, Event Coordinator, Workshop Lead &amp; Product Photographer <span class="when">2023 to 2025</span><br>Events and workshops, product photography, and photo archive management.</p>
<p><b>Diablo Valley College</b>, Darkroom Teaching Assistant <span class="when">2022 to 2023</span></p>
<h2>Exhibitions</h2>
<ul><li><i>Entheogen</i>, solo exhibition, Martin Wong Gallery, San Francisco State University, 2024</li>
<li><i>You're Still Young</i>, group exhibition, YSY Gallery, San Francisco, 2024</li>
<li>Group exhibition, Stillwell Gallery, San Francisco State University, 2024</li>
<li>Student art exhibitions, Diablo Valley College, 2022 and 2023</li></ul>
<h2>Publications</h2>
<ul><li>"The Modern Alchemist: Reviving the Art of Wet Plate Photography," <i>Tools of Time</i>, Camera West, 2024</li>
<li>"The Modern Alchemist: Kallitypes, Iron, Silver, and Sun," <i>Tools of Time</i>, Camera West, 2024</li>
<li>"Home Is Where," curated feature, <i>Float Photo Magazine</i>, 2023</li>
<li>Featured portfolio and writing, <i>Pepper Magazine</i>, July 2023</li>
<li>"Magical Midwest," featured portfolio, <i>Olney Magazine</i>, 2023</li>
<li>Featured work, <i>Uncoiled Magazine</i>, Issue 3, July 2022</li></ul>
<h2>Awards and collections</h2>
<ul><li>Presidential Art Award, Diablo Valley College, 2022 and 2023. Two works in the College's permanent collection: "Berkeley Bird Man" (2022) and "Marooned the Marsh" (2023).</li></ul>
<h2>Processes</h2>
<p>Wet plate collodion, platinum/palladium, kallitype, cyanotype, anthotype, silver-gelatin printing and toning, 4x5 and 8x10 view cameras, preservation digitization.</p>
<p class="small"><a href="../papers/">Research papers are listed on the Papers page &gt;&gt;</a></p>
</div>"""
    page("cv/index.html", "CV", body, active="My CV")


def guestbook():
    body = """<p class="crumb">You are here: <a href="../">Home</a> &gt; <b>Guestbook</b></p>
<h1>Guestbook</h1>
<div class="uc"><div><b>UNDER CONSTRUCTION:</b> the guestbook is being built. For now, say hello on <a href="https://www.instagram.com/thegabrielpaiva/">Instagram</a>.</div></div>"""
    page("guestbook/index.html", "Guestbook", body, active="Guestbook")


def links():
    body = """<p class="crumb">You are here: <a href="../">Home</a> &gt; <b>Links</b></p>
<h1>Links</h1>
<ul class="news">
<li><a href="https://chacruna.net/">Chacruna Institute for Psychedelic Plant Medicines</a></li>
<li><a href="https://www.ciis.edu/">California Institute of Integral Studies</a></li>
</ul>
<hr class="hr">
<div class="ring bev"><b>Psychedelic History Webring</b><br>Peer sites coming soon.</div>"""
    page("links/index.html", "Links", body, active="Links")


def contact():
    body = """<p class="crumb">You are here: <a href="../">Home</a> &gt; <b>Contact</b></p>
<h1>Contact</h1>
<p>For research, archive and creative projects, collaborations and commissions:</p>
<ul class="news">
<li>Instagram: <a href="https://www.instagram.com/thegabrielpaiva/">@thegabrielpaiva</a></li>
<li>LinkedIn: <a href="https://www.linkedin.com/in/gabriel-paiva-808b64243/">Gabriel Paiva</a></li>
<li>E-mail: <a class="em" data-u="gpwork2002" data-d="gmail.com" href="#">gpwork2002 [at] gmail [dot] com</a></li>
</ul>"""
    page("contact/index.html", "Contact", body, active="Contact")


def notfound():
    body = """<h1>404: this vault is empty</h1>
<p>The page you were after isn't here. Try the <a href="/">front door</a> or the <a href="/photographs/">photograph vault</a>.</p>"""
    page("404.html", "Not found", body)


if __name__ == "__main__":
    for f in os.listdir(OUT):
        full = os.path.join(OUT, f)
        if f.endswith(".html"):
            os.remove(full)
        elif os.path.isdir(full) and f not in ("img",):
            shutil.rmtree(full)
    home(); photographs(); papers(); archive(); commissions(); field_notes()
    about(); cv(); guestbook(); links(); contact(); notfound()
    n = sum(1 for _, _, fs in os.walk(OUT) for f in fs if f.endswith(".html"))
    print(f"built {n} pages into site/")
