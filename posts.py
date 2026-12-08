# Batch 1 comparisons. Every competitor claim links to its official source.
DATE="2026-12-08"
GPT_A="https://openai.com/index/introducing-chatgpt-agent/"
GPT_W="https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex"
GPT_P="https://openai.com/chatgpt/pricing/"
CW="https://claude.com/product/cowork"
CW_H="https://support.claude.com/en/articles/13345190-getting-started-with-cowork"
CL_P="https://claude.com/pricing"
GB="https://grok.com/news/introducing-grok-bot"
LI="https://www.lindy.ai/"
LI_P="https://www.lindy.ai/pricing"
MUSE=SRC
TRICKS="https://www.heypana.ai/trick-catalog"
def L(u,t): return f'<a href="{u}" rel="noopener">{t}</a>'
def I(slug,t,rel="../"): return f'<a href="{rel}{slug}/">{t}</a>'
def table(head,rows):
    return '<div class="tw"><table><thead><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def faqhtml(f): return "<h2>Questions people ask</h2>"+"".join(f"<h3>{q}</h3><p>{a}</p>" for q,a in f)
PANA_IS=f'''<p>Pana is your right hand: a personal AI with its own private, dedicated computer that runs 24/7. It works in the real apps you connect, such as Gmail, Google Calendar, Google Drive, Slack, Notion and GitHub, and it builds personal tools for you, called {L(TRICKS,"tricks")}. Your Pana can also connect with other people's Panas. You sign in with the Claude or ChatGPT plan you already have, with no API key to manage. Pana is free during its invite-only beta and is made by Palo Alto Collaboration Company.</p>'''
def CTA_MID(h,p): return f'<div class="cta"><h2>{h}</h2><p>{p}</p><a class="btn" href="{CTA}"><span>Try Pana</span>{ARROW}</a></div>'
CTA_END=f'<div class="cta"><h2>Your right hand.</h2><p>Free during the invite-only beta.</p><a class="btn" href="{CTA}"><span>Get Pana</span>{ARROW}</a></div>'
POSTS=[]
def post(slug,kind,h1,title,desc,lede,body,faq,sources):
    url=BASE+slug+"/"
    src="<h2>Sources</h2><ul>"+"".join(f"<li>{L(u,t)}</li>" for t,u in sources)+"</ul>"
    html_=f'<article><nav class="crumbs"><a href="../">Blog</a> / {kind}</nav><p class="paren">{kind} · December 2026</p><h1>{h1}</h1><p class="lede">{lede}</p>{body}{faqhtml(faq)}{src}{CTA_END}</article>'
    ld=[{"@context":"https://schema.org","@type":"Article","headline":title,"description":desc,"datePublished":DATE,"dateModified":DATE,"image":BASE+"assets/og.jpg","mainEntityOfPage":url,"author":{"@type":"Organization","name":"Pana"},"publisher":{"@type":"Organization","name":"Palo Alto Collaboration Company"}},
        {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":__import__('re').sub('<[^>]+>','',a)}} for q,a in faq]},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Blog","item":BASE},{"@type":"ListItem","position":2,"name":h1,"item":url}]}]
    import os; os.makedirs(slug,exist_ok=True)
    open(f"{slug}/index.html","w").write(page(title,desc,url,html_,"../",ld,"article"))
    POSTS.append((slug,kind,h1,desc))

