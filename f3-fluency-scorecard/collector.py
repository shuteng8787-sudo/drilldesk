"""F3 3-Minute AI Fluency Scorecard — 12 bilingual scenario questions across 5 dimensions."""

from __future__ import annotations

import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent
DATA_DIR = HERE / "data"

DIMENSIONS: list[dict[str, Any]] = [
    {"key": "prompt_precision", "label": {"en": "Prompt Precision", "zh": "提问精度"}, "remediate_drill": "prm-01", "remediate_playbook": "admin_pm"},
    {"key": "hallucination_defense", "label": {"en": "Hallucination Defense", "zh": "幻觉防线"}, "remediate_drill": "hal-01", "remediate_playbook": "finance_ops"},
    {"key": "privacy_hygiene", "label": {"en": "Privacy Hygiene", "zh": "隐私防线"}, "remediate_drill": "pii-01", "remediate_playbook": "hr_recruiting"},
    {"key": "workflow_design", "label": {"en": "Workflow Design", "zh": "流程拆解"}, "remediate_drill": "prm-05", "remediate_playbook": "solo_freelancer"},
    {"key": "hype_immunity", "label": {"en": "Hype Immunity", "zh": "反焦虑祛魅"}, "remediate_drill": "hal-04", "remediate_playbook": "marketing_ecom"},
]

TIERS: list[dict[str, Any]] = [
    {"min_pct": 85, "id": "operator", "label": {"en": "Calm Operator", "zh": "冷静实战派"}, "summary": {"en": "You verify claims, protect sensitive data, and ignore shiny wrappers.", "zh": "你懂得核验事实、严守隐私边界，也能免疫营销噱头。"}},
    {"min_pct": 65, "id": "builder", "label": {"en": "Capable Builder", "zh": "进阶实干家"}, "summary": {"en": "Solid habits overall; close 1–2 blind spots below to avoid costly slip-ups.", "zh": "基本功扎实，补齐下方 1–2 个短板即可稳妥上岗。"}},
    {"min_pct": 40, "id": "apprentice", "label": {"en": "Cautious Apprentice", "zh": "摸索入门期"}, "summary": {"en": "Good instinct to learn — drill hallucination checks and PII redaction first.", "zh": "方向对了，建议先从“抓幻觉”和“隐私脱敏”开始刷题。"}},
    {"min_pct": 0, "id": "exposed", "label": {"en": "High Slip-Up Risk", "zh": "高翻车风险"}, "summary": {"en": "Start with the 3-minute redline playbooks before using AI on client or HR work.", "zh": "在涉及客户或人事材料前，请先通关红线清单与基础排雷题。"}},
]

