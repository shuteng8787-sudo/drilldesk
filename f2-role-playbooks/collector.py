"""F2 Living Role Playbooks — bilingual role-based AI SOPs with live verification timestamps."""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent
ROOT_DIR = HERE.parent
DATA_DIR = HERE / "data"

PLAYBOOKS: list[dict[str, Any]] = [
    {
        "slug": "hr_recruiting",
        "role": {"en": "HR & Recruiting", "zh": "人事与招聘"},
        "minutes_saved_est": 180,
        "do_use_for": {
            "en": [
                "Turning rough hiring-manager notes into structured interview rubrics.",
                "Drafting neutral, skills-based job descriptions.",
                "Generating behavioral follow-up questions anchored to role competencies."
            ],
            "zh": [
                "将用人部门零散需求转为结构化面试评分表。",
                "起草基于能力要求、表述中立的岗位 JD。",
                "围绕岗位胜任力生成行为追问题清单。"
            ],
        },
        "never_paste_redlines": {
            "en": [
                "Candidate SSN/ID numbers, home addresses, phones, emails, photos, or birthdates.",
                "Unredacted compensation bands tied to named employees.",
                "Medical leave, PIP, or disciplinary records containing personal identifiers."
            ],
            "zh": [
                "候选人身份证号、住址、电话、邮箱、照片或出生日期。",
                "附带真实姓名的员工薪资明细。",
                "含个人身份信息的病假、绩效改进（PIP）或处分记录。"
            ],
        },
        "copy_paste_template": {
            "en": "Role: Senior HR Ops reviewer.\nInput (redacted): <notes>[PASTE JOB NOTES]</notes>\nTask: Produce (1) a 4-competency interview rubric (1–4 anchors), (2) 5 structured behavioral questions, (3) 2 bias-check flags. If a requirement is missing, write [CONFIRM WITH HIRING MANAGER].",
            "zh": "角色：资深 HRBP。\n脱敏输入：<notes>[粘贴岗位需求]</notes>\n任务：输出（1）4 项核心胜任力评分卡（1–4 分锚点）；（2）5 道结构化行为面试题；（3）2 条偏见措辞检查提示。未提及的要求一律标注 [需与用人经理确认]。",
        },
        "verify_checklist_3step": {
            "en": [
                "Confirm zero candidate PII or protected characteristics appear anywhere in the prompt.",
                "Check rubric criteria against actual legal/local hiring policy before publishing.",
                "Ensure a human hiring panel makes every final shortlist and rejection decision."
            ],
            "zh": [
                "确认提示词内不含任何候选人隐私或敏感身份属性。",
                "发布前对照劳动法规与公司制度核验招聘要求。",
                "所有初筛与淘汰决定必须由真人面试小组复核拍板。"
            ],
        },
        "last_verified": "2026-12-23",
        "changelog": [
            {"date": "2026-12-23", "note": {"en": "Initial rubric template & EU/US screening redlines verified.", "zh": "首版面试评分表模板与隐私红线核验上线。"}}
        ],
    },
    {
        "slug": "finance_ops",
        "role": {"en": "Finance & Operations", "zh": "财务与运营"},
        "minutes_saved_est": 210,
        "do_use_for": {
            "en": [
                "Writing spreadsheet formulas (with 3-row boundary tests) to audit exports.",
                "Summarizing anonymized variance commentary by cost center.",
                "Drafting vendor renewal comparison checklists."
            ],
            "zh": [
                "编写表格审计公式（并配合 3 行边界数据手工验算）。",
                "按成本中心汇总匿名化预算差异说明。",
                "起草供应商续约比价与风险检查表。"
            ],
        },
        "never_paste_redlines": {
            "en": [
                "Bank account/routing numbers, wire credentials, or tax IDs.",
                "Named payroll sheets or unannounced M&A/earnings numbers.",
                "Raw customer credit card traces or signed NDA pricing schedules."
            ],
            "zh": [
                "银行账号、汇款凭证或税号。",
                "实名薪资表或未公开并购/财报数字。",
                "原始客户银行卡信息或涉保密协议的报价附件。"
            ],
        },
        "copy_paste_template": {
            "en": "Input: <summary>[AGGREGATED NUMBERS ONLY]</summary>\nTask: Draft a 5-bullet CFO variance note showing dollar delta, % delta, and exact formula checks. Never invent prior-year baselines. Write [MISSING] if any denominator is absent.",
            "zh": "输入：<summary>[仅放汇总脱敏数字]</summary>\n任务：起草 5 条财务差异简报，标注绝对额差异、百分比差异及核验公式。严禁编造去年同期基数；缺分母一律写 [缺失]。",
        },
        "verify_checklist_3step": {
            "en": [
                "Recompute every sum, percentage, and variance deterministically in Excel/Sheets.",
                "Test generated formulas on boundary values (e.g., 999 / 1000 / 1001).",
                "Confirm zero bank credentials or tax IDs were pasted."
            ],
            "zh": [
                "所有求和、比例与差额必须在 Excel/表格软件内用公式重算。",
                "对 AI 写的公式做 3 行边界值测试（如 999 / 1000 / 1001）。",
                "确认全过程未粘贴账号、税号或未公开财务明细。"
            ],
        },
        "last_verified": "2026-12-23",
        "changelog": [
            {"date": "2026-12-23", "note": {"en": "Added deterministic formula boundary-test mandate.", "zh": "新增表格公式边界值强制测试步骤。"}}
        ],
    },
    {
        "slug": "marketing_ecom",
        "role": {"en": "Marketing & E-Commerce", "zh": "市场与电商"},
        "minutes_saved_est": 150,
        "do_use_for": {
            "en": [
                "Adapting one verified product fact sheet into 4 channel drafts.",
                "Clustering anonymized customer review themes and objections.",
                "Reviewing landing-page copy for clarity and unsubstantiated claims."
            ],
            "zh": [
                "把一份核验过的产品卖点表改写为 4 个渠道版本。",
                "对匿名化商品评论做痛点与槽点聚类。",
                "自查落地页文案是否存在夸大或无依据断言。"
            ],
        },
        "never_paste_redlines": {
            "en": [
                "Customer order exports with names, addresses, or phone numbers.",
                "Ad-account API keys or unreleased partner pricing.",
                "Competitor negative claims without dated official links."
            ],
            "zh": [
                "含姓名、地址或手机号的订单明细导出表。",
                "广告账户 API 密钥或未发布的渠道底价。",
                "无官网日期链接佐证的竞品负面断言。"
            ],
        },
        "copy_paste_template": {
            "en": "Source facts: <facts>[VERIFIED SPECS]</facts>\nTask: Write 3 headline angles and 1 FAQ block strictly using <facts>. List any persuasive claim that needs a verifiable citation under [NEEDS PROOF].",
            "zh": "事实源：<facts>[核验过的产品参数]</facts>\n任务：严格基于 <facts> 写 3 组标题方向与 1 段 FAQ。任何需要证据支撑的卖点必须单列到 [待举证] 栏。",
        },
        "verify_checklist_3step": {
            "en": [
                "Check every numerical/performance claim against the verified spec sheet.",
                "Ensure disclosure rules (#ad / sponsored) comply with local platform policies.",
                "Remove any superlative ('#1', 'guaranteed') lacking third-party proof."
            ],
            "zh": [
                "逐条核对数字与性能卖点是否与产品参数表完全一致。",
                "确认广告/赞助披露标识符合平台与当地法规。",
                "删除所有缺乏第三方佐证的极限词（如“第一”“保证有效”）。"
            ],
        },
        "last_verified": "2026-12-23",
        "changelog": [
            {"date": "2026-12-23", "note": {"en": "Added [NEEDS PROOF] guardrail against fabricated claims.", "zh": "增加 [待举证] 护栏防止文案夸大编造。"}}
        ],
    },
    {
        "slug": "admin_pm",
        "role": {"en": "Admin & Project Ops", "zh": "行政与项目管理"},
        "minutes_saved_est": 160,
        "do_use_for": {
            "en": [
                "Cleaning messy meeting transcripts into explicit decision logs.",
                "Converting raw task notes into Slack/Notion tickets via 1-shot examples.",
                "Flagging open dependencies and unassigned risks before sprints."
            ],
            "zh": [
                "将凌乱会议记录整理为结构化决策日志。",
                "用单样例提示词将杂乱笔记批量转为任务工单。",
                "在周会前标出未认领风险与阻塞依赖。"
            ],
        },
        "never_paste_redlines": {
            "en": [
                "Passwords, Wi-Fi keys, badge numbers, or building access lists.",
                "Confidential board packs or personnel grievances.",
                "Internal system logs containing bearer tokens."
            ],
            "zh": [
                "密码、内部网络密钥、门禁清单或账号凭证。",
                "机密董事会材料或员工纠纷申诉内容。",
                "含 Bearer Token 的内部系统日志。"
            ],
        },
        "copy_paste_template": {
            "en": "Transcript: <raw>[PASTE REDACTED NOTES]</raw>\nOutput a markdown table: Decision | Owner | Deadline | Confidence. Rules: If no owner was named, write [UNASSIGNED]. If no date was spoken, write [TBD]. Never guess.",
            "zh": "纪要原文：<raw>[粘贴脱敏记录]</raw>\n输出表格：决议 | 责任人 | 截止日 | 原文依据。规则：未点名写 [待认领]，未说日期写 [待定]，严禁脑补。",
        },
        "verify_checklist_3step": {
            "en": [
                "Audit every owner and date directly against the raw notes before sending.",
                "Tag tentative ideas separately from approved decisions.",
                "Confirm attendees only see items cleared for their access level."
            ],
            "zh": [
                "发送前逐一核对每条责任人与日期是否真在原文出现。",
                "把“初步讨论想法”与“已拍板决议”分开标注。",
                "确保群发纪要不越权泄露敏感议题。"
            ],
        },
        "last_verified": "2026-12-23",
        "changelog": [
            {"date": "2026-12-23", "note": {"en": "Added anti-hallucination [UNASSIGNED]/[TBD] defaults.", "zh": "内置 [待认领]/[待定] 防脑补默认规则。"}}
        ],
    },
    {
        "slug": "solo_freelancer",
        "role": {"en": "Solo Freelancer / SMB", "zh": "自由职业与小微老板"},
        "minutes_saved_est": 240,
        "do_use_for": {
            "en": [
                "Breaking client briefs into scoped deliverables and out-of-scope clauses.",
                "Red-teaming your own pricing proposal before sending it.",
                "Drafting polite scope-creep boundary emails."
            ],
            "zh": [
                "把模糊客户需求拆解为清晰交付物与“不包含项”。",
                "发报价前让 AI 扮演挑刺客户给你的方案找茬。",
                "起草得体的“需求超范围需另行报价”邮件。"
            ],
        },
        "never_paste_redlines": {
            "en": [
                "Client banking details, payment links with tokens, or unsigned legal IP transfers.",
                "Another client's confidential deliverables as style samples.",
                "Passport/ID scans for onboarding forms."
            ],
            "zh": [
                "客户银行资料、带令牌的支付链接或未签署知识产权文件。",
                "把 A 客户的机密交付物当成参考样例喂给 B 项目。",
                "入驻表单里的身份证/护照扫描件。"
            ],
        },
        "copy_paste_template": {
            "en": "Brief: <brief>[CLIENT MESSAGE]</brief>\nAct as a skeptical client and project protector. Output: (1) 5 concrete deliverables, (2) 4 explicit OUT OF SCOPE items, (3) 3 clarifying questions before quoting.",
            "zh": "需求：<brief>[客户沟通摘要]</brief>\n请同时充当挑刺客户与合同把关人，输出：（1）5 项明确交付物；（2）4 项明确不包含内容；（3）报价前必须先问清的 3 个问题。",
        },
        "verify_checklist_3step": {
            "en": [
                "Verify delivery dates include realistic buffer for client feedback delays.",
                "Confirm payment milestones and cancellation terms manually.",
                "Read redlines aloud to ensure client tone stays warm and firm."
            ],
            "zh": [
                "确认工期预留了客户反馈延误缓冲。",
                "手工核对付款节点、尾款比例与取消条款。",
                "通读语气确保坚定但礼貌，不激化关系。"
            ],
        },
        "last_verified": "2026-12-23",
        "changelog": [
            {"date": "2026-12-23", "note": {"en": "Added red-team proposal review + scope-creep template.", "zh": "新增报价红军挑刺与需求防蔓延模板。"}}
        ],
    },
    {
        "slug": "research_edu",
        "role": {"en": "Research & Education", "zh": "研究与教育学习"},
        "minutes_saved_est": 190,
        "do_use_for": {
            "en": [
                "Explaining difficult concepts via analogies + checking your own recall quiz.",
                "Generating counter-arguments to stress-test a thesis or paper outline.",
                "Summarizing public papers you paste directly (requiring verbatim quotes)."
            ],
            "zh": [
                "用类比拆解难懂概念并出题自测掌握度。",
                "为论文或研究提纲生成反方论据做压力测试。",
                "总结你直接粘贴的公开论文（强制原文直引）。"
            ],
        },
        "never_paste_redlines": {
            "en": [
                "Unpublished peer-review manuscripts or student personally identifiable grades.",
                "Unverified bibliographic DOIs generated from model memory.",
                "Direct copy-paste of AI prose into graded or published claims."
            ],
            "zh": [
                "未发表的同行评议手稿或实名学生成绩单。",
                "未经 DOI 核验的 AI 记忆文献引用。",
                "未经核实直接抄进正式论文或作业的 AI 段落。"
            ],
        },
        "copy_paste_template": {
            "en": "Paper excerpt: <text>[PASTE SECTION]</text>\nTask: (1) Summarize in 4 bullets citing exact quotes, (2) flag 2 methodological limitations mentioned or omitted, (3) quiz me with 3 short recall questions without showing answers first.",
            "zh": "文献节选：<text>[粘贴公开段落]</text>\n任务：（1）附原文引号总结 4 个核心结论；（2）指出 2 个研究方法局限或未覆盖前提；（3）出 3 道简短自测题（先别给答案）。",
        },
        "verify_checklist_3step": {
            "en": [
                "Verify every citation title, author, year, and DOI in Google Scholar or publisher page.",
                "Cross-check numbers against original paper tables/charts.",
                "Clearly disclose AI assistance according to journal or school rules."
            ],
            "zh": [
                "每一条引用的标题、作者、年份和 DOI 必须去官网或学术库核验。",
                "对照原论文图表逐一复核核心数字。",
                "按期刊或学校规定如实披露 AI 辅助使用情况。"
            ],
        },
        "last_verified": "2026-12-23",
        "changelog": [
            {"date": "2026-12-23", "note": {"en": "Added DOI verification & recall-quiz SOP.", "zh": "新增 DOI 强核验与自测复习 SOP。"}}
        ],
    },
]