# ---------------- Pana vs ChatGPT ----------------
post("pana-vs-chatgpt","Comparison","Pana vs ChatGPT agent",
"Pana vs ChatGPT agent (Work): which AI assistant does more for you? | Pana",
"Pana vs ChatGPT agent and ChatGPT Work compared: model, always-on computer, apps, personal tools, pricing, and where each one wins.",
"ChatGPT can now do work on its own computer. So can Pana. And Pana can run on the ChatGPT plan you already pay for. Here is how the two compare, based on OpenAI's own documentation.",
f'''<h2>What is the short answer?</h2>
<p>Use <strong>ChatGPT</strong> when you want a task done inside a ChatGPT conversation: research, a slide deck, a spreadsheet, a quick errand on the web. Use <strong>Pana</strong> when you want a right hand that keeps working in your own apps around the clock, remembers how you like things done, and builds tools you keep using. They are not either/or: Pana can use your ChatGPT plan as its brain.</p>
<h2>What is ChatGPT agent?</h2>
<p>OpenAI introduced ChatGPT agent as a way for ChatGPT to "do work for you using its own computer, handling complex tasks from start to finish" ({L(GPT_A,"OpenAI")}). It combines Operator's ability to act on websites with deep research, and it works with a visual browser, a text browser, a terminal and API access. It can use ChatGPT connectors such as Gmail and GitHub, and it "requests permission before taking actions of consequence." You can interrupt, take over the browser or stop at any time.</p>
<p>Today OpenAI describes ChatGPT as two modes, Chat and Work. Work is "an agent designed for longer, multi-step work and finished deliverables," available on web and mobile for eligible paid plans, and in the desktop app where your plan includes it ({L(GPT_W,"OpenAI Help Center")}). Work on web and mobile runs in the cloud, and it can use connected apps, create documents, presentations and spreadsheets, or use a browser. Coding has its own home in Codex.</p>
<h2>What is Pana?</h2>{PANA_IS}
<h2>How do Pana and ChatGPT compare at a glance?</h2>
{table(["","ChatGPT (agent / Work)","Pana"],[
["Made by","OpenAI","Palo Alto Collaboration Company"],
["AI model",f"OpenAI's models, chosen in the Work model picker ({L(GPT_W,'source')})","Your ChatGPT or Claude plan, signed in with OAuth"],
["Computer",f"Its own virtual computer for each task ({L(GPT_A,'source')})","Your own private, dedicated computer, on 24/7"],
["Works in your apps",f"Through ChatGPT connectors, like Gmail and GitHub ({L(GPT_A,'source')})","Gmail, Calendar, Drive, Slack, Notion, GitHub and more"],
["Builds you tools","Documents, slides and spreadsheets as deliverables","Personal tools (tricks) with their own screens and data"],
["Voice",f"Yes, ChatGPT Voice in Work ({L(GPT_W,'source')})","Through tricks in the catalog"],
["Price",f"Free $0, Go $8, Plus $20, Pro from $100 a month; Work on eligible paid plans ({L(GPT_P,'source')})","Free in beta, with your own ChatGPT or Claude plan"],
["Availability","Generally available","Invite-only beta"]])}
<h2>How do they handle your apps and accounts?</h2>
<p>ChatGPT reaches your data through connectors. OpenAI says that once connected, ChatGPT can "summarize your inbox for the day or find time slots you're available for a meeting," and that to take action on those sites "you'll still be prompted to log in by taking over the browser" ({L(GPT_A,"OpenAI")}).</p>
<p>Pana works directly in the apps you connect to it. Ask it to clear a backlog in Gmail, move a meeting in Google Calendar, file notes in Notion or Drive, or open an issue on GitHub, and it does the work there, on its own computer, while you do something else.</p>
<h2>Does it keep working when you close the app?</h2>
<p>ChatGPT Work on web and mobile runs in the cloud, and OpenAI notes that Codex Cloud tasks "can continue while your computer is asleep" ({L(GPT_W,"OpenAI Help Center")}). Each task lives in a chat.</p>
<p>Pana's computer is yours and stays on. It is not a session that spins up for one task: it is a home for your ongoing work, your files and your tools, running 24/7. That makes it a natural fit for recurring jobs and anything that needs watching over days or weeks.</p>
<h2>What does each one build for you?</h2>
<p>ChatGPT's strength is finished deliverables: OpenAI highlights editable slideshows, spreadsheets and analyses ({L(GPT_A,"OpenAI")}). Pana builds those too, and it also builds tricks: small personal apps with their own screens and saved data, such as a task board, a WhatsApp inbox or a shared notepad. Browse examples in the {L(TRICKS,"trick catalog")}. A trick sticks around and keeps working, so a one-off request can become a tool you use every day.</p>
{CTA_MID("Already pay for ChatGPT?","Put that plan to work on its own computer, around the clock.")}
<h2>Where does ChatGPT win?</h2>
<ul><li><strong>Ready today for everyone.</strong> ChatGPT has a free plan and paid plans from $8 a month ({L(GPT_P,"OpenAI")}). Pana is in invite-only beta.</li>
<li><strong>Benchmarked deliverables.</strong> OpenAI reports strong results on spreadsheet, browsing and research benchmarks for the model behind ChatGPT agent ({L(GPT_A,"OpenAI")}).</li>
<li><strong>Voice built in.</strong> ChatGPT Voice works with Work on web, mobile and desktop ({L(GPT_W,"OpenAI")}).</li>
<li><strong>One place for chat, work and code.</strong> Chat, Work and Codex live in one ChatGPT account, with Projects shared across them.</li></ul>
<h2>Where does Pana win?</h2>
<ul><li><strong>A computer that is yours.</strong> One private, dedicated machine per person, running 24/7, not a session per task.</li>
<li><strong>Tools that last.</strong> Tricks turn a request into a personal app you keep, and can stand in for paid software.</li>
<li><strong>Your choice of brain.</strong> Use your ChatGPT plan, or switch to Claude, with no API key.</li>
<li><strong>Pana to Pana.</strong> Your Pana can connect with the Panas of people you work with.</li>
<li><strong>Free in beta.</strong> Pana adds no subscription on top of the plan you already have.</li></ul>
<h2>Who should choose which?</h2>
<h3>Choose ChatGPT if</h3><p>You want a single task done inside a conversation, you need it today without an invite, or you rely on ChatGPT Voice.</p>
<h3>Choose Pana if</h3><p>You want ongoing help in your own apps, a computer that stays on for you, and tools built around how you work. If you already pay for ChatGPT, Pana can use that plan. See also {I("pana-vs-claude","Pana vs Claude")} and our roundup of {I("best-ai-personal-assistants-2026","the best AI personal assistants in 2026")}.</p>''',
[("Can I use Pana with my ChatGPT subscription?","Yes. You sign in to your ChatGPT plan with OAuth, and Pana uses it. There is no API key to create."),
("Is Pana built on ChatGPT?","Pana works with the model plan you bring: ChatGPT or Claude. It adds its own computer, memory, app connections and tricks around that model."),
("Does ChatGPT agent have its own computer?","Yes. OpenAI says ChatGPT agent carries out tasks using its own virtual computer, and that ChatGPT Work on web and mobile runs in the cloud."),
("How much does Pana cost?","Pana is free during its invite-only beta. You use your own ChatGPT or Claude plan."),
("Which plans include ChatGPT Work?","OpenAI says Work is available on web and mobile for eligible paid plans. Check OpenAI's pricing page for current plans.")],
[("OpenAI, “Introducing ChatGPT agent”",GPT_A),("OpenAI Help Center, “ChatGPT Work and Codex”",GPT_W),("OpenAI, ChatGPT pricing",GPT_P)])

