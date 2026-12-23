"""Insight article: GST InvoiceNow for Singapore SMEs (timeline 2028-2031, what to send, free solutions)."""
import visuals as V

SLUG = "gst-invoicenow-singapore"
DATE = "2026-12-23"
KEYWORD = "GST InvoiceNow"

SRC = "Sources: IRAS GST InvoiceNow Requirement page; IRAS and IMDA, Committee of Supply 2026 announcement (26 Feb 2026)"
SRCZ = "来源：IRAS GST InvoiceNow 规定页面；IRAS 与 IMDA 2026 年部门预算辩论公告（2026 年 2 月 26 日）"

# ---------- visuals ----------
S_EN = V.stats(
    "GST InvoiceNow in four numbers",
    [("4", "phases for existing", "businesses, 2028 to 2031"),
     ("63,000+", "businesses already", "on the network"),
     ("S$1,000", "transition grant", "for SMEs"),
     ("31 Mar 2027", "last day to pick from", "the current free list")],
    SRC,
    "GST InvoiceNow in four numbers: existing businesses join in 4 phases from 2028 to 2031; over 63,000 businesses are already on the InvoiceNow network; SMEs can get a S$1,000 transition grant; the current list of free solutions can be chosen from until 31 March 2027")
T_EN = V.steps(
    "When existing GST-registered businesses must join",
    [("1 April 2028", "Annual supplies up to S$200,000, and new compulsory registrants"),
     ("1 April 2029", "Annual supplies up to S$1 million"),
     ("1 April 2030", "Annual supplies up to S$4 million"),
     ("1 April 2031", "Annual supplies above S$4 million, plus all GST groups and divisions")],
    "GST InvoiceNow dates for existing businesses: 1 April 2028 for annual supplies up to S$200,000 and new compulsory registrants; 1 April 2029 up to S$1 million; 1 April 2030 up to S$4 million; 1 April 2031 above S$4 million plus GST groups and divisions")
C_EN = V.compare(
    "Two ways to meet the same deadline",
    "Treat it as a tax chore", ["A plug-in sends sales data to IRAS", "Purchase invoices still keyed by hand",
                                "Matching to POs and DOs stays manual", "Data errors show up at GST filing"],
    "Fix the invoice data first", ["Customer and supplier records cleaned once", "Sales and purchases in one structured format",
                                   "Matching and payment chasing can be automated", "Months of practice before your date"],
    "Two ways to meet GST InvoiceNow: as a tax chore, a plug-in sends sales data while purchase invoices, matching and data errors stay manual; fixing invoice data first means clean records, structured sales and purchases, automatable matching and practice before the deadline.")

S_ZH = V.stats(
    "GST InvoiceNow 的四个数字",
    [("4", "现有企业分四批", "2028 至 2031 年"),
     ("63,000+", "家企业已经", "接入网络"),
     ("S$1,000", "中小企业", "过渡津贴"),
     ("2027.3.31", "现有免费方案清单", "可选的最后一天")],
    SRCZ,
    "GST InvoiceNow 的四个数字：现有企业在 2028 至 2031 年分四批上线；已有超过 63,000 家企业接入 InvoiceNow 网络；中小企业可获 1,000 新元过渡津贴；现有免费方案清单可选至 2027 年 3 月 31 日")
T_ZH = V.steps(
    "现有消费税注册企业的上线日期",
    [("2028 年 4 月 1 日", "年应税供应额不超过 20 万新元，以及新的强制注册企业"),
     ("2029 年 4 月 1 日", "年应税供应额不超过 100 万新元"),
     ("2030 年 4 月 1 日", "年应税供应额不超过 400 万新元"),
     ("2031 年 4 月 1 日", "年应税供应额超过 400 万新元，以及所有 GST 集团和分部")],
    "现有企业 GST InvoiceNow 上线日期：2028 年 4 月 1 日，年供应额不超过 20 万新元及新的强制注册企业；2029 年 4 月 1 日，不超过 100 万新元；2030 年 4 月 1 日，不超过 400 万新元；2031 年 4 月 1 日，超过 400 万新元及 GST 集团和分部")
C_ZH = V.compare(
    "同一个截止日期，两种做法",
    "当成报税任务", ["装个插件，把销售数据传给税务局", "进货发票照样手工录入",
                    "对采购单和送货单还是靠人", "资料错误到报税时才发现"],
    "先把发票数据理清楚", ["客户和供应商资料一次理顺", "销售和采购用同一种结构化格式",
                        "对账和催款可以自动化", "截止日前先试运行几个月"],
    "满足 GST InvoiceNow 的两种做法：当成报税任务，只用插件上传销售数据，进货发票、对账和资料错误仍靠人工；先理顺发票数据，则资料干净、格式统一、对账催款可自动化，并能提前试运行。")

