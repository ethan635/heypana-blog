import json, html
BASE="https://heypana.blog/"
CTA="https://www.heypana.ai/?ref=blog"
SRC="https://about.fb.com/news/2026/04/introducing-muse-spark-meta-superintelligence-labs/"
ARROW='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M7 7h10v10"/></svg>'
REFS={"":"blog","best-ai-personal-assistants-2026":"b-best2026","how-to-build-your-own-tools-with-pana":"b-build","how-to-use-pana":"b-howto","how-to-use-pana-as-a-personal-agent":"b-agent","pana-vs-chatgpt-dots":"b-vs-dots","pana-vs-claude-duet":"b-vs-duet","pana-vs-grok-bot":"b-vs-grok","pana-vs-meta-muse":"b-vs-muse"}
def page(title,desc,url,body,rel,ld,ogtype="website"):
    ref=REFS.get(url.replace(BASE,"").strip("/"),"blog")
    return _page(title,desc,url,body,rel,ld,ogtype).replace(CTA,"https://www.heypana.ai/?ref="+ref)
def _page(title,desc,url,body,rel,ld,ogtype="website"):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="{ogtype}"><meta property="og:site_name" content="Pana"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}assets/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Pana">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{html.escape(title)}"><meta name="twitter:description" content="{html.escape(desc)}"><meta name="twitter:image" content="{BASE}assets/og.jpg">
<link rel="preload" href="{rel}assets/fonts/font-81bf124d1741.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{rel}assets/blog.css">
{"".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in ld)}
</head><body><header class="topbar"><a class="brandmark" href="{rel}">Pana<b>.</b></a><nav class="tn"><a class="btn" href="{CTA}"><span>Join the waitlist</span>{ARROW}</a></nav></header>
<main class="wrap">{body}</main>
<footer class="pana-footer"><a class="footer-wordmark" href="{CTA}">Pana<span>.</span></a><div class="footer-bottom"><span>Made by Palo Alto Collaboration Company</span><span><a href="https://pana-guide.surge.sh/">Guide</a><a href="https://pana-savings.surge.sh/savings-calculator/">Software spend calculator</a><a href="https://www.heypana.ai/pana-privacy">Privacy</a><a href="https://www.heypana.ai/pana-terms">Terms</a></span></div></footer></body></html>'''

exec(open('posts.py').read())
