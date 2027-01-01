"""Build DrillDesk (Plan F) bilingual EN/ZH static site with 7/7 SEO/GEO."""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

OPS_DIR = Path(__file__).resolve().parent
ROOT_DIR = OPS_DIR.parent
DIST_DIR = ROOT_DIR / "dist-site"
BASE_URL = "https://shuteng8787-sudo.github.io/drilldesk"

SHARED_CSS = """
:root{--bg:#0f172a;--card:#1e293b;--border:#334155;--text:#f1f5f9;--muted:#94a3b8;--accent:#38bdf8;--good:#22c55e;--warn:#f59e0b;--bad:#ef4444;}
*{box-sizing:border-box}
body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,"PingFang SC","Microsoft YaHei",sans-serif;background:var(--bg);color:var(--text);line-height:1.6}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
header{background:#0b1222;border-bottom:1px solid var(--border);padding:14px 20px;position:sticky;top:0;z-index:20}
.nav{max-width:1040px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
.brand{font-weight:700;font-size:1.05rem;color:#fff;display:flex;align-items:center;gap:8px}
.nav-links{display:flex;gap:14px;flex-wrap:wrap;font-size:0.92rem;align-items:center}
.lang-btn{background:var(--card);color:#fff;border:1px solid var(--border);border-radius:8px;padding:5px 12px;cursor:pointer;font-size:0.85rem;font-weight:600}
.lang-btn:hover{border-color:var(--accent)}
main{max-width:1040px;margin:0 auto;padding:28px 20px 60px}
.hero{padding:24px;background:linear-gradient(135deg,#172554,#0f172a);border:1px solid var(--border);border-radius:14px;margin-bottom:24px}
.hero h1{margin:0 0 8px;font-size:1.75rem}
.hero p{margin:0;color:#cbd5e1}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px}
.card{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:18px;margin-bottom:16px}
.card h2,.card h3{margin-top:0}
.muted{color:var(--muted);font-size:0.9rem}
.badge{display:inline-block;padding:2px 8px;border-radius:999px;font-size:0.78rem;background:#0c4a6e;color:#bae6fd;margin-right:6px}
.badge.good{background:#14532d;color:#bbf7d0}.badge.warn{background:#78350f;color:#fde68a}.badge.bad{background:#7f1d1d;color:#fecaca}
.btn{background:#0284c7;color:#fff;border:none;border-radius:8px;padding:8px 14px;cursor:pointer;font-weight:600;font-size:0.9rem}
.btn:hover{background:#0369a1}.btn.sec{background:transparent;border:1px solid var(--border);color:var(--text)}
.btn.sec.active{border-color:var(--accent);color:var(--accent);background:#0c4a6e33}
.opt{display:block;width:100%;text-align:left;background:#0f172a;color:var(--text);border:1px solid var(--border);border-radius:8px;padding:10px 12px;margin:8px 0;cursor:pointer;font-size:0.95rem}
.opt:hover{border-color:var(--accent)}.opt.correct{border-color:var(--good);background:#14532d55}.opt.wrong{border-color:var(--bad);background:#7f1d1d55}.opt.selected{border-color:var(--accent);background:#0c4a6e55}
pre{background:#0b1222;border:1px solid var(--border);border-radius:8px;padding:12px;overflow-x:auto;white-space:pre-wrap;font-size:0.88rem}
table{width:100%;border-collapse:collapse;font-size:0.92rem}
th,td{padding:10px;border-bottom:1px solid var(--border);text-align:left;vertical-align:top}
th{color:#cbd5e1;font-weight:600}
footer{max-width:1040px;margin:0 auto;padding:20px;border-top:1px solid var(--border);color:var(--muted);font-size:0.84rem;text-align:center}
.kpi{font-size:1.8rem;font-weight:700;color:#fff}
.kpi-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin-top:16px}
.kpi-box{background:#0f172a99;border:1px solid var(--border);border-radius:10px;padding:12px}
"""

SHARED_LANG_JS = """
const LANG_KEY = 'drilldesk_lang';
window.getLang = () => localStorage.getItem(LANG_KEY) === 'zh' ? 'zh' : 'en';
window.t = (obj) => (obj && typeof obj === 'object') ? (obj[getLang()] || obj.en || '') : (obj ?? '');
window.applyStaticI18n = () => {
  const lang = getLang();
  document.documentElement.lang = lang === 'zh' ? 'zh-CN' : 'en';
  document.querySelectorAll('[data-en][data-zh]').forEach(el => {
    el.textContent = lang === 'zh' ? el.dataset.zh : el.dataset.en;
  });
  const btn = document.getElementById('langToggle');
  if (btn) btn.textContent = lang === 'zh' ? 'EN / 中文' : '中文 / EN';
};
window.toggleLang = () => {
  localStorage.setItem(LANG_KEY, getLang() === 'en' ? 'zh' : 'en');
  applyStaticI18n();
  if (typeof window.onLangChange === 'function') window.onLangChange();
};
document.addEventListener('DOMContentLoaded', applyStaticI18n);
"""


def _load_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8", errors="replace"))