EN = {
    "title": "GST InvoiceNow is coming for every SME. Treat it as more than a tax chore.",
    "seo_title": "GST InvoiceNow Requirement: What SMEs Must Do and When",
    "lede": "GST InvoiceNow will cover every GST-registered business in Singapore by April 2031, and IRAS has already told existing registrants their dates. Here is who goes when, what data you send, what is free, and why the smart move is to fix your invoice data now.",
    "meta": "23 December 2026 · 6-minute read",
    "desc": "GST InvoiceNow dates for Singapore SMEs: who must send invoice data to IRAS from 2028 to 2031, what is covered, the free solutions and the S$1,000 grant.",
    "card_summary": "Every GST-registered business must send invoice data to IRAS through InvoiceNow by 2031. Your date, what counts, what is free, and why to start with your data.",
    "closing_q": "If your invoices had to reach IRAS automatically next month, which part of your billing would break first?",
    "body": f"""
<p>Say you run a 12-person trading company in Ubi with about S$2.5 million in annual sales. Sometime this year a letter from IRAS arrived in your myTax Portal inbox, and it was easy to ignore, because the date on it says 1 April 2030.</p>
<p>That is a long way off, and most firms will leave GST InvoiceNow until the last quarter before their date. We think that is a mistake, though not for the reason the software vendors give.</p>
<div class="visual">{S_EN}</div>

<h2>What GST InvoiceNow actually requires</h2>
<p>InvoiceNow is Singapore's nationwide e-invoicing network, built on the Peppol standard. Under the GST InvoiceNow requirement, a GST-registered business sends its invoice data to IRAS through an InvoiceNow-Ready Solution, usually its accounting software or an accredited service provider.</p>
<p>The data covers the standard-rated, zero-rated and exempt supplies and purchases you report in your GST return. Sales invoices, tax invoices, simplified tax invoices, serially numbered receipts, debit notes and credit notes are all in scope. Point-of-sale, simplified invoice and petty cash data can be totalled up before it is sent. Reverse charge transactions, exempt financial services, deemed supplies and import permits are left out.</p>
<p>The timing rule is short. Each batch of data is due on the earlier of two days: the day you file the GST return it belongs to, or that return's due date.</p>

<h2>Who goes when</h2>
<p>New companies went first. Since November 2025, companies that register for GST voluntarily within six months of incorporation have had to send their data, and since 1 April 2026 so has every new voluntary registrant. Existing businesses follow in four steps, by the size of their annual supplies.</p>
<div class="visual">{T_EN}</div>
<p>IRAS has written to every business registered before 2026 with its own date. The letter is in myTax Portal, and IRAS also publishes an implementation date calculator if you can't find it. Overseas vendors under the OVR regime, and businesses registered only because of the reverse charge, are excluded.</p>
<p>For the trading company in Ubi, S$2.5 million of supplies puts it in the 2030 group. That sounds comfortable. But anyone who has changed accounting software knows the switch itself takes a few weeks, while cleaning up years of customer codes, missing GST numbers and half-filled supplier records takes much longer.</p>

<h2>What it costs, and what is free</h2>
<p>SMEs, meaning businesses with annual supplies of S$4 million or less, can get a GST InvoiceNow Transition Grant of S$1,000 towards the cost of switching. Free-of-charge InvoiceNow packages are available up to 31 March 2031. But the current list of free packages is only open for selection until 31 March 2027, and IRAS says the list for April 2027 onwards will come later.</p>
<p>The February announcement also pointed SMEs to the Productivity Solutions Grant for paid software. PSG has since been folded into the <a class="inline" href="/insights/edge-grant-replaces-psg-edg-mra/">EDGE grant</a>, so check what EDGE covers before you sign anything. Over 63,000 businesses were already on the network when the extension was announced, and IRAS expects about 90,000 more to join.</p>

<h2>Why we would not treat it as a tax chore</h2>
<p>The cheapest way to comply is a plug-in that pushes your sales data to IRAS and does nothing else. It will work. It also leaves the expensive part of invoicing exactly where it is: purchase invoices that arrive as PDFs, photos and WhatsApp messages, which someone matches to purchase orders and delivery orders and keys into the accounts by hand.</p>
<div class="visual">{C_EN}</div>
<p>GST InvoiceNow pushes your invoice data into one structured format, with the right identifiers on every customer and supplier. Once that is true, the jobs that eat a finance clerk's week become realistic to automate: matching supplier invoices, flagging duplicates, chasing overdue customers. That is where AI is useful to a trading company, and it is far easier to build on data that is already clean enough for IRAS.</p>
<p>So our view is simple. Use the next three months to choose a solution from the current free list, and put your 2027 budget into how invoices come in, not only how they go out.</p>

<h2>A sensible order of work</h2>
<ol>
<li>Find your date in the IRAS letter on myTax Portal, or run the implementation date calculator.</li>
<li>Ask your accounting software provider whether your plan is InvoiceNow-Ready, and what it costs after any free period.</li>
<li>Clean your customer and supplier records: UENs, GST registration numbers and billing addresses.</li>
<li>Switch on InvoiceNow submission early. Businesses can turn it on before their mandatory date, and a few months of practice beats a rushed quarter.</li>
<li>Then look at the incoming side: how purchase invoices reach you, and how many hours matching takes each month.</li>
</ol>
<p>If invoice matching and data clean-up are taking your team's evenings, that is the kind of process we take over for <a class="inline" href="/retail-fnb-trading/">retail, F&amp;B and trading companies</a>. Your staff approve; we prepare.</p>

<p class="small"><em>This article is general information, not tax advice. Check your own date and obligations with IRAS or your tax agent.</em></p>
<p class="small"><strong>Sources:</strong>
<a href="https://www.iras.gov.sg/taxes/goods-services-tax-(gst)/gst-invoicenow-requirement">IRAS, GST InvoiceNow Requirement</a> ·
<a href="https://www.iras.gov.sg/news-events/newsroom/committee-of-supply-2026--extension-of-gst-invoicenow-requirement-to-all-gst-registered-businesses-by-april-2031">IRAS, Extension of GST InvoiceNow Requirement to all GST-registered businesses by April 2031 (26 Feb 2026)</a></p>
""",
}

