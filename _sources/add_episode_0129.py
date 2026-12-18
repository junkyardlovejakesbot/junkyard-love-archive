"""Add episode 0129 (Iggy Perillo, From the Vault) from published sources only (RSS item + Transistor published transcript.txt + published chapters.json + YouTube upload).
Targeted injection (same approach as 0127 and 0128). Downstream: build_ask_junkyard.py -> pass2_crawler_survivability.py.
No Archive picks. No published quote list in the description -> no quotes. Clip summaries empty. No promo zone."""
import json, re, csv, io, shutil, html as H
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "_sources"
WORK = Path("/tmp/e129")
ORIGIN = "https://junkyardlovejakesbot.github.io/junkyard-love-archive"
esc = lambda s: H.escape(s, quote=True)

NUM = "0129"
SLUG = "0129-iggy-perillo-from-the-vault-what-new-leaders-get-wrong"
GUEST = "Iggy Perillo"
GSLUG = "iggy-perillo"
FOLDER = SRC / "content" / "0129-iggy-perillo"
RSS_TITLE = "What New Leaders Get Wrong About Being Clear | Iggy Perillo (From the Vault)"
YT_TITLE = "What New Leaders Get Wrong About Being Clear | Iggy Perillo (From the Vault)"
TITLE = RSS_TITLE
BROWSE = "What New Leaders Get Wrong About Being Clear (From the Vault)"
DATE = "2026-12-17"
DUR_S = 3628
DUR = "1:00:28"
DUR_ISO = "PT1H0M28S"
YT = "00zzBMWk014"
YT_URL = f"https://www.youtube.com/watch?v={YT}"
RSS_EP = "https://share.transistor.fm/s/71cea1a6"
AUDIO = "https://claritaspod.com/measure/2.gum.fm/op3.dev/e/pscrb.fm/rss/p/pdst.fm/e/dts.podtrac.com/redirect.mp3/prfx.byspotify.com/e/media.transistor.fm/71cea1a6/75c87640.mp3"
GUID = "dede424e-625c-45ee-8829-c721b19d10e7"
SPOTIFY = "https://open.spotify.com/show/45J7CBdM8j29doqyBp2bFs"
APPLE = "https://podcasts.apple.com/us/podcast/the-junkyard-love-podcast/id1489118788"
THUMB = f"https://i.ytimg.com/vi/{YT}/hqdefault.jpg"
EP_URL = f"{ORIGIN}/episodes/{SLUG}/"

RAW = (WORK / "desc.html").read_text(encoding="utf-8")
_paras = re.findall(r"<p>(.*?)</p>", RAW.split("<ul>")[0], re.S)
ABOUT = _paras[:4]
QUOTES = []

def hms(s):
    s = int(s)
    return f"{s//3600:02d}:{s%3600//60:02d}:{s%60:02d}"

def anc(s):
    return "t-" + hms(s).replace(":", "-")

_pub_ch = json.loads((WORK / "chapters.json").read_text(encoding="utf-8"))["chapters"]
CHAPTERS = [(c["startTime"], c["title"]) for c in _pub_ch]
assert len(ABOUT) == 4 and ABOUT[1].startswith("Iggy Perillo was running") and len(CHAPTERS) == 34, (len(ABOUT), len(CHAPTERS))
NOTES_TAIL = _paras[4:]
GUEST_LINKS = [
    ("WSL Leadership website", "https://www.wslleadership.com/", ""),
    ("Books Applied Podcast", "https://www.wslleadership.com/podcast", ""),
    ("Speaking and workshops", "https://www.wslleadership.com/speaking", ""),
    ("Courses and workshops", "https://wslleadership.com/courses", ""),
    ("Free monthly meet-up (the power-with rewire)", "https://go.wslleadership.com/rewire", ""),
    ("LinkedIn", "https://www.linkedin.com/in/iggyperillo/", ""),
]
KEYWORDS = re.search(r"<itunes:keywords>(.*?)</itunes:keywords>", (WORK / "rss_item.xml").read_text(encoding="utf-8")).group(1)
TOPICS = [("work-money-building", "Work, Money & Building")]

