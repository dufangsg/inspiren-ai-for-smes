"""Insight article: the 400% AI tax deduction under the Enterprise Innovation Scheme (YA 2027-2028)."""
import visuals as V

SLUG = "ai-tax-deduction-eis-400"
DATE = "2026-12-21"

# ---------- visuals ----------
S_EN = V.stats(
    "The AI deduction in four numbers",
    [("400%", "tax deduction on", "qualifying AI spend"),
     ("S$50,000", "spend cap", "per Year of Assessment"),
     ("S$200,000", "maximum deduction", "per YA at the cap"),
     ("71.5%", "of Singapore firms", "not yet using AI")],
    "Sources: IRAS EIS page; MOF Budget 2026 Annex C-1; MOM, Adoption of AI Among Firms (Apr 2026)",
    "The AI deduction in four numbers: 400% tax deduction on qualifying AI spend; S$50,000 spend cap per Year of Assessment; S$200,000 maximum deduction per year at the cap; 71.5% of Singapore firms had not yet adopted AI in MOM's early-2026 survey")
C_EN = V.compare(
    "What can count, and what doesn't",
    "Does not qualify", ["Servers, GPUs and other hardware", "The part a PSG or other grant paid for",
                         "AI systems you sub-license to others", "General IT work not tied to an AI system"],
    "Can qualify", ["AI software subscriptions and licences", "AI consultancy and system development",
                    "Data and analytics work for an AI system", "Training tied to an AI system"],
    "Can qualify: AI software subscriptions and licences, AI consultancy and system development, data and analytics for an AI system, training tied to an AI system. Does not qualify: hardware, grant-funded portions, AI systems sub-licensed to others, general IT services.",
    "Based on IRAS e-Tax Guide on EIS (Aug 2026) as summarised by EY and RSM. Check your own case with your tax agent.")
B_EN = V.bars(
    "Deduction on S$50,000 of qualifying AI spend",
    [("Ordinary deduction", 50000, "S$50,000"), ("With the EIS AI rule", 200000, "S$200,000")],
    "Source: IRAS EIS page. Actual tax saved depends on your chargeable income and exemptions.",
    "Deduction on S$50,000 of qualifying AI spend: S$50,000 under the ordinary rule, S$200,000 under the EIS AI rule")

S_ZH = V.stats(
    "四个数字看懂 AI 税务扣除",
    [("400%", "AI 合格支出", "可按 4 倍扣税"),
     ("5 万新元", "支出上限", "每个评税年度"),
     ("20 万新元", "最高扣除额", "每年封顶时"),
     ("71.5%", "新加坡企业", "尚未使用 AI")],
    "资料来源：IRAS EIS 页面；财政部 2026 年预算附件 C-1；人力部《企业 AI 应用情况》（2026 年 4 月）",
    "四个数字：合格 AI 支出可享 400% 扣税；每个评税年度支出上限 5 万新元；封顶时最高扣除 20 万新元；人力部 2026 年初调查中 71.5% 的新加坡企业尚未使用 AI")
C_ZH = V.compare(
    "哪些能算，哪些不能算",
    "不能算", ["服务器、GPU 等硬件", "PSG 等津贴已经补贴的部分", "转授权给别人使用的 AI 系统", "和 AI 系统无关的一般 IT 服务"],
    "可能算", ["AI 软件订阅和授权费", "AI 咨询和系统开发", "为 AI 系统做的数据和分析", "围绕 AI 系统的培训"],
    "可能算：AI 软件订阅和授权费、AI 咨询和系统开发、为 AI 系统做的数据分析、围绕 AI 系统的培训。不能算：硬件、津贴已补贴部分、转授权的 AI 系统、一般 IT 服务。",
    "依据 IRAS 2026 年 8 月 EIS 税务指南（EY、RSM 整理），具体请与税务代理确认。")
B_ZH = V.bars(
    "5 万新元合格 AI 支出，能扣多少",
    [("普通扣除", 50000, "5 万新元"), ("按 EIS AI 规则", 200000, "20 万新元")],
    "资料来源：IRAS EIS 页面。实际省下的税取决于应税收入和免税额。",
    "5 万新元合格 AI 支出：普通扣除 5 万新元，按 EIS AI 规则扣除 20 万新元")

