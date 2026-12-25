"""Insight article: AI grants in Singapore for SMEs (EDGE, EIS AI deduction, ECI, Job Redesign+, sector programmes)."""
import visuals as V

SLUG = "ai-grant-singapore"
DATE = "2026-12-25"
KEYWORD = "AI grant Singapore"

SRC = "Sources: Enterprise Singapore EDGE Grant; CSA EDGE Cybersecurity Solutions; Budget 2026 (EIS); DISG ECI; MOM, 30 Apr 2026"
SRCZ = "来源：企业发展局 EDGE 津贴；CSA；2026 年财政预算案（EIS）；DISG 企业算力计划；人力部 2026 年 4 月 30 日"

# ---------- visuals ----------
S_EN = V.stats(
    "Four AI support schemes, four different caps",
    [("S$30,000", "EDGE grant a year for", "digital and AI tools"),
     ("S$50,000", "AI spend a year that", "gets 400% tax deduction"),
     ("S$105,000", "ECI consultancy", "support per company"),
     ("S$150,000", "Job Redesign+ cap", "per company")],
    SRC,
    "Four AI support schemes for Singapore companies: EDGE grant up to S$30,000 a year for digital and AI tools within a S$100,000 total cap; Enterprise Innovation Scheme 400% tax deduction on up to S$50,000 of AI spend a year for YA2027 and YA2028; Enterprise Compute Initiative covers 70% of consultancy up to S$105,000 per company; Job Redesign+ up to S$150,000 per company")
B_EN = V.bars(
    "Say an SME buys a S$40,000 pre-approved AI solution",
    [("Price of the solution", 40000, "S$40,000"),
     ("EDGE grant at up to 50%", 20000, "S$20,000"),
     ("What the company pays", 20000, "S$20,000")],
    "Hypothetical example. EDGE support for SMEs on digital solutions: up to 50%, within S$30,000 a year (CSA, Enterprise Singapore)",
    "Hypothetical example: an SME buys a S$40,000 pre-approved AI solution; at up to 50% EDGE support the grant is S$20,000 and the company pays S$20,000, within the S$30,000 yearly limit for digital solutions")
C_EN = V.compare(
    "Which scheme fits where you are",
    "Starting out with AI", ["EDGE: pre-approved AI tool, up to 50%", "EIS: 400% deduction on AI spend",
                             "Sector deals, such as the F&B programme", "Most SMEs with under 10 staff start here"],
    "Already built AI before", ["ECI: cloud credits plus 70% consultancy", "Needs 10+ staff and a 2-person tech team",
                                "Job Redesign+ for retraining the team", "Champions of AI for larger leaders"],
    "Which AI scheme fits: SMEs starting out use EDGE for pre-approved AI tools at up to 50%, the EIS 400% tax deduction and sector programmes such as the F&B programme; companies that have built AI before can use the Enterprise Compute Initiative with cloud credits and 70% consultancy support if they have 10 or more staff and a tech team of two, Job Redesign+ for retraining, and Champions of AI for larger leaders.")

S_ZH = V.stats(
    "四个 AI 支持计划，四个不同上限",
    [("S$30,000", "EDGE 每年数码和", "AI 工具津贴上限"),
     ("S$50,000", "每年 AI 开支可享", "400% 税务扣除"),
     ("S$105,000", "企业算力计划", "顾问费最高补贴"),
     ("S$150,000", "工作重设计划", "每家公司上限")],
    SRCZ,
    "新加坡四个 AI 支持计划：EDGE 津贴每年最多 3 万新元用于数码和 AI 工具，总上限 10 万新元；企业创新计划对每年最多 5 万新元的 AI 开支给予 400% 税务扣除，适用于 2027 和 2028 课税年；企业算力计划补贴 70% 顾问费，每家公司最多 10.5 万新元；工作重设加强计划每家公司最多 15 万新元")
B_ZH = V.bars(
    "假设一家中小企业购买 4 万新元的预批准 AI 方案",
    [("方案价格", 40000, "S$40,000"),
     ("EDGE 津贴（最高 50%）", 20000, "S$20,000"),
     ("公司自付", 20000, "S$20,000")],
    "假设案例。中小企业数码方案的 EDGE 支持最高 50%，每年上限 3 万新元（CSA、企业发展局）",
    "假设案例：中小企业购买 4 万新元的预批准 AI 方案，EDGE 最高 50% 支持即 2 万新元津贴，公司自付 2 万新元，在每年 3 万新元数码方案上限之内")
