"""Niche landing pages: /ai/<niche>/ (one per industry reel), the /ai/ hub and /llms.txt.

Content lives in niches.json. Each page: the reel, what AI does, the workflow step by step,
what we build (automations, add-ons, optional website), how it works, real reviews (only when
added to "reviews"), the free guide, FAQs, and the free-call form + calendar.
Called from build.py: urls = niche_pages.build(globals()).
"""
import json, os

UPLOAD_DATES = {"dental": "2026-12-01", "restoration": "2026-11-30", "plumbing": "2026-11-29", "real-estate": "2026-11-30", "attorneys": "2026-11-30"}

CSS = """<style>
.ni .wrap{max-width:1080px}
.ni-hero{padding:56px 0 40px}
.ni-hero .wrap{display:grid;grid-template-columns:1.15fr .85fr;gap:48px;align-items:center}
.ni-hero h1{font-family:"Lora",serif;color:var(--ink);font-size:clamp(34px,4.6vw,54px);line-height:1.06;margin:8px 0 16px}
.ni-hero p.lede{font-size:19px;line-height:1.55;color:var(--body);margin:0 0 24px;max-width:46ch}
.ni-cta{display:flex;gap:12px;flex-wrap:wrap}
.ni-video{justify-self:center;width:100%;max-width:330px;border-radius:28px;background:var(--navy);padding:10px;box-shadow:0 24px 60px rgba(15,27,45,.28)}
.ni-video video{display:block;width:100%;aspect-ratio:9/16;border-radius:20px;background:#000}
.ni-video .cap{color:#C9C2B3;font-size:13px;text-align:center;padding:8px 4px 2px}
.ni h2{font-family:"Lora",serif;color:var(--ink);font-size:clamp(28px,3.6vw,38px);margin:8px 0 10px}
.ni .sec{padding:56px 0;border-top:2px dashed var(--line)}
.ni .center{text-align:center}
.ni .lead2{max-width:62ch;margin:0 auto 28px;color:var(--body);font-size:17px;line-height:1.6}
.ni-grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.ni-card{background:var(--paper);border:1px solid var(--line);border-radius:18px;padding:22px;text-align:left}
.ni-card h3{font-family:"Lora",serif;color:var(--ink);font-size:21px;margin:0 0 8px}
.ni-card p{margin:0;line-height:1.55;color:var(--body)}
.ni-card .num{display:inline-flex;width:34px;height:34px;border-radius:10px;background:var(--blue);color:#fff;font-weight:600;align-items:center;justify-content:center;margin-bottom:12px}
.ni-steps{list-style:none;padding:0;margin:0 auto;max-width:760px;counter-reset:s}
.ni-steps li{counter-increment:s;position:relative;background:var(--paper);border:1px solid var(--line);border-radius:16px;padding:16px 18px 16px 64px;margin-bottom:12px;text-align:left;line-height:1.5}
.ni-steps li:before{content:counter(s);position:absolute;left:16px;top:14px;width:32px;height:32px;border-radius:50%;background:var(--navy);color:#fff;font-weight:600;display:flex;align-items:center;justify-content:center}
.ni-steps b{color:var(--ink)}
.ni-fix{display:inline-block;margin-top:8px;background:#FFF4D6;border:1px solid #F2D98A;color:#6B5310;border-radius:999px;padding:3px 12px;font-size:14px}
.ni-offer .otag{font-family:"Caveat",cursive;color:var(--gold);font-size:22px}
.ni-chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.ni-chips span{background:#EEF3FF;color:var(--blue-deep);border-radius:999px;padding:5px 12px;font-size:14px}
.ni-how{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;counter-reset:h}
.ni-quote{background:var(--paper);border:1px solid var(--line);border-radius:18px;padding:22px;text-align:left}
.ni-quote blockquote{margin:0 0 10px;font-size:18px;line-height:1.5;color:var(--ink)}
.ni-quote .who{color:var(--muted);font-size:14px}
.ni-guides{display:flex;gap:18px;justify-content:center;flex-wrap:wrap}
.ni-guide{display:flex;gap:16px;align-items:center;background:var(--paper);border:1px solid var(--line);border-radius:18px;padding:14px;max-width:460px;text-align:left;text-decoration:none;color:inherit}
.ni-guide img{width:110px;border-radius:10px;flex:none}
.ni-guide b{display:block;color:var(--ink);font-family:"Lora",serif;font-size:19px;margin-bottom:4px}
.ni-faq{max-width:760px;margin:0 auto;text-align:left}
.ni-faq details{background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:14px 18px;margin-bottom:10px}
.ni-faq summary{cursor:pointer;font-weight:600;color:var(--ink)}
.ni-faq p{margin:10px 0 2px;line-height:1.6;color:var(--body)}
.ni-book{display:grid;grid-template-columns:.9fr 1.1fr;gap:28px;text-align:left;align-items:start}
.ni-book .panel{background:var(--paper);border:1px solid var(--line);border-radius:18px;padding:24px}
.ni-book textarea,.ni-book select{width:100%;padding:13px 16px;border:1px solid var(--line);border-radius:12px;font-family:inherit;font-size:16px;background:#fff;color:var(--ink);box-sizing:border-box}
.ni-book .two{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.ni-book .book iframe{width:100%;height:900px;border:0;border-radius:12px;background:#fff}
.ni-book ol{padding-left:20px;line-height:1.6}
.ni-hub{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:18px}
.ni-hub a{display:block;background:var(--paper);border:1px solid var(--line);border-radius:18px;overflow:hidden;text-decoration:none;color:inherit;text-align:left}
.ni-hub img{display:block;width:100%;aspect-ratio:4/5;object-fit:cover;object-position:top}
.ni-hub span{display:block;padding:12px 14px;font-family:"Lora",serif;font-weight:700;color:var(--ink)}
@media(max-width:860px){.ni-hero .wrap,.ni-book{grid-template-columns:1fr}.ni-grid3,.ni-how{grid-template-columns:1fr}.ni-hero{padding-top:32px}}
@media(max-width:600px){.ni-book .two{grid-template-columns:1fr}.ni-guide{flex-direction:column;align-items:flex-start}}
</style>"""

