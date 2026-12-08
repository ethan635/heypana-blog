# Comparisons against specific products. Every competitor claim links to its official source.
import re, os
DATE="2026-12-08"
DOTS="https://openai.com/index/introducing-dots/"
DOTS_PLUS="https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/"
GPT_P="https://openai.com/chatgpt/pricing/"
DUET="https://claude.com/resources/articles/claude-duet"
DUET_P="https://claude.com/product/claude-duet"
CL_P="https://claude.com/pricing"
GB="https://grok.com/news/introducing-grok-bot"
MUSE="https://ai.meta.com/muse/"
TRICKS="https://www.heypana.ai/trick-catalog"
def L(u,t): return f'<a href="{u}" rel="noopener">{t}</a>'
def I(slug,t,rel="../"): return f'<a href="{rel}{slug}/">{t}</a>'
def table(head,rows):
    return '<div class="tw"><table><thead><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def shot(name,alt,cap,rel="../"): return f'<figure class="shot"><img src="{rel}assets/img/guide-{name}.webp" alt="{alt}" width="1280" height="900"><figcaption>{cap} From the Pana Guide.</figcaption></figure>'
def faqhtml(f): return '<h2 id="faq">Questions people ask</h2>'+"".join(f"<h3>{q}</h3><p>{a}</p>" for q,a in f)
PANA_IS=f'''<p>Pana is your right hand: a personal AI with its own private, dedicated computer. It works in the real apps you connect, such as Gmail, Google Calendar, Google Drive, Slack, Notion and GitHub, remembers your people, projects and preferences, and builds the apps you need, called {L(TRICKS,"tricks")}, so you stop paying for software you could simply ask for, and runs them for you. It asks before it sends, pays, posts or deletes. With Circle, your Pana can also work with the Panas of people you invite, such as your company or your family. It works with your Claude Pro or Max plan or your ChatGPT plan, with no API key to manage. Pana is free during its beta and is made by Palo Alto Collaboration Company.</p>'''
def CTA_MID(h,p): return f'<div class="cta"><h2>{h}</h2><p>{p}</p><a class="btn" href="{CTA}"><span>Join the waitlist</span>{ARROW}</a></div>'
CTA_END=f'<div class="cta"><h2>Apps should be free.</h2><p>Free during the beta. Bring your Claude or ChatGPT plan.</p><a class="btn" href="{CTA}"><span>Join the waitlist</span>{ARROW}</a></div>'
POSTS=[]
def post(slug,kind,h1,title,desc,lede,body,faq,sources):
    url=BASE+slug+"/"
    heads=re.findall(r'<h2 id="([^"]+)">([^<]+)</h2>',body)+[("faq","Questions people ask")]
    toc='<nav class="toc"><span class="paren">On this page</span><ol>'+"".join(f'<li><a href="#{i}">{t}</a></li>' for i,t in heads)+'</ol></nav>'
    src="<h2>Sources</h2><ul>"+"".join(f"<li>{L(u,t)}</li>" for t,u in sources)+"</ul>"
    html_=f'<article><nav class="crumbs"><a href="../">Blog</a> / {kind}</nav><p class="paren">{kind} · December 8, 2026</p><h1>{h1}</h1><p class="lede">{lede}</p>{toc}{body}{faqhtml(faq)}{src}{CTA_END}</article>'
    ld=[{"@context":"https://schema.org","@type":"Article","headline":title,"description":desc,"datePublished":DATE,"dateModified":DATE,"image":BASE+"assets/og.jpg","mainEntityOfPage":url,"author":{"@type":"Organization","name":"Pana"},"publisher":{"@type":"Organization","name":"Palo Alto Collaboration Company"}},
        {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',a)}} for q,a in faq]},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Blog","item":BASE},{"@type":"ListItem","position":2,"name":h1,"item":url}]}]
    os.makedirs(slug,exist_ok=True)
    open(f"{slug}/index.html","w").write(page(title,desc,url,html_,"../",ld,"article"))
    POSTS.append((slug,kind,h1,desc))
def H(i,t): return f'<h2 id="{i}">{t}</h2>'
def how(name,srcs): return H("method",f"How did we compare Pana and {name}?")+f"<p>We read {name}'s official announcement and product pages on December 8, 2026 ({srcs}) and compared them with how Pana works today. Every {name} fact below links to its source. Where a detail such as a price is not stated by the maker, we say so instead of guessing.</p>"

# ---------------- Shared comparison pieces ----------------
def DISC(name): return f'<p class="disclosure"><strong>We make Pana, so we are biased.</strong> We have tried to be fair to {name}: every claim about it links to its maker\'s own page, we start with where it is genuinely better than us, and then we explain how we differ. The choice is yours.</p>'
def SHOTS_WORKS(): return shot("works","Pana Guide chapter showing how Pana plans and acts in your real tools","How Pana works.")
def SHOTS_TRICKS(): return shot("tricks","Pana Guide chapter showing how to build a trick in four steps","Build a trick in four steps.")
def SHOTS_PRIV(): return shot("privacy","Pana Guide chapter on privacy and approvals","Privacy: your own dedicated instance, and Pana checks with you before it sends, posts or deletes.")
PANA_DIFF_COMMON=f'''<li><strong>A private, dedicated computer per person.</strong> Your Pana's instance is yours alone.</li>
<li><strong>Your existing plan.</strong> Pana works with your Claude Pro or Max plan or your ChatGPT plan, signed in without an API key.</li>
<li><strong>New tricks for old tools.</strong> Pana builds tricks, apps with their own screens and saved data that you keep and change by asking, instead of another subscription ({L(TRICKS,"catalog")}).</li>
<li><strong>Circle.</strong> Invite the people you work with, and your Pana can work with theirs and share tricks.</li>
<li><strong>Free in beta.</strong> No Pana fee during the beta on top of the plan you already have.</li>'''
def CHOOSE(name,them,us): return H("choose","Which should you choose?")+f"<p>{them} {us} We would rather you pick the one that fits than pick us by default.</p>"

# ---------------- Pana vs ChatGPT dots ----------------
post("pana-vs-chatgpt-dots","Comparison","Pana vs ChatGPT dots",
"Pana vs ChatGPT dots: an honest comparison from the makers of Pana | Pana",
"Pana vs OpenAI's ChatGPT dots, written by the team that makes Pana: where dots are better, how Pana differs, and sources for every claim.",
"We make Pana, so we are biased. OpenAI's dots and Pana share an idea: an AI with a computer of its own that does real work for you. Here is where dots are genuinely better, how Pana differs, and how to choose.",
f'''{DISC("ChatGPT dots")}
{how("ChatGPT dots",L(DOTS,"OpenAI"))}
{H("what","What are ChatGPT dots?")}
<p>OpenAI introduced dots on September 29, 2026 as "always-on agents built to handle everything." Each dot is powered by GPT‑6 Astra, has "their own cloud computer," learns from feedback, and "can work towards your goals 24/7." Through OpenAI's plugins, dots "can readily connect to over 4,000 apps" ({L(DOTS,"OpenAI")}). On November 3, 2026 OpenAI added GPT‑6.1 Terra to the models that power dots ({L(DOTS,"OpenAI")}).</p>
<p>You reach your dot through ChatGPT, Slack or Teams, and you can talk to it on a voice call. You can open its computer to inspect its work, and with your permission it can also connect to your laptop ({L(DOTS,"OpenAI")}). OpenAI began the rollout on Pro, Business Premium and Enterprise plans in eligible markets, and later said dots are available with ChatGPT Plus worldwide ({L(DOTS_PLUS,"OpenAI")}).</p>
{H("pana","What is Pana?")}{PANA_IS}
{SHOTS_WORKS()}
{H("better","Where are ChatGPT dots genuinely better than us?")}
<ul><li><strong>Slack and Teams.</strong> Your dot works inside the chat tools your team already uses ({L(DOTS,"OpenAI")}). Pana lives in its own app.</li>
<li><strong>A much larger app catalog.</strong> OpenAI cites over 4,000 apps through plugins ({L(DOTS,"OpenAI")}).</li>
<li><strong>Voice calls.</strong> You can hop on a call with your dot ({L(DOTS,"OpenAI")}).</li>
<li><strong>Your laptop, with permission.</strong> A dot can connect to your own computer ({L(DOTS,"OpenAI")}).</li>
<li><strong>Built by the model maker.</strong> Dots run on OpenAI's newest models directly, with company features such as specialist dots for access management ({L(DOTS,"OpenAI")}).</li></ul>
{H("glance","How do Pana and ChatGPT dots compare at a glance?")}
{table(["","ChatGPT dots","Pana"],[
["Made by","OpenAI","Palo Alto Collaboration Company"],
["AI model",f"GPT‑6 Astra, plus GPT‑6.1 Terra ({L(DOTS,'source')})","Works with your Claude Pro or Max plan or your ChatGPT plan"],
["Own computer",f"Yes, a cloud computer ({L(DOTS,'source')})","Yes, a private, dedicated instance per person"],
["Where you talk to it",f"ChatGPT, Slack, Teams, voice calls ({L(DOTS,'source')})","The Pana app on iOS, Android and the web"],
["Apps",f"Over 4,000 through plugins ({L(DOTS,'source')})","Gmail, Google Calendar, Google Drive, Slack, Notion, GitHub and more"],
["Builds you tools",f"Finished work such as decks, apps and fixes ({L(DOTS,'source')})","Apps (tricks) with their own screens and saved data"],
["Price","Included in eligible ChatGPT plans. OpenAI's dots posts do not state a separate price","Free in beta, with your own Claude or ChatGPT plan"]])}
{H("differ","How does Pana differ?")}
<ul>{PANA_DIFF_COMMON}</ul>
{SHOTS_TRICKS()}
{CHOOSE("ChatGPT dots","If your work runs through Slack or Teams, you need a very wide set of app connections, or you want everything inside ChatGPT, dots are a strong fit.","If you want a personal right hand on its own private instance that builds apps you keep and works with the Claude or ChatGPT plan you already have, Pana may suit you better.")}
<p>See also {I("pana-vs-claude-duet","Pana vs Claude Duet")} and {I("best-ai-personal-assistants-2026","AI personal assistants worth knowing in 2026")}.</p>''',
[("Can I use Pana with my ChatGPT subscription?","Yes. Pana works with a paid ChatGPT plan. You sign in to it, with no API key to create."),
("Do ChatGPT dots have their own computer?","Yes. OpenAI says each dot has its own cloud computer, and you can open it to inspect its work."),
("Which ChatGPT plans include dots?","OpenAI began with Pro, Business Premium and Enterprise in eligible markets and later announced dots for ChatGPT Plus worldwide. Check OpenAI's pricing page for current plan prices."),
("How much does Pana cost?","Pana is free during its beta. You use your own Claude or ChatGPT plan.")],
[("OpenAI, “Introducing dots,” September 29, 2026, updated November 3, 2026",DOTS),("OpenAI, “Bringing dots to more people in ChatGPT”",DOTS_PLUS),("OpenAI, ChatGPT pricing",GPT_P)])

# ---------------- Pana vs Claude Duet ----------------
post("pana-vs-claude-duet","Comparison","Pana vs Claude Duet",
"Pana vs Claude Duet: an honest comparison from the makers of Pana | Pana",
"Pana vs Anthropic's Claude Duet, written by the team that makes Pana: where Duet is better, how Pana differs, and sources for every claim.",
"We make Pana, so we are biased. Anthropic's Claude Duet is a proactive agent that keeps working when you step away. Here is where Duet is genuinely better, how Pana differs, and how to choose.",
f'''{DISC("Claude Duet")}
{how("Claude Duet",L(DUET,"Anthropic"))}
{H("what","What is Claude Duet?")}
<p>Anthropic opened a research preview of Claude Duet on October 21, 2026, "a new app where Claude works as a proactive agent. It comes to you with what needs your attention, completes tasks you ask of it, keeps working even when you step away, and checks with you before it acts on your behalf" ({L(DUET,"Anthropic")}). It is built around Claude Opus 5.5 ({L(DUET,"Anthropic")}).</p>
<p>Each morning Duet sends a short brief on the most important items across your connected apps, and during the day it messages you when something needs your attention. It is a standalone app on iOS and Android and on claude.ai. In the preview it is included in Pro, Max and Ultra plans, uses the same usage limits as the rest of Claude, and starts with US subscribers by waitlist ({L(DUET,"Anthropic")}). Anthropic says Duet "never directly sees your passwords or sign-in tokens."</p>
{H("pana","What is Pana?")}{PANA_IS}
{SHOTS_WORKS()}
{H("better","Where is Claude Duet genuinely better than us?")}
<ul><li><strong>Built by the model maker.</strong> Duet shares your Claude account, memory, skills and connectors ({L(DUET_P,"Anthropic")}).</li>
<li><strong>A daily brief out of the box.</strong> Duet decides what needs you and what can wait ({L(DUET,"Anthropic")}).</li>
<li><strong>Published safety work.</strong> Anthropic describes classifiers for actions and sensitive information, red teaming and a bug bounty ({L(DUET,"Anthropic")}).</li>
<li><strong>Same subscription.</strong> If you already pay for Claude, Duet is part of the same subscription ({L(DUET,"Anthropic")}).</li></ul>
{H("glance","How do Pana and Claude Duet compare at a glance?")}
{table(["","Claude Duet","Pana"],[
["Made by","Anthropic","Palo Alto Collaboration Company"],
["AI model",f"Claude Opus 5.5 ({L(DUET,'source')})","Works with your Claude Pro or Max plan or your ChatGPT plan"],
["Proactive",f"Morning brief and alerts ({L(DUET,'source')})","Routines on a schedule you set"],
["Asks before acting",f"Yes ({L(DUET,'source')})","Yes, before it sends, posts, buys or deletes"],
["Builds you tools",f"Dashboards, forecasts, prototypes, web apps ({L(DUET,'source')})","Apps (tricks) with their own screens and saved data"],
["Availability",f"Research preview, US, waitlist ({L(DUET,'source')})","Invite only beta"],
["Price","Included in Pro, Max and Ultra. Anthropic's Duet post does not state a separate price","Free in beta, with your own Claude or ChatGPT plan"]])}
{H("differ","How does Pana differ?")}
<ul>{PANA_DIFF_COMMON}</ul>
{SHOTS_PRIV()}
{CHOOSE("Claude Duet","If you are a US Claude subscriber and want a morning brief and alerts inside Anthropic's own apps, Duet is a strong fit.","If you want a right hand on its own private instance that builds apps you keep, works with the Panas in your Circle, and works with the Claude or ChatGPT plan you already have, Pana may suit you better.")}
<p>See also {I("pana-vs-chatgpt-dots","Pana vs ChatGPT dots")} and {I("best-ai-personal-assistants-2026","AI personal assistants worth knowing in 2026")}.</p>''',
[("Can I use Pana with my Claude subscription?","Yes. Pana works with a paid Claude plan (Pro or Max). You sign in to it, with no API key needed."),
("Who can get Claude Duet?","Anthropic says the research preview starts with US Pro, Max and Ultra subscribers by waitlist."),
("Does Claude Duet cost extra?","Anthropic says it is included in Pro, Max and Ultra plans during the preview and uses the same usage limits. Check Claude's pricing page for plan prices."),
("How much does Pana cost?","Pana is free during its beta. You bring your own Claude or ChatGPT plan.")],
[("Anthropic, “Introducing Claude Duet,” October 21, 2026",DUET),("Anthropic, Claude Duet product page",DUET_P),("Anthropic, Claude pricing",CL_P)])

# ---------------- Pana vs Grok Bot ----------------
post("pana-vs-grok-bot","Comparison","Pana vs Grok Bot",
"Pana vs Grok Bot: an honest comparison from the makers of Pana | Pana",
"Pana vs xAI's Grok Bot, written by the team that makes Pana: where Grok Bot is better, how Pana differs, and sources for every claim.",
"We make Pana, so we are biased. Grok Bot and Pana both give an AI a computer of its own to do real work. Here is where Grok Bot is genuinely better, how Pana differs, and how to choose.",
f'''{DISC("Grok Bot")}
{how("Grok Bot",L(GB,"Grok"))}
{H("what","What is Grok Bot?")}
<p>Grok Bot launched on August 11, 2026 as "your team of always-on agents. They have their own computer, work inside tools and apps like you do, and keep working 24/7" ({L(GB,"Grok")}). Bots sign into your tools, work across apps and inboxes, and "only come back when something needs your approval." You can run several bots at once, with one managing the others, and they can message each other and share context.</p>
<p>Grok Bot is in beta for SuperGrok, SuperGrok Plus and SuperGrok Heavy subscribers, Cursor Pro, Pro+ and Ultra, and Cursor Teams Standard and Premium, on desktop and iOS. It "comes with its own usage, separate from your Grok and Cursor plans." Enterprise users can join a waitlist ({L(GB,"Grok")}).</p>
{H("pana","What is Pana?")}{PANA_IS}
{SHOTS_WORKS()}
{H("better","Where is Grok Bot genuinely better than us?")}
<ul><li><strong>Many agents in parallel.</strong> Several bots can split lanes, with one managing the others, and message each other ({L(GB,"Grok")}). Pana is one right hand.</li>
<li><strong>Separate usage.</strong> Bot work does not count against your Grok or Cursor plan usage ({L(GB,"Grok")}).</li>
<li><strong>Bundled with Cursor.</strong> Eligible Cursor subscribers already qualify ({L(GB,"Grok")}).</li>
<li><strong>Ready made specialist roles.</strong> Grok describes bots for inbox, expenses, recruiting and more ({L(GB,"Grok")}).</li></ul>
{H("glance","How do Pana and Grok Bot compare at a glance?")}
{table(["","Grok Bot","Pana"],[
["Made by","xAI (the Grok team)","Palo Alto Collaboration Company"],
["Own computer",f"Yes, bots share a cloud computer ({L(GB,'source')})","Yes, a private, dedicated instance per person"],
["Works in your apps",f"Signs into tools, apps and websites ({L(GB,'source')})","Gmail, Google Calendar, Google Drive, Slack, Notion, GitHub and more"],
["Multiple agents",f"Many bots that coordinate ({L(GB,'source')})","One right hand that works with the Panas in your Circle"],
["Builds you tools","Finishes jobs in your existing tools","Apps (tricks) with their own screens and saved data"],
["Price","Bundled with eligible SuperGrok and Cursor plans. The launch post does not state a separate price","Free in beta, with your own Claude or ChatGPT plan"]])}
{H("differ","How does Pana differ?")}
<ul>{PANA_DIFF_COMMON}</ul>
{SHOTS_TRICKS()}
{CHOOSE("Grok Bot","If you already subscribe to SuperGrok or Cursor and want several bots running parallel lanes of business work, Grok Bot is a strong fit.","If you want one personal right hand on a private instance that builds apps around you and works with the Claude or ChatGPT plan you already have, Pana may suit you better.")}
<p>See also {I("best-ai-personal-assistants-2026","AI personal assistants worth knowing in 2026")}.</p>''',
[("Who can get Grok Bot?","Grok says it is in beta for SuperGrok, SuperGrok Plus, SuperGrok Heavy and eligible Cursor subscribers on desktop and iOS, with its own usage separate from those plans."),
("Does Grok Bot have its own computer?","Yes. Its launch post says bots have a computer of their own in the cloud."),
("Which AI plans does Pana work with?","A paid Claude plan (Pro or Max) or a paid ChatGPT plan."),
("How much does Pana cost?","Pana is free during its beta. You bring your own Claude or ChatGPT plan.")],
[("Grok, “Introducing Grok Bot,” August 11, 2026",GB)])

# ---------------- Pana vs Meta Muse ----------------
post("pana-vs-meta-muse","Comparison","Pana vs Meta Muse",
"Pana vs Meta Muse: an honest comparison from the makers of Pana | Pana",
"Pana vs Meta's Muse personal AI agent, written by the team that makes Pana: where Muse is better, how Pana differs, and sources for every claim.",
"We make Pana, so we are biased. Meta's Muse and Pana are both personal AI agents that do real work with a computer of their own. Here is where Muse is genuinely better, how Pana differs, and how to choose.",
f'''{DISC("Muse")}
{how("Muse",L(MUSE,"Meta"))}
{H("what","What is Meta Muse?")}
<p>Meta describes Muse as a personal AI agent that "takes on real tasks, and it does them better because it knows you." You chat with it in the Muse app on mobile or desktop or directly in WhatsApp, by message or voice. Meta says each Muse "runs on its own dedicated Secure Virtual Machine" with a browser shared by you and your agent, works with your apps, builds its own tools, and "checks with you before important actions like sending an email or making a purchase" ({L(MUSE,"Meta")}).</p>
<p>Meta says Muse "is available for free with a usage limit," with a paid subscription for more. Meta's Muse page does not state the subscription price. There is also a Muse app for Mac that works with your desktop files, apps and browser tabs ({L(MUSE,"Meta")}).</p>
{H("pana","What is Pana?")}{PANA_IS}
{SHOTS_WORKS()}
{H("better","Where is Muse genuinely better than us?")}
<ul><li><strong>In WhatsApp.</strong> You can talk to Muse inside WhatsApp, by message or voice ({L(MUSE,"Meta")}).</li>
<li><strong>Free with no other plan.</strong> Muse is free with a usage limit, with no separate AI subscription needed ({L(MUSE,"Meta")}). Pana needs a paid Claude or ChatGPT plan.</li>
<li><strong>A shared browser and a Mac app.</strong> You and Muse share a browser, and the Mac app works with your desktop files and tabs ({L(MUSE,"Meta")}).</li>
<li><strong>Everyday life examples.</strong> Meta's examples span grocery shopping, family calendars, trip bookings and budgeting ({L(MUSE,"Meta")}).</li>
<li><strong>Small business skills.</strong> Muse for Small Business adds skills and connectors for owners ({L(MUSE,"Meta")}).</li></ul>
{H("glance","How do Pana and Muse compare at a glance?")}
{table(["","Meta Muse","Pana"],[
["Made by","Meta","Palo Alto Collaboration Company"],
["Own computer",f"A dedicated Secure Virtual Machine ({L(MUSE,'source')})","A private, dedicated instance per person"],
["Where you talk to it",f"Muse app on mobile and desktop, WhatsApp, voice ({L(MUSE,'source')})","The Pana app on iOS, Android and the web"],
["Asks before acting",f"Yes, before important actions ({L(MUSE,'source')})","Yes, before it sends, posts, buys or deletes"],
["Builds tools",f"Builds its own tools ({L(MUSE,'source')})","Apps (tricks) with their own screens and saved data"],
["Price","Free with a usage limit; paid subscription price not stated on Meta's page","Free in beta, with your own Claude or ChatGPT plan"]])}
{H("differ","How does Pana differ?")}
<ul>{PANA_DIFF_COMMON}</ul>
{SHOTS_PRIV()}
{CHOOSE("Muse","If you live in WhatsApp and want a free personal agent for life admin with no other subscription, Muse is a strong fit.","If you already pay for Claude or ChatGPT and want a right hand on a private instance that builds apps you keep and works with the Panas in your Circle, Pana may suit you better.")}
<p>See also {I("best-ai-personal-assistants-2026","AI personal assistants worth knowing in 2026")}.</p>''',
[("Is Muse free?","Meta says Muse is available for free with a usage limit, with a paid subscription if you want more. Meta's page does not state that price."),
("Does Muse have its own computer?","Meta says each Muse runs on its own dedicated Secure Virtual Machine with a browser shared by you and your agent."),
("Does Pana use its own AI model?","No. Pana works with your paid Claude (Pro or Max) or ChatGPT plan."),
("How much does Pana cost?","Pana is free during its beta. You bring your own Claude or ChatGPT plan.")],
[("Meta, “Muse: Meta's personal AI agent”",MUSE)])

# ---------------- Roundup (unranked) ----------------
rows=[
[L(DOTS,"ChatGPT dots"),"OpenAI","Always-on agents in ChatGPT, Slack and Teams","Included in eligible ChatGPT plans"],
[L(DUET,"Claude Duet"),"Anthropic","A proactive agent with a morning brief","Included in Pro, Max, Ultra (US preview)"],
[L(GB,"Grok Bot"),"xAI","Teams of always-on work bots","Bundled with eligible SuperGrok and Cursor plans"],
[L(MUSE,"Meta Muse"),"Meta","A personal agent in WhatsApp and the Muse app","Free with a usage limit; paid tier price not stated"],
["Pana","Palo Alto Collaboration Company (us)","A personal right hand on its own private instance that builds your apps","Free in beta, with your Claude or ChatGPT plan"]]
post("best-ai-personal-assistants-2026","Roundup","AI personal assistants worth knowing in 2026",
"AI personal assistants in 2026: ChatGPT dots, Claude Duet, Grok Bot, Meta Muse and Pana | Pana",
"An unranked look at AI personal assistants in 2026, written by the makers of Pana: ChatGPT dots, Claude Duet, Grok Bot, Meta Muse and Pana, with sources.",
"We make Pana, so we are biased, and this list is not a ranking. In 2026 personal AI went from answering to doing. Here are the assistants worth knowing and what each is good at, with every claim linked to the maker's own page.",
f'''<p class="disclosure"><strong>We make Pana, so we are biased.</strong> That is why we do not rank this list or name a winner. The products appear in no particular order, with Pana last. Read the makers' pages and pick what fits you.</p>
{H("table","How do the assistants compare?")}
{table(["Assistant","Made by","What it is","Price"],rows)}
{H("method","How did we put this together?")}
<p>We looked at what matters when you hand off real work: does it act in your actual accounts, does it keep working when you leave, what does it build for you, and can you get it today. Competitor details come only from each maker's official pages, read on December 8, 2026. Where a maker does not state a price, the table says so.</p>
{H("dots","ChatGPT dots: good for teams in Slack and Teams")}
<p>OpenAI's dots are "always-on agents" with their own cloud computer, powered by GPT‑6 Astra, connecting to over 4,000 apps and reachable in ChatGPT, Slack and Teams ({L(DOTS,"OpenAI")}). They started on Pro, Business Premium and Enterprise and reached ChatGPT Plus later ({L(DOTS_PLUS,"OpenAI")}). Read {I("pana-vs-chatgpt-dots","Pana vs ChatGPT dots")}.</p>
{H("duet","Claude Duet: good for a daily brief")}
<p>Claude Duet is Anthropic's proactive agent, built around Claude Opus 5.5, that sends a morning brief and keeps working when you step away. It is a research preview for US Pro, Max and Ultra subscribers by waitlist ({L(DUET,"Anthropic")}). Read {I("pana-vs-claude-duet","Pana vs Claude Duet")}.</p>
{H("grok","Grok Bot: good for a team of work bots")}
<p>Grok Bot is "your team of always-on agents" with their own computer, in beta since August 11, 2026 for SuperGrok and Cursor subscribers on desktop and iOS ({L(GB,"Grok")}). Read {I("pana-vs-grok-bot","Pana vs Grok Bot")}.</p>
{H("muse","Meta Muse: good inside WhatsApp")}
<p>Muse is Meta's personal AI agent on a dedicated Secure Virtual Machine, reachable in the Muse app and WhatsApp, free with a usage limit ({L(MUSE,"Meta")}). Read {I("pana-vs-meta-muse","Pana vs Meta Muse")}.</p>
{H("pana","Pana: our own product")}{PANA_IS}
{SHOTS_TRICKS()}''',
[("Which AI personal assistant is best in 2026?","It depends on the job, and since we make Pana we will not name a winner. Dots suit teams in Slack or Teams, Claude Duet suits US Claude subscribers who want a daily brief, Grok Bot suits people who want several work bots, Muse suits people who live in WhatsApp, and Pana suits people who want a personal right hand that builds their apps for them."),
("Which AI plans does Pana work with?","A paid Claude plan (Pro or Max) or a paid ChatGPT plan, signed in without an API key."),
("Is Pana free?","Yes, during its beta. You bring your own Claude or ChatGPT plan."),
("Who makes Pana?","Palo Alto Collaboration Company, the publisher of this blog.")],
[("OpenAI, “Introducing dots”",DOTS),("OpenAI, “Bringing dots to more people in ChatGPT”",DOTS_PLUS),("Anthropic, “Introducing Claude Duet”",DUET),("Grok, “Introducing Grok Bot”",GB),("Meta, Muse",MUSE)])

# ---------------- Tutorials ----------------
def ph(n,alt,cap,w=800,h=1600): return f'<figure class="shot phone"><img src="../assets/img/guide-app-{n}.webp" alt="{alt}" width="{w}" height="{h}"><figcaption>{cap} From the Pana Guide.</figcaption></figure>'
def Q(t): return f'<blockquote class="prompt">{t}</blockquote>'
GUIDE="https://pana-guide.surge.sh/"
post("how-to-use-pana","Guide","How to use Pana: get started with your AI right hand",
"How to use Pana: a getting started guide to your AI right hand | Pana",
"How to use Pana, step by step: activate it, connect Claude or ChatGPT, connect your apps, give it a first job, set a routine and tune Settings.",
"New to Pana? This guide walks you from invitation to a first useful result. Each part has the short answer and a prompt you can copy.",
f'''{H("what","What is Pana?")}{PANA_IS}
{H("activate","How do you activate your Pana?")}
<p>Open the link in your invitation email and sign in with the exact address it was sent to. Your Pana is set aside for that email and runs on its own dedicated computer. You can use it on the web or in the Pana app for iPhone and Android. No invitation yet? Join the waitlist at {L(CTA,"heypana.ai")} and you will get one in a coming batch.</p>
<p>Once you are in, give your Pana a name, a tone and a voice. It is yours, so make it sound like someone you want to work with.</p>
{ph("act-4","Pana chat where the user names their Pana, sets its tone and changes its voice","Name your Pana and pick its tone and voice.")}
{H("brain","How do you connect your Claude or ChatGPT plan?")}
<p>Pana works with a paid Claude plan (Pro or Max) or a paid ChatGPT plan. When it asks, pick one, sign in to that account, copy the code it shows and paste it back into Pana. There is no API key to create and nothing extra to pay during the beta. Claude Pro works to get started; Max gives you more room if you use Pana all day.</p>
{ph("cc-2","Pana screen, step 2: Sign in to your Claude or ChatGPT account","Sign in to your Claude or ChatGPT account.")}
{H("apps","How do you connect your apps?")}
<p>Open the Settings trick and scroll to Connections. Tap Connect next to Gmail, Google Calendar, Google Drive, Slack, Notion, GitHub and more, then press Allow on the app's own page. Your password stays with the app. For anything not on the list, just ask in chat.</p>
{Q("Help me with my inbox.")}
<p>Pana points you to the right connection and walks you through it.</p>
{ph("app-2","Pana screen, step 2: Approve on the app's own page","Approve on the app's own page. It lists exactly what Pana may do.")}
{H("first","How do you give Pana its first job?")}
<p>Write it the way you would ask a capable assistant: one plain sentence, with what you want back and where to stop.</p>
{Q("What needs a reply today? Draft answers for the three most important ones, but don't send anything.")}
<p>Pana reads your inbox, drafts the replies and shows them to you. It always checks with you before it sends, pays, posts or deletes anything.</p>
{CTA_MID("Ready for your first handoff?","Free during the beta. Bring your Claude or ChatGPT plan.")}
{H("routine","How do you set your first routine?")}
<p>A routine is a job Pana does on a schedule. Say the job and the time in one sentence, approve the plan, and it runs on Pana's own computer. You can pause or resume it any time.</p>
{Q("Every weekday at 8, send me a short brief: today's meetings, emails that need me, and anything due this week.")}
{ph("act-5","Pana chat suggesting a first routine","Pana suggests a first routine right after setup.")}
{H("memory","How does Pana remember you?")}
<p>Pana keeps notes on your people, projects and preferences as you work together, so you do not repeat yourself. Ask what it remembers at any time, and ask it to forget anything you like. Those notes are kept on your private instance.</p>
{Q("Remember that I prefer morning meetings and never book anything on Friday afternoons.")}
{H("settings","Which settings should you set first?")}
<p>Open the Settings trick and spend five minutes on three things: your timezone, quiet hours (for example 10 PM to 8 AM) and proactivity (Minimal, Balanced or Always on). Balanced is a good place to start. You can also change any of these by asking in chat.</p>
{H("next","What should you try next?")}
<ul><li>Hand off real work: read {I("how-to-use-pana-as-a-personal-agent","how to use Pana as a personal agent")}.</li>
<li>Build a tool of your own: read {I("how-to-build-your-own-tools-with-pana","how to build your own tools with Pana")}.</li>
<li>See how Pana compares in {I("best-ai-personal-assistants-2026","the AI personal assistants worth knowing in 2026")}.</li></ul>''',
[("Do I need an invitation to use Pana?","Yes, Pana is invite only during the beta. Join the waitlist at heypana.ai to get one."),
("Which AI plan do I need?","A paid Claude plan (Pro or Max) or a paid ChatGPT plan. Pana signs in to it, with no API key."),
("Does Pana work on my phone?","Yes. Use the Pana app for iPhone and Android, or the web. Your Pana is the same everywhere."),
("How much does Pana cost?","Pana is free during its beta. You bring your own Claude or ChatGPT plan.")],
[("Pana Guide, Activate your Pana",GUIDE+"activate-your-pana.html"),("Pana Guide, Connect an app",GUIDE+"connect-an-app.html"),("Pana Guide, Set up Settings",GUIDE+"set-up-settings.html")])

post("how-to-use-pana-as-a-personal-agent","Guide","How to use Pana as a personal agent",
"How to use Pana as a personal agent: hand off real work and routines | Pana",
"How to use Pana as a personal AI agent: hand off errands in your own apps, decide what it may do, put work on a schedule and work with other people's Panas.",
"A personal agent does real work for you, in your own accounts, while you get on with your day. This guide shows how to hand Pana that kind of work, with prompts you can copy.",
f'''{H("what","What is a personal AI agent, and is Pana one?")}
<p>A personal AI agent is software that does errands for you with your own accounts, not just answers questions. Pana is one. It runs on a private computer of its own, works in the apps you connect, and reports back in chat.</p>
{shot("works","Pana Guide chapter showing how Pana plans and acts in your real tools","How Pana works: you ask, it acts in your real tools and reports back.")}
{H("handoff","How do you hand Pana a real errand?")}
<p>Say the outcome you want, the apps it should use, and where it should stop. Pana plans, does the work and shows you the result.</p>
{Q("Find a 30 minute slot next week that works for me and the three people on this thread, and draft the invite. Don't send it yet.")}
{Q("Go through my Drive and collect every contract that renews in the next 90 days into one table with dates and amounts.")}
{Q("Read the last two weeks of the #launch channel in Slack and write me a one page status with open questions.")}
{H("ask","When does Pana ask you first?")}
<p>Pana checks with you before it sends, pays, posts or deletes anything. You see the draft or the action, then say yes, change it, or stop. Reading, sorting, researching and drafting happen without interrupting you.</p>
{H("schedule","How do you put work on a schedule?")}
<p>Turn any errand into a routine by adding a time. Pana shows the plan, you approve it, and it appears as Active in the Routines trick. Each run lands in chat or in a trick.</p>
{Q("Every Monday at 8, send me the top 5 things competitors changed last week.")}
{ph("rtn-1","Pana chat setting up a weekly routine","Set a routine in one sentence.")}
{ph("rt-1","The Routines list with Morning brief, Inbox sweep and Weekly review","All your routines in one place.",390,844)}
<p>Not sure where to start? Scroll to the bottom of the Routines trick for ready made ones such as Daily briefing, Important news of the day and Weekly journal, and tap Add. You can pause or stop any routine from its detail page.</p>
{ph("rt-3","Suggested routines: Daily briefing, Important news of the day, Weekly journal","Ready made routines to start from.",390,520)}
{CTA_MID("Hand off the work you keep putting off.","Free during the beta.")}
{H("memory","How does Pana learn how you like things done?")}
<p>Tell it once. Pana remembers your people, projects and preferences and uses them next time, so a follow up like "send it to the usual list" just works.</p>
{Q("When I say the team, I mean the five people in the Monday product meeting.")}
{H("phone","How do you hand off work from your phone?")}
<p>Use the Pana app for iPhone or Android, type or talk. With the Whisper trick you tap once and speak, and Pana answers out loud while it does the job.</p>
{Q("Add eggs to my shopping list, remind me tomorrow to book the dentist, and remind me tonight to call my aunt.")}
{H("others","Can your Pana work with other people's Panas?")}
<p>Yes. Invite the people you work with to your Circle, and your Pana can work with theirs, for example to find a time or share a tool you both use. Pana still checks with you before anything leaves your side.</p>
{H("ideas","What can you hand off this week?")}
<ul><li>Sales: research a prospect and draft the follow up after a call.</li>
<li>Marketing: a weekly roundup of what competitors posted and changed.</li>
<li>Company ops: a morning brief of meetings, emails and deadlines.</li>
<li>A weekly sweep of your inbox for anything waiting on you.</li>
<li>Research on a trip, a purchase or a vendor, with a short recommendation.</li>
<li>A tracker that Pana keeps up to date, built as a trick. See {I("how-to-build-your-own-tools-with-pana","how to build your own tools with Pana")}.</li></ul>''',
[("What is a personal AI agent?","Software that does errands for you in your own accounts, not just answers questions. Pana is one, and runs on its own private computer."),
("Will Pana send emails without asking?","No. Pana checks with you before it sends, pays, posts or deletes anything."),
("Can I pause a routine?","Yes. Open it in the Routines trick and pause or resume it from its detail page."),
("Is my data private?","Each Pana runs on its own private, dedicated instance used only by you. See the Pana privacy policy for the details.")],
[("Pana Guide, Set up and use routines",GUIDE+"routines.html"),("Pana Guide, Connect an app",GUIDE+"connect-an-app.html"),("Pana Guide, Talk to Pana by voice",GUIDE+"voice.html")])

post("how-to-build-your-own-tools-with-pana","Guide","How to build your own tools with Pana",
"How to build your own tools with Pana: make a trick in a message | Pana",
"How to build your own app with AI in Pana: describe a trick, let Pana build it, refine it, put it to work with routines, and share it with a link.",
"With Pana you say what you need and your own computer builds it, with no code. These apps are called tricks. This guide shows how to build one, improve it and share it.",
f'''{H("what","What is a trick?")}
<p>Software should fit you, not the other way around. A trick is an app Pana builds for you: a tracker, a dashboard, a planner, a game. Why pay a monthly fee for software when you can say what you need and have your own Pana build it? It lives in your Pana app with its own screen and saved data, kept private on your instance. Pana can use it too, so the tool and your right hand work together.</p>
{shot("tricks","Pana Guide chapter showing how to build a trick in four steps","Build a trick: describe it, Pana builds it, try it, refine it.")}
{H("describe","How do you describe the tool you want?")}
<p>Say what it should do and what you want to see. Rough is fine.</p>
{Q("Build me a reading tracker with a shelf view and a weekly goal.")}
{ph("bld-1","Pana screen, step 1: Describe it","Step 1: describe it in your own words.")}
{H("build","What happens while Pana builds it?")}
<p>Pana designs the screens, wires up the data and tests it. When it is ready, the trick appears in your launcher on its own.</p>
{ph("bld-2","Pana screen, step 2: Let Pana build it","Step 2: Pana builds and tests it.")}
{H("refine","How do you change it?")}
<p>Open it, use it and tell Pana what to change, the way you would talk to a designer.</p>
{Q("Make the chart weekly and add a button to mark a book as finished.")}
{ph("bld-3","Pana screen, step 3: Try it and refine","Step 3: try it and refine.")}
{CTA_MID("Have an idea for a tool?","Describe it once. Pana builds it for you.")}
{H("work","How do you put a trick to work?")}
<p>Connect it to your apps, feed it on a schedule with a routine, or use it from chat.</p>
{Q("Every Friday, log my workouts from my calendar into my training tracker and tell me how the week went.")}
{ph("bld-4","Pana screen, step 4: Put it to work","Step 4: put it to work with routines and your apps.")}
{H("ideas","What can you build?")}
<ul><li><strong>At work:</strong> a deal pipeline, a hiring board, a launch checklist, a weekly metrics dashboard.</li>
<li><strong>At home:</strong> a budget, a meal planner, a family calendar, a habit tracker.</li>
<li><strong>For fun:</strong> a reading log, a movie list, a small game.</li></ul>
<p>Paying for a tool you barely use? That is the idea behind {L("https://unsaascribe.ai/","#UnSaaScribe")}: ask Pana to build the part you actually need and cancel the rest. Your next CRM does not have to be a subscription.</p>
<p>Prefer to start from something ready? Browse the {L(TRICKS,"trick catalog")} and ask Pana to install one, then make it yours.</p>
{H("share","How do you share a trick?")}
<p>Ask Pana to share it. Get a link, and anyone with a Pana installs their own empty copy, with none of your data. Or share it with someone in your Circle, and you both use the same trick with the same data.</p>
{Q("I want to share my Budget trick.")}
{ph("shr-1","Pana screen: ask Pana to share a trick","Ask Pana to share a trick by link or directly.")}
{H("tips","What makes a good trick?")}
<ul><li>Solve one job well, then grow it.</li><li>Say what you want to see on screen, not how to build it.</li><li>Pair it with a routine so it stays up to date without you.</li></ul>
<p>New to Pana? Start with {I("how-to-use-pana","how to use Pana")}.</p>''',
[("Do I need to code to build a trick?","No. You describe it in a message and Pana builds, tests and installs it."),
("Where does a trick's data live?","On your private Pana instance. Shared links never include your data."),
("Can I change a trick later?","Yes. Ask Pana in chat, at any time."),
("Can I start from a ready made trick?","Yes. Browse the trick catalog, ask Pana to install one, then change it to fit how you work.")],
[("Pana Guide, Build a trick",GUIDE+"build-a-trick.html"),("Pana Guide, Share a trick",GUIDE+"share-a-trick.html"),("Pana trick catalog",TRICKS)])

# ---------------- Index, sitemap ----------------
order=["how-to-use-pana","how-to-use-pana-as-a-personal-agent","how-to-build-your-own-tools-with-pana","best-ai-personal-assistants-2026","pana-vs-chatgpt-dots","pana-vs-claude-duet","pana-vs-grok-bot","pana-vs-meta-muse"]
P={p[0]:p for p in POSTS}
cards="".join(f'<li><a href="{s}/"><span class="paren">{P[s][1]}</span><h2>{P[s][2]}</h2><p>{P[s][3]}</p></a></li>' for s in order)
idx=f'''<section class="hero"><h1>The Pana blog</h1><p class="lede">Hand off the work you keep putting off. Honest comparisons and step-by-step guides for getting more done with Pana.</p></section>
<ul class="cards">{cards}</ul>
<div class="cta"><h2>Apps should be free.</h2><a class="btn" href="{CTA}"><span>Join the waitlist</span>{ARROW}</a></div>'''
open("index.html","w").write(page("Pana blog: AI personal assistant comparisons and guides","Hand off the work you keep putting off. Honest comparisons and step-by-step guides for getting more done with Pana.",BASE,idx,"",[{"@context":"https://schema.org","@type":"Blog","name":"Pana blog","url":BASE,"publisher":{"@type":"Organization","name":"Palo Alto Collaboration Company"},"blogPost":[{"@type":"BlogPosting","headline":P[s][2],"url":BASE+s+"/"} for s in order]}]))
open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+f'<url><loc>{BASE}</loc><lastmod>{DATE}</lastmod></url>'+"".join(f'<url><loc>{BASE}{s}/</loc><lastmod>{DATE}</lastmod></url>' for s in order)+'</urlset>\n')
open("robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
