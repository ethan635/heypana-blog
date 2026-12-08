import json, html
BASE="https://www.heypana.ai/blog/"
CTA="https://www.heypana.ai/?ref=blog"
SRC="https://about.fb.com/news/2026/04/introducing-muse-spark-meta-superintelligence-labs/"
ARROW='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M7 7h10v10"/></svg>'
def page(title,desc,url,body,rel,ld,ogtype="website"):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="{ogtype}"><meta property="og:site_name" content="Pana"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}assets/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{html.escape(title)}"><meta name="twitter:description" content="{html.escape(desc)}"><meta name="twitter:image" content="{BASE}assets/og.jpg">
<link rel="preload" href="{rel}assets/fonts/font-81bf124d1741.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{rel}assets/blog.css">
{"".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in ld)}
</head><body><header class="topbar"><a class="brandmark" href="{rel}">Pana<b>.</b></a><nav class="tn"><a class="btn" href="{CTA}"><span>Get Pana</span>{ARROW}</a></nav></header>
<main class="wrap">{body}</main>
<footer class="pana-footer"><a class="footer-wordmark" href="{CTA}">Pana<span>.</span></a><div class="footer-bottom"><span>Made by Palo Alto Collaboration Company</span><span><a href="https://www.heypana.ai/pana-privacy">Privacy</a><a href="https://www.heypana.ai/pana-terms">Terms</a></span></div></footer></body></html>'''

faq=[
("Is Pana a replacement for Meta AI?","Not exactly. Meta AI with Muse Spark is an assistant built into Meta's apps and glasses. Pana is a personal assistant that runs on its own machine and does work in your real accounts. Many people could use both."),
("Which one is better for everyday questions?","For quick answers, voice chat, photos of the world around you, and shopping across Marketplace, Meta AI is the more direct fit. It is available inside WhatsApp, Instagram, Facebook, Messenger and Threads, per Meta."),
("Which one is better for getting work done in my own accounts?","Pana. It runs 24/7 on its own machine, works inside the accounts you connect, and builds personal tools for you. Meta's announcement describes Meta AI as an assistant that answers, sees, and builds shareable mini-apps, not one that operates your accounts."),
("Does Pana use its own AI model?","No. Pana works with the Claude or ChatGPT plan you already have. Meta AI runs on Muse Spark, Meta's own model."),
("Can I get Pana today?","Pana is in invite beta. You can request access at heypana.ai."),
]
art_title="Pana vs Meta Muse: which AI assistant is right for you?"
art_desc="A factual comparison of Pana and Meta AI powered by Muse Spark: what each does, where each wins, and who should pick which."
art_url=BASE+"pana-vs-meta-muse/"
c=lambda t:f'<a href="{SRC}" rel="noopener">{t}</a>'
body=f'''<article><p class="paren">Comparison · December 2026</p><h1>Pana vs Meta Muse</h1>
<p class="lede" style="margin-top:0">Meta's Muse Spark and Pana both promise a personal AI. They are built for different jobs. Here is what each one does, based on Meta's own announcement and how Pana works.</p>
<h2>The short answer</h2>
<p>Pick <strong>Meta AI with Muse Spark</strong> if you want a fast assistant inside the apps you already use: voice chat, live camera help, shopping and answers in WhatsApp, Instagram and Facebook. Pick <strong>Pana</strong> if you want a right hand that does work for you in your own accounts, around the clock, and builds tools just for you.</p>
<h2>What is Meta Muse?</h2>
<p>Muse Spark is "the first in a new series of large language models built by Meta Superintelligence Labs," announced on April 8, 2026 ({c("Meta Newsroom")}). Meta says it now powers the Meta AI assistant in the Meta AI app and meta.ai, with Instant and Thinking modes, and that Meta AI "can launch multiple subagents in parallel to tackle your question."</p>
<p>In a May 12, 2026 update, Meta said Muse Spark brings voice conversations and live AI to the Meta AI app, Marketplace search in shopping mode, a rollout to Ray-Ban Meta and Oakley Meta glasses in the US and Canada, and Meta AI across WhatsApp, Instagram, Facebook, Messenger and Threads ({c("source")}).</p>
<h2>What is Pana?</h2>
<p>Pana is your right hand: a personal AI that runs 24/7 on its own machine, does work in your real accounts, and builds personal tools (we call them tricks) that can replace paid SaaS. It uses the Claude or ChatGPT plan you already pay for. Pana is in invite beta.</p>
<h2>Pana vs Muse at a glance</h2>
<table><thead><tr><th></th><th>Meta AI (Muse Spark)</th><th>Pana</th></tr></thead><tbody>
<tr><td>Made by</td><td>Meta Superintelligence Labs</td><td>Palo Alto Collaboration Company</td></tr>
<tr><td>AI model</td><td>Muse Spark, Meta's own</td><td>Your Claude or ChatGPT plan</td></tr>
<tr><td>Where it lives</td><td>Meta AI app, meta.ai, WhatsApp, Instagram, Facebook, Messenger, Threads, Meta glasses</td><td>Its own always-on machine, reached from the Pana app</td></tr>
<tr><td>Voice and live camera</td><td>Yes, per Meta</td><td>Not its focus</td></tr>
<tr><td>Smart glasses</td><td>Ray-Ban Meta, Oakley Meta, Meta Ray-Ban Display</td><td>No</td></tr>
<tr><td>Shopping</td><td>Shopping mode with Marketplace and creator content</td><td>Can shop and research on the web for you</td></tr>
<tr><td>Works in your own accounts</td><td>Not described in Meta's announcement</td><td>Yes, in the accounts you connect</td></tr>
<tr><td>Runs tasks 24/7</td><td>Not described</td><td>Yes</td></tr>
<tr><td>Builds tools for you</td><td>Websites and mini-games from a prompt, shareable</td><td>Personal tools (tricks) that keep your data and run ongoing</td></tr>
<tr><td>Availability</td><td>Rolling out, starting in the US</td><td>Invite beta</td></tr>
</tbody></table>
<h2>Where Meta Muse wins</h2>
<ul><li><strong>Reach.</strong> Meta AI is already inside apps billions of people use ({c("Meta")}). Pana is a separate app in invite beta.</li>
<li><strong>Voice, camera and glasses.</strong> Natural voice with interruptions, live AI from your camera, and support on Meta glasses. Pana does not offer glasses support.</li>
<li><strong>Social and shopping context.</strong> Answers draw on public posts, Reels and Marketplace listings near you. Pana does not have that Meta content.</li>
<li><strong>No AI plan needed.</strong> Meta AI runs on Meta's model. Pana needs your own Claude or ChatGPT plan.</li></ul>
<h2>Where Pana wins</h2>
<ul><li><strong>It does the work, not just the answer.</strong> Pana acts in your real accounts, like email, calendar or project tools you connect.</li>
<li><strong>Always on.</strong> Pana runs 24/7 on its own machine, so long jobs keep going after you close the app.</li>
<li><strong>Tools built for you.</strong> Pana builds personal tools that track and run things for you, which can stand in for paid SaaS.</li>
<li><strong>Your model choice.</strong> Bring the Claude or ChatGPT plan you already trust.</li>
<li><strong>A private instance.</strong> Each Pana runs on its own dedicated machine.</li></ul>
<div class="cta"><h2>Want a right hand that gets things done?</h2><p>Pana works in your accounts, around the clock.</p><a class="btn" href="{CTA}"><span>Try Pana</span>{ARROW}</a></div>
<h2>Who should choose which?</h2>
<h3>Choose Meta AI with Muse Spark if</h3><p>You live in WhatsApp and Instagram, want quick answers and voice, use Meta glasses, or shop on Marketplace.</p>
<h3>Choose Pana if</h3><p>You want to hand off real tasks, keep work running while you sleep, and replace a few subscriptions with tools made for you.</p>
<h2>FAQ</h2>
{"".join(f"<h3>{q}</h3><p>{a}</p>" for q,a in faq)}
<h2>Sources</h2><ul><li>{c("Meta, “Introducing Muse Spark: MSL’s First Model, Purpose-Built to Prioritize People,” April 8, 2026, updated May 12, 2026")}</li></ul>
<div class="cta"><h2>Your right hand.</h2><a class="btn" href="{CTA}"><span>Get Pana</span>{ARROW}</a></div>
</article>'''
ld=[{"@context":"https://schema.org","@type":"Article","headline":art_title,"description":art_desc,"datePublished":"2026-12-08","dateModified":"2026-12-08","image":BASE+"assets/og.jpg","mainEntityOfPage":art_url,"author":{"@type":"Organization","name":"Pana"},"publisher":{"@type":"Organization","name":"Palo Alto Collaboration Company"}},
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}]
open("pana-vs-meta-muse/index.html","w").write(page(art_title,art_desc,art_url,body,"../",ld,"article"))
idx=f'''<section class="hero"><h1>The Pana blog</h1><p class="lede">Comparisons, how-tos and answers about getting a personal AI to do real work.</p></section>
<ul class="cards"><li><a href="pana-vs-meta-muse/"><span class="paren">Comparison</span><h2>Pana vs Meta Muse</h2><p>{art_desc}</p></a></li></ul>
<div class="cta"><h2>Your right hand.</h2><a class="btn" href="{CTA}"><span>Get Pana</span>{ARROW}</a></div>'''
open("index.html","w").write(page("Pana blog: personal AI comparisons and how-tos","Comparisons, how-tos and answers about Pana, your personal AI right hand.",BASE,idx,"",[{"@context":"https://schema.org","@type":"Blog","name":"Pana blog","url":BASE}]))
open("sitemap.xml","w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{BASE}</loc><lastmod>2026-12-08</lastmod></url><url><loc>{art_url}</loc><lastmod>2026-12-08</lastmod></url></urlset>\n')
open("robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