# ---------------- Pana vs Claude ----------------
post("pana-vs-claude","Comparison","Pana vs Claude Cowork",
"Pana vs Claude (Cowork): which AI assistant fits you? | Pana",
"Pana vs Claude and Claude Cowork compared: where each runs, apps, scheduling, personal tools, pricing, and where each one wins.",
"Claude Cowork turned Claude into an assistant that does multi-step work. Pana does that on its own always-on computer, and it can run on the Claude plan you already have. Here is how they compare, based on Anthropic's own pages.",
f'''<h2>What is the short answer?</h2>
<p>Use <strong>Claude</strong> with Cowork when you want polished documents, research and file work steered from Claude's own app. Use <strong>Pana</strong> when you want a right hand with a private computer of its own that works in your apps 24/7 and builds tools you keep. You do not have to choose: Pana can use your Claude plan.</p>
<h2>What is Claude Cowork?</h2>
<p>Anthropic describes Claude Cowork as completing "tasks you can steer from anywhere. Give it a goal, and it works across your files and tools" ({L(CW,"Anthropic")}). Cowork is now part of Claude itself: "When a task calls for working with your files, Claude brings in Cowork's capabilities automatically." It runs on web, desktop and mobile; it opens browsers for web tasks and "takes over your screen only when it has to." You can close your laptop and it keeps going, and you can schedule a task "for any cadence."</p>
<p>Cowork is on paid plans: Pro, Max, Ultra, Team and Enterprise ({L(CW_H,"Claude Help Center")}). Sessions run remotely in the cloud, scheduled tasks "don't need your computer to be awake," and when a task needs a local file or your browser, Claude reaches it through the Claude Desktop app. Plugins bundle skills, connectors and sub-agents, and permission modes control when Claude asks before acting.</p>
<h2>What is Pana?</h2>{PANA_IS}
<h2>How do Pana and Claude compare at a glance?</h2>
{table(["","Claude (with Cowork)","Pana"],[
["Made by","Anthropic","Palo Alto Collaboration Company"],
["AI model","Claude models","Your Claude or ChatGPT plan, signed in with OAuth"],
["Where work runs",f"In the cloud, plus your computer through Claude Desktop when needed ({L(CW_H,'source')})","Your own private, dedicated computer, on 24/7"],
["Works in your apps",f"Connectors and plugins; browser and computer use as fallbacks ({L(CW,'source')})","Gmail, Calendar, Drive, Slack, Notion, GitHub and more"],
["Scheduled tasks",f"Yes, any cadence ({L(CW,'source')})","Yes, it runs around the clock"],
["Builds you tools","Documents, decks, spreadsheets and research","Personal tools (tricks) with their own screens and data"],
["Price",f"Pro $17/mo annual or $20 monthly, Max $100, Ultra $200 ({L(CL_P,'source')})","Free in beta, with your own Claude or ChatGPT plan"],
["Availability","Paid plans","Invite-only beta"]])}
<h2>Where does the work actually happen?</h2>
<p>Claude splits work between Anthropic's cloud and your own machine. Anthropic says computer use, which lets Claude operate your screen, is "in research preview," and that Claude "reaches for your connectors and integrations first, falls back to your browser when needed, and only uses your screen as a last resort" ({L(CW,"Anthropic")}).</p>
<p>Pana has a computer of its own, separate from yours. It signs in to the apps you connect and works there without borrowing your screen, so your laptop stays yours and long jobs keep going.</p>
<h2>What does each one build for you?</h2>
<p>Cowork focuses on "polished work for your review": decks, spreadsheets, research and organized files ({L(CW,"Anthropic")}). Pana does that kind of work too, and also builds tricks: small personal apps with their own screens and saved data, like a task board, a WhatsApp inbox or a shared notepad ({L(TRICKS,"see the catalog")}). They keep running after the conversation ends.</p>
{CTA_MID("Already pay for Claude?","Give it a computer of its own that never clocks out.")}
<h2>Where does Claude win?</h2>
<ul><li><strong>Built by the model maker.</strong> Cowork, Claude Code, Claude in Chrome and plugins all come from Anthropic and share one account ({L(CW_H,"Anthropic")}).</li>
<li><strong>Work on your local files.</strong> Through Claude Desktop, Cowork can work directly in folders you choose on your computer.</li>
<li><strong>Team controls.</strong> Admins can set access by team, manage spend limits and stream activity to their SIEM ({L(CW,"Anthropic")}).</li>
<li><strong>Available now.</strong> Any paid Claude plan includes Cowork. Pana is in invite-only beta.</li></ul>
<h2>Where does Pana win?</h2>
<ul><li><strong>A computer that is yours.</strong> A private, dedicated machine per person, running 24/7.</li>
<li><strong>Tools that last.</strong> Tricks turn a request into a personal app you keep using.</li>
<li><strong>Your choice of brain.</strong> Use Claude today and ChatGPT tomorrow, with no API key.</li>
<li><strong>Pana to Pana.</strong> Your Pana can connect with the Panas of people you work with.</li>
<li><strong>Free in beta.</strong> No extra subscription on top of your Claude plan.</li></ul>
<h2>Who should choose which?</h2>
<h3>Choose Claude if</h3><p>You mostly want finished documents and research, you work in local folders, or your company manages Claude for a team.</p>
<h3>Choose Pana if</h3><p>You want a right hand that lives on its own computer, works in your apps day and night, and builds tools around you. Your Claude plan comes with you. Also read {I("pana-vs-chatgpt","Pana vs ChatGPT agent")} and {I("best-ai-personal-assistants-2026","the best AI personal assistants in 2026")}.</p>''',
[("Can I use Pana with my Claude subscription?","Yes. You sign in to your Claude plan with OAuth, and Pana uses it. No API key needed."),
("Is Claude Cowork free?","No. Anthropic says Cowork is available on paid plans: Pro, Max, Ultra, Team and Enterprise."),
("Does Claude Cowork run when my laptop is closed?","Anthropic says yes: sessions run in the cloud and scheduled tasks do not need your computer to be awake. Tasks that need local files or your browser go through Claude Desktop on your computer."),
("How is Pana different from Claude Cowork?","Pana runs on its own private, dedicated computer that is on 24/7, works in the apps you connect, builds personal tools called tricks, and lets you choose Claude or ChatGPT as its model."),
("How much does Pana cost?","Pana is free during its invite-only beta. You bring your own Claude or ChatGPT plan.")],
[("Anthropic, Claude Cowork",CW),("Claude Help Center, “Get started with Claude Cowork”",CW_H),("Anthropic, Claude pricing",CL_P)])

