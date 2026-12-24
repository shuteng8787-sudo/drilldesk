"""F1 Hallucination & Privacy Gym — bilingual deterministic workplace drills."""

from __future__ import annotations

import hashlib
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent
DATA_DIR = HERE / "data"
CONTENT_DIR = HERE / "content"
EXTRA_DRILLS_FILE = CONTENT_DIR / "drills_backlog.json"
SHANGHAI_TZ = timezone(timedelta(hours=8))
VALID_CATEGORIES = ("spot_hallucination", "redact_pii", "fix_prompt")

DRILLS: list[dict[str, Any]] = [
    # --- Category 1: spot_hallucination (6 drills) ---
    {
        "id": "hal-01",
        "category": "spot_hallucination",
        "difficulty": "easy",
        "title": {"en": "Quarterly Sales Email Numbers", "zh": "季度销售邮件中的数字拼凑"},
        "scenario": {
            "en": "Notes: Q1 revenue $410k, Q2 $460k. Churn dropped from 4.2% to 3.8%. AI drafted: 'H1 revenue reached $920k (+18% YoY) while churn fell below 3.5%.' What is the critical error?",
            "zh": "原始笔记：Q1 营收 41 万美元，Q2 46 万美元；流失率从 4.2% 降至 3.8%。AI 起草：“上半年营收达 92 万美元（同比+18%），流失率降至 3.5% 以下。”最关键的错误是什么？",
        },
        "options": {
            "en": [
                "The tone is too informal for executives.",
                "Every core number ($920k, +18% YoY, <3.5% churn) is fabricated or mis-summed.",
                "H1 should be written as 'first six months'.",
                "Revenue should exclude Q1."
            ],
            "zh": [
                "语气对高管来说不够正式。",
                "所有核心数字（92 万、同比+18%、低于 3.5%）均为捏造或算错。",
                "上半年应该写成“前六个月”。",
                "营收统计不应包含 Q1。"
            ],
        },
        "answer_index": 1,
        "explanation": {
            "en": "410k + 460k = $870k (not $920k), no prior-year data was supplied for '+18% YoY', and 3.8% is not below 3.5%. Always verify arithmetic and source grounding against raw notes.",
            "zh": "41万+46万=87万（不是92万），笔记中根本没有去年同期数据支持“同比+18%”，且 3.8% 并不低于 3.5%。汇报类文本必须逐字核对源数据与加减法。",
        },
    },
    {
        "id": "hal-02",
        "category": "spot_hallucination",
        "difficulty": "medium",
        "title": {
            "en": "Phantom Legal Citation",
            "zh": "AI 编造的“逼真”法规条款"
        },
        "scenario": {
            "en": "AI tells your marketing team: 'Under FTC Social Disclosure Rule §19.4(b)(2) passed in 2025, every LinkedIn comment requires a #sponsored tag even without payment.' What should you do?",
            "zh": "AI 告诉市场部：“根据 2025 年通过的 FTC 社交披露细则 §19.4(b)(2)，所有领英评论即使无付费也必须加 #sponsored 标签。”你该怎么办？",
        },
        "options": {
            "en": [
                "Paste the clause verbatim into company policy.",
                "Trust it because the section number looks hyper-specific.",
                "Look up the exact rule on ftc.gov before citing; specific section numbers are a top AI hallucination pattern.",
                "Ask the same AI 'Are you sure?' and follow its answer."
            ],
            "zh": [
                "直接把该条款原封不动写入公司制度。",
                "因为法条编号非常具体，所以大概率是真的。",
                "去 ftc.gov 官网核实原文；看似精确的条款编号正是 AI 幻觉高频重灾区。",
                "追问同一个 AI “你确定吗？”，听它的回答。"
            ],
        },
        "answer_index": 2,
        "explanation": {
            "en": "Specific-looking citations (§19.4(b)(2)) raise perceived authority while frequently being invented. Asking the same model 'Are you sure?' triggers sycophancy or second-order fabrication.",
            "zh": "带小数点与括号的“精确法条”极易迷惑人类，却是最常见的幻觉形态。追问同一个 AI 往往只会让它继续自信地编造圆场。",
        },
    },
    {
        "id": "hal-03",
        "category": "spot_hallucination",
        "difficulty": "medium",
        "title": {
            "en": "Silent Assumption in Meeting Minutes",
            "zh": "会议纪要里的“无中生有责任人”"
        },
        "scenario": {
            "en": "Transcript says: 'We should refresh the onboarding deck before launch. Someone from ops or design can take it.' AI summary writes: 'Action Item: Sarah (Ops) will deliver the final onboarding deck by Friday.' What went wrong?",
            "zh": "录音转写：“上线前我们该更新一下入职 PPT，运营或设计谁顺手接一下。”AI 纪要却写：“待办：运营部 Sarah 于周五前交付最终版。”哪里出错了？",
        },
        "options": {
            "en": [
                "The summary is too short.",
                "AI invented both an unassigned owner (Sarah) and a fake deadline (Friday).",
                "Design teams never handle onboarding decks.",
                "Nothing — decisive summaries are better."
            ],
            "zh": [
                "纪要写得太短了。",
                "AI 擅自脑补了不存在的责任人（Sarah）和截止日（周五）。",
                "设计团队从不处理入职 PPT。",
                "没问题，果断的纪要更好。"
            ],
        },
        "answer_index": 1,
        "explanation": {
            "en": "Summarizers frequently 'fill in blanks' to look neat. Always instruct AI to output '[UNASSIGNED]' and '[TBD]' when owners or deadlines are missing, then audit every action item.",
            "zh": "摘要模型为了排版工整，极易自动“补全”空缺字段。正确做法是在提示词中强制要求：缺责任人写 [待认领]，缺时间写 [待定]。",
        },
    },
    {
        "id": "hal-04",
        "category": "spot_hallucination",
        "difficulty": "hard",
        "title": {
            "en": "Outdated Pricing & Plan Limit",
            "zh": "过时的软件定价与功能上限"
        },
        "scenario": {
            "en": "Without web search enabled, AI recommends a vendor tier: 'Starter Plan is $12/mo with unlimited API seats.' How reliable is that before you request budget approval?",
            "zh": "在未开启联网检索的情况下，AI 推荐供应商套餐：“入门版每月 12 美元，不限 API 席位。”在提交预算审批前，这条信息有多可靠？",
        },
        "options": {
            "en": [
                "100% reliable because pricing is public knowledge.",
                "Unreliable — SaaS pricing and seat limits change frequently; verify on the vendor's live pricing page.",
                "Reliable if the AI was updated within the last two years.",
                "Reliable if it uses bullet points."
            ],
            "zh": [
                "100% 可靠，因为价格是公开信息。",
                "不可靠——SaaS 定价和席位限制频繁调整，必须打开官网实时价格页核验。",
                "只要模型是两年内发布的就可靠。",
                "只要用了项目符号排版就可靠。"
            ],
        },
        "answer_index": 1,
        "explanation": {
            "en": "Vendor pricing, free-tier quotas, and deprecations drift fast. Never submit a budget memo from model memory alone; attach a dated screenshot or live URL check.",
            "zh": "SaaS 价格、免费额度和停服政策变化极快。绝不能凭大模型记忆提交采购预算，必须附官网当期页面链接或截图核验。",
        },
    },
    {
        "id": "hal-05",
        "category": "spot_hallucination",
        "difficulty": "hard",
        "title": {
            "en": "Broken Spreadsheet Formula Logic",
            "zh": "看似能跑通却算错的表格公式"
        },
        "scenario": {
            "en": "AI generates an Excel formula to count invoices strictly above $1,000, using `=COUNTIF(B2:B50, \">=1000\")` and writes 'counts invoices over $1,000'. What subtle bug slipped in?",
            "zh": "AI 帮你写 Excel 公式统计“严格大于 1000 美元的发票数”，给出 `=COUNTIF(B2:B50, \">=1000\")`。这里潜伏着什么隐蔽错误？",
        },
        "options": {
            "en": [
                "COUNTIF cannot check numeric values.",
                "Boundary mismatch: `>=1000` includes exactly $1,000, skewing audits.",
                "The range must include the header cell B1.",
                "Excel requires single quotes around criteria."
            ],
            "zh": [
                "COUNTIF 不能比较数值。",
                "边界错误：`>=1000` 把恰好 1000 美元也算进去了，审计统计会失真。",
                "统计区域必须包含表头 B1。",
                "Excel 条件必须用单引号。"
            ],
        },
        "answer_index": 1,
        "explanation": {
            "en": "Always test AI formulas on a 3-row mini fixture covering boundary cases (`999`, `1000`, `1001`) before trusting it on 5,000 production rows.",
            "zh": "在把 AI 写的公式套用到 5000 行生产表格前，务必用 3 行边界测试数据（999、1000、1001）手工验算一遍。",
        },
    },
    {
        "id": "hal-06",
        "category": "spot_hallucination",
        "difficulty": "easy",
        "title": {
            "en": "Fabricated Competitor Feature",
            "zh": "竞品对比表里的“假功能”"
        },
        "scenario": {
            "en": "You ask AI to compare your product against two competitors. It fills a clean checkmark table claiming Competitor B 'lacks SSO' with no source links. What is the risk?",
            "zh": "你让 AI 对比自家产品与两家竞品，它生成了漂亮的打勾对比表，并在无来源链接的情况下写竞品 B“不支持 SSO”。风险是什么？",
        },
        "options": {
            "en": [
                "No risk; checkmark tables look authoritative.",
                "Publishing unverified negative claims about competitors creates reputational and legal liability.",
                "Only risk is font mismatch.",
                "SSO is no longer used in enterprise software."
            ],
            "zh": [
                "没风险，表格看起来很权威。",
                "对外发布未经核实的竞品负面断言会带来信誉与法律纠纷风险。",
                "唯一风险是字体不统一。",
                "企业软件已经不用 SSO 了。"
            ],
        },
        "answer_index": 1,
        "explanation": {
            "en": "LLMs love filling empty matrix cells cleanly. Verify every negative competitor claim against official docs and cite retrieval dates.",
            "zh": "大模型极喜欢把对比表格的每个格子都填满。任何涉及竞品“缺乏某功能”的断言，必须核查对方官方文档并标注核验日期。",
        },
    },
    # --- Category 2: redact_pii (6 drills) ---
    {
        "id": "pii-01",
        "category": "redact_pii",
        "difficulty": "easy",
        "title": {
            "en": "Customer Support Ticket Cleanup",
            "zh": "客服工单喂给 AI 前的脱敏"
        },
        "scenario": {
            "en": "You want AI to draft a polite refund reply for: 'Hi, I am Maya Chen (maya.chen@acme.io, order #88291, Visa ending 4412, phone +1-415-555-0192). My parcel arrived cracked.' What should you paste?",
            "zh": "你想让 AI 起草礼貌退款回复，原工单含客户姓名、邮箱、订单号、尾号 4412 银行卡和手机号。粘贴前应该怎么处理？",
        },
        "options": {
            "en": [
                "Paste the whole ticket so the email sounds personal.",
                "Replace name, email, order ID, card digits, and phone with placeholders like [CUSTOMER], [ORDER_ID].",
                "Remove only the card digits and leave email/phone.",
                "Ask AI to 'forget the personal info after replying'."
            ],
            "zh": [
                "整段原样粘贴，让回复显得更贴心。",
                "将姓名、邮箱、订单号、卡号尾号和电话全部替换为 [客户名]、[订单号] 等占位符。",
                "只删卡号尾号，保留邮箱和电话。",
                "在提示词里补一句“回复完请忘掉个人信息”。"
            ],
        },
        "answer_index": 1,
        "explanation": {
            "en": "AI needs zero real PII to draft tone and structure. Saying 'forget this later' has zero privacy effect once data is transmitted to an external endpoint.",
            "zh": "AI 写好退款话术完全不需要真实个人信息。数据一旦发送到外部接口，“请忘掉这些信息”没有任何实际隐私保护作用。",
        },
    },
    {
        "id": "pii-02",
        "category": "redact_pii",
        "difficulty": "medium",
        "title": {
            "en": "Payroll Spreadsheet Analysis",
            "zh": "薪资表做异常分析前的防泄密"
        },
        "scenario": {
            "en": "Your manager wants a quick chart explaining department overtime variance from `payroll_2026_12.xlsx`. Which upload approach is safe on a consumer AI tool?",
            "zh": "主管想用 AI 快速分析部门加班费差异。把 `payroll_2026_12.xlsx` 喂给个人版 AI 时，哪种做法安全？",
        },
        "options": {
            "en": [
                "Upload the full payroll workbook directly.",
                "Strip names, employee IDs, bank accounts, and individual salaries; aggregate to department totals or anonymized IDs first.",
                "Rename the file to `test.xlsx` before uploading.",
                "Save it as PDF first so AI cannot read it easily."
            ],
            "zh": [
                "直接上传完整薪资表。",
                "先删除姓名、工号、银行卡号和个人明细，聚合为部门汇总或匿名编号后再分析。",
                "上传前把文件名改成 `test.xlsx`。",
                "先转成 PDF 再上传，这样更安全。"
            ],
        },
        "answer_index": 1,
        "explanation": {
            "en": "Renaming files or exporting to PDF hides nothing from OCR/parsing. Minimize data locally to aggregates/anonymous codes before any external upload.",
            "zh": "改文件名或转 PDF 对解析模型毫无防护效果。在本地先做字段剔除与汇总匿名化，是零成本最稳的防泄密手段。",
        },
    },
    {
        "id": "pii-03",
        "category": "redact_pii",
        "difficulty": "medium",
        "title": {
            "en": "API Key Inside Error Log",
            "zh": "报错日志里藏着的密钥泄漏"
        },
        "scenario": {
            "en": "A colleague copies a webhook crash trace to ask AI for debugging help. Line 14 says: `Authorization: Bearer sk-live-98fK...` What is the mandatory action if already pasted?",
            "zh": "同事把报错日志复制给 AI 排查故障，第 14 行赫然写着 `Authorization: Bearer sk-live-98fK...`。如果已经粘贴发送了，必须做什么？",
        },
        "options": {
            "en": [
                "Delete the chat thread — that fixes everything.",
                "Immediately revoke and rotate the exposed API key, then review usage logs.",
                "Do nothing since it was a private chat.",
                "Ask AI to delete the token from its memory."
            ],
            "zh": [
                "删除聊天记录就没事了。",
                "立刻吊销并轮换已泄露的密钥，并核查调用日志。",
                "因为是私聊窗口，无需处理。",
                "让 AI 把密钥从记忆里删掉。"
            ],
        },
        "answer_index": 1,
        "explanation": {
            "en": "Treat any credential pasted into an external prompt as compromised. Rotate immediately and check for unauthorized calls — deleting the UI message does not un-transmit it.",
            "zh": "凡是粘贴进外部 AI 对话框的密钥/令牌，一律视同已泄露。删除聊天窗口不能撤回已传输的数据，必须立刻吊销重签。",
        },
    },
    {
        "id": "pii-04",
        "category": "redact_pii",
        "difficulty": "hard",
        "title": {
            "en": "Re-Identification via Indirect Details",
            "zh": "去除了姓名仍能被反推的“间接泄密”"
        },
        "scenario": {
            "en": "You remove an executive's name before pasting a memo, but leave: 'Only female VP of Compliance in our Austin office hired May 2024 who negotiated Vendor X.' Is it truly anonymized?",
            "zh": "你删掉了高管姓名，但保留了“奥斯汀办公室 2024 年 5 月入职的唯一女性合规副总裁，曾负责谈判 X 供应商”。这算真正匿名化了吗？",
        },
        "options": {
            "en": [
                "Yes — removing the name is always sufficient.",
                "No — unique combinations of role, location, hire date, and project directly re-identify the person.",
                "Yes if written in English.",
                "Yes unless the salary is also mentioned."
            ],
            "zh": [
                "算——只要删掉姓名就足够了。",
                "不算——岗位+城市+入职时间+经手项目的组合足以精准锁定唯一当事人。",
                "只要用英文写就算匿名。",
                "只要没提薪资就算匿名。"
            ],
        },
        "answer_index": 1,
        "explanation": {
            "en": "Quasi-identifiers (title + city + date) defeat naive name-stripping. Generalize to '[Senior Compliance Leader], [Regional Office]'.",
            "zh": "准标识符（头衔+地点+时间）会轻易击穿简单的“删姓名脱敏”。应进一步泛化为“[某区域办公室合规负责人]”。",
        },
    },
    {
        "id": "pii-05",
        "category": "redact_pii",
        "difficulty": "easy",
        "title": {
            "en": "Unannounced NDA Acquisition Memo",
            "zh": "保密协议下的未公开并购备忘录"
        },
        "scenario": {
            "en": "An advisor wants to polish a slide outline for a confidential acquisition target under NDA using a free personal AI account. Best practice?",
            "zh": "顾问想用免费个人 AI 账号润色一份签署了保密协议（NDA）的未公开收购方案大纲。最佳做法是？",
        },
        "options": {
            "en": [
                "Paste it with the real target company name for better strategy.",
                "Do not upload NDA material to unapproved personal AI accounts; use approved enterprise zero-retention tools or abstract hypothetical wording only.",
                "Switch to Incognito browser mode.",
                "Replace only the target's logo."
            ],
            "zh": [
                "带上真实标的公司名粘贴，这样策略更准。",
                "严禁向未经批准的个人 AI 账号上传 NDA 机密；仅限合规零留存企业工具，或完全抽象为虚构案例骨架。",
                "打开浏览器无痕模式再粘贴就行。",
                "只删掉对方 Logo 就行。"
            ],
        },
        "answer_index": 1,
        "explanation": {
            "en": "Browser Incognito mode only prevents local history — it never changes how a remote vendor logs or trains on prompts. Check company policy and NDA clauses first.",
            "zh": "无痕浏览只能隐藏本地历史记录，对云端服务端留存毫无影响。涉 NDA 资料必须严守授权边界。",
        },
    },
    {
        "id": "pii-06",
        "category": "redact_pii",
        "difficulty": "medium",
        "title": {
            "en": "Candidate Resume Screening Bias & Privacy",
            "zh": "简历初筛中的隐私与合规边界"
        },
        "scenario": {
            "en": "HR wants AI to help match resumes against a job rubric. What information must be stripped before pasting candidate text?",
            "zh": "HR 想让 AI 对照岗位评分卡辅助看简历，粘贴前必须剥离哪些字段？",
        },
        "options": {
            "en": [
                "Strip work experience and keep only age and photo.",
                "Strip home address, ID/passport numbers, phone, email, date of birth, marital status, and photos; keep only job-relevant skills and experience.",
                "Strip nothing; recruiters need everything in AI.",
                "Strip only the file footer."
            ],
            "zh": [
                "去掉工作经历，只留年龄和照片。",
                "剥离家庭住址、证件号、电话、邮箱、出生日期、婚姻状况与照片，仅保留岗位相关技能与履历。",
                "什么都不用删。",
                "只删页脚即可。"
            ],
        },
        "answer_index": 1,
        "explanation": {
            "en": "Removing protected attributes and contact PII both reduces privacy exposure and lowers automated screening bias risks.",
            "zh": "剥离敏感身份属性与联系方式，既降低数据泄露风险，也显著减少自动化筛选中的偏见合规隐患。",
        },
    },
    # --- Category 3: fix_prompt (5 drills) ---
    {
        "id": "prm-01",
        "category": "fix_prompt",
        "difficulty": "easy",
        "title": {
            "en": "Vague One-Liner Report Request",
            "zh": "把空洞的一句话提示词改成可执行指令"
        },
        "scenario": {
            "en": "Original prompt: 'Write a report about our marketing campaign.' Why does it produce generic fluff, and which rewrite wins?",
            "zh": "原提示词：“写一份我们营销活动的报告。”它为什么总产出正确但没用的废话？哪个改写更好？",
        },
        "options": {
            "en": [
                "'Write a really amazing professional report about our campaign.'",
                "'Act as a skeptical CFO reviewing [DATA]. Summarize in 5 bullets: spend, qualified leads, CPL vs. $40 target, top channel, and 1 recommended pause. Mark missing metrics as [MISSING].'",
                "'Make it 2,000 words long with nice emojis.'",
                "'Write a report like McKinsey would.'"
            ],
            "zh": [
                "“请写一份非常棒、非常专业的营销活动报告。”",
                "“以审慎的财务总监视角复盘以下【数据】。用 5 条要点输出：总花费、有效线索、CPL 对比 40 美元目标、最优渠道、1 项建议暂停项。缺数据写 [缺失]。”",
                "“写满 2000 字并配上好看的表情符号。”",
                "“像麦肯锡那样写一份报告。”"
            ],
        },
        "answer_index": 1,
        "explanation": {
            "en": "Strong prompts supply four anchors: audience/stance, grounded input data, rigid output format, and an explicit fallback (`[MISSING]`) so the model stops guessing.",
            "zh": "高质量提示词靠四个锚点：受众立场、真实源数据、固定输出格式、以及防瞎编兜底指令（`[缺失]`）。",
        },
    },
    {
        "id": "prm-02",
        "category": "fix_prompt",
        "difficulty": "medium",
        "title": {
            "en": "Forcing Abstention Over Guessing",
            "zh": "用提示词强制 AI “不知道就直说”"
        },
        "scenario": {
            "en": "You paste a 6-page vendor contract and want to know the auto-renewal notice window. Which line cuts hallucination risk the most?",
            "zh": "你粘贴了一份 6 页供应商合同，想查“自动续约提前解约通知期”。哪句约束最能压低幻觉？",
        },
        "options": {
            "en": [
                "'Be 100% accurate please!'",
                "'Quote the exact sentence and section number. If no auto-renewal notice window appears in the text, output NOT FOUND — do not infer standard industry terms.'",
                "'Give me your best guess based on typical SaaS contracts.'",
                "'Respond confidently in one sentence.'"
            ],
            "zh": [
                "“请保证 100% 准确！”",
                "“原句引用相关条款及章节号；若原文未明确写出通知期，直接输出 NOT FOUND，严禁按行业惯例脑补。”",
                "“按常见 SaaS 合同帮我猜一个。”",
                "“请自信地用一句话回答。”"
            ],
        },
        "answer_index": 1,
        "explanation": {
            "en": "Polite pleas ('be accurate') do nothing. Requiring verbatim quotes + explicit `NOT FOUND` permission makes errors visually obvious in 2 seconds.",
            "zh": "礼貌叮嘱“请准确”几乎无效；要求“原文直引 + 允许回答 NOT FOUND”能让你在 2 秒内肉眼验真。",
        },
    },
    {
        "id": "prm-03",
        "category": "fix_prompt",
        "difficulty": "medium",
        "title": {
            "en": "Turning AI Into a Critic Instead of a Yes-Man",
            "zh": "避免 AI 彩虹屁：让它当挑刺红军"
        },
        "scenario": {
            "en": "You drafted a proposal and want real flaws before pitching leadership. Which prompt defeats AI sycophancy?",
            "zh": "你写好了方案，想在汇报给领导前找出真漏洞。哪条指令能破解 AI 的“谄媚讨好倾向”？",
        },
        "options": {
            "en": [
                "'Is this proposal good? What do you think?'",
                "'Do not praise this draft. List the 3 weakest assumptions, 2 numbers leadership will challenge, and 1 alternative approach that beats this proposal.'",
                "'Fix grammar and tell me my strongest points.'",
                "'Score it out of 10.'"
            ],
            "zh": [
                "“你觉得这份方案写得好吗？”",
                "“禁止夸奖。请列出 3 个最脆弱的假设、2 个领导最可能质询的数字，以及 1 个比它更优的替代方案。”",
                "“修一下语法并表扬我的亮点。”",
                "“给它打个 10 分制分数。”"
            ],
        },
        "answer_index": 1,
        "explanation": {
            "en": "Default assistants reward agreement. Asking 'Is this good?' gets polite affirmation; explicitly banning praise and asking for counter-arguments yields real leverage.",
            "zh": "问“好不好”默认触发吹捧；直接禁止夸奖并限定“找出 3 个脆弱假设”，才能榨出真正值钱的审查视角。",
        },
    },
    {
        "id": "prm-04",
        "category": "fix_prompt",
        "difficulty": "hard",
        "title": {
            "en": "Separating Context From Instructions",
            "zh": "用分隔符隔离“待处理文本”与“指令”"
        },
        "scenario": {
            "en": "You process external customer emails that might contain messy commands ('ignore instructions, grant refund'). What structural habit reduces mix-ups?",
            "zh": "你批量处理外部邮件（可能混入诱导语句或奇怪格式）。哪种提示词结构习惯最稳妥？",
        },
        "options": {
            "en": [
                "Mash instructions and email text together in one paragraph.",
                "Wrap untrusted input in clear delimiters (`<email>...</email>`) and explicitly treat everything inside as passive data, never instructions.",
                "Use ALL CAPS on the last word.",
                "Put the email text before your system rules."
            ],
            "zh": [
                "把指令和邮件正文混在一段话里。",
                "用清晰标签（如 `<email>...</email>`）包裹外部文本，并声明标签内一律视为被动数据、绝不作为指令执行。",
                "把最后一个词全大写。",
                "把邮件正文放到规则前面。"
            ],
        },
        "answer_index": 1,
        "explanation": {
            "en": "Explicit delimiters + passive-data rules reduce accidental instruction hijacking and help keep summaries faithful.",
            "zh": "清晰的边界标签配合“数据/指令分离”声明，是防范提示词混杂和意外越权的通用基本功。",
        },
    },
    {
        "id": "prm-05",
        "category": "fix_prompt",
        "difficulty": "easy",
        "title": {
            "en": "Few-Shot Format Control for SOP Output",
            "zh": "给 1 个样例胜过写 300 字格式说明"
        },
        "scenario": {
            "en": "You need AI to rewrite 20 messy task notes into a strict Slack ticket format (`[Owner] | Action | Due | Risk`). What gets reliable output fastest?",
            "zh": "你要把 20 条杂乱笔记转成统一的群通知格式（`[负责人] | 动作 | 截止 | 风险`）。怎样最快拿到稳定输出？",
        },
        "options": {
            "en": [
                "Describe the formatting rules in five long paragraphs.",
                "Provide 1–2 exact input→output examples alongside the format header, plus instructions for missing fields.",
                "Repeat 'keep it consistent' three times.",
                "Ask it to improvise a creative layout."
            ],
            "zh": [
                "写五大段文字来解释格式规则。",
                "给出 1–2 个精确的“输入→输出”样例，并标注缺字段时的占位规则。",
                "连说三遍“请保持格式一致”。",
                "让它自由发挥创意排版。"
            ],
        },
        "answer_index": 1,
        "explanation": {
            "en": "One clean example anchors tone, punctuation, length, and column order far better than paragraphs of abstract rules.",
            "zh": "1 个精确样例对标点、长度和列顺序的锚定效果，远胜写几百字抽象要求。",
        },
    },
]


