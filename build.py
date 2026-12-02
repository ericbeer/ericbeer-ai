"""Build ericbeer.ai from guides.json. Run: python3 build.py  (writes the HTML pages in place)."""
import json, html, os

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://ericbeer.ai"
G = json.load(open(os.path.join(ROOT, "guides.json")))
SOCIAL = json.load(open(os.path.join(ROOT, "social.json")))
e = html.escape
import hashlib
CSS_V = hashlib.md5(open(os.path.join(ROOT, "assets", "style.css"), "rb").read()).hexdigest()[:8]
JS_V = hashlib.md5(open(os.path.join(ROOT, "assets", "site.js"), "rb").read()).hexdigest()[:8]

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Caveat:wght@500;700&family=Lora:wght@600;700&family=Poppins:wght@400;500;600&display=swap" rel="stylesheet">'

TOPICS = {"agents": "AI agents", "getting-started": "Getting started", "prompts": "Prompts"}

CONSENT = ('<label class="consent"><input type="checkbox" name="sms_consent" value="yes"> '
           '<span>Text me too. I agree to receive text messages from Eric Beer about free guides, events and offers. '
           'Message frequency varies. Msg &amp; data rates may apply. Reply STOP to opt out, HELP for help. Not required to get the guide.</span></label>')


def head(title, desc, path, extra=""):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/assets/eric-hero.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230F1B2D'/%3E%3Ctext x='32' y='43' font-family='Georgia' font-size='30' font-weight='700' text-anchor='middle' fill='%23C8963E'%3EEB%3C/text%3E%3C/svg%3E">
{FONTS}
<link rel="stylesheet" href="/assets/style.css?v={CSS_V}">
{extra}
</head>"""


def nav(active):
    items = [("/", "Home"), ("/guides/", "Free guides"), ("/contact/", "Contact")]
    lis = "".join(f'<li class="nav-{t.split()[0].lower()}"><a href="{h}"{" aria-current=page" if h == active else ""}>{t}</a></li>' for h, t in items)
    lis += f'<li><a class="nav-cta" href="/workflow/"{" aria-current=page" if active == "/workflow/" else ""}>Book a free call</a></li>'
    return f'<header class="nav"><div class="wrap"><a class="brand" href="/">Eric Beer<span>.</span></a><nav aria-label="Main"><ul>{lis}</ul></nav></div></header>'


FOOT = f"""<footer><div class="wrap">
<div class="socials">{"".join(f'<a href="{p["url"]}" rel="noopener">{p["name"]}</a>' for p in SOCIAL["profiles"])}<a href="/guides/">Free guides</a><a href="/#newsletter">Newsletter</a><a href="/#work-with-eric">Work with Eric</a></div>
<div>Eric Beer &middot; AI teams for business owners, no tech required</div>
<div style="margin-top:6px">&copy; 2026 Eric Beer &middot; <a href="/privacy/">Privacy</a></div>
</div></footer>
<script src="/assets/site.js?v={JS_V}" defer></script>"""


def card(g):
    chips = "".join(f'<span class="chip">{TOPICS.get(t, t)}</span>' for t in g["topics"]) + f'<span class="chip tool">{e(g["tool"])}</span>'
    return f"""<article class="card" data-topics="{' '.join(g['topics'])}">
<a class="thumb" href="/guides/{g['slug']}/"><img src="{g['cover']}" alt="Cover of {e(g['short'])}" loading="lazy"></a>
<div class="chips">{chips}</div>
<h3>{e(g['title'])}</h3>
<p>{e(g['blurb'])}</p>
<a class="go" href="/guides/{g['slug']}/">Get the guide &rarr;</a>
</article>"""


def waitlist_form():
    return f"""<form class="form" data-form="waitlist" action="https://services.leadconnectorhq.com/hooks/Xq2iuMgGjsWRjh9q58Ii/webhook-trigger/6aa5f268-4cb9-4a6b-a068-58cd4b644894" method="post">
<input type="hidden" name="type" value="waitlist">
<div><label for="wl-name">First name</label><input id="wl-name" type="text" name="first_name" autocomplete="given-name" required></div>
<div><label for="wl-email">Email</label><input id="wl-email" type="email" name="email" autocomplete="email" required></div>
<button class="btn btn-gold" type="submit">Join the waitlist</button>
<div class="msg" role="status" aria-live="polite"></div>
<p class="note">Founding members get their first month for $47. No spam, unsubscribe anytime.</p>
</form>"""


def lead_form(guide, fid, cta="Send me the guide"):
    return f"""<form class="form" data-form="lead" data-guide="{guide}" action="https://services.leadconnectorhq.com/hooks/Xq2iuMgGjsWRjh9q58Ii/webhook-trigger/6aa5f268-4cb9-4a6b-a068-58cd4b644894" method="post">