# Copies the website choice into the notes field (the notes reach the CRM contact), before site.js sends the form.
FORM_JS = """<script>document.addEventListener("submit",function(e){var f=e.target;if(!f.matches||!f.matches("[data-form=workflow]"))return;var s=f.querySelector("[name=website_wanted]"),m=f.querySelector("[name=message]");if(s&&m&&s.value&&m.value.indexOf("Website:")!==0)m.value="Website: "+s.value+(m.value?"\\n"+m.value:"");},true);</script>"""


def build(ctx):
    head, nav, FOOT, CONSENT, write, e, SITE, CAL_FREE, ROOT = (ctx[k] for k in ("head", "nav", "FOOT", "CONSENT", "write", "e", "SITE", "CAL_FREE", "ROOT"))
    guides = {g["slug"]: g for g in ctx["G"]}
    N = json.load(open(os.path.join(ROOT, "niches.json")))
    person = {"@type": "Person", "name": "Eric Beer", "url": SITE + "/"}

    def ld(obj):
        return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + "</script>"

    def form(n):
        return f"""<form class="form" data-form="workflow" action="https://services.leadconnectorhq.com/hooks/Xq2iuMgGjsWRjh9q58Ii/webhook-trigger/6aa5f268-4cb9-4a6b-a068-58cd4b644894" method="post">
<input type="hidden" name="type" value="workflow"><input type="hidden" name="plan" value="free-call"><input type="hidden" name="service" value="ai-workflow"><input type="hidden" name="industry" value="{e(n['industry'])}">
<div class="two"><div><label for="w-first">First name</label><input id="w-first" type="text" name="first_name" autocomplete="given-name" required></div>
<div><label for="w-last">Last name</label><input id="w-last" type="text" name="last_name" autocomplete="family-name"></div></div>
<div><label for="w-email">Email</label><input id="w-email" type="email" name="email" autocomplete="email" required></div>
<div><label for="w-phone">Phone</label><input id="w-phone" type="tel" name="phone" autocomplete="tel" placeholder="(555) 555-5555" required></div>
<div><label for="w-company">Business name</label><input id="w-company" type="text" name="company" autocomplete="organization" required></div>
<div><label for="w-site">Website (if you have one)</label><input id="w-site" type="text" name="website" placeholder="yourbusiness.com"></div>
<div><label for="w-web">Do you want a new website too?</label><select id="w-web" name="website_wanted"><option value="">Pick one</option><option>Yes, build me a new website</option><option>No, connect AI to my current website</option><option>Not sure yet</option></select></div>
<div class="two"><div><label for="w-team">Team size</label><select id="w-team" name="team_size" required><option value="">Pick one</option><option>Just me</option><option>2-10</option><option>11-50</option><option>51+</option></select></div>
<div><label for="w-rev">Monthly revenue</label><select id="w-rev" name="monthly_revenue" required><option value="">Pick one</option><option>Under $10K</option><option>$10K-$50K</option><option>$50K-$250K</option><option>$250K+</option></select></div></div>
<div><label for="w-when">When do you want to start?</label><select id="w-when" name="timeline" required><option value="">Pick one</option><option>Right away</option><option>In the next 30 days</option><option>In 1-3 months</option><option>Just exploring</option></select></div>
<div><label for="w-leads">How do customers reach you today?</label><input id="w-leads" type="text" name="lead_sources" placeholder="Calls, website form, DMs, referrals..."></div>
<div><label for="w-notes">Your questions for the call, and what you want AI to handle</label><textarea id="w-notes" name="message" rows="5" placeholder="Ask us anything. Tell us what eats your team's time and what you'd love to hand off."></textarea></div>
{CONSENT.replace("Not required to get the guide.", "Not required.")}
<button class="btn btn-primary" type="submit">Next: pick a time</button>
<div class="msg" role="status" aria-live="polite"></div>
<p class="note">We'll use this to prepare for your call and answer your questions. You'll also get my short daily email about using AI in your business. Unsubscribe anytime.</p>
</form>
<div class="book" id="book-free" hidden><h3>Pick a time for your free call</h3><iframe title="Book a free call" data-src="{CAL_FREE}" loading="lazy"></iframe><p class="note"><a href="{CAL_FREE}" target="_blank" rel="noopener">Open the calendar in a new tab</a></p></div>"""

    urls = []
    for n in N:
        path = f"/ai/{n['slug']}/"
        video, poster = f"/assets/ai/{n['slug']}.mp4", f"/assets/ai/{n['slug']}.jpg"
        wins = "".join(f'<div class="ni-card"><span class="num">{i}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, (t, d) in enumerate(n["wins"], 1))
        steps = "".join(f'<li><b>{e(t)}</b>: {e(d)}' + (f'<br><span class="ni-fix">Fix built in: {e(f)}</span>' if f else "") + "</li>" for t, d, f in n["steps"])
        chips = "".join(f"<span>{e(a)}</span>" for a in n["addons"])
        reviews = n.get("reviews") or []
        rev_html = ""
        if reviews:
            qs = "".join(f'<div class="ni-quote"><blockquote>&ldquo;{e(r["quote"])}&rdquo;</blockquote><div class="who">{e(r["name"])}, {e(r["business"])}'
                         + (f' &middot; {e(r["disclosure"])}' if r.get("disclosure") else "") + "</div></div>" for r in reviews)
            rev_html = f'<section class="sec center"><div class="wrap"><div class="script">real results</div><h2>What {e(n["name"].lower())} say</h2><div class="ni-grid3">{qs}</div></div></section>'
        gl = [(n["guide"], n["guide_title"])] + ([tuple(n["guide2"])] if n.get("guide2") else [])
        gcards = "".join(f'<a class="ni-guide" href="/guides/{s}/"><img src="{guides[s]["cover"] if s in guides else ""}" alt="" loading="lazy"><span><b>{e(t)}</b>Every step and every prompt, free. Build it yourself &rarr;</span></a>' for s, t in gl)
        faqs = n["faqs"] + [
            ["What does it cost?", "It depends on what you pick. We start with the simple automations that pay off fastest and price it on the call. You can add bigger systems later."],
            ["Do I need a new website?", "No. We can connect the automations to the website you have, or build you a new one from your Google listing, reviews and photos if you want it."]]
        faq_html = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faqs)
        schema = [
            {"@context": "https://schema.org", "@type": "Service", "name": f"AI automations for {n['name'].lower()}", "serviceType": "AI automation and workflow setup",
             "description": n["desc"], "provider": person, "areaServed": "US", "audience": {"@type": "BusinessAudience", "name": n["name"]}, "url": SITE + path},
            {"@context": "https://schema.org", "@type": "VideoObject", "name": f"The AI workflow for {n['name'].lower()}", "description": n["sub"],
             "thumbnailUrl": SITE + poster, "contentUrl": SITE + video, "uploadDate": UPLOAD_DATES.get(n["slug"], "2026-12-01")},
            {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]},
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "AI by industry", "item": SITE + "/ai/"},
                {"@type": "ListItem", "position": 2, "name": n["name"], "item": SITE + path}]}]
        if reviews:
            schema[0]["review"] = [{"@type": "Review", "reviewBody": r["quote"], "author": {"@type": "Person", "name": r["name"]}} for r in reviews]
        page = head(n["title"], n["desc"], path, CSS + "".join(ld(s) for s in schema)) + f"""
<body data-keyword="{e(n['keyword'].lower())}" class="ni">
{nav('')}
<main>
<section class="ni-hero"><div class="wrap">
<div><div class="script">AI for {e(n['name'].lower())}</div>
<h1>{e(n['h1'])}</h1>
<p class="lede">{e(n['sub'])}</p>
<div class="ni-cta"><a class="btn btn-primary" href="#book">Book a free call &rarr;</a><a class="btn btn-ghost" href="/guides/{n['guide']}/">Get the free guide</a></div></div>
<div class="ni-video"><video controls playsinline preload="none" poster="{poster}"><source src="{video}" type="video/mp4"></video><div class="cap">The whole workflow in 2 minutes</div></div>
</div></section>

<section class="sec center"><div class="wrap"><div class="script">what AI does for you</div><h2>Built for your {e(n['noun'])}</h2>
<p class="lead2">You know you should be using AI. This is exactly where it fits, and what it handles so your team can work on the business.</p>
<div class="ni-grid3">{wins}</div></div></section>

<section class="sec center"><div class="wrap"><div class="script">the workflow</div><h2>Step by step, with a fix at every step</h2>
<p class="lead2">Every agent has a backup plan. When something goes wrong, it fixes it or brings in the right person.</p>
<ol class="ni-steps">{steps}</ol></div></section>

<section class="sec center ni-offer"><div class="wrap"><div class="script">done for you</div><h2>What we build for you</h2>
<p class="lead2">We build it, connect it to the tools you already use, and set it up so it works for you. Start simple; add more any time.</p>
<div class="ni-grid3">
<div class="ni-card"><div class="otag">the core</div><h3>Your AI workflow</h3><p>The workflow in the video, built for your {e(n['noun'])} and connected to your phone, website, calendar and CRM. Every fix set to your rules, and your team trained.</p></div>
<div class="ni-card"><div class="otag">add-ons</div><h3>Picked by outcome</h3><p>Choose the results you want most. We add them on top, one at a time or all at once.</p><div class="ni-chips">{chips}</div></div>
<div class="ni-card"><div class="otag">optional</div><h3>A beautiful website</h3><p>A fast, modern site built from your Google listing, reviews and photos, with the AI built in. Already have a website? We connect everything to it.</p></div>
</div></div></section>

<section class="sec center"><div class="wrap"><div class="script">how it works</div><h2>Three steps</h2>
<div class="ni-how">
<div class="ni-card"><span class="num">1</span><h3>Tell us about your business</h3><p>Two minutes. Add any questions you want answered on the call.</p></div>
<div class="ni-card"><span class="num">2</span><h3>Free call</h3><p>We map where AI fits, answer your questions and show you what we'd build.</p></div>
<div class="ni-card"><span class="num">3</span><h3>We build it for you</h3><p>We build it, connect everything and train your team, so it works while you run the business.</p></div>
</div></div></section>
{rev_html}
<section class="sec center"><div class="wrap"><div class="script">rather do it yourself?</div><h2>Get the free guide</h2>
<p class="lead2">The full workflow from the video, with every prompt, free.</p><div class="ni-guides">{gcards}</div></div></section>

<section class="sec center"><div class="wrap"><div class="script">questions</div><h2>Common questions</h2><div class="ni-faq">{faq_html}</div></div></section>

<section class="sec" id="book"><div class="wrap"><div class="center"><div class="script">free call</div><h2>Book your free call</h2></div>
<div class="ni-book">
<div class="panel"><h3>What happens next</h3><ol><li><b>Fill out the form.</b> Two minutes, plus any questions you have.</li><li><b>Pick a time</b> on the next screen.</li><li><b>On the call</b> we map your workflow, answer your questions and show you what we'd build.</li></ol>
<p class="note" style="margin-top:14px">Want to try it yourself first? <a href="/guides/{n['guide']}/">Get the free guide</a>.</p></div>
<div class="panel">{form(n)}</div>
</div></div></section>
</main>
{FOOT}
{FORM_JS}
</body></html>"""
        write(path, page)
        urls.append(path)

    hub_cards = "".join(f'<a href="/ai/{n["slug"]}/"><img src="/assets/ai/{n["slug"]}.jpg" alt="" loading="lazy"><span>{e(n["name"])} &rarr;</span></a>' for n in N)
    hub_ld = ld({"@context": "https://schema.org", "@type": "ItemList", "name": "AI workflows by industry",
                 "itemListElement": [{"@type": "ListItem", "position": i, "name": n["name"], "url": f"{SITE}/ai/{n['slug']}/"} for i, n in enumerate(N, 1)]})
    hub = head("AI for Your Business, by Industry | Eric Beer", "See exactly how AI works in your kind of business: dental practices, restoration companies, plumbers, real estate agents and law firms. Watch the workflow, get the free guide, or have us build it.", "/ai/", CSS + hub_ld) + f"""
<body class="ni">
{nav('')}
<main><section class="ni-hero" style="padding-bottom:20px"><div class="wrap" style="display:block;text-align:center">
<div class="script">AI for your business</div><h1>See exactly how AI works in your business</h1>
<p class="lede" style="margin:0 auto 10px">Pick your industry. Watch the 2-minute workflow, get the free guide, or have us build it for you.</p></div></section>
<section class="sec center" style="border-top:0;padding-top:10px"><div class="wrap"><div class="ni-hub">{hub_cards}</div>
<p class="lead2" style="margin-top:30px">Don't see your industry? <a href="/workflow/">Tell us about your business</a> and we'll map where AI fits.</p></div></section></main>
{FOOT}
</body></html>"""
    write("/ai/", hub)
    urls.insert(0, "/ai/")

    lines = ["# Eric Beer (ericbeer.ai)", "",
             "> Eric Beer helps business owners who know they need AI but don't know how to use it. He shows exactly how AI fits each industry, gives the step-by-step guides away free, and builds the AI automations (and optionally a new website) for businesses that want it done for them.", "",
             "## AI workflows by industry"]
    for n in N:
        lines.append(f"- [{n['name']}]({SITE}/ai/{n['slug']}/): {n['sub']}")
    lines += ["", "## Free guides"]
    for g in ctx["G"][:40]:
        lines.append(f"- [{g['short']}]({SITE}/guides/{g['slug']}/): {g['blurb']}")
    lines += ["", "## Work with Eric", f"- [Book a free call]({SITE}/workflow/): tell us about your business and we'll map where AI fits, then build it with you or for you."]
    open(os.path.join(ROOT, "llms.txt"), "w").write("\n".join(lines) + "\n")
    return urls