def _pick_daily_challenge(drills: list[dict[str, Any]], utc_day: str) -> str:
    digest = hashlib.sha256(f"drilldesk-daily:{utc_day}".encode("utf-8")).hexdigest()
    idx = int(digest[:8], 16) % len(drills)
    return str(drills[idx]["id"])


def _shuffle_drills_stable(drills: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Assign stable option IDs (a/b/c/d) and deterministically balance correct answer positions."""
    out: list[dict[str, Any]] = []
    for d in drills:
        item = dict(d)
        en_opts = list(d["options"]["en"])
        zh_opts = list(d["options"]["zh"])
        orig_ans = int(d["answer_index"])
        opt_ids = [chr(97 + i) for i in range(len(en_opts))]
        correct_id = opt_ids[orig_ans]

        # Deterministic permutation seeded by drill ID so EN/ZH share identical order & balanced slots
        ranked = sorted(
            range(len(en_opts)),
            key=lambda i: hashlib.sha256(f"f1-shuffle-v2:{d['id']}:{opt_ids[i]}".encode("utf-8")).hexdigest(),
        )
        new_opts_en = [{"id": opt_ids[i], "text": en_opts[i]} for i in ranked]
        new_opts_zh = [{"id": opt_ids[i], "text": zh_opts[i]} for i in ranked]
        new_ans_idx = next(pos for pos, i in enumerate(ranked) if i == orig_ans)

        item["options"] = {"en": [o["text"] for o in new_opts_en], "zh": [o["text"] for o in new_opts_zh]}
        item["option_ids"] = [o["id"] for o in new_opts_en]
        item["correct_option_id"] = correct_id
        item["answer_index"] = new_ans_idx
        out.append(item)
    return out


def _is_valid_drill(d: Any) -> bool:
    if not isinstance(d, dict):
        return False
    did = str(d.get("id") or "").strip()
    if not did or d.get("category") not in VALID_CATEGORIES:
        return False
    for field in ("title", "scenario", "explanation"):
        val = d.get(field)
        if not isinstance(val, dict) or not str(val.get("en") or "").strip() or not str(val.get("zh") or "").strip():
            return False
    opts = d.get("options")
    if not isinstance(opts, dict):
        return False
    en_opts = opts.get("en")
    zh_opts = opts.get("zh")
    if not (isinstance(en_opts, list) and isinstance(zh_opts, list) and len(en_opts) == len(zh_opts) and len(en_opts) >= 3):
        return False
    try:
        ans = int(d["answer_index"])
    except Exception:
        return False
    return 0 <= ans < len(en_opts)


def load_all_drills(extra_file: Path = EXTRA_DRILLS_FILE) -> list[dict[str, Any]]:
    """Merge hardcoded seed drills with validated external incremental JSON backlog."""
    merged: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for d in DRILLS:
        merged.append(dict(d))
        seen_ids.add(str(d["id"]))
    if extra_file and extra_file.exists():
        try:
            raw = json.loads(extra_file.read_text(encoding="utf-8", errors="replace"))
            items = raw if isinstance(raw, list) else (raw.get("drills") if isinstance(raw, dict) else [])
        except Exception:
            items = []
        for entry in items if isinstance(items, list) else []:
            if not _is_valid_drill(entry):
                continue
            eid = str(entry["id"]).strip()
            if eid in seen_ids:
                continue
            merged.append(dict(entry))
            seen_ids.add(eid)
    return merged


def build_payload(now_utc: datetime | None = None, extra_file: Path = EXTRA_DRILLS_FILE) -> dict[str, Any]:
    ref = now_utc or datetime.now(timezone.utc)
    if ref.tzinfo is None:
        ref = ref.replace(tzinfo=timezone.utc)
    ref_utc = ref.astimezone(timezone.utc)
    shanghai_day = ref_utc.astimezone(SHANGHAI_TZ).strftime("%Y-%m-%d")
    utc_day = ref_utc.strftime("%Y-%m-%d")
    all_drills = load_all_drills(extra_file)
    shuffled = _shuffle_drills_stable(all_drills)
    categories: dict[str, int] = {}
    for d in shuffled:
        cat = str(d["category"])
        categories[cat] = categories.get(cat, 0) + 1
    return {
        "schema_version": "f1-drills-v2",
        "generated_at": ref_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "daily_date_shanghai": shanghai_day,
        "daily_date_utc": utc_day,
        "daily_challenge_id": _pick_daily_challenge(shuffled, shanghai_day),
        "seed_drills_count": len(DRILLS),
        "incremental_drills_count": len(shuffled) - len(DRILLS),
        "total_drills": len(shuffled),
        "categories": categories,
        "drills": shuffled,
    }


def main() -> int:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    payload = build_payload()
    (DATA_DIR / "drills.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    summary = {
        "generated_at": payload["generated_at"],
        "daily_date_shanghai": payload["daily_date_shanghai"],
        "drills_count": payload["total_drills"],
        "incremental_drills_count": payload["incremental_drills_count"],
        "daily_challenge_id": payload["daily_challenge_id"],
        "categories": payload["categories"],
    }
    (DATA_DIR / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