C_ZH = V.compare(
    "按公司现在的阶段选计划",
    "刚开始用 AI", ["EDGE：预批准 AI 工具，最高 50%", "EIS：AI 开支 400% 税务扣除",
                  "行业专项，例如餐饮 AI 整合计划", "十人以下的公司多数从这里开始"],
    "已经做过 AI 项目", ["企业算力计划：云额度加 70% 顾问费", "需要 10 名以上员工和 2 人技术团队",
                     "工作重设计划：员工转岗培训", "AI 领航计划：面向行业领先企业"],
    "按阶段选择 AI 计划：刚开始的中小企业用 EDGE 购买预批准 AI 工具（最高 50%）、EIS 400% 税务扣除和餐饮等行业专项；已经做过 AI 的公司，若有 10 名以上员工和 2 人技术团队，可申请企业算力计划（云额度加 70% 顾问费），并用工作重设计划培训员工，较大的领先企业可参加 AI 领航计划。")

EN = {
    "title": "AI Grants in Singapore: Which One Actually Fits a Small Business",
    "seo_title": "AI Grant Singapore: Which Scheme Fits Your SME",
    "lede": "Type AI grant Singapore into Google and you will find at least five schemes, and most of them were not written with a 15-person company in mind. Here is which ones a small business can really use in 2027, how much each is worth, and the order we would apply in.",
    "meta": "25 December 2026 · 7-minute read",
    "desc": "AI grant Singapore guide for SMEs: EDGE, the 400% EIS tax deduction, ECI and Job Redesign+, who qualifies, what each is worth, and which to use first.",
    "card_summary": "Five schemes promise AI funding, but only two or three fit a small business. What EDGE, EIS, ECI and Job Redesign+ are worth, and the order to use them.",
    "closing_q": "If someone paid half, which part of your week would you hand to AI first?",
    "body": f"""
<p>Take a 15-person renovation contractor in Woodlands. The owner wants an AI tool that turns site measurements and WhatsApp photos into a priced quotation, because right now he does them himself at night. He searches for an AI grant in Singapore and gets EDGE, EIS, ECI, Champions of AI, Job Redesign+ and a bank programme, all in the first page of results.</p>
<p>Most of that page is not for him. Two schemes cover nearly everything a business his size needs, and one more becomes useful later. The rest are built for companies with their own tech teams.</p>
<div class="visual">{S_EN}</div>

<h2>EDGE is where most SMEs should start</h2>
<p>Since 30 September 2026, Enterprise Singapore's EDGE grant has replaced PSG, EDG and MRA. For AI, the useful part is the Automation and Digitalisation area. If the tool you want is on IMDA's SMEs Go Digital list of pre-approved solutions, an SME can get up to 50% of the qualifying cost back, and up to S$30,000 a year can go to digital solutions inside the overall S$100,000 cap.</p>
<p>The rules that trip people up have not changed. You need at least 30% Singaporean or PR shareholding. You must apply before you sign or pay a deposit. And it is a reimbursement, so you pay the vendor in full first and claim afterwards. We wrote a fuller walk-through in <a href="/insights/edge-grant-replaces-psg-edg-mra/">our guide to how EDGE replaced PSG, EDG and MRA</a>.</p>
<p>For the contractor, a S$40,000 pre-approved solution would come down to about S$20,000. That is real money, but notice what it does not cover: the weeks of setting up his price list and templates so the tool gives answers he trusts.</p>
<div class="visual">{B_EN}</div>

<h2>The 400% tax deduction on AI spend</h2>
<p>Budget 2026 added AI adoption to the Enterprise Innovation Scheme. For Years of Assessment 2027 and 2028, a company can deduct 400% of up to S$50,000 of qualifying AI spending each year. For a company with a December year-end, that means money spent in 2026 and 2027.</p>
<p>A deduction only helps if you have taxable profit for it to reduce. At the 17% corporate rate, the extra S$150,000 of deduction is worth up to about S$25,500 in tax, which is generous for a profitable firm and worth nothing to one making a loss this year. Before you count on both EDGE and EIS for the same invoice, ask your tax agent how the grant-funded part is treated. Our <a href="/insights/ai-tax-deduction-eis-400/">article on the EIS AI deduction</a> goes through the detail.</p>

<h2>ECI and the schemes for companies further along</h2>
<p>The Enterprise Compute Initiative gets a lot of press, and it is a good scheme. It pairs a company with Google Cloud, Microsoft or AWS for cloud credits, and covers 70% of a consultancy project capped at S$105,000. But read the entry rules. You need at least 10 staff in Singapore, a tech team of two or more, a custom AI solution you have built before, and data ready for the use case. You also commit people for up to six months to deliver a working product.</p>
<p>Our contractor has none of that, and that is normal. ECI is for the trading firm with an in-house developer who has already built a pricing model and wants to take it further. If that is you, it may also be worth looking at what the compute itself costs; our <a href="/ai-compute/">GPU rental page</a> covers the options.</p>
<p>Job Redesign+, part of the Enterprise Workforce Transformation Package, supports job redesign projects including AI adoption, up to S$150,000 per company, with SNEF matching employers to programmes. It suits a company that is changing several roles at once. Champions of AI is aimed at leading firms doing company-wide transformation, so most SMEs can skip it for now.</p>
<div class="visual">{C_EN}</div>

<h2>Check for a sector programme before anything else</h2>
<p>Some industries have their own route. F&amp;B operators, for example, have an Enterprise Singapore and UOB programme that funds up to 50% of connecting their systems and adding AI, with a provider applying on their behalf. We covered it in <a href="/insights/fnb-ai-integration-programme-up-to-50-percent/">the F&amp;B AI integration programme article</a>. Banks run similar matching schemes. These are often simpler than going through EDGE yourself, so ask your trade association or bank before you start a form.</p>

<h2>The order we would use them in</h2>
<p>For most SMEs, the sequence is short. Pick one process that costs real hours. Check whether a pre-approved solution fits it and apply under EDGE before signing anything. Keep the invoices clean so your tax agent can look at the EIS claim at year-end. Leave ECI until you have someone in-house who has built AI before.</p>
<p>The mistake we see most often is choosing the tool because it is on a grant list. A 50% discount on software nobody uses is still a loss. Count the hours first, then find the money.</p>
<p>If the process you want to fix is paperwork such as quotations, claims, client files or invoice matching, that is the work we take on for SMEs. We can tell you in a <a href="/">free 30-minute review</a> whether it fits a pre-approved solution or is cheaper done another way.</p>
""",
}