<input type="hidden" name="type" value="lead"><input type="hidden" name="guide" value="{guide}">
<div><label for="{fid}-name">First name</label><input id="{fid}-name" type="text" name="first_name" autocomplete="given-name" required></div>
<div><label for="{fid}-email">Email</label><input id="{fid}-email" type="email" name="email" autocomplete="email" required></div>
<div><label for="{fid}-phone">Phone</label><input id="{fid}-phone" type="tel" name="phone" autocomplete="tel" placeholder="(555) 555-5555" required></div>
{CONSENT}
<button class="btn btn-primary" type="submit">{cta}</button>
<div class="msg" role="status" aria-live="polite"></div>
<p class="note">By signing up you'll join my weekly newsletter, From the Desk of Eric Beer. One email a week. Unsubscribe anytime.</p>
</form>"""


CLUB = f"""<section class="block" id="waitlist"><div class="wrap"><div class="club">
<div class="script">launching soon on Skool</div>
<h2>Your AI agent team, handed to you</h2>
<p class="sub" style="color:#C9C2B3">The community where I hand you the AI agents and systems I use to run my business, and show you how to put them to work. Nothing gatekept.</p>
<ul>
<li>Ready-made AI agents you copy into your business</li>
<li>Every guide and system I build, in full detail</li>
<li>Live calls to help you put your agents to work</li>
<li>Business owners doing the same thing, sharing what works</li>
</ul>
<div class="price"><s>$97/month</s> Founding members: <b>$47 first month</b></div>
{waitlist_form()}
</div></div></section>"""


# The Skool waitlist is hidden for now (set SHOW_WAITLIST = True to bring the block back).
SHOW_WAITLIST = False


def newsletter_form():
    return f"""<form class="form" data-form="newsletter" action="https://services.leadconnectorhq.com/hooks/Xq2iuMgGjsWRjh9q58Ii/webhook-trigger/6aa5f268-4cb9-4a6b-a068-58cd4b644894" method="post">
<input type="hidden" name="type" value="newsletter">
<div><label for="nl-name">First name</label><input id="nl-name" type="text" name="first_name" autocomplete="given-name" required></div>
<div><label for="nl-email">Email</label><input id="nl-email" type="email" name="email" autocomplete="email" required></div>
<button class="btn btn-gold" type="submit">Get the newsletter</button>
<div class="msg" role="status" aria-live="polite"></div>
<p class="note">Free. One email a week, every Tuesday. Unsubscribe anytime.</p>
</form>"""


# <span id="waitlist"> keeps old /#waitlist links landing here.
NEWSLETTER = f"""<section class="block" id="newsletter"><span id="waitlist" aria-hidden="true"></span><div class="wrap"><div class="club">
<div class="script">from the desk of Eric Beer</div>
<h2>One email a week. Everything worth knowing.</h2>
<p class="sub" style="color:#C9C2B3">Every Tuesday: what's new in AI and what it means for your business, what I'm building, and new ways to make more money with it.</p>
<ul>
<li>What changed in AI this week, in plain English</li>
<li>What I'm building, and the guides and agents behind it</li>
<li>New offers, partner deals and ways to work together, first</li>
</ul>
{newsletter_form()}
</div></div></section>"""


def work_section():
    sk = os.environ.get("EB_SKOOL_URL") or ""
    community_btn = (f'<a class="btn btn-gold" href="{sk}" rel="noopener">Join the community &rarr;</a>' if sk.startswith("http")
                     else '<a class="btn btn-gold" href="/#newsletter">Join the community &rarr;</a>')
    return f"""<section class="block work" id="work-with-eric"><div class="wrap">