# ---------------- Pana vs Grok Bot ----------------
post("pana-vs-grok-bot","Comparison","Pana vs Grok Bot",
"Pana vs Grok Bot: two always-on AI assistants compared | Pana",
"Pana vs xAI's Grok Bot compared: own computer, apps, multiple bots, model choice, availability, and where each one wins.",
"Grok Bot and Pana share a big idea: an AI with a computer of its own that keeps working 24/7. They differ in who they serve and how you pay. Here is the comparison, based on the Grok Bot launch post.",
f'''<h2>What is the short answer?</h2>
<p>Pick <strong>Grok Bot</strong> if you already pay for SuperGrok or Cursor and want a team of bots for work like sales, ops and bug fixes. Pick <strong>Pana</strong> if you want one personal right hand, on its own private computer, that runs on the Claude or ChatGPT plan you already use and builds personal tools for you.</p>
<h2>What is Grok Bot?</h2>
<p>Grok Bot launched on August 11, 2026 as "your team of always-on agents. They have their own computer, work inside tools and apps like you do, and keep working 24/7" ({L(GB,"Grok")}). Bots sign into your tools, work across apps and inboxes, and "only come back when something needs your approval." You can run several bots at once, let them message each other and coordinate in group chats, and show a bot a workflow once so it saves it as a routine.</p>
<p>Grok Bot is in beta for SuperGrok, SuperGrok Plus and SuperGrok Heavy subscribers, Cursor Pro, Pro+ and Ultra, and Cursor Teams Standard and Premium, on desktop and iOS. It "comes with its own usage, separate from your Grok and Cursor plans." Enterprise users can join a waitlist ({L(GB,"Grok")}).</p>
<h2>What is Pana?</h2>{PANA_IS}
<h2>How do Pana and Grok Bot compare at a glance?</h2>
{table(["","Grok Bot","Pana"],[
["Made by","The Grok team (SpaceXSI)","Palo Alto Collaboration Company"],
["AI model","Grok","Your Claude or ChatGPT plan, signed in with OAuth"],
["Own computer",f"Yes, bots share a cloud computer ({L(GB,'source')})","Yes, a private, dedicated computer per person"],
["Runs 24/7",f"Yes ({L(GB,'source')})","Yes"],
["Works in your apps",f"Signs into tools, apps and websites ({L(GB,'source')})","Gmail, Calendar, Drive, Slack, Notion, GitHub and more"],
["Multiple agents",f"Many bots, with group chats ({L(GB,'source')})","One right hand; connects with other people's Panas"],
["Builds you tools","Saves workflows as routines","Personal tools (tricks) with their own screens and data"],
["Who can get it",f"SuperGrok and Cursor subscribers, desktop and iOS ({L(GB,'source')})","Invite-only beta, free"]])}
<h2>How are they alike?</h2>
<p>Both give the AI a computer of its own, both sign into the tools you already use, and both keep working after you step away. If you have been waiting for an assistant that finishes the job instead of handing you a draft, both are built for that.</p>
<h2>How are they different?</h2>
<p><strong>Team of bots vs one right hand.</strong> Grok Bot is pitched as "AI teammates": a chief-of-staff bot over specialists for inbox, expenses, recruiting and more, and its launch examples are mostly work teams ({L(GB,"Grok")}). Pana is one personal assistant who knows you across work and life, and it connects with other people's Panas when you collaborate.</p>
<p><strong>Your model, your plan.</strong> Grok Bot runs on Grok and requires a SuperGrok or Cursor subscription. Pana runs on the Claude or ChatGPT plan you already have.</p>
<p><strong>Routines vs tricks.</strong> Grok Bot learns a workflow by watching and saves it as a routine. Pana can also build tricks, personal apps with their own screens and data, from a task board to a WhatsApp inbox ({L(TRICKS,"catalog")}).</p>
{CTA_MID("Want an always-on right hand?","Pana runs on its own computer, with the plan you already have.")}
<h2>Where does Grok Bot win?</h2>
<ul><li><strong>Many agents in parallel.</strong> Several bots can split lanes, message each other and coordinate in a group chat ({L(GB,"Grok")}).</li>
<li><strong>Learn by watching.</strong> Ask a bot to follow along while you do a job, and it saves the steps as a routine.</li>
<li><strong>Separate usage.</strong> Bot work does not count against your Grok or Cursor plan usage.</li>
<li><strong>Bundled with Cursor.</strong> If you already pay for Cursor Pro or above, you are eligible.</li></ul>
<h2>Where does Pana win?</h2>
<ul><li><strong>Bring Claude or ChatGPT.</strong> Use the model plan you trust, with no API key and no new AI subscription.</li>
<li><strong>A private computer per person.</strong> Your Pana's machine is dedicated to you.</li>
<li><strong>Tools that last.</strong> Tricks give you personal apps, not just saved steps.</li>
<li><strong>Pana to Pana.</strong> Connect your Pana with the Panas of people you work with.</li>
<li><strong>Free in beta.</strong></li></ul>
<h2>Who should choose which?</h2>
<h3>Choose Grok Bot if</h3><p>You already subscribe to SuperGrok or Cursor and want a team of bots running parallel lanes of business work.</p>
<h3>Choose Pana if</h3><p>You want one personal right hand on a private computer, built on your Claude or ChatGPT plan, that also builds tools around you. Compare more in {I("best-ai-personal-assistants-2026","the best AI personal assistants in 2026")}.</p>''',
[("Is Grok Bot free?","Grok Bot is in beta for SuperGrok, SuperGrok Plus, SuperGrok Heavy and eligible Cursor subscribers, with its own usage separate from those plans. Check Grok's site for current terms."),
("Does Grok Bot have its own computer?","Yes. Its launch post says bots share a computer of their own in the cloud, so jobs do not stall when you step away."),
("Can Pana use Grok?","Pana works with the Claude or ChatGPT plan you bring."),
("What is a Pana trick?","A trick is a personal tool Pana builds for you, with its own screen and data, such as a task board or a WhatsApp inbox. You can browse examples in the trick catalog."),
("How much does Pana cost?","Pana is free during its invite-only beta. You bring your own Claude or ChatGPT plan.")],
[("Grok, “Introducing Grok Bot,” August 11, 2026",GB)])

