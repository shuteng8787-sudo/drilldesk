"""F4 No-Hype Weekly Filter — calm anti-slop curation & wrapper-savings archive (capped at 52 weeks)."""

from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent
DATA_DIR = HERE / "data"
CONTENT_DIR = HERE / "content"
EXTRA_ISSUES_FILE = CONTENT_DIR / "issues_archive.json"
ARCHIVE_MAX_WEEKS = 52
SHANGHAI_TZ = timezone(timedelta(hours=8))

SEED_ISSUES: list[dict[str, Any]] = [
    {
        "week": "2026-W52",
        "published_date": "2026-12-23",
        "worth_5_min": [
            {
                "title": {"en": "Learn 1 habit: require verbatim quotes + [NOT FOUND]", "zh": "练好 1 个习惯：强制原文直引 + 允许写 [未找到]"},
                "why": {"en": "Cuts everyday contract/report hallucinations more than buying any plugin.", "zh": "压低合同和汇报幻觉的效果，胜过买任何付费插件。"},
            },
            {
                "title": {"en": "Local PII placeholder macro before pasting work text", "zh": "养成粘贴工作文本前先脱敏占位符的习惯"},
                "why": {"en": "Takes 15 seconds and prevents HR/customer data leaks permanently.", "zh": "只需 15 秒，彻底堵死客户与人事隐私外泄风险。"},
            },
            {
                "title": {"en": "Audit overlapping AI subscriptions once a quarter", "zh": "每季度清理一次重叠的 AI 会员订阅"},
                "why": {"en": "Most households/teams pay for 2–4 thin wrappers duplicating one base plan.", "zh": "大多数个人和小团队都在为 2–4 个功能重叠的套壳会员重复付费。"},
            },
        ],
        "hype_to_ignore": [
            {"en": "'1,000 Secret Mega-Prompts' PDF bundles", "zh": "“1000 条神秘超级提示词”付费 PDF"},
            {"en": "'Quit your job with 1-click faceless AI videos' courses", "zh": "“一键 AI 无人视频躺赚辞职”卖课帖"},
            {"en": "'New model kills every analyst tomorrow' panic threads", "zh": "“新模型明天消灭全部白领”制造焦虑长帖"},
            {"en": "Paid countdown-timer PDF summarizer wrappers", "zh": "带倒计时促销的套壳 PDF 总结月付工具"},
            {"en": "Screenshot-only benchmark wins without real workflow evals", "zh": "脱离真实场景的单张跑分截图吹嘘"},
            {"en": "'Secret jailbreak phrases for business productivity'", "zh": "所谓“办公效率隐藏越狱口令”"},
            {"en": "Annual-lock subscriptions for single-prompt micro-apps", "zh": "只包了一层提示词却诱导年付的小工具"},
            {"en": "'Replace your lawyer/CPA with a chatbot' claims", "zh": "“用聊天机器人直接取代律师/会计”断言"},
            {"en": "AI avatar coaches selling generic goal-setting clichés", "zh": "复读鸡汤的 AI 数字人人生导师课"},
            {"en": "Paid prompt-pack newsletters recycling free official docs", "zh": "把免费官方文档改头换面售卖的付费周刊"},
        ],
        "wrapper_savings": [
            {
                "category": {"en": "PDF Q&A Wrapper", "zh": "PDF 问答套壳工具"},
                "typical_paid_usd_mo": 20,
                "free_native_alt": {"en": "Built-in file upload on base free/existing assistant tier + quote rule", "zh": "用现有免费/基础版对话直接传文件 + 强制引用规则"},
            },
            {
                "category": {"en": "Generic Email Rewriter", "zh": "通用邮件润色插件"},
                "typical_paid_usd_mo": 15,
                "free_native_alt": {"en": "Reusable 3-line tone prompt saved in clipboard manager", "zh": "剪贴板存好 1 条三行语气模板即可复用"},
            },
            {
                "category": {"en": "Prompt Library Subscription", "zh": "提示词库月付订阅"},
                "typical_paid_usd_mo": 19,
                "free_native_alt": {"en": "Role playbooks with redlines & 1-shot examples (free here)", "zh": "免费开放的岗位 SOP + 单样例模板（本站直接抄）"},
            },
            {
                "category": {"en": "Basic Meeting Summary App", "zh": "基础会议纪要会员"},
                "typical_paid_usd_mo": 25,
                "free_native_alt": {"en": "Platform auto-transcript + [UNASSIGNED]/[TBD] cleanup prompt", "zh": "会议软件自带转写 + [待认领]/[待定] 核对模板"},
            },
        ],
    }
]