<div class="script">work with Eric</div>
<h2>Ways to work with me</h2>
<p class="sub">Learn it with the community, or have us build it for you.</p>
<div class="offers">
<div class="panel offer">
<div class="otag">learn it yourself</div>
<h3>Join the community</h3>
<p>The AI agents and systems I use, handed to you, with people doing the same thing.</p>
<ul><li>Ready-made AI agents</li><li>Every guide in full</li><li>Live calls</li></ul>
{community_btn}
</div>
<div class="panel offer">
<div class="otag">done for you</div>
<h3>We build your AI workflow</h3>
<p>Tell us about your business. We'll map where AI fits and build it for you.</p>
<ul><li>2-minute form</li><li>Free call</li><li>Built around your business</li></ul>
<a class="btn btn-primary" href="/workflow/?want=ai-workflow">Book my AI workflow call &rarr;</a>
</div>
<div class="panel offer">
<div class="otag">done for you</div>
<h3>Your own affiliate network</h3>
<p>We set up and run an affiliate network for your offer: tracking, partners and payouts.</p>
<ul><li>Tracking set up</li><li>Partners recruited</li><li>Commissions handled</li></ul>
<a class="btn btn-primary" href="/workflow/?want=affiliate-network">Book my affiliate network call &rarr;</a>
</div>
</div>
</div></section>"""


SIGNUP = (CLUB if SHOW_WAITLIST else NEWSLETTER) + '\n<hr class="divider">\n' + work_section()


def write(path, content):
    full = os.path.join(ROOT, path.strip("/"), "index.html") if not path.endswith(".html") else os.path.join(ROOT, path.strip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(content)


def watch_section():
    if not SOCIAL.get("videos"): return ""
    vids = "".join(
        f'<article class="vid"><a class="vthumb" href="{e(next(iter(v["links"].values())))}" rel="noopener" target="_blank">'
        f'<img src="{v["cover"]}" alt="{e(v["title"] or "Video by Eric Beer")}" loading="lazy" width="360" height="640"><span class="play" aria-hidden="true">&#9654;</span></a>'
        f'<h3>{e(v["title"])}</h3><div class="vlinks">'
        + "".join(f'<a href="{e(u)}" rel="noopener" target="_blank">{n}</a>' for n, u in v["links"].items())
        + "</div></article>" for v in SOCIAL["videos"][:int(SOCIAL.get("feed", {}).get("show", 4))])
    follow = "".join(f'<a class="btn btn-ghost" href="{p["url"]}" rel="noopener" target="_blank">{p["name"]} <span class="h">{e(p["handle"])}</span></a>' for p in SOCIAL["profiles"])
    return f"""<section class="block" id="watch"><div class="wrap">
<div class="script">watch &amp; learn</div>
<h2>See how I put AI to work</h2>
<p class="sub">Short videos on how I run my business with an AI team. Watch on whichever app you like.</p>
<div class="vids">{vids}</div>
<div class="follow">{follow}</div>
</div></section>"""


# ---------- home ----------
featured = [g for g in G if g.get("featured")][:3]
home = head("Eric Beer | AI teams for business owners", "Free guides, prompts and AI agent systems for business owners who want results from AI without learning the tech.", "/") + f"""
<body>
{nav('/')}
<main>
<section class="hero"><div class="wrap grid">
<div>
<div class="script">hi, I'm</div>
<h1>Eric <em>Beer</em></h1>
<div class="tag">AI teams for business owners, no tech required</div>
<p class="lead">I help business owners put AI agents to work: more leads, faster follow-up, less busywork. No coding and no 50 tools. Just the exact prompts, systems and agent teams I use to run my own business, broken down so you can copy them.</p>
<div class="cta-row"><a class="btn btn-primary" href="#newsletter">Get the newsletter</a><a class="btn btn-ghost" href="/guides/">Browse free guides</a></div>
<div class="script ps" style="font-size:24px">p.s. want us to build it for you? <a href="/workflow/">book a free call</a> &rarr;</div>
<div class="pills"><span class="pill"><b>20+ yrs</b> in performance marketing</span><span class="pill">founder of <b>BeChosen</b></span><span class="pill">runs his business with an <b>AI team</b></span></div>
</div>
<div><figure class="polaroid"><span class="tape"></span><img src="/assets/eric-hero.jpg" alt="Eric Beer" width="720" height="900"><span class="sticker">AI obsessed</span><figcaption class="cap">building my AI team</figcaption></figure></div>
</div></section>
<hr class="divider">
{SIGNUP}
<hr class="divider">
<section class="block"><div class="wrap">
<div class="script">most loved</div>
<h2>Start with these free guides</h2>
<p class="sub">The exact prompts and setups I use. All free, all copy-paste.</p>
<div class="cards">{''.join(card(g) for g in featured)}<div class="card soon"><div class="script">more coming every week</div><p>Comment the keyword on any reel and I'll DM you the guide.</p></div></div>
<p style="margin-top:28px"><a class="btn btn-ghost" href="/guides/">See all free guides</a></p>
</div></section>
<hr class="divider">
{watch_section()}
<hr class="divider">
<section class="block about"><div class="wrap grid">
<figure class="polaroid"><span class="tape"></span><img src="/assets/eric-about.jpg" alt="Eric Beer" loading="lazy" width="720" height="900"><figcaption class="cap">hi again</figcaption></figure>
<div>
<div class="script">about me</div>
<h2>A marketer who handed his busywork to AI</h2>
<p>I've spent 20+ years in performance marketing and lead generation, and I'm the founder of BeChosen. I'm not a developer. I got tired of learning tool after tool, so I built an AI team that runs parts of my business: a manager for each outcome, agents that each do one job, and decisions that come straight to me.</p>
<p>Here I share exactly how I do it, so you can do it too.</p>
<a class="btn btn-ghost" href="/contact/">Get in touch</a>
</div>
</div></section>
</main>
{FOOT}
</body></html>"""
write("/", home)

# ---------- library ----------
filters = '<button type="button" data-filter="all" aria-pressed="true">All</button>' + "".join(
    f'<button type="button" data-filter="{k}" aria-pressed="false">{v}</button>' for k, v in TOPICS.items())
lib = head("Free AI guides | Eric Beer", "Every free AI guide, prompt pack and agent setup Eric Beer has shared, in one place.", "/guides/") + f"""
<body>
{nav('/guides/')}
<main><section class="block"><div class="wrap">
<div class="script">the whole library</div>
<h2>Free guides</h2>
<p class="sub">Every prompt pack, agent setup and cheat sheet I've shared, in one place. All free, all copy-paste.</p>
<p class="script" style="font-size:22px">looking for a specific guide? comment the keyword under the reel on @ericbeerofficial and I'll DM it</p>
<div class="filters" role="toolbar" aria-label="Filter guides">{filters}</div>
<p class="note">Showing {len(G)} guides</p>
<div class="cards">{''.join(card(g) for g in G)}</div>
</div></section>
<hr class="divider">
{SIGNUP}
</main>
{FOOT}
</body></html>"""
write("/guides/", lib)

# ---------- guide pages ----------
# Public page = teaser + sign-up. The free part lives on a private page that is only sent by email
# (or in a DM to someone ManyChat already captured). The locked part is never in any page's HTML.
SKOOL_URL = os.environ.get("EB_SKOOL_URL") or "/#newsletter"
SKOOL_LIVE = SKOOL_URL.startswith("http")
SKOOL_CTA = "Start my 7-day free trial" if SKOOL_LIVE else "Get first access"


def content(slug):
    return json.load(open(os.path.join(ROOT, "content", f"{slug}.json")))


def full_access_card(g):
    line = ("Get the full guide, every other guide, the AI agents I use and live calls inside my community. "
            "Free for 7 days, then $97/month. Cancel anytime." if SKOOL_LIVE else
            "The full guide, every other guide, the AI agents I use and live calls are going inside my community. "
            "Get my newsletter and you'll be first to hear when it opens.")
    return f"""<div class="full-card"><h2>Want the complete guide?</h2><p>{line}</p>