# ---------------- Roundup ----------------
rows=[
["<strong>Pana</strong>","Personal right hand on its own 24/7 computer","Your Claude or ChatGPT plan","Free in invite-only beta"],
[L(GPT_W,"ChatGPT (Work / agent)"),"Multi-step deliverables in ChatGPT","OpenAI","Free $0; Go $8; Plus $20; Pro from $100"],
[L(CW,"Claude with Cowork"),"Documents, research and file work","Claude","Pro $17–20; Max $100; Ultra $200"],
[L(GB,"Grok Bot"),"Teams of always-on bots for work","Grok","Beta for SuperGrok and Cursor subscribers"],
[L(MUSE,"Meta AI (Muse Spark)"),"Answers, voice and camera in Meta apps","Muse Spark","Not stated in announcement"],
[L(LI,"Lindy"),"An AI employee for business jobs","Not stated","Free $50 credits; Team $49.99/mo"]]
post("best-ai-personal-assistants-2026","Roundup","The best AI personal assistants in 2026",
"Best AI personal assistants in 2026: Pana, ChatGPT, Claude, Grok Bot, Meta AI, Lindy | Pana",
"The best AI personal assistants of 2026 compared: Pana, ChatGPT Work, Claude Cowork, Grok Bot, Meta AI with Muse Spark and Lindy. Features, pricing and who each is for.",
"In 2026 personal AI went from answering to doing. Here are the assistants worth knowing, what each is best at, and how they compare, with every claim linked to the maker's own page.",
f'''<h2>What is the best AI personal assistant in 2026?</h2>
<p>It depends on the job. <strong>Pana</strong> is our pick for a personal right hand that works in your own apps around the clock and builds tools for you. <strong>ChatGPT</strong> and <strong>Claude</strong> are strong if you want finished deliverables inside their own apps. <strong>Grok Bot</strong> suits people who want a team of work bots. <strong>Meta AI</strong> is the easiest everyday helper inside WhatsApp and Instagram. <strong>Lindy</strong> targets business jobs like leads and invoices. Yes, we make Pana, so we link every competitor claim to its source and say plainly where each one wins.</p>
<h2>How do the assistants compare?</h2>
{table(["Assistant","Best for","Model","Price"],rows)}
<h2>How did we choose?</h2>
<p>We looked at what matters when you hand off real work: does it act in your actual accounts, does it keep working when you leave, can you choose the model, what does it build for you, and can you get it today. Competitor details come only from each company's official pages, listed under Sources.</p>
<h2>1. Pana: best personal right hand</h2>{PANA_IS}
<p><strong>Best for:</strong> people who want ongoing help across email, calendar, docs and projects, plus personal tools that replace a few subscriptions. <strong>Keep in mind:</strong> Pana is invite-only for now.</p>
{CTA_MID("Want a right hand that gets things done?","Free during the invite-only beta.")}
<h2>2. ChatGPT (Work and agent): best for finished deliverables</h2>
<p>ChatGPT agent does "work for you using its own computer," with a visual browser, terminal and connectors such as Gmail and GitHub ({L(GPT_A,"OpenAI")}). ChatGPT now offers Chat and Work, where Work is "an agent designed for longer, multi-step work and finished deliverables" on eligible paid plans ({L(GPT_W,"OpenAI")}). Plans run from Free to Pro at $100 a month and up ({L(GPT_P,"OpenAI")}). Read {I("pana-vs-chatgpt","Pana vs ChatGPT agent")}.</p>
<h2>3. Claude with Cowork: best for documents and files</h2>
<p>Claude Cowork "works across your files and tools," runs on web, desktop and mobile, keeps going when you close your laptop, and runs scheduled tasks ({L(CW,"Anthropic")}). It is on paid plans: Pro, Max, Ultra, Team and Enterprise ({L(CW_H,"Anthropic")}). Read {I("pana-vs-claude","Pana vs Claude")}.</p>
<h2>4. Grok Bot: best for a team of work bots</h2>
<p>Grok Bot is "your team of always-on agents" with their own computer, launched in beta on August 11, 2026 for SuperGrok and Cursor subscribers on desktop and iOS ({L(GB,"Grok")}). Bots can coordinate with each other and learn routines by watching you. Read {I("pana-vs-grok-bot","Pana vs Grok Bot")}.</p>
<h2>5. Meta AI with Muse Spark: best inside Meta's apps</h2>
<p>Meta AI runs on Muse Spark, Meta's model, and is in the Meta AI app, WhatsApp, Instagram, Facebook, Messenger, Threads and Meta's glasses, with voice, live camera help and Marketplace shopping ({L(MUSE,"Meta")}). Read {I("pana-vs-meta-muse","Pana vs Meta Muse")}.</p>
<h2>6. Lindy: best for business jobs</h2>
<p>Lindy calls itself "the AI employee that plugs into your tools, learns how you work, and takes real work off your plate," with jobs like chasing invoices, answering leads and updating a CRM ({L(LI,"Lindy")}). It includes a Slack-native teammate, scheduled routines and meeting notes. A free start includes $50 in credits for 7 days, and Team is $49.99 a month per active user ({L(LI_P,"Lindy pricing")}).</p>
<h2>Which assistant can actually do tasks for you?</h2>
<p>All six do more than chat, but in different places. Pana, ChatGPT Work, Claude Cowork and Grok Bot each run work on a computer in the cloud. Lindy works through the tools it plugs into. Meta AI is focused on answers, voice and shopping inside Meta's apps.</p>
<h2>Which one runs on the AI plan I already have?</h2>
<p>Pana. You sign in with your Claude or ChatGPT plan, with no API key. The others run on their maker's own models and plans.</p>
<h2>Is there a free AI personal assistant?</h2>
<p>Pana is free during its invite-only beta, using your own model plan. ChatGPT and Claude have free tiers, though ChatGPT Work and Claude Cowork need paid plans. Meta AI is available in Meta's apps, and Lindy offers free starting credits.</p>''',
[("What is the best AI personal assistant in 2026?","For a personal right hand that works in your own apps 24/7 and builds tools for you, Pana. For finished deliverables, ChatGPT or Claude. For a team of work bots, Grok Bot. For everyday help in WhatsApp and Instagram, Meta AI."),
("Which AI assistant can use my existing ChatGPT or Claude subscription?","Pana. You connect your plan with OAuth, with no API key."),
("Which AI assistants keep working when my computer is off?","Pana, Grok Bot, ChatGPT Work on web and mobile, and Claude Cowork's cloud sessions and scheduled tasks all run without your computer, per each maker."),
("Is Pana free?","Yes, during its invite-only beta. You bring your own Claude or ChatGPT plan."),
("Who makes Pana?","Palo Alto Collaboration Company.")],
[("OpenAI, “Introducing ChatGPT agent”",GPT_A),("OpenAI Help Center, “ChatGPT Work and Codex”",GPT_W),("OpenAI, ChatGPT pricing",GPT_P),("Anthropic, Claude Cowork",CW),("Claude Help Center, “Get started with Claude Cowork”",CW_H),("Anthropic, Claude pricing",CL_P),("Grok, “Introducing Grok Bot”",GB),("Meta, “Introducing Muse Spark”",MUSE),("Lindy",LI),("Lindy pricing",LI_P),("Pana trick catalog",TRICKS)])