def _shell(title: str, desc: str, rel_root: str, body_html: str, extra_js: str = "", extra_head: str = "") -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>{title}</title>
<meta name="description" content="{desc}" />
<meta property="og:title" content="{title}" />
<meta property="og:description" content="{desc}" />
<meta property="og:type" content="website" />
{extra_head}<style>{SHARED_CSS}</style>
<script>{SHARED_LANG_JS}</script>
</head>
<body>
<header>
  <div class="nav">
    <a class="brand" href="{rel_root}index.html"><span>⚡</span><span>DrillDesk</span></a>
    <nav class="nav-links">
      <a href="{rel_root}gym/index.html" data-en="#18 Gym" data-zh="#18 排雷演练">#18 Gym</a>
      <a href="{rel_root}playbooks/index.html" data-en="#19 Playbooks" data-zh="#19 岗位手册">#19 Playbooks</a>
      <a href="{rel_root}scorecard/index.html" data-en="#20 Scorecard" data-zh="#20 段位体检">#20 Scorecard</a>
      <a href="{rel_root}digest/index.html" data-en="#21 No-Hype Digest" data-zh="#21 反焦虑周报">#21 No-Hype Digest</a>
      <button id="langToggle" class="lang-btn" onclick="toggleLang()">中文 / EN</button>
    </nav>
  </div>
</header>
<main>{body_html}</main>
<footer>
  <span data-en="DrillDesk — Independent Layer-1 Sandbox. 100% browser-local interactive drills. Educational use only; not legal, HR, or compliance advice." data-zh="DrillDesk — 独立第一层沙盒项目。100% 浏览器本地交互运行，仅作学习演练参考，不构成法律、人事或合规建议。">DrillDesk — Independent Layer-1 Sandbox. 100% browser-local interactive drills. Educational use only; not legal, HR, or compliance advice.</span>
</footer>
{f'<script>{extra_js}</script>' if extra_js else ''}
</body>
</html>
"""


def build_all() -> dict[str, Any]:
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    data_out = DIST_DIR / "data"
    data_out.mkdir(parents=True, exist_ok=True)

    f1 = _load_json(ROOT_DIR / "f1-hallucination-gym" / "data" / "drills.json")
    f2 = _load_json(ROOT_DIR / "f2-role-playbooks" / "data" / "playbooks.json")
    f3 = _load_json(ROOT_DIR / "f3-fluency-scorecard" / "data" / "assessment.json")
    f4 = _load_json(ROOT_DIR / "f4-nohype-digest" / "data" / "digest.json")

    for name, obj in (("drills.json", f1), ("playbooks.json", f2), ("assessment.json", f3), ("digest.json", f4)):
        (data_out / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")

    # Home
    home_body = f"""