<a class="btn btn-gold" href="{SKOOL_URL}">{SKOOL_CTA} &rarr;</a></div>"""


def call_box(g):
    kw = g.get("keyword", "").lower()
    href = "/workflow/" + (f"?kw={kw}" if kw else "")
    return f"""<div class="call-box"><div class="script">want it built for you?</div>
<h3>Book a free call</h3>
<p>Tell us about your business in 2 minutes, then pick a time. We'll show you the AI workflow that fits, and build it with you or for you.</p>
<a class="btn btn-primary" href="{href}">Tell us about your business &rarr;</a></div>"""


def unlock_block(g, c):
    locked = "".join(f"<li>{e(x)}</li>" for x in c["locked"])
    bars = "".join('<span class="bar" style="width:%d%%"></span>' % w for w in (96, 88, 92, 70, 95, 84, 60, 90, 78))
    price = ('7 days free, then <b>$97/month</b>. Cancel anytime.' if SKOOL_LIVE else
             'Opening soon. Newsletter readers hear first.')
    return f"""<section class="locked"><div class="fade" aria-hidden="true">{bars}</div>
<div class="lockbox">
<div class="script">the rest of this guide is inside the community</div>
<h2>Unlock the full guide</h2>
<ul class="lock-list">{locked}</ul>
<p>Get this guide in full, every other guide, the AI agents I use, and live calls, inside my community.</p>
<div class="price">{price}</div>
<a class="btn btn-gold" href="{SKOOL_URL}">{SKOOL_CTA}</a>
</div></section>"""


for g in G:
    c = content(g["slug"])
    inside = "".join(f"<li>{e(s['title'])}</li>" for s in c["free"]) + "".join(f'<li class="lk">{e(x)}</li>' for x in c["locked"])
    page = head(f"{g['short']} | free guide by Eric Beer", g["blurb"], f"/guides/{g['slug']}/") + f"""