EN = {
    "title": "The 400% AI tax deduction is real. Don't let it make your buying decisions.",
    "lede": "From YA 2027, Singapore companies can deduct four times what they spend on qualifying AI, up to S$50,000 a year. For a company with a December year-end, the first year of that window closes in ten days. Here is what counts, what doesn't, and why panic-buying software this week is a bad idea.",
    "meta": "21 December 2026 · 6-minute read",
    "desc": "Singapore's Enterprise Innovation Scheme now gives a 400% tax deduction on up to S$50,000 of qualifying AI spend for YA 2027 and YA 2028. What qualifies, what doesn't, what it is worth to an SME, and what to do before your financial year closes.",
    "card_summary": "From YA 2027, qualifying AI spend gets a 400% tax deduction, capped at S$50,000 a year. What counts, what it is really worth, and what to do before 31 December.",
    "closing_q": "Which AI cost on your books this year would you be comfortable defending to IRAS?",
    "body": f"""
<p>Picture the owner of a 20-person interior design firm in Ubi, reading on a Sunday that AI spending now gets a 400% tax deduction. His books close on 31 December. The obvious thought is to sign up for three AI tools before Christmas, for the tax.</p>
<p>It would be a mistake. The rule is real, and for many SMEs its first year ends in ten days, but buying tools for the deduction gets the logic backwards.</p>
<div class="visual">{S_EN}</div>

<h2>What changed</h2>
<p>In Budget 2026 the government added AI adoption to the Enterprise Innovation Scheme. For Years of Assessment 2027 and 2028, a business can claim a 400% tax deduction on up to S$50,000 of qualifying AI expenditure each year. There is no cash payout option for this one, unlike some other parts of the scheme. IRAS put the detailed rules into its updated EIS e-Tax Guide at the end of August.</p>
<p>The timing is what catches people out. YA 2027 is based on the financial year that ends in 2026. If your company closes its books on 31 December, AI spending from January to December this year is what counts for the first claim. If your year ended in March or June 2026, that year is already over, and any qualifying spend in it may belong in your YA 2027 return. That is worth a look before you file.</p>

<h2>What it is actually worth</h2>
<p>A S$50,000 spend can become a S$200,000 deduction. That sounds like free money until you do the arithmetic.</p>
<div class="visual">{B_EN}</div>
<p>You would have deducted the S$50,000 anyway as a normal business expense. The scheme adds another S$150,000. At the 17% corporate rate that is up to S$25,500 of extra tax saved, and only if you have enough taxable profit to absorb it. A company that pays little tax after the startup or partial exemptions will save less. A company that is making a loss gets a bigger loss to carry forward, which helps later, not now.</p>
<p>So the honest summary: the scheme takes something like a third to a half off the real cost of AI you were going to buy anyway. It does not make a bad purchase a good one.</p>

<h2>What counts</h2>
<p>IRAS recognises two kinds of qualifying spending: subscribing to or licensing an AI system, and buying AI business services such as consultancy, system development, data and analytics work, or training tied to an AI system.</p>
<div class="visual">{C_EN}</div>
<p>Hardware is out, so the GPU server you buy goes under capital allowances instead. Any part paid for by a grant such as PSG has to be taken off first. Bundled invoices are a problem: if your accounting software has an AI feature, only the AI portion is enhanced, and you need a reasonable basis for that split. Ask vendors for itemised invoices now rather than in eleven months.</p>
<p>The grey area is general-purpose assistants. A team subscription to a chatbot is plausibly an AI system subscription, but how it is used, and whether it is a business expense at all, still matters. I would not build a claim on personal accounts paid with a company card.</p>

<h2>What to do in the next ten days</h2>
<p>Very little, and that is the point. Paying in December for a licence you will use next year doesn't necessarily make it this year's expense; under normal accrual accounting it belongs to the year you use it. Your accountant will tell you the same.</p>
<p>The useful work is on paper. List every AI-related cost your company paid in 2026, from subscriptions and pilot projects to consultants and training. Pull the invoices. Mark which ones were grant-funded (our <a href="/insights/ai-grant-singapore/">AI grant Singapore guide</a> lists the schemes that might have paid for them). Write two lines on what each tool is used for. That file is what your tax agent needs for YA 2027, and it is also an honest picture of whether the money did anything.</p>
<p>Then plan 2027 properly. YA 2028 gives you a second S$50,000 window. Spend it on one process that costs you real hours, and measure it. The MOM survey earlier this year found that implementation cost and lack of in-house expertise were the two biggest barriers for SMEs. The deduction helps with the first. It does nothing for the second.</p>
<p>If you want help with that second part, our consultation and private deployment work is the kind of AI business service the scheme was written for, and we itemise our invoices so your accountant can check the claim. <a class="inline" href="/contact/">Book a free 30-minute review</a> or see our <a class="inline" href="/ai-compute/">AI compute and deployment</a> page.</p>

<p class="small"><em>This article is general information, not tax advice. Rules and their interpretation can change; confirm your own position with a tax agent or IRAS.</em></p>
<p class="small"><strong>Sources:</strong>
<a href="https://www.iras.gov.sg/schemes/disbursement-schemes/enterprise-innovation-scheme-(eis)">IRAS, Enterprise Innovation Scheme</a> ·
<a href="https://isomer-user-content.by.gov.sg/137/e8e0cd35-9515-4fbc-966a-5d21ebc3fd6a/fy2026_annexc1.pdf">MOF, Budget 2026 Annex C-1</a> ·
<a href="https://www.ey.com/content/dam/ey-unified-site/ey-com/en-sg/technical/singapore-tax-alerts/documents/ey-sg-indroduces-enhanced-tax-deduction-for-ai-adoption-under-the-eis-10-2026.pdf">EY tax alert on AI adoption under EIS (Oct 2026)</a> ·
<a href="https://www.rsm.global/singapore/insights/enterprise-innovation-scheme">RSM Singapore, Enterprise Innovation Scheme</a> ·
<a href="https://www.cla-ts.com/wp-content/uploads/2026/09/Enterprise-Innovation-Scheme-EIS-New-Tax-Incentive-for-AI-Adoption.pdf">CLA, EIS new tax incentive for AI adoption (Sep 2026)</a> ·
<a href="https://www.mom.gov.sg/newsroom/press-releases/2026/0430-adoption-of-ai-among-firms">MOM, Adoption of AI among firms (30 Apr 2026)</a></p>
""",
}