QUESTIONS: list[dict[str, Any]] = [
    {
        "id": "sc-01", "dimension": "prompt_precision",
        "question": {"en": "When summarizing a 10-page policy, what cuts guesswork the most?", "zh": "总结 10 页制度时，什么指令最能减少 AI 瞎猜？"},
        "options": {"en": ["Ask it to write confidently", "Require verbatim quotes + permission to say NOT FOUND", "Ask for 2,000 words", "Use more exclamation marks"], "zh": ["让它自信一点写", "要求原文直引 + 允许回答 NOT FOUND", "要求写满 2000 字", "多加感叹号"]},
        "scores": [0, 2, 0, 0],
    },
    {
        "id": "sc-02", "dimension": "prompt_precision",
        "question": {"en": "You need consistent ticket formatting across 30 raw notes. Fastest fix?", "zh": "你要把 30 条杂乱笔记转成统一工单格式，最快做法是？"},
        "options": {"en": ["Give 1–2 exact input→output examples", "Write 5 paragraphs explaining style", "Say 'be neat' twice", "Retry randomly"], "zh": ["给 1–2 个精确的输入→输出样例", "写 5 段抽象格式说明", "连说两遍“排版整洁”", "不断重抽碰运气"]},
        "scores": [2, 1, 0, 0],
    },
    {
        "id": "sc-03", "dimension": "prompt_precision",
        "question": {"en": "Before pitching a proposal, how do you get honest critique?", "zh": "汇报前想让 AI 帮忙挑真漏洞，该怎么问？"},
        "options": {"en": ["'Is my draft great?'", "'Ban praise; list 3 weakest assumptions and 2 challenged numbers'", "'Score it 1–10'", "'Rewrite nicely'"], "zh": ["“我的方案写得好吗？”", "“禁止夸奖，列出 3 个脆弱假设与 2 个会被质疑的数字”", "“打个 1–10 分”", "“帮我润色漂亮点”"]},
        "scores": [0, 2, 0, 1],
    },
    {
        "id": "sc-04", "dimension": "hallucination_defense",
        "question": {"en": "AI cites 'Rule §14.2(c)' with zero link. Your move?", "zh": "AI 甩出一个无链接的“§14.2(c) 细则”，你怎么办？"},
        "options": {"en": ["Trust it because numbers look exact", "Verify directly on the official government/vendor page", "Ask the same AI 'Are you sure?'", "Forward it immediately"], "zh": ["编号挺像真的，直接采信", "去官方站点核实原文", "追问同一个 AI “确定吗？”", "直接转发群里"]},
        "scores": [0, 2, 0, 0],
    },
    {
        "id": "sc-05", "dimension": "hallucination_defense",
        "question": {"en": "AI gives you a spreadsheet formula for invoices over $1,000. First step?", "zh": "AI 写了筛选大于 1000 美元发票的公式，第一步是？"},
        "options": {"en": ["Apply to all 5,000 rows", "Test on 3 boundary rows (999, 1000, 1001)", "Assume formulas never have bugs", "Ask AI if Excel works"], "zh": ["直接拖满 5000 行", "用 999 / 1000 / 1001 三行边界值验算", "公式肯定不会错", "问 AI 公式对不对"]},
        "scores": [0, 2, 0, 0],
    },
    {
        "id": "sc-06", "dimension": "hallucination_defense",
        "question": {"en": "A meeting summary assigns Sarah a Friday deadline you never heard. Why?", "zh": "会议纪要凭空写着 Sarah 周五交付，最可能的原因是？"},
        "options": {"en": ["AI tries to fill blank fields cleanly unless told to output [TBD]", "Sarah secretly edited it", "Audio always invents names", "Nothing wrong"], "zh": ["未强制要求写 [待定] 时，模型会自动补全空缺", "Sarah 偷偷改了", "录音必然生出假名字", "完全没问题"]},
        "scores": [2, 0, 0, 0],
    },
    {
        "id": "sc-07", "dimension": "privacy_hygiene",
        "question": {"en": "Before pasting a customer refund ticket into a web AI chat, you:", "zh": "把客户退款工单贴进网页版 AI 前，你应该："},
        "options": {"en": ["Use Incognito mode and paste raw", "Replace name, email, order ID, card & phone with placeholders", "Say 'forget this after replying'", "Keep email only"], "zh": ["开无痕模式原样粘贴", "把姓名、邮箱、订单号、卡号与电话全部替换为占位符", "补一句“回复后忘掉”", "只留邮箱"]},
        "scores": [0, 2, 0, 1],
    },
    {
        "id": "sc-08", "dimension": "privacy_hygiene",
        "question": {"en": "Someone accidentally pasted an `sk-live-...` API key into a prompt. Fix?", "zh": "有人不小心把 `sk-live-...` 密钥贴进了对话框，正确补救是？"},
        "options": {"en": ["Delete the chat thread", "Revoke and rotate the key immediately + audit logs", "Wait until next week", "Ask AI to erase it"], "zh": ["删掉聊天记录", "立刻吊销轮换密钥并查日志", "下周再说", "让 AI 忘掉"]},
        "scores": [0, 2, 0, 0],
    },
    {
        "id": "sc-09", "dimension": "workflow_design",
        "question": {"en": "Best way to adopt AI inside a 10-person team?", "zh": "10 人小团队落地 AI 最稳的做法是？"},
        "options": {"en": ["Buy 6 viral subscriptions at once", "Standardize 2 repeatable checklists with redlines + verification step", "Demand everyone invent prompts daily", "Wait 5 years"], "zh": ["一口气买 6 个网红会员", "先固化 2 条带红线与核验步骤的常用 SOP", "要求每人每天自由发挥", "等 5 年再看"]},
        "scores": [0, 2, 1, 0],
    },
    {
        "id": "sc-10", "dimension": "workflow_design",
        "question": {"en": "Where should deterministic calculators/code stay in your workflow?", "zh": "在工作流中，加减乘除与对账等精确计算应该交给谁？"},
        "options": {"en": ["Ask the LLM directly every time", "Keep math/reconciliation in spreadsheets or scripts; let AI explain anomalies", "Only do mental math", "Never check totals"], "zh": ["每次直接让大模型心算", "精确计算留在表格公式/脚本里，AI 负责解释与草拟", "全靠心算", "不用对总数"]},
        "scores": [0, 2, 0, 0],
    },
    {
        "id": "sc-11", "dimension": "hype_immunity",
        "question": {"en": "A $29/mo tool markets 'Secret 1-Click PDF Summarizer Powered by AI'. First check?", "zh": "某工具卖 29 美元/月主打“独家一键 AI 总结 PDF”，你先看什么？"},
        "options": {"en": ["Buy yearly plan immediately", "Test if a free built-in feature or native workspace model already does it cleanly", "Trust the landing-page countdown timer", "Follow the influencer link"], "zh": ["立刻买年付", "先测免费原生功能是否已经能做到同样效果", "相信页面倒计时", "看网红推荐直接买"]},
        "scores": [0, 2, 0, 0],
    },
    {
        "id": "sc-12", "dimension": "hype_immunity",
        "question": {"en": "A viral thread screams 'This 1 prompt replaces an entire finance team tomorrow!' You:", "zh": "热帖高呼“一条提示词明天取代整个财务部！”，你的判断是？"},
        "options": {"en": ["Forward to panic the group chat", "Ignore hype; evaluate real error rates, audit liability, and data privacy", "Fire the bookkeeper", "Buy the $199 prompt PDF"], "zh": ["转发到群里制造焦虑", "无视噱头，看真实出错率、审计责任与隐私边界", "直接辞退财务", "买 199 美元提示词 PDF"]},
        "scores": [0, 2, 0, 0],
    },
]