<body data-guide="{g['slug']}" data-keyword="{g.get('keyword','').lower()}">
{nav('/guides/')}
<main>
<section class="guide-hero"><div class="wrap grid">
<div>
<div class="script">free guide</div>
<h1>{e(g['title'])}</h1>
<p class="lead">{e(g['blurb'])}</p>
<div class="inside"><h2>What's inside</h2><ol>{inside}</ol><p class="note" style="text-align:left;margin-top:10px">The first {len(c['free'])} parts are free. The rest is inside the community.</p></div>
</div>
<div>
<div class="panel lock-only" id="get">
<h3 style="text-align:center">Get the free guide</h3>
<p class="note" style="margin:0 0 14px">Tell me where to send it and you'll get it right here.</p>
{lead_form(g['slug'], 'g')}
</div>
<div class="unlocked unlock-box">
<h3>You're in<span data-first-name></span>.</h3>
<p>Here's your free guide. Bookmark it so you can come back to it.</p>
<p><a class="btn btn-gold" href="/g/{g['slug']}-{c['key']}/">Open the guide &rarr;</a></p>
<p style="font-size:14px;color:#C9C2B3;margin:14px 0 0">You're also on my weekly newsletter, From the Desk of Eric Beer. Unsubscribe anytime.</p>
</div>
{call_box(g)}
<figure class="cover" style="margin:28px 0 0"><img src="{g['cover']}" alt="Cover of {e(g['short'])}"></figure>
</div>
</div></section>
<hr class="divider">
<section class="block"><div class="wrap">
<div class="script">keep going</div>
<h2>More free guides</h2>
<div class="cards">{''.join(card(x) for x in G if x['slug'] != g['slug'])}<div class="card soon"><div class="script">new guides every week</div><p><a href="/guides/">See the library</a></p></div></div>
</div></section>
</main>
{FOOT}
</body></html>"""
    write(f"/guides/{g['slug']}/", page)

    free = "".join(f'<section class="gsec"><div class="gnum">{i + 1}</div><h2>{e(s["title"])}</h2>{s["body"]}</section>' for i, s in enumerate(c["free"]))
    private = head(f"{g['short']} | Eric Beer", g["blurb"], f"/g/{g['slug']}-{c['key']}/", '<meta name="robots" content="noindex, nofollow">') + f"""