ZH = {
    "title": "GST InvoiceNow 电子发票要来了：别只把它当成报税任务",
    "seo_title": "GST InvoiceNow电子发票：中小企业何时上线 | 洞察",
    "lede": "到 2031 年 4 月，新加坡所有消费税（GST）注册企业都要通过 InvoiceNow 把发票数据传给税务局，IRAS 已经把日期通知到各家企业。谁先谁后、要传什么、哪些免费，以及为什么现在就该先把发票数据理清楚。",
    "meta": "2026 年 12 月 23 日 · 约 6 分钟阅读",
    "desc": "新加坡 GST InvoiceNow 电子发票规定：2028 至 2031 年各类企业的上线日期、要传哪些数据、免费方案和 1,000 新元津贴。",
    "card_summary": "2031 年前，所有消费税注册企业都要通过 InvoiceNow 向税务局传发票数据。你的日期、要传什么、哪些免费，以及为什么先理数据。",
    "closing_q": "如果下个月发票就要自动传给税务局，你们开票流程里最先出问题的会是哪一环？",
    "body": f"""
<p>设想一家在 Ubi 做五金进出口的贸易公司，12 个人，年营业额两百多万新元，货从佛山和宁波进。今年某一天，myTax Portal 里多了一封税务局的信，写着这家公司的 InvoiceNow 上线日期：2030 年 4 月 1 日。</p>
<p>还有三年多，老板看一眼就放下了。大多数公司都会这样，拖到最后一个季度再找软件商。我们觉得这样做吃亏，原因和软件商说的不太一样。</p>
<div class="visual">{S_ZH}</div>

<h2>GST InvoiceNow 到底要求什么</h2>
<p>InvoiceNow 是新加坡全国性的电子发票网络，用的是 Peppol 标准。按照 GST InvoiceNow 规定，消费税注册企业要通过 InvoiceNow-Ready 方案，也就是支持它的会计软件或认可的服务商，把发票数据传给税务局（IRAS）。</p>
<p>要传的是你在 GST 申报表里申报的标准税率、零税率和豁免的销售与采购数据。销售发票、税务发票、简易税务发票、连号收据、借项和贷项通知单都算在内；收银机、简易发票和零用金的数据可以汇总后再传。反向征税交易、豁免的金融服务、视同供应和进口准证不用传。</p>
<p>时间上只有一条：每批数据要在对应那期 GST 申报的提交日或截止日之前传完，以较早的为准。</p>

<h2>谁先上线，谁后上线</h2>
<p>新公司最早。2025 年 11 月起，成立六个月内自愿注册 GST 的公司就要传数据；2026 年 4 月 1 日起，所有新的自愿注册企业都要传。现有企业则按年供应额分四批上线：</p>
<div class="visual">{T_ZH}</div>
<p>2026 年以前注册的企业，税务局已经逐家发信通知日期，信在 myTax Portal 里；找不到的话，IRAS 网站上也有日期计算表可以自己查。按海外供应商（OVR）制度注册的海外企业，以及只因反向征税才注册的企业，不在规定范围内。</p>
<p>开头那家贸易公司，年供应额两百多万，落在 2030 年那一批。听上去时间很宽裕。但换过会计软件的人都知道，换系统本身几周就够，真正费时间的是把多年积下来的客户代码、缺失的 GST 注册号和填了一半的供应商资料理清楚。</p>

<h2>要花多少钱，哪些免费</h2>
<p>年供应额不超过 400 万新元的中小企业，可以申请 1,000 新元的 GST InvoiceNow 过渡津贴，用来抵转换的费用。免费的 InvoiceNow 方案可以用到 2031 年 3 月 31 日，但要留意：现有的免费方案清单只能选到 2027 年 3 月 31 日，之后的清单税务局说会另行公布。</p>
<p>今年 2 月的公告还提到可以用生产力解决方案津贴（PSG）买付费软件。PSG 现在已经并入 <a class="inline" href="/zh/insights/edge-grant-replaces-psg-edg-mra/">EDGE 津贴</a>，签约之前先确认 EDGE 能补贴什么。公告时已有超过 63,000 家企业接入网络，税务局预计还会再增加约 9 万家。</p>

<h2>为什么不该只当成报税任务</h2>
<p>最省事的合规办法，是装一个插件，把销售数据推给税务局，其余什么都不动。这样确实能过关，可开票里最费工的那部分原封不动：供应商的发票还是以 PDF、照片、微信和 WhatsApp 消息的形式进来，有人要一张张对采购单、对送货单，再手工录进账里。</p>
<div class="visual">{C_ZH}</div>
<p>InvoiceNow 会逼着你把发票数据统一成一种结构化格式，每个客户和供应商的识别资料都要对。做到这一步，财务每周最耗时间的几件事就有条件交给系统：对供应商发票、找重复单据、催逾期客户付款。对贸易公司来说，AI 真正派得上用场的地方就在这里，而且在已经够干净、能交给税务局的数据上做，难度小得多。</p>
<p>所以我们的建议很直接：趁接下来三个月，从现有免费清单里先选定方案；2027 年的预算，花在理顺发票怎么进来上，而不只是发票怎么出去。</p>

<h2>建议的先后顺序</h2>
<ol>
<li>在 myTax Portal 找到税务局的通知信，或用日期计算表确认你的上线日期。</li>
<li>问会计软件商：你现在用的方案是否支持 InvoiceNow，免费期过后要收多少钱。</li>
<li>把客户和供应商资料理一遍：UEN、GST 注册号、开票地址。</li>
<li>提前开启 InvoiceNow 上传。企业可以在强制日期之前自愿开启，先试运行几个月，总比最后一个季度手忙脚乱好。</li>
<li>再回头看进货这一端：供应商发票怎么到你手里，每个月对账要花多少小时。</li>
</ol>
<p>如果对账和整理资料正在占用同事的晚上，这正是我们为<a class="inline" href="/zh/retail-fnb-trading/">零售、餐饮与贸易企业</a>接手的工作：资料我们来准备，你的同事负责审批。</p>

<p class="small"><em>本文仅为一般信息，不构成税务意见。具体日期和义务请向 IRAS 或你的税务代理确认。</em></p>
<p class="small"><strong>来源：</strong>
<a href="https://www.iras.gov.sg/taxes/goods-services-tax-(gst)/gst-invoicenow-requirement">IRAS，GST InvoiceNow 规定</a> ·
<a href="https://www.iras.gov.sg/news-events/newsroom/committee-of-supply-2026--extension-of-gst-invoicenow-requirement-to-all-gst-registered-businesses-by-april-2031">IRAS，GST InvoiceNow 规定扩展至所有注册企业（2026 年 2 月 26 日）</a></p>
""",
}
