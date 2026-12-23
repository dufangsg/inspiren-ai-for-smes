#!/usr/bin/env python3
"""Keyword retargeting of the service pages (Dec 2026).

One search phrase per page, placed in <title>, <meta description>, <h1> and the
opening line. Hand-edited pages, so each replacement must match exactly once.
Run from the repo root: python3 tools/seo_keywords_2026_12.py
"""
import html, sys

E = lambda s: html.escape(s, quote=False).replace("'", "&#x27;")

# path: (keyword, title, description, (old_h1, new_h1))
PAGES = {
    "index.html": ("AI automation for SMEs",
        "AI Automation for SMEs in Singapore | Inspiren",
        "AI automation for Singapore SMEs: we take over one paperwork or admin process in construction, clinics, professional services or retail. A person approves every result.",
        ("Hand one process to AI. Get the result back, every month.",
         "AI automation for Singapore SMEs: hand one process to AI, get the result back every month.")),
    "how-it-works/index.html": ("AI implementation",
        "How AI Implementation Works for SMEs: Review, Pilot, Monthly",
        "How AI implementation works with us: a free 30-minute review, a paid pilot of 4 to 8 weeks, then a monthly service you can stop with one month's notice.",
        ("Start with one process. Keep it only if it works.",
         "How AI implementation works: start with one process, keep it only if it works.")),
    "ai-compute/index.html": ("GPU rental Singapore",
        "GPU Rental Singapore: AI Compute for SMEs | Inspiren",
        "GPU rental in Singapore for AI training, fine-tuning and inference, billed from Singapore. We compare GPU cloud providers, set up accounts and support you.",
        ("GPU compute you can actually get, afford and get help with.",
         "GPU rental in Singapore: compute you can actually get, afford and get help with.")),
    "clinics/index.html": ("AI for GP clinics",
        "AI for GP Clinics in Singapore: Notes, Letters and Reports",
        "AI for GP clinics in Singapore: consult notes, referral letters, medical reports and follow-ups drafted for your doctors to review and sign.",
        ("Finish the paperwork before the last patient leaves.",
         "AI for GP clinics: finish the paperwork before the last patient leaves.")),
    "construction-facilities/index.html": ("AI for construction companies",
        "AI for Construction Companies in Singapore: Claims and WSH",
        "AI for construction companies in Singapore: progress claims, WSH and safety documents, manpower data and CORENET X submission packs, checked by your team.",
        ("Less paperwork between your site and your payment.",
         "AI for construction companies: less paperwork between your site and your payment.")),
    "professional-services/index.html": ("AI for accounting firms",
        "AI for Accounting and Law Firms in Singapore | Inspiren",
        "AI for accounting firms, law firms and corporate secretaries in Singapore: client onboarding files, recurring filings and first drafts, reviewed by your professionals.",
        ("Let your team do the advising. We&#x27;ll prepare the paperwork.",
         "AI for accounting and law firms: your team advises, we prepare the paperwork.")),
    "retail-fnb-trading/index.html": ("AI for retail",
        "AI for Retail and F&amp;B in Singapore: WhatsApp Orders, Invoices",
        "AI for retail, F&amp;B and trading businesses in Singapore: an operations assistant that turns WhatsApp and email orders into confirmed orders and matches invoices.",
        ("An extra pair of hands for orders, messages and invoices.",
         "AI for retail, F&amp;B and trading: an extra pair of hands for orders, messages and invoices.")),
    "setting-up-in-singapore/index.html": ("setting up a company in Singapore",
        "Setting Up a Company in Singapore as a Foreign Firm: Paperwork",
        "Setting up a company in Singapore from overseas? We prepare document packs, licence and product registration dossiers, hiring paperwork and a bilingual back office.",
        ("Setting up in Singapore? We handle the paperwork between your HQ and here.",
         "Setting up a company in Singapore? We handle the paperwork between your HQ and here.")),
    "zh/index.html": ("AI 自动化",
        "新加坡中小企业 AI 自动化服务 | Inspiren",
        "新加坡中小企业 AI 自动化服务：承接建筑与设施、诊所、专业服务、零售餐饮与贸易的一项文书或行政流程，每份成果都由人审核。预约免费 30 分钟评估。",
        ("把一项流程交给 AI，每月取回结果。",
         "新加坡中小企业 AI 自动化：把一项流程交给 AI，每月取回结果。")),
    "zh/how-it-works/index.html": ("AI 落地",
        "AI 落地怎么做：评估、试点、按月服务 | Inspiren",
        "AI 落地服务流程：先免费 30 分钟评估，再进行 4 至 8 周的付费试点，然后是可提前一个月通知终止的月度服务。",
        ("先从一项流程开始，有效才继续。",
         "AI 落地怎么做：先从一项流程开始，有效才继续。")),
    "zh/ai-compute/index.html": ("算力租赁",
        "算力租赁与 GPU 租赁：新加坡开票 | Inspiren",
        "新加坡算力租赁与 GPU 租赁服务，覆盖训练、微调和推理，新加坡公司开票。我们替你比较平台、代为开通，并提供中文支持。",
        ("用得上、算得清、有人管的 GPU 算力",
         "新加坡算力租赁：用得上、算得清、有人管的 GPU 算力")),
    "zh/clinics/index.html": ("诊所 AI",
        "新加坡诊所 AI：诊疗笔记、转诊信与医疗报告 | Inspiren",
        "新加坡诊所 AI 文书服务：为全科诊所和医院起草诊疗笔记、转诊信、医疗报告和患者随访，每一份都由医生审阅并签署。",
        ("在最后一位病人离开前完成文书。",
         "诊所用 AI：在最后一位病人离开前完成文书。")),
    "zh/construction-facilities/index.html": ("建筑公司 AI",
        "新加坡建筑公司 AI：进度款申请与安全文件 | Inspiren",
        "新加坡建筑公司 AI 文书服务：为承包商、分包商和设施管理方准备进度付款申请、安全文件、人力数据及 CORENET X 报批材料。",
        ("现场与付款之间的文书更少。",
         "建筑公司用 AI：现场与付款之间的文书更少。")),
    "zh/professional-services/index.html": ("会计师事务所 AI",
        "会计师事务所与律所 AI | 新加坡 | Inspiren",
        "为新加坡会计师事务所、律所及公司秘书机构提供 AI 文书服务：客户开户档案、定期申报和初稿，由贵方专业人员审阅并决定。",
        ("让贵方团队负责咨询，文书由我们准备。",
         "会计师事务所与律所用 AI：团队负责咨询，文书由我们准备。")),
    "zh/retail-fnb-trading/index.html": ("零售餐饮 AI",
        "零售、餐饮与贸易公司 AI 助手：WhatsApp 订单与对账",
        "零售、餐饮与贸易公司的 AI 运营助手：处理 WhatsApp 和邮件订单、询价、发票对账和价目表，重要事项由贵方员工审批。",
        ("为订单、消息和发票多添一双手。",
         "零售、餐饮与贸易公司的 AI 助手：为订单、消息和发票多添一双手。")),
    "zh/setting-up-in-singapore/index.html": ("新加坡开公司",
        "新加坡开公司：海外企业落户文书与双语后勤 | Inspiren",
        "在新加坡开公司？我们为海外企业准备文件包、牌照及产品注册资料、招聘文书，并提供双语后勤支持，由贵方持证顾问负责递交。",
        ("在新加坡落户？我们负责总部与新加坡之间的文书工作。",
         "在新加坡开公司？我们负责总部与新加坡之间的文书工作。")),
}


def once(text, old, new, label, path):
    n = text.count(old)
    if n != 1:
        sys.exit(f"{path}: {label} matched {n} times")
    return text.replace(old, new)


import re
for path, (kw, title, desc, (old_h1, new_h1)) in PAGES.items():
    t = open(path, encoding="utf-8").read()
    t = re.sub(r"<title>[^<]*</title>", f"<title>{title}</title>", t, count=1)
    desc_attr = desc.replace('"', "&quot;").replace("'", "&#x27;")
    t, n = re.subn(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc_attr}">', t, count=1)
    assert n == 1, path
    t = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + title + m.group(2), t)
    t = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + desc_attr + m.group(2), t)
    t = once(t, f"<h1>{old_h1}</h1>", f"<h1>{new_h1}</h1>", "h1", path)
    assert len(re.sub(r"&[a-z#0-9]+;", "x", title)) <= 64, (path, title)
    open(path, "w", encoding="utf-8").write(t)
    print(f"ok  {path:42s} [{kw}]")