def _iso_week_key(week_str: str) -> tuple[int, int] | None:
    m = re.fullmatch(r"(\d{4})-W(\d{2})", str(week_str or "").strip())
    if not m:
        return None
    return int(m.group(1)), int(m.group(2))


def _is_valid_issue(it: Any) -> bool:
    if not isinstance(it, dict):
        return False
    if _iso_week_key(str(it.get("week") or "")) is None:
        return False
    if not str(it.get("published_date") or "").strip():
        return False
    w5 = it.get("worth_5_min")
    hype = it.get("hype_to_ignore")
    sav = it.get("wrapper_savings")
    return (
        isinstance(w5, list) and len(w5) == 3
        and isinstance(hype, list) and len(hype) == 10
        and isinstance(sav, list) and len(sav) >= 3
    )


def load_or_update_archive(now_utc: datetime | None = None, extra_file: Path = EXTRA_ISSUES_FILE) -> dict[str, Any]:
    ref = now_utc or datetime.now(timezone.utc)
    if ref.tzinfo is None:
        ref = ref.replace(tzinfo=timezone.utc)
    ref_utc = ref.astimezone(timezone.utc)
    iso_y, iso_w, _ = ref_utc.astimezone(SHANGHAI_TZ).isocalendar()
    current_key = (iso_y, iso_w)
    current_iso_week = f"{iso_y}-W{iso_w:02d}"

    archive_file = DATA_DIR / "digest.json"
    existing_issues: list[dict[str, Any]] = []
    if archive_file.exists():
        try:
            old = json.loads(archive_file.read_text(encoding="utf-8", errors="replace"))
            if isinstance(old.get("issues"), list):
                existing_issues = old["issues"]
        except Exception:
            existing_issues = []

    by_week: dict[str, dict[str, Any]] = {}
    for it in existing_issues:
        if _is_valid_issue(it):
            by_week[str(it["week"])] = it
    for seed in SEED_ISSUES:
        by_week[seed["week"]] = seed
    if extra_file and extra_file.exists():
        try:
            raw = json.loads(extra_file.read_text(encoding="utf-8", errors="replace"))
            extra_list = raw if isinstance(raw, list) else (raw.get("issues") if isinstance(raw, dict) else [])
        except Exception:
            extra_list = []
        for it in extra_list if isinstance(extra_list, list) else []:
            if _is_valid_issue(it):
                by_week[str(it["week"])] = it

    published_candidates: list[dict[str, Any]] = []
    scheduled_upcoming_weeks = 0
    for wk, it in by_week.items():
        wkey = _iso_week_key(wk)
        if wkey is None:
            continue
        if wkey <= current_key:
            published_candidates.append(it)
        else:
            scheduled_upcoming_weeks += 1

    if not published_candidates:
        published_candidates = [dict(s) for s in SEED_ISSUES]

    ordered = sorted(published_candidates, key=lambda x: _iso_week_key(str(x["week"])) or (0, 0), reverse=True)[:ARCHIVE_MAX_WEEKS]
    latest = ordered[0]
    issue_status = "current_week_published" if latest["week"] == current_iso_week else "no_new_issue_this_week"
    total_items = sum(len(it.get("worth_5_min", [])) + len(it.get("hype_to_ignore", [])) + len(it.get("wrapper_savings", [])) for it in ordered)
    example_cost_sum = sum(int(x.get("typical_paid_usd_mo") or 0) for x in latest.get("wrapper_savings", []))

    return {
        "schema_version": "f4-digest-v2",
        "generated_at": ref_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "current_iso_week": current_iso_week,
        "latest_issue_week": latest["week"],
        "issue_status": issue_status,
        "archive_weeks": len(ordered),
        "scheduled_upcoming_weeks": scheduled_upcoming_weeks,
        "archive_cap_weeks": ARCHIVE_MAX_WEEKS,
        "total_items": total_items,
        "illustrative_wrapper_cost_sum_usd_mo": example_cost_sum,
        "latest_monthly_savings_usd": example_cost_sum,
        "savings_label": "Illustrative sum of typical paid wrapper subscriptions (not realized customer savings).",
        "issues": ordered,
    }


def main() -> int:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    payload = load_or_update_archive()
    (DATA_DIR / "digest.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    summary = {
        "generated_at": payload["generated_at"],
        "current_iso_week": payload["current_iso_week"],
        "latest_issue_week": payload["latest_issue_week"],
        "issue_status": payload["issue_status"],
        "archive_weeks": payload["archive_weeks"],
        "scheduled_upcoming_weeks": payload["scheduled_upcoming_weeks"],
        "items_count": payload["total_items"],
        "illustrative_wrapper_cost_sum_usd_mo": payload["illustrative_wrapper_cost_sum_usd_mo"],
    }
    (DATA_DIR / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