def content_folder():
    (FOLDER / "captions").mkdir(parents=True, exist_ok=True)
    shutil.copy(WORK / "transcript.txt", FOLDER / "captions" / "transistor.txt")
    shutil.copy(WORK / "desc.html", FOLDER / "source-rss-description.html")
    shutil.copy(WORK / "rss_item.xml", FOLDER / "source-rss-item.xml")
    shutil.copy(WORK / "chapters.json", FOLDER / "source-transistor-chapters.json")
    (FOLDER / "source-youtube-title.txt").write_text(YT_TITLE + "\n", encoding="utf-8")
    (FOLDER / "source-about.md").write_text("\n\n".join(ABOUT) + "\n", encoding="utf-8")
    (FOLDER / "source-quotes.md").write_text("\n", encoding="utf-8")
    (FOLDER / "source-timestamps.md").write_text(
        "(Published chapters - Transistor chapters.json from the feed.)\n\n"
        + "\n".join(f"- [{hms(s)}](#{anc(s)}) - {t}" for s, t in CHAPTERS) + "\n",
        encoding="utf-8",
    )
    (FOLDER / "source-links.md").write_text("\n".join(f"- {a}: {u}" for a, u, _ in GUEST_LINKS) + "\n", encoding="utf-8")
    (FOLDER / "source-hashtags.txt").write_text("", encoding="utf-8")
    meta = {
        "episode_number": NUM, "episodeNumber": 129, "title": TITLE, "title_rss": RSS_TITLE, "title_youtube": YT_TITLE,
        "guest": GUEST, "datePublished": DATE, "duration_seconds": DUR_S, "duration_iso": DUR_ISO, "duration_human": DUR,
        "youtube_url": YT_URL, "rss_url": RSS_EP, "audio_url": AUDIO, "spotify_show": SPOTIFY, "apple_show": APPLE,
        "guid": GUID, "explicit": False,
    }
    (FOLDER / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    turns = json.loads((WORK / "turns.json").read_text(encoding="utf-8"))
    words = sum(len(t["text"].split()) for t in turns)
    (FOLDER / "TRANSCRIPT_SOURCE.txt").write_text(
        f"Source: Transistor published transcript.txt (share.transistor.fm/s/71cea1a6/transcript.txt, linked from the RSS item as podcast:transcript). Text, timestamps, and speaker labels are the published file, unedited.\n"
        f"Video: {YT_URL}\nTurns/paragraphs: {len(turns)}\nWord count: {words}\n"
        "Cleanup: none to the words; published-audio clock (YouTube chapters = RSS chapters).\n",
        encoding="utf-8",
    )
    (FOLDER / "SOURCES.txt").write_text(
        f"Description source: Jacob's published copy (RSS item content:encoded)\n"
        f"YouTube: {YT} (published title: {YT_TITLE}; confirmed via oEmbed)\n"
        f"RSS guid: {GUID}\nTranscript: Transistor published transcript.txt\nChapters: Transistor chapters.json\n"
        "No published quote list. No Archive picks. No promo zone.\n",
        encoding="utf-8",
    )
    return turns, words

def paragraphs(turns):
    paras = []
    seen = set()
    for t in turns:
        s = int(t["start"])
        while anc(s) in seen:
            s += 1
        pid = anc(s)
        seen.add(pid)
        paras.append({"spk": t["spk"], "start": t["start"], "s": s, "id": pid, "text": t["text"]})
    return paras

def page_shell():
    ref = (ROOT / "episodes/0128-dieter-randolph-from-the-vault-funerals-meaning/index.html").read_text(encoding="utf-8")
    head_top = ref.split("<title>")[0]
    m = re.search(r'</head>\n<body>\n(<div class="wrap">.*?</header>\n)', ref, re.S)
    foot = ref[ref.index("</article>"):]
    return head_top, m.group(1), foot

def episode_page(paras, words):
    head_top, header, foot = page_shell()
    desc = ABOUT[0][:157].rsplit(" ", 1)[0] + "..."
    jsonld = {
        "@context": "https://schema.org", "@type": "PodcastEpisode", "name": TITLE, "url": EP_URL,
        "partOfSeries": {"@type": "PodcastSeries", "name": "The Junkyard Love Podcast", "url": ORIGIN + "/", "webFeed": "https://feeds.transistor.fm/the-junkyard-love-podcast"},
        "datePublished": DATE, "duration": DUR_ISO, "episodeNumber": 129, "contributor": {"@type": "Person", "name": GUEST},
        "sameAs": [YT_URL, RSS_EP],
        "associatedMedia": [
            {"@type": "VideoObject", "name": TITLE, "contentUrl": YT_URL, "embedUrl": f"https://www.youtube.com/embed/{YT}", "thumbnailUrl": THUMB},
            {"@type": "AudioObject", "contentUrl": AUDIO},
        ],
        "transcript": {"@type": "CreativeWork", "url": EP_URL + "episode.md", "encodingFormat": "text/markdown"},
        "actor": {"@type": "Person", "name": GUEST},
    }
    o = [
        head_top + f"<title>{esc(TITLE)}</title>",
        f'<meta name="description" content="{esc(desc)}">',
        f'<meta property="og:title" content="{esc(TITLE)}">',
        f'<meta property="og:description" content="{esc(desc)}">',
        '<meta property="og:type" content="article">',
        f'<meta property="og:url" content="{EP_URL}">',
        '<link rel="stylesheet" href="assets/style.css">',
        f'<link rel="canonical" href="{EP_URL}">',
        f'<meta name="twitter:image" content="{THUMB}">',
        f'<meta name="twitter:description" content="{esc(desc)}">',
        f'<meta name="twitter:title" content="{esc(TITLE)}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta property="og:image" content="{THUMB}">',
        "</head>", "<body>", header,
        '<script type="application/ld+json">\n' + json.dumps(jsonld, indent=2, ensure_ascii=False) + "\n</script>",
        "<article>", '<div class="ep-hero">',
        f'<div class="ep-hero-media"><img src="{THUMB}" alt="" width="480" height="360"></div>',
        '<div class="ep-hero-text">', "",
        f"<h1>{esc(TITLE)}</h1>",
        f'<p class="browse-subtitle">{esc(BROWSE)}</p>',
        f'<p class="meta">Episode {NUM} · Published {DATE} · 2026 · {DUR} · Guest: <a href="guests/{GSLUG}/index.html">{esc(GUEST)}</a></p>',
        '<div class="listen">',
        f'  <a href="{YT_URL}">YouTube</a>',
        f'  <a href="{SPOTIFY}">Spotify (show)</a>',
        f'  <a href="{APPLE}">Apple (show)</a>',
        f'  <a href="{RSS_EP}">RSS episode</a>',
        "</div>",
        "<!-- topic-chips:start -->",
        '<p class="topic-chips"><span class="topic-chips-label">Topics</span>',
    ]
    o += [f'  <a class="topic-chip" href="topics/{s}/index.html">{esc(t).replace("&#x27;", chr(39))}</a>' for s, t in TOPICS]
    o += [
        "</p>", "<!-- topic-chips:end -->", "</div><!-- /.ep-hero-text --></div><!-- /.ep-hero -->", "",
        f'<div class="yt-embed"><iframe src="https://www.youtube.com/embed/{YT}" title="YouTube video" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>',
        "<h2>About</h2>",
        f'<p class="note transcript-files"><a href="episodes/{SLUG}/episode.md">Transcript (markdown)</a></p>',
        '<div class="about">',
    ]
    o += [f"<p>{p}</p>" for p in ABOUT]
    o += [f"<p>{p}</p>" for p in NOTES_TAIL]
    o += ["</div>", "<h2>Chapters</h2>", '<p class="note">Published chapters (Transistor).</p>', '<ul class="chapters">']
    o += [f'<li><a href="#{anc(s)}">{hms(s)}</a> - {esc(t)}</li>' for s, t in CHAPTERS]
    o += ["</ul>", "<h2>Guest</h2>", f'<p><a href="guests/{GSLUG}/index.html">{esc(GUEST)}</a></p>', '<ul class="guest-links">']
    o += [f'<li><a href="{u}">{esc(a)}</a></li>' for a, u, _ in GUEST_LINKS]
    o += [
        "</ul>",
        "<h2>Tags / keywords</h2>", f'<p class="tags">{esc(KEYWORDS)}</p>',
        "<h2>Full transcript</h2>",
        f'<p class="note">Source: Transistor published transcript (text, times, and speaker labels as published). Word count: {words}.</p>',
        '<div class="transcript">',
    ]
    before = {}
    for c, _ in CHAPTERS:
        idx = max([i for i, p in enumerate(paras) if p["s"] <= c + 2] or [0])
        before.setdefault(idx, []).append(c)
    for i, p in enumerate(paras):
        for c in before.get(i, []):
            if anc(c) != p["id"]:
                o.append(f'<span id="{anc(c)}" class="chapter-anchor"></span>')
        o.append(f'<p class="cue" id="{p["id"]}"><a class="ts" href="#{p["id"]}">[{hms(p["s"])}]</a> <span class="speaker">{p["spk"]}:</span> {esc(p["text"])}</p>')
    o.append("</div>")
    html_out = "\n".join(o) + "\n" + foot
    d = ROOT / "episodes" / SLUG
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(html_out, encoding="utf-8")

    md = [
        f"# {TITLE}", "", f"- Episode: {NUM}", f"- Date: {DATE}", f"- Duration: {DUR}", f"- Guest: [{GUEST}](/guests/{GSLUG}/)",
        f"- YouTube: {YT_URL}", f"- RSS: {RSS_EP}", f"- Spotify (show): {SPOTIFY}", f"- Apple (show): {APPLE}", "", "## About", "",
    ]
    md += [x for p in ABOUT + NOTES_TAIL for x in (re.sub(r"<br>", "\n", re.sub(r"<a href=\"([^\"]*)\">[^<]*</a>", r"\1", p)), "")]
    md += ["## Chapters", "", "Published chapters (Transistor).", ""]
    md += [f"- [{hms(s)}](#{anc(s)}) - {t}" for s, t in CHAPTERS]
    md += ["", "## Guest links (from published notes)", ""]
    md += [f"- {a}: {u}" for a, u, _ in GUEST_LINKS]
    md += ["", "## Tags / keywords", "", KEYWORDS, "", "## Transcript", ""]
    md += [f"[{hms(p['s'])}] {p['spk']}: {p['text']}\n" for p in paras]
    (d / "episode.md").write_text("\n".join(md) + "\n", encoding="utf-8")

def card(title):
    return (
        f'<a class="ep-card" href="episodes/{SLUG}/index.html"><div class="ep-card-thumb"><img src="{THUMB}" alt="" loading="lazy" width="480" height="360"></div>'
        f'<div class="ep-card-body"><p class="ep-card-title">{title}</p><p class="ep-card-meta">Episode {NUM} · {GUEST} · {DUR}</p></div></a>'
    )

def list_pages():
    p = ROOT / "episodes/index.html"
    s = p.read_text(encoding="utf-8")
    if SLUG not in s:
        ref = '<a class="ep-card" href="episodes/0128-dieter-randolph'
        assert ref in s, "missing 0128 anchor in episodes/index.html"
        s = s.replace(ref, card(esc(BROWSE)) + "\n" + ref, 1)
        p.write_text(s, encoding="utf-8")
    for slug, _ in TOPICS:
        p = ROOT / "topics" / slug / "index.html"
        s = p.read_text(encoding="utf-8")
        if SLUG in s:
            continue
        m = re.search(r'<div class="card-grid">\n', s)
        s = s[:m.end()] + card(esc(BROWSE)) + "\n" + s[m.end():]
        p.write_text(s, encoding="utf-8")
    p = ROOT / "guests/index.html"
    s = p.read_text(encoding="utf-8")
    if f'data-guest-slug="{GSLUG}"' not in s:
        li = f'<li data-guest-name="iggy perillo" data-guest-slug="{GSLUG}"><a href="guests/{GSLUG}/index.html">{GUEST}</a></li>'
        items = list(re.finditer(r'<li data-guest-name="([^"]*)" data-guest-slug="[^"]*">.*?</li>', s))
        after = [m for m in items if m.group(1) > "iggy perillo"]
        pos = after[0].start() if after else items[-1].end()
        s = s[:pos] + li + s[pos:]
        p.write_text(s, encoding="utf-8")

def guest_page():
    ref = (ROOT / "guests/dieter-randolph/index.html").read_text(encoding="utf-8")
    head_top = ref.split("<title>")[0]
    header = re.search(r'(<div class="wrap">.*?</header>\n)', ref, re.S).group(1)
    foot = ref[ref.index('<footer class="site">'):]
    gurl = f"{ORIGIN}/guests/{GSLUG}/"
    d = "Iggy Perillo on The Junkyard Love Podcast - episodes, published notes, and what she made (when verified)."
    o = [
        head_top + f"<title>{GUEST} - The Junkyard Love Podcast</title>",
        f'<meta name="description" content="{d}">',
        f'<meta property="og:title" content="{GUEST}">',
        f'<meta property="og:description" content="{d}">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:url" content="{gurl}">',
        '<link rel="stylesheet" href="assets/style.css">',
        f'<link rel="canonical" href="{gurl}">',
        f'<meta name="twitter:image" content="{THUMB}">',
        f'<meta name="twitter:description" content="{d}">',
        f'<meta name="twitter:title" content="{GUEST}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta property="og:image" content="{THUMB}">',
        "</head>", "<body>", header,
        f"<h1>{GUEST}</h1>",
        f'<p class="lede guest-about">{ABOUT[1]}</p>',
        "<h2>Episodes</h2>",
        '<ul class="list guest-episodes">',
        f'<li><a href="episodes/{SLUG}/index.html"><strong>{NUM}</strong> - {esc(BROWSE)}</a><br><span class="note">Episode {NUM} · {DATE} · {DUR}</span></li>',
        "</ul>",
        '<h2 class="also-made">Also made</h2>',
        '<p class="also-made-item"><a href="https://www.wslleadership.com/" target="_blank" rel="noopener">WSL Leadership</a> <span class="note">(coaching, workshops, and trainings)</span></p>',
        '<p class="also-made-item"><a href="https://www.wslleadership.com/podcast" target="_blank" rel="noopener">Books Applied Podcast</a> <span class="note">(podcast)</span></p>',
        '<p class="also-made-item"><a href="https://go.wslleadership.com/rewire" target="_blank" rel="noopener">The Power-With Rewire</a> <span class="note">(free monthly online meet-up)</span></p>',
        '<p class="clip-permission note">You’re welcome to clip this conversation. I won’t copyright you.</p>',
        "",
    ]
    dd = ROOT / "guests" / GSLUG
    dd.mkdir(parents=True, exist_ok=True)
    (dd / "index.html").write_text("\n".join(o) + "\n" + foot, encoding="utf-8")

def indexes():
    for path in (SRC / "episodes_index.json", ROOT / "assets/episodes_index.json"):
        e = json.loads(path.read_text(encoding="utf-8"))
        e["episodes"] = [x for x in e["episodes"] if x["number"] != NUM]
        e["episodes"].append({
            "slug": SLUG, "number": NUM, "browse_title": BROWSE, "canonical_title": TITLE, "guest": GUEST,
            "duration": DUR, "duration_seconds": DUR_S, "date": DATE, "youtube_id": YT, "youtube_url": YT_URL,
            "spotify_show": SPOTIFY, "apple_show": APPLE, "rss_url": RSS_EP,
            "topics": [{"slug": s, "title": t} for s, t in TOPICS],
            "chapters": [{"start": hms(s), "start_seconds": s, "title": t} for s, t in CHAPTERS],
            "quotes": [],
        })
        e["episode_count"] = len(e["episodes"])
        for t in e.get("topics", []):
            if t["slug"] in dict(TOPICS):
                t["count"] = sum(1 for x in e["episodes"] if any(tt["slug"] == t["slug"] for tt in x.get("topics", [])))
        path.write_text(json.dumps(e, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for path in (SRC / "clips_index.json", ROOT / "assets/clips_index.json"):
        c = json.loads(path.read_text(encoding="utf-8"))
        c["clips"] = [x for x in c["clips"] if x.get("episode_number") != NUM]
        for s, t in CHAPTERS:
            c["clips"].append({
                "episode_slug": SLUG, "episode_number": NUM, "browse_title": BROWSE, "guest": GUEST,
                "start": hms(s), "start_seconds": s, "title": t, "short_summary": "", "long_summary": "",
                "topic_tags": [x for x, _ in TOPICS], "youtube_id": YT, "host_open": False,
            })
        c["clip_count"] = len(c["clips"])
        c["episode_count"] = len({x["episode_slug"] for x in c["clips"]})
        path.write_text(json.dumps(c, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def inventory_llms():
    p = ROOT / "inventory.csv"
    rows = list(csv.reader(io.StringIO(p.read_text(encoding="utf-8"), newline="")))
    hdr = rows[0]
    rows = [r for r in rows if r[0] != NUM]
    row = dict(
        episode_number=NUM, exact_public_title=TITLE, title_rss=RSS_TITLE, title_youtube=YT_TITLE, title_conflict="none",
        publish_date=DATE, duration=DUR, duration_seconds=str(DUR_S), guest_name=GUEST, youtube_url=YT_URL,
        audio_enclosure_url=AUDIO, rss_episode_url=RSS_EP, youtube_match_method="episode_number",
        youtube_captions_exist="unknown", listen_notes_transcript="no/unknown", has_timestamps="yes",
        has_quotes="no", has_hashtags="no", has_guest_links="yes",
        description_chars=str(len((WORK / "desc.html").read_text(encoding="utf-8"))),
    )
    rows.insert(1, [row.get(h, "") for h in hdr])
    out = io.StringIO()
    csv.writer(out, lineterminator="\r\n").writerows(rows)
    p.write_text(out.getvalue(), encoding="utf-8")
    p = ROOT / "llms.txt"
    s = p.read_text(encoding="utf-8")
    if SLUG not in s:
        s = s.replace("## Episodes (processed)\n", f"## Episodes (processed)\n- [{NUM} {GUEST} - {BROWSE}]({EP_URL}) - {DATE}\n", 1)
        u = EP_URL + "episode.md"
        s = s.replace("## Episode markdown mirrors\n", f"## Episode markdown mirrors\n- [{u}]({u})\n", 1)
        p.write_text(s, encoding="utf-8")

if __name__ == "__main__":
    turns, words = content_folder()
    paras = paragraphs(turns)
    (FOLDER / "transcript.md").write_text("".join(f"[{hms(p['s'])}] {p['spk']}: {p['text']}\n\n" for p in paras), encoding="utf-8")
    episode_page(paras, words)
    guest_page()
    list_pages()
    indexes()
    inventory_llms()
    print("paras", len(paras), "words", words)