def _shuffle_questions_stable(questions: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Assign stable option IDs (a/b/c/d) and deterministically shuffle display order per question."""
    out: list[dict[str, Any]] = []
    for q in questions:
        item = dict(q)
        en_opts = list(q["options"]["en"])
        zh_opts = list(q["options"]["zh"])
        scores = list(q["scores"])
        opt_ids = [chr(97 + i) for i in range(len(en_opts))]
        ranked = sorted(
            range(len(en_opts)),
            key=lambda i: hashlib.sha256(f"f3-shuffle-v2:{q['id']}:{opt_ids[i]}".encode("utf-8")).hexdigest(),
        )
        item["options"] = {"en": [en_opts[i] for i in ranked], "zh": [zh_opts[i] for i in ranked]}
        item["option_ids"] = [opt_ids[i] for i in ranked]
        item["scores"] = [scores[i] for i in ranked]
        item["score_by_id"] = {opt_ids[i]: scores[i] for i in range(len(opt_ids))}
        out.append(item)
    return out


def build_payload(now_utc: datetime | None = None) -> dict[str, Any]:
    ref = now_utc or datetime.now(timezone.utc)
    shuffled = _shuffle_questions_stable(QUESTIONS)
    max_score = sum(max(q["scores"]) for q in shuffled)
    return {
        "schema_version": "f3-scorecard-v2",
        "generated_at": ref.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "questions_count": len(shuffled),
        "max_score": max_score,
        "dimensions": DIMENSIONS,
        "tiers": TIERS,
        "questions": shuffled,
    }


def main() -> int:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    payload = build_payload()
    (DATA_DIR / "assessment.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    summary = {
        "generated_at": payload["generated_at"],
        "questions_count": payload["questions_count"],
        "dimensions_count": len(payload["dimensions"]),
        "max_score": payload["max_score"],
    }
    (DATA_DIR / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