<body class="reading">
{nav('/guides/')}
<main><article class="guide-read wrap">
{full_access_card(g)}
<div class="script">your free guide</div>
<h1>{e(g['title'])}</h1>
<div class="gintro">{c['intro']}</div>
{call_box(g)}
{free}
{unlock_block(g, c)}
</article>
<hr class="divider">
<section class="block"><div class="wrap">
<div class="script">keep going</div>
<h2>More free guides</h2>
<div class="cards">{''.join(card(x) for x in G if x['slug'] != g['slug'])}<div class="card soon"><div class="script">new guides every week</div><p><a href="/guides/">See the library</a></p></div></div>
<p style="margin-top:24px"><a class="btn btn-primary" href="/">Explore ericbeer.ai</a> <a class="btn btn-ghost" href="/#newsletter">Get the newsletter</a> <a class="btn btn-ghost" href="/workflow/">Book a free call</a></p>
</div></section>
{watch_section()}
</main>
{FOOT}
</body></html>"""
    write(f"/g/{g['slug']}-{c['key']}/", private)

# ---------- contact ----------
contact = head("Contact | Eric Beer", "Partnerships, speaking and collaborations with Eric Beer.", "/contact/") + f"""
<body>
{nav('/contact/')}
<main><section class="block contact"><div class="wrap">
<div class="script">say hello</div>
<h2>Let's talk</h2>
<p class="sub">Partnerships, speaking, podcasts and collaborations. Every message comes to me.</p>
<div class="grid">
<div class="panel"><h3>I'd love to hear about</h3><p>Partnerships and joint ventures, podcast and stage invites, and anything that helps more business owners actually use AI.</p><p><a class="btn btn-ghost" href="/guides/">Browse free guides</a></p></div>
<div class="panel">
<form class="form" data-form="contact" action="https://services.leadconnectorhq.com/hooks/Xq2iuMgGjsWRjh9q58Ii/webhook-trigger/6aa5f268-4cb9-4a6b-a068-58cd4b644894" method="post">
<input type="hidden" name="type" value="contact">
<div><label for="c-name">First name</label><input id="c-name" type="text" name="first_name" required></div>
<div><label for="c-email">Email</label><input id="c-email" type="email" name="email" required></div>
<div><label for="c-msg">What's on your mind?</label><input id="c-msg" type="text" name="message" required></div>
<button class="btn btn-primary" type="submit">Send</button>
<div class="msg" role="status" aria-live="polite"></div>
</form>
</div>
</div>
</div></section></main>
{FOOT}
</body></html>"""
write("/contact/", contact)

# ---------- custom AI workflow request ----------
CAL_FREE = "https://links.performancemarketer.io/widget/booking/Hat7LhUidtWMZePvyHGX"
WF_FIELDS = """<input type="hidden" name="type" value="workflow">
<input type="hidden" name="plan" value="free-call">
<fieldset class="plan"><legend>What do you want help with?</legend>
<label class="opt"><input type="radio" name="service" value="ai-workflow" checked> <span><b>An AI workflow</b> for my business</span></label>
<label class="opt"><input type="radio" name="service" value="affiliate-network"> <span><b>My own affiliate network</b>, set up and run for me</span></label>
<label class="opt"><input type="radio" name="service" value="not-sure"> <span><b>Not sure yet</b>, let's talk</span></label>
</fieldset>
<div class="two"><div><label for="w-first">First name</label><input id="w-first" type="text" name="first_name" autocomplete="given-name" required></div>
<div><label for="w-last">Last name</label><input id="w-last" type="text" name="last_name" autocomplete="family-name"></div></div>
<div><label for="w-email">Email</label><input id="w-email" type="email" name="email" autocomplete="email" required></div>
<div><label for="w-phone">Phone</label><input id="w-phone" type="tel" name="phone" autocomplete="tel" placeholder="(555) 555-5555" required></div>
<div><label for="w-company">Company name</label><input id="w-company" type="text" name="company" autocomplete="organization" required></div>
<div><label for="w-site">Website</label><input id="w-site" type="text" name="website" placeholder="yourcompany.com"></div>
<div><label for="w-industry">What does your business do?</label><input id="w-industry" type="text" name="industry" placeholder="For example: plumbing, personal injury law, dental office"></div>
<div class="two"><div><label for="w-team">Team size</label><select id="w-team" name="team_size" required><option value="">Pick one</option><option>Just me</option><option>2-10</option><option>11-50</option><option>51+</option></select></div>
<div><label for="w-rev">Monthly revenue</label><select id="w-rev" name="monthly_revenue" required><option value="">Pick one</option><option>Under $10K</option><option>$10K-$50K</option><option>$50K-$250K</option><option>$250K+</option></select></div></div>
<div><label for="w-when">When do you want to start?</label><select id="w-when" name="timeline" required><option value="">Pick one</option><option>Right away</option><option>In the next 30 days</option><option>In 1-3 months</option><option>Just exploring</option></select></div>
<div><label for="w-leads">How do customers reach you today?</label><input id="w-leads" type="text" name="lead_sources" placeholder="Calls, website form, DMs, referrals..."></div>
<div><label for="w-notes">Anything you want to add</label><textarea id="w-notes" name="message" rows="5" placeholder="What you're doing now, the tasks that eat your time, what you'd love AI to handle"></textarea></div>"""
# Each workflow video on the sign-up page: ?kw=<keyword> shows that one; no keyword shows the picker.
# (keyword, label, video file in /assets/ai/, headline, line under it, guide slug, service)
WF_VIDEOS = [
 ("chair", "Dental practices", "dental", "Every call answered. Every chair filled.", "AI answers every call, books new patients and fills cancellations from your waitlist.", "ai-dental-front-desk-workflow", "ai-workflow"),
 ("flood", "Restoration companies", "restoration", "The job goes to whoever answers first", "AI answers the 2 AM call and gets your crew moving.", "ai-water-damage-workflow", "ai-workflow"),
 ("plumber", "Plumbers", "plumbing", "Every missed call is a job for the next plumber", "AI picks up, books the job and only wakes you up for the real emergencies.", "plumbing-emergency-playbook", "ai-workflow"),
 ("listing", "Real estate agents", "real-estate", "Turn \"What's my home worth?\" into listings", "AI answers every home-value lead and follows up until they're ready to talk.", "ai-listing-workflow", "ai-workflow"),
 ("booked", "Law firms: your website", "attorneys", "The client signs with the firm that answers first", "A website with AI that answers injury clients and books them with your firm.", "website-books-injury-clients", "ai-workflow"),
 ("retainer", "Law firms: intake", "retainer", "From first text to signed retainer", "AI handles the intake, step by step, and brings your team in when it needs them.", "first-text-to-signed-retainer", "ai-workflow"),
 ("build", "The front desk that thinks", "build", "A front desk that thinks", "See how an AI front desk gets built for a business like yours.", "front-desk-that-thinks", "ai-workflow"),
 ("mortgage", "Mortgage lead gen", "mortgage", "Every mortgage lead called", "AI calls every lead, qualifies them and sends the good ones to your lenders.", "ai-mortgage-lead-workflow", "ai-workflow"),
 ("arbitrage", "Lead gen arbitrage", "arbitrage", "Buy the click. Sell the lead.", "How lead gen arbitrage works, step by step, with example numbers.", "lead-gen-arbitrage-map", "affiliate-network"),
 ("network", "Your own creator network", "network", "Own your attention instead of renting it", "See how a creator network gets your business in front of new customers.", "owned-attention-playbook", "not-sure"),
 ("partners", "Your own affiliate program", "partners", "Let your people sell it for you", "Your customers, partners and fans promote your offer, and AI agents run the program.", "launch-your-affiliate-program", "affiliate-network"),
 ("operator", "Your own affiliate network", "operator", "Own the network", "Build your own affiliate network with AI. No product to build.", "own-your-affiliate-network", "affiliate-network"),
]
import json as _json
WF_JSON = _json.dumps({k: dict(label=l, v=v, h=h, p=p, g=g, s=s) for k, l, v, h, p, g, s in WF_VIDEOS}, ensure_ascii=False).replace("<", "\\u003c")
WF_PICK = "".join(f'<a href="/workflow/?kw={k}"><img src="/assets/ai/{v}.jpg" alt="" loading="lazy"><span>{e(l)} &rarr;</span></a>' for k, l, v, h, p, g, s in WF_VIDEOS)
WF_SCRIPT = """<script>(function(){var W=__D__,q=new URLSearchParams(location.search),k=(q.get("kw")||"").toLowerCase();if(!k&&q.get("want")==="affiliate-network")k="partners";var w=W[k],box=document.getElementById("wf-show"),pick=document.getElementById("wf-pick");if(!w)return;
document.getElementById("wf-h").textContent=w.h;document.getElementById("wf-p").textContent=w.p;document.getElementById("wf-tag").textContent=w.label;
var v=document.getElementById("wf-v");v.poster="/assets/ai/"+w.v+".jpg";v.src="/assets/ai/"+w.v+".mp4";
var g=document.getElementById("wf-g");if(w.g){g.href="/guides/"+w.g+"/";g.hidden=false}
var r=document.querySelector('input[name="service"][value="'+w.s+'"]');if(r&&!q.get("want"))r.checked=true;
box.hidden=false;document.getElementById("wf-top").hidden=true;pick.parentNode.appendChild(pick);document.getElementById("wf-pick-h").textContent="See the other workflows";
})();</script>""".replace("__D__", WF_JSON)
WF_CSS = """<style>.wf-show{display:grid;grid-template-columns:1fr 330px;gap:48px;align-items:center;text-align:left;margin-bottom:40px}.wf-show[hidden]{display:none}.wf-show h1{font-family:"Lora",serif;color:var(--ink);font-size:clamp(32px,4.4vw,50px);line-height:1.08;margin:8px 0 14px}.wf-show .lede{font-size:18px;line-height:1.55;margin:0 0 22px;max-width:46ch}.wf-cta{display:flex;gap:12px;flex-wrap:wrap}.wf-vid{background:var(--navy);padding:10px;border-radius:28px;box-shadow:0 24px 60px rgba(15,27,45,.28)}.wf-vid video{display:block;width:100%;aspect-ratio:9/16;border-radius:20px;background:#000}.wf-pick{margin:34px 0}.wf-pick h3{font-family:"Lora",serif;color:var(--ink);font-size:24px;margin:0 0 16px}.wf-pick .g{display:grid;grid-template-columns:repeat(6,1fr);gap:14px}.wf-pick a{display:block;background:var(--paper);border:1px solid var(--line);border-radius:16px;overflow:hidden;text-decoration:none;color:inherit;text-align:left}.wf-pick img{display:block;width:100%;aspect-ratio:4/5;object-fit:cover;object-position:top}.wf-pick span{display:block;padding:10px 12px;font-weight:600;color:var(--ink);font-size:15px;line-height:1.3}@media(max-width:860px){.wf-show{grid-template-columns:minmax(0,1fr);gap:24px}.wf-vid{max-width:330px;width:100%;justify-self:center;box-sizing:border-box}.wf-pick .g{grid-template-columns:repeat(2,minmax(0,1fr))}}</style>"""
workflow = head("Work with Eric | Eric Beer", "Tell us about your business, then book a free call: an AI workflow or your own affiliate network, built for you.", "/workflow/") + f"""
<body data-keyword="">
{nav('')}
<main><section class="block contact workflow"><div class="wrap">
<div class="wf-show" id="wf-show" hidden><div><div class="script" id="wf-tag"></div><h1 id="wf-h"></h1><p class="lede" id="wf-p"></p>
<div class="wf-cta"><a class="btn btn-primary" href="#book">Book a free call &rarr;</a><a class="btn btn-ghost" id="wf-g" href="/guides/" hidden>Get the free guide</a></div></div>
<div class="wf-vid"><video id="wf-v" controls playsinline preload="none"></video></div></div>
<div id="wf-top"><div class="script">for business owners</div>
<h2>Work with us</h2>
<p class="sub">Tell us about your business, then book a free call. We'll build your AI workflow, or set up and run your own affiliate network.</p></div>
<div class="wf-pick" id="wf-pick"><h3 id="wf-pick-h">Watch a workflow</h3><div class="g">{WF_PICK}</div></div>
<div class="grid" id="book">
<div class="panel">
<h3>Ways to start</h3>
<ul class="ways"><li><b>Do it yourself:</b> grab a <a href="/guides/">free step-by-step guide</a>.</li><li><b>Join the community:</b> <a href="/#work-with-eric">learn it with us</a>.</li><li><b>Done for you:</b> fill out this form and book a free call.</li></ul>
<h3 style="margin-top:22px">How it works</h3>
<ol class="steps"><li><b>Tell us about your business.</b> Two minutes, right here.</li><li><b>Book your call</b> on the next screen.</li><li><b>We talk it through</b> and show you how to put it to work.</li></ol>
</div>
<div class="panel">
<form class="form" data-form="workflow" action="https://services.leadconnectorhq.com/hooks/Xq2iuMgGjsWRjh9q58Ii/webhook-trigger/6aa5f268-4cb9-4a6b-a068-58cd4b644894" method="post">
{WF_FIELDS}
{CONSENT.replace("Not required to get the guide.", "Not required.")}
<button class="btn btn-primary" type="submit">Next: book my call</button>
<div class="msg" role="status" aria-live="polite"></div>
<p class="note">We'll use this to prepare for your call. You'll also get my weekly newsletter about using AI in your business. Unsubscribe anytime.</p>
</form>
<div class="book" id="book-free" hidden><h3>Pick a time for your free call</h3><iframe title="Book a free call" data-src="{CAL_FREE}" loading="lazy"></iframe><p class="note"><a href="{CAL_FREE}" target="_blank" rel="noopener">Open the calendar in a new tab</a></p></div>
</div>
</div>
</div></section></main>
{FOOT}
{WF_CSS}{WF_SCRIPT}
<style>.workflow textarea{{width:100%;padding:13px 16px;border:1px solid var(--line);border-radius:12px;font-family:inherit;font-size:16px;background:#fff;color:var(--ink);resize:vertical;box-sizing:border-box}}.workflow .two{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}.workflow .steps,.workflow .ways{{text-align:left;padding-left:20px;line-height:1.6}}.workflow .steps li,.workflow .ways li{{margin-bottom:8px}}.workflow .plan{{border:0;padding:0;margin:0 0 6px}}.workflow .plan legend{{font-weight:600;margin-bottom:8px}}.workflow .opt{{display:flex;gap:10px;align-items:flex-start;border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin-bottom:10px;background:#fff;cursor:pointer;line-height:1.45}}.workflow .opt input{{margin-top:4px}}.workflow select{{width:100%;padding:13px 16px;border:1px solid var(--line);border-radius:12px;font-family:inherit;font-size:16px;background:#fff;color:var(--ink)}}.workflow .book iframe{{width:100%;height:900px;border:0;border-radius:12px;background:#fff}}@media(max-width:600px){{.workflow .two{{grid-template-columns:1fr}}}}</style>
</body></html>"""
write("/workflow/", workflow)


# ---------- privacy ----------
privacy = head("Privacy | Eric Beer", "How Eric Beer handles your information.", "/privacy/") + f"""
<body>
{nav('')}
<main><section class="block"><div class="wrap" style="max-width:720px;text-align:left">
<h2>Privacy</h2>
<p>When you sign up for a guide, my newsletter or a call, I collect the name, email and phone number you give me, plus which guide you asked for. I use it to send you what you asked for, my weekly newsletter, and offers I think can help you. You can unsubscribe from email at any time with the link in every email, and stop texts by replying STOP.</p>
<p>I store your information in my CRM (GoHighLevel). I don't sell your information. This site doesn't use advertising trackers; it remembers on your own device that you've signed up, so you don't have to fill the form twice.</p>
<p>To have your information removed, use the <a href="/contact/">contact form</a>.</p>
</div></section></main>
{FOOT}
</body></html>"""
write("/privacy/", privacy)

# ---------- 404, CNAME, robots, sitemap ----------
write("/404.html", head("Not found | Eric Beer", "Page not found.", "/404") + f"<body>{nav('')}<main><section class='block'><div class='wrap'><div class='script'>oops</div><h2>That page wandered off</h2><p class='sub'>Try the free guides instead.</p><a class='btn btn-primary' href='/guides/'>Browse free guides</a></div></section></main>{FOOT}</body></html>")
# CNAME is written once ericbeer.ai DNS points at GitHub Pages
if os.environ.get("EB_DOMAIN"): open(os.path.join(ROOT, "CNAME"), "w").write("ericbeer.ai\n")
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
import niche_pages
AI_URLS = niche_pages.build(globals())
urls = ["/", "/guides/", "/contact/", "/privacy/", "/help/", "/workflow/"] + [f"/guides/{g['slug']}/" for g in G] + AI_URLS
open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}{u}</loc></url>" for u in urls) + "</urlset>\n")
print("built", len(urls), "pages")