ZH = {
    "title": "新加坡 AI 津贴怎么申请：小公司真正用得上的是哪几个",
    "seo_title": "新加坡AI津贴：中小企业该申请哪个 | 洞察",
    "lede": "在网上搜新加坡 AI 津贴，会跳出至少五个计划，但大部分不是为十几个人的公司设计的。这篇说清楚 2027 年小企业真正能用的是哪几个、每个值多少钱，以及建议的申请顺序。",
    "meta": "2026 年 12 月 25 日 · 约 7 分钟阅读",
    "desc": "新加坡 AI 津贴指南：EDGE、400% AI 税务扣除、企业算力计划和工作重设计划，谁能申请、各值多少、先用哪个。",
    "card_summary": "号称支持 AI 的计划有五六个，小公司用得上的只有两三个。EDGE、EIS、企业算力计划各值多少，先申请哪个。",
    "closing_q": "如果有人替你出一半的钱，你最想先把哪件事交给 AI？",
    "body": f"""
<p>一家在裕廊做五金和建材批发的贸易公司，老板娘每天要回几十条 WhatsApp 询价，再手工开报价单。她听说政府有 AI 津贴，上网一查，EDGE、EIS、企业算力计划、AI 领航计划、工作重设计划，还有银行的专项，名字一个比一个长。</p>
<p>说白了，这里面真正适合十几人公司的，就两个。第三个等公司有了自己的技术人员再看，其余的是给大企业准备的。</p>
<div class="visual">{S_ZH}</div>

<h2>先看 EDGE 津贴</h2>
<p>2026 年 9 月 30 日起，企业发展局用 EDGE 津贴取代了 PSG、EDG 和 MRA。跟 AI 有关的是“自动化与数码化”这一块：如果你要买的工具在资讯通信媒体发展局（IMDA）SMEs Go Digital 的预批准清单上，中小企业最高可获 50% 补贴，每年最多 3 万新元可用于数码方案，算在每年 10 万新元的总上限里面。</p>
<p>几条老规矩还在。公司要有至少 30% 的新加坡公民或永久居民股份；必须先申请，再签约、付订金；而且是报销制，先全额付款给供应商，完工后再申请发还。更详细的规则可以看<a href="/zh/insights/edge-grant-replaces-psg-edg-mra/">我们写的 EDGE 津贴解读</a>。</p>
<p>按这个算，一套 4 万新元的预批准 AI 方案，公司自己大约出 2 万。但津贴不管的是另一半功夫：把价目表、客户资料和报价模板整理好，让 AI 给出的报价你敢直接发出去。</p>
<div class="visual">{B_ZH}</div>

<h2>AI 开支的 400% 税务扣除</h2>
<p>2026 年财政预算案把“采用 AI”加进了企业创新计划（EIS）。2027 和 2028 两个课税年，每年最多 5 万新元的合格 AI 开支可以按 400% 扣税。如果公司财年在 12 月结束，对应的就是 2026 和 2027 年花的钱。</p>
<p>要注意，扣除额是用来抵利润的。按 17% 的公司税率，多出来的 15 万新元扣除最多省下约 25,500 新元税；如果今年本来就亏损，这笔优惠暂时用不上。同一张发票能不能既拿 EDGE 又报 EIS，先问清楚你的报税代理。细节在<a href="/zh/insights/ai-tax-deduction-eis-400/">这篇 EIS AI 税务扣除文章</a>里。</p>

<h2>企业算力计划适合谁</h2>
<p>企业算力计划（ECI）新闻报道很多，计划本身也不错：由 Google Cloud、Microsoft 或 AWS 提供云额度，政府补贴 70% 的顾问费，每家公司最多 10.5 万新元。但门槛要看清楚：在新加坡至少 10 名员工，至少 2 人的技术团队，以前自己做过定制的 AI 方案，手上有能用的数据，还要投入人手最长六个月做出可用的产品。</p>
<p>前面那家批发公司一条都不符合，这很正常。ECI 更适合已经有开发人员、做过定价模型、想再往前走一步的公司。到了那一步，算力成本也要算进去，可以看看我们的<a href="/zh/ai-compute/">算力租赁页面</a>。</p>
<p>另外，工作重设加强计划（Job Redesign+）属于企业员工转型配套，支持包括采用 AI 在内的岗位重设项目，每家公司最多 15 万新元，由新加坡全国雇主联合会（SNEF）帮企业对接。适合一次要调整好几个岗位的公司。AI 领航计划（Champions of AI）面向做全公司转型的领先企业，多数中小企业暂时不用看。</p>
<div class="visual">{C_ZH}</div>

<h2>有行业专项的，先走专项</h2>
<p>有些行业有自己的通道。比如餐饮业，企业发展局和大华银行合办的计划，最高补贴 50% 用来打通各个系统并加上 AI，由方案供应商代为申请，详见<a href="/zh/insights/fnb-ai-integration-programme-up-to-50-percent/">餐饮 AI 整合计划这篇</a>。银行也有类似的对接项目，往往比自己填 EDGE 表格省事。动手之前，先问问行业商会或者你的开户银行。</p>

<h2>我们建议的顺序</h2>
<p>对大多数中小企业，顺序其实很简单：先挑一件最花时间的事；看有没有合适的预批准方案，在签约前提交 EDGE 申请；发票和合同留好，年底交给报税代理评估 EIS；等公司里有人做过 AI 项目，再考虑企业算力计划。</p>
<p>最常见的错误，是因为某个工具在津贴清单上就买了它。没人用的软件，打五折也是浪费。先算清楚省多少工时，再去找钱。</p>
<p>如果你想交出去的是报价、进度款申请、客户档案、发票对账这类文书工作，这正是我们为中小企业做的事。<a href="/zh/">免费 30 分钟评估</a>里，我们会告诉你它适合走预批准方案，还是换个做法更省钱。</p>
""",
}