ZH = {
    "title": "AI 支出能扣 4 倍税，但别为了扣税去买 AI",
    "lede": "从 2027 评税年度起，新加坡企业在合格 AI 上的支出，每年最多 5 万新元，可以按 400% 扣税。12 月年结的公司，第一年的窗口还剩十天。哪些钱能算、实际能省多少、这十天该做什么，一次讲清楚。",
    "meta": "2026 年 12 月 21 日 · 约 6 分钟阅读",
    "desc": "新加坡企业创新计划（EIS）为 2027 和 2028 评税年度的合格 AI 支出提供 400% 扣税，每年上限 5 万新元。哪些支出符合条件、对中小企业实际值多少、年结前该做什么。",
    "card_summary": "2027 评税年度起，合格 AI 支出可按 400% 扣税，每年上限 5 万新元。哪些能算、实际省多少、12 月 31 日前该做什么。",
    "closing_q": "今年账上的哪一笔 AI 支出，你有把握向税务局讲清楚？",
    "body": f"""
<p>设想一家做建材贸易的公司：在新加坡注册，母公司在佛山，财年跟着集团走，12 月 31 日结账。老板听说新加坡现在 AI 花一块钱能抵四块税，第一反应是年底前赶紧多买几个 AI 软件。</p>
<p>规定是真的，但"花一块抵四块"的理解不太对。对很多 12 月年结的公司来说，这项优惠的第一年，十天后就结束了。</p>
<div class="visual">{S_ZH}</div>

<h2>到底改了什么</h2>
<p>2026 年财政预算把"采用 AI"加进了企业创新计划（Enterprise Innovation Scheme，简称 EIS）。2027 和 2028 两个评税年度，企业在合格 AI 上的支出，每年最多 5 万新元，可以按 400% 从应税收入里扣除。和 EIS 里的其他项目不同，这一项不能换成现金补贴。IRAS 在 8 月底更新的 EIS 税务指南里写明了细则。</p>
<p>容易搞错的是时间。2027 评税年度对应的是 2026 年结束的那个财年。12 月 31 日年结的公司，今年 1 月到 12 月的 AI 支出，就是第一次申报要用的数。如果你的财年在 2026 年 3 月或 6 月就结束了，那一年已经过去，里面符合条件的 AI 支出可能要放进 2027 评税年度的报税表，报税前值得翻一翻账。</p>

<h2>实际能省多少</h2>
<p>5 万新元的支出，最多变成 20 万新元的扣除额，听上去很划算。但算一下账就清楚了。</p>
<div class="visual">{B_ZH}</div>
<p>这 5 万新元本来就可以作为正常经营费用扣掉，新规多给的是另外 15 万。按 17% 的企业所得税率，最多多省 2.55 万新元，前提是你有足够的应税利润。享受初创免税或部分免税、实际交税不多的公司，省得更少。亏损的公司只会让结转亏损变大，好处要等以后盈利了才体现。</p>
<p>说得直白一点：这项优惠大约能把一笔"本来就要花"的 AI 支出的实际成本，再降三分之一到一半。买错了的东西，打完折也还是买错了。</p>

<h2>哪些钱能算</h2>
<p>IRAS 认可两类支出：订阅或授权使用 AI 系统；购买 AI 相关的商业服务，比如咨询、系统开发、数据和分析，以及围绕 AI 系统的培训。</p>
<div class="visual">{C_ZH}</div>
<p>硬件不在里面，买 GPU 服务器走的是资本减免，不是这一项。PSG 等津贴已经补贴的部分要先扣掉。最麻烦的是打包发票：比如财务软件里带了一个 AI 功能，只有 AI 那部分能享受加倍扣除，而且你要有合理的拆分依据。现在就请供应商开分项发票，比明年报税时再去补要省事得多。</p>
<p>灰色地带是通用型 AI 助手。公司统一订阅的团队版聊天工具，说它是"AI 系统订阅"有一定道理，但用途、是不是经营费用，照样要讲得清。员工用公司卡付的个人账户，我不建议拿来申报。</p>

<h2>这十天该做什么</h2>
<p>不多，而且这正是重点。12 月提前付明年的软件年费，不一定就算今年的支出；按权责发生制，它属于实际使用的那一年。你的会计师大概也会这么说。</p>
<p>真正有用的功夫在纸面上。把公司 2026 年所有和 AI 有关的支出列一张表：订阅、试点项目、外包咨询、培训，一项项把发票找出来，标出哪些拿过津贴（有哪些<a href="/zh/insights/ai-grant-singapore/">新加坡 AI 津贴</a>可以看这篇），再给每个工具写两句话说明用在哪里。这份清单就是税务代理做 2027 评税年度申报要的材料，也能让你看清楚这些钱到底有没有花出效果。</p>
<p>然后认真规划 2027 年。2028 评税年度还有一次 5 万新元的额度。把它花在一个真正耗人工的流程上，花之前定好怎么衡量。人力部今年的调查显示，中小企业用 AI 最大的两个障碍是实施成本和缺乏内部人才。扣税能缓解第一个，对第二个没什么帮助。</p>
<p>第二件事如果需要帮手，我们的咨询和私有化部署服务正是这项计划所说的"AI 商业服务"，发票分项列明，方便你的会计师核对。<a class="inline" href="/zh/contact/">预约免费 30 分钟评估</a>，或看看我们的 <a class="inline" href="/zh/ai-compute/">AI 算力与部署</a> 页面。</p>

<p class="small"><em>本文为一般性信息，不构成税务意见。规定和解读可能变化，请与税务代理或 IRAS 确认你的具体情况。</em></p>
<p class="small"><strong>资料来源：</strong>
<a href="https://www.iras.gov.sg/schemes/disbursement-schemes/enterprise-innovation-scheme-(eis)">IRAS，企业创新计划（EIS）</a> ·
<a href="https://isomer-user-content.by.gov.sg/137/e8e0cd35-9515-4fbc-966a-5d21ebc3fd6a/fy2026_annexc1.pdf">财政部，2026 年预算附件 C-1</a> ·
<a href="https://www.ey.com/content/dam/ey-unified-site/ey-com/en-sg/technical/singapore-tax-alerts/documents/ey-sg-indroduces-enhanced-tax-deduction-for-ai-adoption-under-the-eis-10-2026.pdf">EY 税务快讯：EIS 下的 AI 采用（2026 年 10 月）</a> ·
<a href="https://www.rsm.global/singapore/insights/enterprise-innovation-scheme">RSM 新加坡，企业创新计划</a> ·
<a href="https://www.cla-ts.com/wp-content/uploads/2026/09/Enterprise-Innovation-Scheme-EIS-New-Tax-Incentive-for-AI-Adoption.pdf">CLA，EIS 新增 AI 采用税务优惠（2026 年 9 月）</a> ·
<a href="https://www.mom.gov.sg/newsroom/press-releases/2026/0430-adoption-of-ai-among-firms">人力部，企业 AI 应用情况（2026 年 4 月 30 日）</a></p>
""",
}