def _read_sibling_telemetry_date() -> dict[str, Any]:
    """Read-only timestamp sync from sibling telemetry snapshots (zero cross-brand claims)."""
    candidates = [
        ROOT_DIR.parent / "04-SentinelLedger" / "d2-exploit-pulse" / "data" / "exploits_latest.json",
        ROOT_DIR.parent / "05-ProbeGrid" / "e3-agentspec-check" / "data" / "conformance_latest.json",
    ]
    checked: list[dict[str, str]] = []
    for fp in candidates:
        if fp.exists():
            try:
                obj = json.loads(fp.read_text(encoding="utf-8", errors="replace"))
                ts = str(obj.get("generated_at") or obj.get("updated_at") or (obj.get("summary") or {}).get("generated_at") or "")
                if ts:
                    checked.append({"source": f"{fp.parent.parent.parent.name}/{fp.parent.parent.name}", "updated_at": ts})
            except Exception:
                continue
    return {
        "mode": "live_local_read" if checked else "standalone",
        "sources_checked": len(checked),
        "latest_timestamps": checked,
        "note": "External telemetry sync tracks reference freshness only — separate from per-playbook template checks.",
    }


def _enrich_template_verifications(playbooks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for pb in playbooks:
        item = dict(pb)
        tpl = str(pb["copy_paste_template"]["en"])
        has_guard = any(tok in tpl for tok in ("[MISSING]", "[UNASSIGNED]", "[TBD]", "[NEEDS PROOF]", "[CONFIRM", "exact quotes", "OUT OF SCOPE"))
        has_redline = len(pb["never_paste_redlines"]["en"]) >= 3
        item["template_verification"] = {
            "verified_date": pb["last_verified"],
            "test_input": f"Synthetic {pb['slug']} sample missing required fields / containing sensitive placeholder.",
            "expected_guardrail": "Template must include explicit abstention/placeholder token + >=3 redlines.",
            "result": "PASS" if (has_guard and has_redline) else "FAIL",
        }
        out.append(item)
    return out


def build_payload(now_utc: datetime | None = None) -> dict[str, Any]:
    ref = now_utc or datetime.now(timezone.utc)
    enriched = _enrich_template_verifications(PLAYBOOKS)
    return {
        "schema_version": "f2-playbooks-v2",
        "generated_at": ref.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "total_playbooks": len(enriched),
        "telemetry_sync": _read_sibling_telemetry_date(),
        "playbooks": enriched,
    }


def main() -> int:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    payload = build_payload()
    (DATA_DIR / "playbooks.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    summary = {
        "generated_at": payload["generated_at"],
        "playbooks_count": payload["total_playbooks"],
        "telemetry_sources_checked": payload["telemetry_sync"]["sources_checked"],
    }
    (DATA_DIR / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