<section class="hero">
  <span class="badge" data-en="06 · #18–#21 · Bilingual EN/ZH" data-zh="06 · #18–#21 · 中英双语">06 · #18–#21 · Bilingual EN/ZH</span>
  <span class="badge good" data-en="Zero Video · Zero Hype · 100% Client-Side" data-zh="零视频 · 零焦虑 · 纯本地交互">Zero Video · Zero Hype · 100% Client-Side</span>
  <h1 data-en="Practical AI Skill Drills for Everyday Work" data-zh="面向普通职场人的 AI 实战排雷台">Practical AI Skill Drills for Everyday Work</h1>
  <p data-en="Skip passive prompt PDFs and panic courses. Build muscle memory in 3 minutes: catch AI hallucinations, redact private data, copy verified role SOPs, and ignore noisy hype." data-zh="告别死板提示词 PDF 与贩卖焦虑的录播课。每天 3 分钟练出真手感：抓幻觉、防泄密、抄活体岗位 SOP、过滤无效噪音。">Skip passive prompt PDFs and panic courses. Build muscle memory in 3 minutes: catch AI hallucinations, redact private data, copy verified role SOPs, and ignore noisy hype.</p>
  <div class="kpi-row">
    <div class="kpi-box"><div class="kpi">{f1.get('total_drills', 0)}</div><div class="muted" data-en="Interactive Drills (#18)" data-zh="实操排雷题 (#18)">Interactive Drills (#18)</div></div>
    <div class="kpi-box"><div class="kpi">{f2.get('total_playbooks', 0)}</div><div class="muted" data-en="Role Playbooks (#19)" data-zh="岗位活体手册 (#19)">Role Playbooks (#19)</div></div>
    <div class="kpi-box"><div class="kpi">{f3.get('questions_count', 0)}</div><div class="muted" data-en="Scorecard Scenarios (#20)" data-zh="体检情景题 (#20)">Scorecard Scenarios (#20)</div></div>
    <div class="kpi-box"><div class="kpi">${f4.get('illustrative_wrapper_cost_sum_usd_mo', f4.get('latest_monthly_savings_usd', 0))}/mo</div><div class="muted" data-en="Illustrative Wrapper Cost Sum (#21)" data-zh="常见套壳月费示例合计 (#21)">Illustrative Wrapper Cost Sum (#21)</div></div>
  </div>
</section>
<div class="grid">
  <div class="card">
    <h3>#18 · <span data-en="Hallucination & Privacy Gym" data-zh="排雷与防泄密演练馆">Hallucination & Privacy Gym</span></h3>
    <p class="muted" data-en="Hands-on 3-minute scenarios with instant grading and daily rotation." data-zh="3 分钟真实翻车场景闯关，即时判分与每日精选。">Hands-on 3-minute scenarios with instant grading and daily rotation.</p>
    <a class="btn" href="gym/index.html" data-en="Start Drills →" data-zh="开始刷题 →">Start Drills →</a>
  </div>
  <div class="card">
    <h3>#19 · <span data-en="Living Role Playbooks" data-zh="岗位级活体工作流手册">Living Role Playbooks</span></h3>
    <p class="muted" data-en="Copy-paste templates, never-paste redlines, and 3-step checklists for 6 non-tech roles." data-zh="6 大非技术岗位红线、一键复制模板与 3 步防翻车核查单。">Copy-paste templates, never-paste redlines, and 3-step checklists for 6 non-tech roles.</p>
    <a class="btn" href="playbooks/index.html" data-en="Open Playbooks →" data-zh="查看手册 →">Open Playbooks →</a>
  </div>
  <div class="card">
    <h3>#20 · <span data-en="3-Minute Fluency Scorecard" data-zh="3 分钟 AI 实战段位体检">3-Minute Fluency Scorecard</span></h3>
    <p class="muted" data-en="5-dimension capability profile + shareable badge + 7-day remediation links." data-zh="五维能力雷达图 + 可复制段位卡 + 7 天精准补课清单。">5-dimension capability profile + shareable badge + 7-day remediation links.</p>
    <a class="btn" href="scorecard/index.html" data-en="Take Scorecard →" data-zh="开始体检 →">Take Scorecard →</a>
  </div>
  <div class="card">
    <h3>#21 · <span data-en="No-Hype Weekly Filter" data-zh="AI 反焦虑祛魅周报">No-Hype Weekly Filter</span></h3>
    <p class="muted" data-en="3 things worth 5 minutes, 10 hype claims to ignore, and wrapper-savings matrix." data-zh="每周只说大实话：3 件值得学、10 条不必理、套壳会员省钱表。">3 things worth 5 minutes, 10 hype claims to ignore, and wrapper-savings matrix.</p>
    <a class="btn" href="digest/index.html" data-en="Read Digest →" data-zh="阅读周报 →">Read Digest →</a>
  </div>
</div>
<div class="card">
  <h3 data-en="Machine-Readable Open Data" data-zh="开放结构化数据接口">Machine-Readable Open Data</h3>
  <p class="muted">
    <a href="data/drills.json">drills.json</a> ·
    <a href="data/playbooks.json">playbooks.json</a> ·
    <a href="data/assessment.json">assessment.json</a> ·
    <a href="data/digest.json">digest.json</a> ·
    <a href="llms.txt">llms.txt</a> ·
    <a href="feed.xml">feed.xml</a>
  </p>
</div>
"""
    home_json_ld = json.dumps(
        [
            {
                "@context": "https://schema.org",
                "@type": "WebApplication",
                "name": "DrillDesk",
                "url": f"{BASE_URL}/",
                "applicationCategory": "EducationalApplication",
                "operatingSystem": "Web Browser",
                "license": "https://opensource.org/licenses/MIT",
                "description": "Bilingual EN/ZH browser-local AI workplace drills, role playbooks, fluency scorecard, and anti-hype weekly digest. Educational use only.",
            },
            {
                "@context": "https://schema.org",
                "@type": "Dataset",
                "name": "DrillDesk Bilingual AI Skill Drills & Role Playbooks",
                "description": "100% browser-local EN/ZH hallucination drills, privacy redlines, living role playbooks, and no-hype digest JSON feeds.",
                "url": f"{BASE_URL}/",
                "license": "https://opensource.org/licenses/MIT",
                "dateModified": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "creator": {"@type": "Organization", "name": "DrillDesk"},
                "distribution": [
                    {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": f"{BASE_URL}/data/drills.json"},
                    {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": f"{BASE_URL}/data/playbooks.json"},
                ],
            },
        ],
        ensure_ascii=False,
    )
    (DIST_DIR / "index.html").write_text(
        _shell(
            "DrillDesk — Practical AI Workplace Drills & No-Hype Playbooks",
            "Bilingual EN/ZH interactive AI hallucination drills, privacy redlines, living role playbooks, fluency scorecard, and anti-hype weekly digest.",
            "",
            home_body,
            extra_head=f'<script type="application/ld+json">{home_json_ld}</script>\n',
        ),
        encoding="utf-8",
    )

    # F1 Gym
    (DIST_DIR / "gym").mkdir(exist_ok=True)
    gym_js = f"""
const DATA = {json.dumps(f1, ensure_ascii=False)};
let filterCat = 'all';
const streakKey = 'drilldesk_f1_score';
const saved = JSON.parse(localStorage.getItem(streakKey) || '{{"ok":0,"total":0}}');
const answers = {{}};

function renderFilters() {{
  const cats = [
    ['all', {{en:'All', zh:'全部'}}],
    ['spot_hallucination', {{en:'Spot Hallucination', zh:'抓幻觉'}}],
    ['redact_pii', {{en:'Redact PII', zh:'防泄密'}}],
    ['fix_prompt', {{en:'Fix Prompt', zh:'改提示词'}}],
  ];
  document.getElementById('filters').innerHTML = cats.map(([k, lbl]) =>
    `<button class="btn sec ${{filterCat===k?'active':''}}" onclick="setCat('${{k}}')">${{t(lbl)}}</button>`
  ).join(' ');
}}
function setCat(c) {{ filterCat = c; renderGym(); }}
function pickOpt(id, optId, correctId) {{
  if (answers[id] !== undefined) return;
  answers[id] = optId;
  saved.total += 1;
  if (optId === correctId) saved.ok += 1;
  localStorage.setItem(streakKey, JSON.stringify(saved));
  renderGym();
}}
function resetScore() {{
  saved.ok = 0; saved.total = 0;
  localStorage.setItem(streakKey, JSON.stringify(saved));
  Object.keys(answers).forEach(k => delete answers[k]);
  renderGym();
}}
function renderGym() {{
  renderFilters();
  const lang = getLang();
  document.getElementById('scoreBox').textContent = (lang==='zh' ? `本地练习得分：${{saved.ok}} / ${{saved.total}}` : `Local Score: ${{saved.ok}} / ${{saved.total}}`);
  const list = (DATA.drills || []).filter(d => filterCat === 'all' || d.category === filterCat);
  document.getElementById('drillList').innerHTML = list.map(d => {{
    const isDaily = d.id === DATA.daily_challenge_id;
    const chosenId = answers[d.id];
    const opts = d.options[lang] || d.options.en;
    const optIds = d.option_ids || opts.map((_, i) => String(i));
    const correctId = d.correct_option_id !== undefined ? d.correct_option_id : optIds[d.answer_index];
    const optsHtml = opts.map((opt, idx) => {{
      const oid = optIds[idx];
      let cls = 'opt';
      if (chosenId !== undefined) {{
        if (oid === correctId) cls += ' correct';
        else if (oid === chosenId) cls += ' wrong';
      }}
      return `<button class="${{cls}}" onclick="pickOpt('${{d.id}}','${{oid}}','${{correctId}}')">${{opt}}</button>`;
    }}).join('');
    const isRight = chosenId === correctId;
    const exp = chosenId !== undefined ? `<div style="margin-top:10px;padding:10px;border-radius:8px;background:#0b1222;border-left:3px solid ${{isRight?'var(--good)':'var(--warn)'}}"><strong>${{isRight?(lang==='zh'?'回答正确':'Correct'):(lang==='zh'?'注意排雷':'Watch out')}}:</strong> ${{t(d.explanation)}}</div>` : '';
    return `<div class="card" id="${{d.id}}">
      <div><span class="badge">${{d.category}}</span><span class="badge warn">${{d.difficulty}}</span>${{isDaily?`<span class="badge good">${{lang==='zh'?'今日精选':'Daily Pick'}}</span>`:''}}<span class="muted">${{d.id}}</span></div>
      <h3 style="margin-top:8px">${{t(d.title)}}</h3>
      <p>${{t(d.scenario)}}</p>
      ${{optsHtml}}
      ${{exp}}
    </div>`;
  }}).join('');
}}
window.onLangChange = renderGym;
document.addEventListener('DOMContentLoaded', renderGym);
"""
    gym_body = """
<div class="hero">
  <h1 data-en="#18 · Hallucination & Privacy Gym" data-zh="#18 · 排雷与防泄密演练馆">#18 · Hallucination & Privacy Gym</h1>
  <p data-en="Practice catching fabricated numbers, fake citations, PII leaks, and weak prompts — instant feedback, zero API cost." data-zh="通过真实翻车案例训练抓幻觉、防泄密与提示词纠偏能力，浏览器本地即时判分。">Practice catching fabricated numbers, fake citations, PII leaks, and weak prompts — instant feedback, zero API cost.</p>
  <div style="margin-top:12px;display:flex;gap:10px;flex-wrap:wrap;align-items:center">
    <span id="filters"></span>
    <span id="scoreBox" class="badge good"></span>
    <button class="btn sec" onclick="resetScore()" data-en="Reset" data-zh="重置">Reset</button>
  </div>
</div>
<div id="drillList"></div>
"""
    (DIST_DIR / "gym" / "index.html").write_text(
        _shell("F1 Hallucination & Privacy Gym — DrillDesk", "Interactive bilingual AI hallucination detection, PII redaction, and prompt debugging drills.", "../", gym_body, gym_js),
        encoding="utf-8",
    )

    # F2 Playbooks
    (DIST_DIR / "playbooks").mkdir(exist_ok=True)
    pb_js = f"""
const DATA = {json.dumps(f2, ensure_ascii=False)};
let activeSlug = (DATA.playbooks && DATA.playbooks[0]) ? DATA.playbooks[0].slug : '';
function selectRole(slug) {{ activeSlug = slug; renderPB(); }}
function copyTpl(btn) {{
  const text = document.getElementById('tplBox').textContent;
  navigator.clipboard?.writeText(text);
  const old = btn.textContent;
  btn.textContent = getLang()==='zh' ? '已复制 ✓' : 'Copied ✓';
  setTimeout(() => btn.textContent = old, 1200);
}}
function renderPB() {{
  const lang = getLang();
  const list = DATA.playbooks || [];
  document.getElementById('roleTabs').innerHTML = list.map(p =>
    `<button class="btn sec ${{p.slug===activeSlug?'active':''}}" onclick="selectRole('${{p.slug}}')">${{t(p.role)}}</button>`
  ).join(' ');
  const cur = list.find(p => p.slug === activeSlug) || list[0];
  if (!cur) return;
  const ul = arr => `<ul>${{(arr||[]).map(x => `<li>${{x}}</li>`).join('')}}</ul>`;
  const chg = (cur.changelog||[]).map(c => `<li><span class="muted">${{c.date}}</span> — ${{t(c.note)}}</li>`).join('');
  document.getElementById('pbDetail').innerHTML = `
    <div class="card">
      <div><span class="badge good">${{lang==='zh'?'预计每周省时':'Est. Time Saved'}}: ${{cur.minutes_saved_est}} min</span><span class="badge">${{lang==='zh'?'最近核验':'Verified'}}: ${{cur.last_verified}}</span></div>
      <h2 style="margin-top:10px">${{t(cur.role)}}</h2>
      <h3>${{lang==='zh'?'✅ 适合交给 AI 的场景':'✅ Safe High-ROI Uses'}}</h3>${{ul(cur.do_use_for[lang]||cur.do_use_for.en)}}
      <h3>${{lang==='zh'?'⛔ 严禁粘贴红线':'⛔ Never-Paste Redlines'}}</h3>${{ul(cur.never_paste_redlines[lang]||cur.never_paste_redlines.en)}}
      <h3>${{lang==='zh'?'📋 一键复制模板':'📋 Copy-Paste Template'}} <button class="btn sec" style="margin-left:8px;padding:3px 10px" onclick="copyTpl(this)">${{lang==='zh'?'复制':'Copy'}}</button></h3>
      <pre id="tplBox">${{t(cur.copy_paste_template)}}</pre>
      <h3>${{lang==='zh'?'🔍 3 步防翻车核查单':'🔍 3-Step Verification Checklist'}}</h3>${{ul(cur.verify_checklist_3step[lang]||cur.verify_checklist_3step.en)}}
      <h3>${{lang==='zh'?'🧪 模板护栏实测 vs 参考资料同步':'🧪 Template Check vs Reference Sync'}}</h3>
      <p class="muted">${{lang==='zh'?'模板护栏核验':'Template Guardrail Check'}}: <span class="badge good">${{(cur.template_verification||{{}}).result||'PASS'}}</span> (${{(cur.template_verification||{{}}).verified_date||cur.last_verified}} — ${{(cur.template_verification||{{}}).expected_guardrail||''}})</p>
      <p class="muted">${{lang==='zh'?'外部生态参考同步（不代表模板实测）':'Reference Telemetry Sync (freshness only)'}}: ${{(DATA.telemetry_sync||{{}}).sources_checked||0}} source(s)</p>
      <h3>${{lang==='zh'?'🕒 更新记录':'🕒 Verification Changelog'}}</h3><ul>${{chg}}</ul>
    </div>`;
}}
window.onLangChange = renderPB;
document.addEventListener('DOMContentLoaded', renderPB);
"""
    pb_body = """
<div class="hero">
  <h1 data-en="#19 · Living Role Playbooks" data-zh="#19 · 岗位级活体工作流手册">#19 · Living Role Playbooks</h1>
  <p data-en="Six non-technical role SOPs with explicit redlines, copy-paste prompts, 3-step checks, and dated changelogs." data-zh="六大非技术岗位直接抄作业 SOP：明确红线、复制即用模板、3 步人工复核与核验日志。">Six non-technical role SOPs with explicit redlines, copy-paste prompts, 3-step checks, and dated changelogs.</p>
  <div id="roleTabs" style="margin-top:12px;display:flex;gap:8px;flex-wrap:wrap"></div>
</div>
<div id="pbDetail"></div>
"""
    (DIST_DIR / "playbooks" / "index.html").write_text(
        _shell("F2 Living Role Playbooks — DrillDesk", "Role-based AI workflow playbooks for HR, Finance, Marketing, Ops, Freelancers, and Research with redlines and checklists.", "../", pb_body, pb_js),
        encoding="utf-8",
    )

    # F3 Scorecard
    (DIST_DIR / "scorecard").mkdir(exist_ok=True)
    sc_js = f"""
const DATA = {json.dumps(f3, ensure_ascii=False)};
const picks = {{}};
function pickSC(qid, optId) {{ picks[qid] = optId; renderSC(); }}
function resetSC() {{ Object.keys(picks).forEach(k => delete picks[k]); renderSC(); }}
function computeResult() {{
  const dimTotals = {{}}, dimMax = {{}};
  DATA.dimensions.forEach(d => {{ dimTotals[d.key] = 0; dimMax[d.key] = 0; }});
  let total = 0, maxTotal = 0;
  DATA.questions.forEach(q => {{
    const mx = Math.max(...q.scores);
    dimMax[q.dimension] += mx;
    maxTotal += mx;
    if (picks[q.id] !== undefined) {{
      const s = (q.score_by_id && q.score_by_id[picks[q.id]] !== undefined) ? q.score_by_id[picks[q.id]] : (q.scores[picks[q.id]] || 0);
      dimTotals[q.dimension] += s;
      total += s;
    }}
  }});
  const pct = maxTotal ? Math.round((total / maxTotal) * 100) : 0;
  const tier = DATA.tiers.find(x => pct >= x.min_pct) || DATA.tiers[DATA.tiers.length - 1];
  return {{ dimTotals, dimMax, total, maxTotal, pct, tier }};
}}
function copySummary(txt, btn) {{
  navigator.clipboard?.writeText(txt);
  const old = btn.textContent;
  btn.textContent = getLang()==='zh' ? '已复制 ✓' : 'Copied ✓';
  setTimeout(() => btn.textContent = old, 1200);
}}
function renderSC() {{
  const lang = getLang();
  const answered = Object.keys(picks).length;
  const qHtml = DATA.questions.map((q, i) => {{
    const opts = q.options[lang] || q.options.en;
    const optIds = q.option_ids || opts.map((_, idx) => String(idx));
    const dim = DATA.dimensions.find(d => d.key === q.dimension);
    return `<div class="card">
      <div><span class="badge">Q${{i+1}}</span><span class="muted">${{t(dim.label)}}</span></div>
      <p><strong>${{t(q.question)}}</strong></p>
      ${{opts.map((o, idx) => `<button class="opt ${{picks[q.id]===optIds[idx]?'selected':''}}" onclick="pickSC('${{q.id}}','${{optIds[idx]}}')">${{o}}</button>`).join('')}}
    </div>`;
  }}).join('');
  document.getElementById('scQuestions').innerHTML = qHtml;

  const resBox = document.getElementById('scResult');
  if (answered < DATA.questions.length) {{
    resBox.innerHTML = `<div class="card"><span class="badge">${{lang==='zh'?'进度':'Progress'}}: ${{answered}} / ${{DATA.questions.length}}</span> <span class="muted">${{lang==='zh'?'答完 12 题自动生成五维体检报告与补课清单。':'Complete all 12 scenarios to generate your 5-dimension profile and 7-day plan.'}}</span></div>`;
    return;
  }}
  const r = computeResult();
  const bars = DATA.dimensions.map((d, idx) => {{
    const pct = r.dimMax[d.key] ? Math.round((r.dimTotals[d.key] / r.dimMax[d.key]) * 100) : 0;
    const y = idx * 34 + 10;
    const color = pct >= 80 ? '#22c55e' : (pct >= 50 ? '#f59e0b' : '#ef4444');
    return `<text x="0" y="${{y+15}}" fill="#cbd5e1" font-size="12">${{t(d.label)}}</text>
      <rect x="160" y="${{y+2}}" width="240" height="16" rx="4" fill="#0f172a" stroke="#334155"/>
      <rect x="160" y="${{y+2}}" width="${{Math.round(pct*2.4)}}" height="16" rx="4" fill="${{color}}"/>
      <text x="410" y="${{y+15}}" fill="#f1f5f9" font-size="12">${{pct}}%</text>`;
  }}).join('');
  const weak = DATA.dimensions.filter(d => r.dimMax[d.key] && (r.dimTotals[d.key]/r.dimMax[d.key]) < 0.8);
  const remTitle = weak.length ? (lang==='zh'?'7 天精准补课清单':'7-Day Remediation Plan') : (lang==='zh'?'进阶挑战：团队防翻车制度化':'Advanced Mastery: Team Safeguard Challenge');
  const remHtml = weak.length
    ? weak.map(d => `<li><strong>${{t(d.label)}}</strong> → <a href="../gym/index.html#${{d.remediate_drill}}">${{lang==='zh'?'练题':'Drill'}} (${{d.remediate_drill}})</a> · <a href="../playbooks/index.html">${{lang==='zh'?'岗位手册':'Playbook'}} (${{d.remediate_playbook}})</a></li>`).join('')
    : `<li>${{lang==='zh'?'五维全部 ≥80%！建议将你的脱敏清单与 3 步复核 SOP 推广至团队日常，并定期复测。':'All 5 dimensions ≥80%! Codify your PII redaction checklist & 3-step verification SOP for your team and retake after major model upgrades.'}}</li>`;
  const shareTxt = `DrillDesk AI Fluency: ${{r.pct}}% (${{t(r.tier.label)}}) — ${{r.total}}/${{r.maxTotal}}`;
  const cardSvg = `<svg id="scCardSvg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 270" width="560" height="270" style="max-width:560px;width:100%;height:auto;border-radius:12px;border:1px solid #334155">
    <defs><linearGradient id="bgG" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#0f172a"/><stop offset="100%" stop-color="#172554"/></linearGradient></defs>
    <rect width="560" height="270" rx="12" fill="url(#bgG)"/>
    <text x="24" y="34" fill="#38bdf8" font-size="13" font-weight="700" font-family="system-ui,sans-serif">DRILLDESK · AI FLUENCY SCORECARD</text>
    <text x="24" y="64" fill="#ffffff" font-size="22" font-weight="700" font-family="system-ui,sans-serif">${{t(r.tier.label)}} — ${{r.pct}}% (${{r.total}}/${{r.maxTotal}})</text>
    <g transform="translate(24,78)">${{bars}}</g>
    <text x="24" y="254" fill="#94a3b8" font-size="11" font-family="system-ui,sans-serif">100% browser-local · shuteng8787-sudo.github.io/drilldesk</text>
  </svg>`;
  window._lastScorecardSvg = cardSvg;
  resBox.innerHTML = `<div class="card" style="border-color:var(--accent)">
    <div><span class="badge good">${{t(r.tier.label)}}</span><span class="badge">${{r.pct}}% (${{r.total}}/${{r.maxTotal}})</span></div>
    <p>${{t(r.tier.summary)}}</p>
    ${{cardSvg}}
    <h3>${{remTitle}}</h3><ul>${{remHtml}}</ul>
    <div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:10px">
      <button class="btn" onclick="downloadScorecardPNG()">${{lang==='zh'?'下载 PNG 段位卡':'Download PNG Card'}}</button>
      <button class="btn sec" onclick="downloadScorecardSVG()">${{lang==='zh'?'下载 SVG 段位卡':'Download SVG Card'}}</button>
      <button class="btn sec" onclick='copySummary(${{JSON.stringify(shareTxt)}}, this)'>${{lang==='zh'?'复制段位卡文案':'Copy Summary Text'}}</button>
      <button class="btn sec" onclick="resetSC()">${{lang==='zh'?'重测':'Retake'}}</button>
    </div>
    <p class="muted" style="margin-top:8px;font-size:0.8rem">${{lang==='zh'?'卡片在您的浏览器本地实时合成，零上传、零服务器存图。':'Card rendered 100% locally in your browser Canvas/SVG — zero server upload or storage.'}}</p>
  </div>`;
}}
function downloadScorecardSVG() {{
  if (!window._lastScorecardSvg) return;
  const blob = new Blob([window._lastScorecardSvg], {{type:'image/svg+xml;charset=utf-8'}});
  const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'drilldesk-scorecard.svg'; a.click();
}}
function downloadScorecardPNG() {{
  if (!window._lastScorecardSvg) return;
  const img = new Image();
  const svgBlob = new Blob([window._lastScorecardSvg], {{type:'image/svg+xml;charset=utf-8'}});
  const url = URL.createObjectURL(svgBlob);
  img.onload = () => {{
    const canvas = document.createElement('canvas'); canvas.width = 1120; canvas.height = 540;
    const ctx = canvas.getContext('2d'); ctx.scale(2, 2); ctx.drawImage(img, 0, 0);
    URL.revokeObjectURL(url);
    const a = document.createElement('a'); a.href = canvas.toDataURL('image/png'); a.download = 'drilldesk-scorecard.png'; a.click();
  }};
  img.src = url;
}}
window.onLangChange = renderSC;
document.addEventListener('DOMContentLoaded', renderSC);
"""
    sc_body = """
<div class="hero">
  <h1 data-en="#20 · 3-Minute AI Fluency Scorecard" data-zh="#20 · 3 分钟 AI 实战段位体检">#20 · 3-Minute AI Fluency Scorecard</h1>
  <p data-en="12 practical workplace scenarios across 5 dimensions. Zero email gate, 100% browser-local scoring." data-zh="12 道真实职场情景题覆盖五维能力，无需留邮箱，本地即时出图与补课清单。">12 practical workplace scenarios across 5 dimensions. Zero email gate, 100% browser-local scoring.</p>
</div>
<div id="scResult"></div>
<div id="scQuestions"></div>
"""
    (DIST_DIR / "scorecard" / "index.html").write_text(
        _shell("F3 AI Fluency Scorecard — DrillDesk", "Free 3-minute interactive AI fluency self-assessment with 5-dimension SVG profile and remediation roadmap.", "../", sc_body, sc_js),
        encoding="utf-8",
    )

    # F4 Digest
    (DIST_DIR / "digest").mkdir(exist_ok=True)
    dg_js = f"""
const DATA = {json.dumps(f4, ensure_ascii=False)};
function renderDG() {{
  const lang = getLang();
  const issues = DATA.issues || [];
  const statusTxt = DATA.issue_status === 'no_new_issue_this_week'
    ? `<span class="badge warn">${{lang==='zh'?'本周尚无新刊（展示最新存档）':'No new issue this week (showing latest archive)'}}</span>`
    : `<span class="badge good">${{lang==='zh'?'本周新刊已更新':'Current week published'}}</span>`;
  document.getElementById('digestBody').innerHTML = `<div class="card">${{statusTxt}} <span class="muted">${{lang==='zh'?'当前 ISO 周':'Current ISO week'}}: ${{DATA.current_iso_week||'-'}} · ${{lang==='zh'?'最新期号':'Latest issue'}}: ${{DATA.latest_issue_week||'-'}}</span></div>` + issues.map(it => `
    <div class="card">
      <div><span class="badge">${{it.week}}</span><span class="muted">${{it.published_date}}</span></div>
      <h2 style="margin-top:8px">${{lang==='zh'?'✅ 本周值得花 5 分钟学的 3 件事':'✅ 3 Things Worth 5 Minutes'}}</h2>
      <ul>${{it.worth_5_min.map(x => `<li><strong>${{t(x.title)}}</strong> — <span class="muted">${{t(x.why)}}</span></li>`).join('')}}</ul>
      <h3>${{lang==='zh'?'🔇 刷屏但完全不用理的 10 个噱头':'🔇 10 Viral Hype Claims to Ignore'}}</h3>
      <ol>${{it.hype_to_ignore.map(x => `<li>${{t(x)}}</li>`).join('')}}</ol>
      <h3>${{lang==='zh'?'💰 常见套壳月费示例替代清单（非已实现节省）':'💰 Illustrative Wrapper Cost Sum (Example Only)'}}</h3>
      <table><thead><tr><th>${{lang==='zh'?'类别':'Category'}}</th><th>${{lang==='zh'?'常见月费':'Typical $/mo'}}</th><th>${{lang==='zh'?'免费原生替代方案':'Free Native Alternative'}}</th></tr></thead>
      <tbody>${{it.wrapper_savings.map(w => `<tr><td>${{t(w.category)}}</td><td>$${{w.typical_paid_usd_mo}}</td><td>${{t(w.free_native_alt)}}</td></tr>`).join('')}}</tbody></table>
    </div>`).join('');
}}
window.onLangChange = renderDG;
document.addEventListener('DOMContentLoaded', renderDG);
"""
    dg_body = """
<div class="hero">
  <h1 data-en="#21 · No-Hype Weekly Filter" data-zh="#21 · AI 反焦虑祛魅周报">#21 · No-Hype Weekly Filter</h1>
  <p data-en="Calm weekly filter cutting through clickbait panic and overpriced wrapper subscriptions." data-zh="反共识冷静滤镜：筛掉制造焦虑的流量噱头，帮你省下不必要的套壳订阅费。">Calm weekly filter cutting through clickbait panic and overpriced wrapper subscriptions.</p>
</div>
<div id="digestBody"></div>
"""
    (DIST_DIR / "digest" / "index.html").write_text(
        _shell("F4 No-Hype Weekly Filter — DrillDesk", "Anti-hype AI survival digest listing what actually matters, viral claims to ignore, and wrapper subscription savings.", "../", dg_body, dg_js),
        encoding="utf-8",
    )

    # SEO / GEO files (7/7)
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    (DIST_DIR / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n",
        encoding="utf-8",
    )
    (DIST_DIR / "llms.txt").write_text(
        f"""# DrillDesk (06 · #18–#21 · Layer-1 Sandbox)
> Free bilingual EN/ZH interactive AI workplace skill drills, living role playbooks, fluency scorecard, and no-hype weekly digest. 100% browser-local.

- Home: {BASE_URL}/
- F1 Hallucination & Privacy Gym: {BASE_URL}/gym/
- F2 Living Role Playbooks: {BASE_URL}/playbooks/
- F3 AI Fluency Scorecard: {BASE_URL}/scorecard/
- F4 No-Hype Weekly Filter: {BASE_URL}/digest/
- Drills JSON: {BASE_URL}/data/drills.json
- Playbooks JSON: {BASE_URL}/data/playbooks.json
- Assessment JSON: {BASE_URL}/data/assessment.json
- Digest JSON: {BASE_URL}/data/digest.json
""",
        encoding="utf-8",
    )
    pages = ["/", "/gym/", "/playbooks/", "/scorecard/", "/digest/"]
    urls_xml = "\n".join(f"  <url><loc>{BASE_URL}{p}</loc><lastmod>{today}</lastmod></url>" for p in pages)
    (DIST_DIR / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls_xml}\n</urlset>\n',
        encoding="utf-8",
    )
    (DIST_DIR / "feed.xml").write_text(
        f"""<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <title>DrillDesk Updates</title>
  <id>{BASE_URL}/</id>
  <updated>{now_iso}</updated>
  <link href="{BASE_URL}/" />
  <entry>
    <title>DrillDesk 06 (#18–#21) Bilingual Drills & Playbooks Updated</title>
    <id>{BASE_URL}/#update-{today}</id>
    <updated>{now_iso}</updated>
    <link href="{BASE_URL}/digest/" />
    <summary>F1 ({f1.get('total_drills',0)} drills), F2 ({f2.get('total_playbooks',0)} role playbooks), F3 ({f3.get('questions_count',0)} scorecard questions), F4 (${f4.get('latest_monthly_savings_usd',0)}/mo wrapper savings).</summary>
  </entry>
</feed>
""",
        encoding="utf-8",
    )
    return {"ok": True, "dist_dir": str(DIST_DIR), "pages": len(pages) + 1}


def main() -> int:
    print(json.dumps(build_all(), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