# ---------------- Index, sitemap ----------------
POSTS.append(("pana-vs-meta-muse","Comparison","Pana vs Meta Muse",art_desc))
order=["best-ai-personal-assistants-2026","pana-vs-chatgpt","pana-vs-claude","pana-vs-grok-bot","pana-vs-meta-muse"]
P={p[0]:p for p in POSTS}
cards="".join(f'<li><a href="{s}/"><span class="paren">{P[s][1]}</span><h2>{P[s][2]}</h2><p>{P[s][3]}</p></a></li>' for s in order)
idx=f'''<section class="hero"><h1>The Pana blog</h1><p class="lede">Comparisons, how-tos and answers about getting a personal AI to do real work.</p></section>
<ul class="cards">{cards}</ul>
<div class="cta"><h2>Your right hand.</h2><a class="btn" href="{CTA}"><span>Get Pana</span>{ARROW}</a></div>'''
open("index.html","w").write(page("Pana blog: AI personal assistant comparisons and guides","Compare Pana with ChatGPT, Claude, Grok Bot, Meta AI and more. Guides and answers about getting a personal AI to do real work.",BASE,idx,"",[{"@context":"https://schema.org","@type":"Blog","name":"Pana blog","url":BASE,"publisher":{"@type":"Organization","name":"Palo Alto Collaboration Company"},"blogPost":[{"@type":"BlogPosting","headline":P[s][2],"url":BASE+s+"/"} for s in order]}]))
open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+f'<url><loc>{BASE}</loc><lastmod>{DATE}</lastmod></url>'+"".join(f'<url><loc>{BASE}{s}/</loc><lastmod>{DATE}</lastmod></url>' for s in order)+'</urlset>\n')
open("robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
