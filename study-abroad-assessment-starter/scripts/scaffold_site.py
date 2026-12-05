#!/usr/bin/env python3
"""Generate a self-contained study-abroad assessment starter page.

The output is a single responsive HTML file with no external dependencies.
It is a lead-generation demo, not the full 37-dimension scoring engine.
"""

from __future__ import annotations

import argparse
import html
from pathlib import Path

TEMPLATE = r'''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="dark light">
<title>__BRAND__ · 留学与全球定居评估</title>
<meta name="description" content="__HEADLINE__。用硬约束先筛选，再比较长期落地条件。">
<style>
:root{
  --navy:#071426;--navy2:#0d213b;--ink:#0f1b2d;--muted:#62738a;
  --line:#dde6f0;--paper:#f5f8fc;--white:#fff;--cyan:#38bdf8;
  --blue:#2563eb;--green:#0f9f6e;--shadow:0 18px 60px rgba(15,35,65,.10);
  --r:20px;--max:1160px
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);
  font-family:"Microsoft YaHei","PingFang SC","Segoe UI",sans-serif;
  -webkit-font-smoothing:antialiased;line-height:1.65}
a{color:inherit}
.skip{position:absolute;left:-999px;top:8px;background:#fff;color:#111;padding:10px 14px;
  border-radius:8px;z-index:100}
.skip:focus{left:8px}
.wrap{max-width:var(--max);margin:auto;padding:0 24px}
header{position:sticky;top:0;z-index:20;background:rgba(7,20,38,.9);
  border-bottom:1px solid rgba(255,255,255,.1);backdrop-filter:blur(16px)}
.nav{min-height:68px;display:flex;align-items:center;justify-content:space-between;gap:24px}
.brand{display:flex;align-items:center;gap:11px;color:#fff;text-decoration:none;
  font-weight:760;letter-spacing:.02em}
.mark{width:34px;height:34px;border-radius:11px;display:grid;place-items:center;
  color:#fff;background:linear-gradient(135deg,#2563eb,#38bdf8);
  box-shadow:0 0 30px rgba(56,189,248,.36);font-weight:800}
.links{display:flex;align-items:center;gap:26px}
.links a{color:#b9c8da;text-decoration:none;font-size:14px}
.links a:hover{color:#fff}
.menu{display:none;border:0;background:transparent;color:#fff;font-size:24px;cursor:pointer}
.hero{position:relative;overflow:hidden;color:#fff;background:
  radial-gradient(950px 520px at 76% 0%,rgba(37,99,235,.42),transparent 68%),
  radial-gradient(700px 400px at 8% 102%,rgba(14,165,233,.18),transparent 70%),
  linear-gradient(145deg,#071426,#0a1b31 54%,#0b2848)}
.hero:before{content:"";position:absolute;inset:0;pointer-events:none;opacity:.2;
  background-image:linear-gradient(rgba(148,180,220,.12) 1px,transparent 1px),
    linear-gradient(90deg,rgba(148,180,220,.12) 1px,transparent 1px);
  background-size:56px 56px;mask-image:linear-gradient(to bottom,#000,transparent 92%)}
.hero .wrap{position:relative;padding-top:82px;padding-bottom:54px}
.eyebrow{color:#7dd3fc;font-size:12px;font-weight:800;letter-spacing:.2em;text-transform:uppercase}
h1{font-size:clamp(38px,6vw,72px);line-height:1.12;letter-spacing:-.035em;
  margin:20px 0 18px;max-width:900px}
.lead{max-width:720px;color:#bdcadc;font-size:clamp(16px,2vw,20px);margin:0}
.actions{display:flex;flex-wrap:wrap;gap:12px;margin-top:30px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;
  border-radius:12px;padding:13px 20px;font-weight:700;text-decoration:none;
  background:linear-gradient(135deg,#2563eb,#0ea5e9);color:#fff;
  box-shadow:0 12px 34px rgba(14,165,233,.26)}
.btn.ghost{background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.2);
  box-shadow:none;color:#dce8f7}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;margin-top:44px;
  border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.09);
  border-radius:16px;overflow:hidden}
.stat{background:rgba(4,14,28,.58);padding:18px 20px}
.stat b{display:block;font-size:24px;color:#fff}
.stat span{font-size:12.5px;color:#9fb2ca}
section{padding:78px 0}
.kicker{color:#0b7db6;font-size:12px;font-weight:800;letter-spacing:.17em}
h2{font-size:clamp(28px,4vw,42px);line-height:1.25;letter-spacing:-.025em;margin:10px 0 12px}
.sub{color:var(--muted);max-width:720px;margin:0 0 30px}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.card{background:var(--white);border:1px solid var(--line);border-radius:var(--r);
  padding:26px;box-shadow:0 8px 30px rgba(20,45,80,.04)}
.num{font-size:12px;font-weight:800;letter-spacing:.2em;color:#0b7db6}
.card h3{font-size:20px;margin:18px 0 8px}
.card p{color:var(--muted);font-size:14.5px;margin:0}
.model{background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.layers{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.layer{border:1px solid var(--line);border-radius:16px;padding:20px;background:var(--paper)}
.layer b{display:block;font-size:15px;margin-bottom:5px}
.layer .pct{font-size:26px;font-weight:800;color:var(--blue);letter-spacing:-.03em}
.layer p{font-size:13px;color:var(--muted);margin:8px 0 0}
.preview{display:grid;grid-template-columns:1.05fr .95fr;gap:34px;align-items:center}
.report{background:linear-gradient(160deg,#0c1e35,#0a1525);color:#fff;
  border-radius:24px;padding:24px;box-shadow:var(--shadow);border:1px solid #1d3a5b}
.report-head{display:flex;justify-content:space-between;gap:10px;font-size:12px;color:#9fb2ca}
.report h3{margin:16px 0 4px;font-size:24px}
.rows{margin-top:18px;display:grid;gap:10px}
.row{display:grid;grid-template-columns:92px 1fr 46px;gap:12px;align-items:center;
  font-size:13px;color:#cbd7e5}
.bar{height:7px;background:#162d48;border-radius:999px;overflow:hidden}
.bar i{display:block;height:100%;border-radius:inherit;
  background:linear-gradient(90deg,#38bdf8,#2563eb)}
.locked{margin-top:16px;border:1px dashed #365a7c;border-radius:12px;padding:14px;
  color:#9fb2ca;font-size:12.5px;background:rgba(56,189,248,.05)}
.note{color:#8ba1b9;font-size:11.5px;margin-top:12px}
.checks{list-style:none;padding:0;margin:12px 0 0;display:grid;gap:10px}
.checks li:before{content:"✓";color:var(--green);font-weight:900;margin-right:9px}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.step{background:#fff;border:1px solid var(--line);border-radius:16px;padding:24px}
.step b{display:block;color:#0b7db6;font-size:12px;letter-spacing:.14em}
.step h3{font-size:18px;margin:12px 0 6px}
.step p{font-size:14px;color:var(--muted);margin:0}
.cta{background:linear-gradient(135deg,#0b1d34,#0b3052);border-radius:24px;
  padding:38px;color:#fff;display:flex;align-items:center;justify-content:space-between;gap:24px}
.cta h2{font-size:clamp(26px,4vw,38px);margin:0 0 8px}
.cta p{margin:0;color:#b9c8da}
footer{padding:32px 0 44px;color:#78899d;font-size:12.5px}
.disclaimer{border-top:1px solid var(--line);padding-top:20px;max-width:900px}
.reveal{opacity:0;transform:translateY(12px);transition:.55s ease}
.reveal.in{opacity:1;transform:none}
@media(max-width:900px){
  .cards,.steps{grid-template-columns:1fr}
  .layers{grid-template-columns:1fr 1fr}
  .preview{grid-template-columns:1fr}
  .stats{grid-template-columns:1fr 1fr}
  .links{display:none;position:absolute;top:68px;left:0;right:0;padding:16px 24px;
    background:#081426;flex-direction:column;align-items:flex-start}
  .links.open{display:flex}
  .menu{display:block}
  .cta{align-items:flex-start;flex-direction:column}
}
@media(max-width:520px){
  .wrap{padding:0 18px}.hero .wrap{padding-top:58px}
  .layers{grid-template-columns:1fr}
  .stat{padding:15px}
  .card,.step{padding:21px}
  .cta{padding:28px}
}
@media(prefers-reduced-motion:reduce){
  html{scroll-behavior:auto}.reveal{opacity:1;transform:none;transition:none}
}
</style>
</head>
<body>
<a class="skip" href="#main">跳到正文</a>
<header>
  <div class="wrap nav">
    <a class="brand" href="#"><span class="mark">G</span><span>__BRAND__</span></a>
    <button class="menu" id="menu" aria-label="打开菜单" aria-expanded="false">☰</button>
    <nav class="links" id="links" aria-label="主导航">
      <a href="#features">能解决什么</a>
      <a href="#model">评估模型</a>
      <a href="#preview">报告预览</a>
      <a href="#process">使用流程</a>
      <a class="btn" href="#contact" style="padding:9px 15px">预约咨询</a>
    </nav>
  </div>
</header>
<main id="main">
  <section class="hero" aria-labelledby="title">
    <div class="wrap">
      <div class="eyebrow">STUDY ABROAD / DECISION INTELLIGENCE</div>
      <h1 id="title">__HEADLINE__</h1>
      <p class="lead">__SUBHEAD__</p>
      <div class="actions">
        <a class="btn" href="#contact">领取免费评估 →</a>
        <a class="btn ghost" href="#preview">查看报告结构</a>
      </div>
      <div class="stats" aria-label="产品概览">
        <div class="stat"><b>__COUNTRIES__</b><span>示例国家</span></div>
        <div class="stat"><b>__PROGRAMS__</b><span>示例项目</span></div>
        <div class="stat"><b>37 维</b><span>加权评估模型</span></div>
        <div class="stat"><b>4 层</b><span>决策报告结构</span></div>
      </div>
    </div>
  </section>

  <section id="features">
    <div class="wrap">
      <div class="kicker">01 / 先筛硬条件</div>
      <h2>先判断“能不能去”，再讨论“值不值得去”</h2>
      <p class="sub">把年龄、学历、语言、职业、资金等硬约束放在第一层，避免用户被“排名高”误导。</p>
      <div class="cards">
        <article class="card reveal"><div class="num">01 / ELIGIBILITY</div>
          <h3>硬约束筛查</h3><p>不满足条件的项目直接淘汰，并明确告诉用户卡在哪一条，而不是笼统说“条件不足”。</p>
        </article>
        <article class="card reveal"><div class="num">02 / COMPATIBILITY</div>
          <h3>四层加权评分</h3><p>资格准入、落地生存、路径可行、成本风险分开计算，再形成国家与项目排序。</p>
        </article>
        <article class="card reveal"><div class="num">03 / ACTION</div>
          <h3>差距补齐路线</h3><p>把“差一点”翻译成可执行动作：补语言、补经验、补资金，还是换项目。</p>
        </article>
      </div>
    </div>
  </section>

  <section class="model" id="model">
    <div class="wrap">
      <div class="kicker">02 / 37 DIMENSIONS</div>
      <h2>四层模型，把短期冲动变成长期决策</h2>
      <p class="sub">37 个指标分四层，层权重之和为 1；资格层负责过滤，其余三层负责排序。</p>
      <div class="layers">
        <div class="layer"><span class="pct">34%</span><b>资格准入</b><p>年龄、学历、语言、职业、资金等硬门槛，共 9 维。</p></div>
        <div class="layer"><span class="pct">30%</span><b>落地生存</b><p>就业、收入、税负、治安、公共服务等长期生活条件，共 10 维。</p></div>
        <div class="layer"><span class="pct">21%</span><b>路径可行</b><p>审理周期、居住要求、永居与入籍确定性等身份路径，共 9 维。</p></div>
        <div class="layer"><span class="pct">15%</span><b>成本风险</b><p>学费、生活费、机会成本、拒签和政策变化风险，共 9 维。</p></div>
      </div>
    </div>
  </section>

  <section id="preview">
    <div class="wrap preview">
      <div>
        <div class="kicker">03 / REPORT PREVIEW</div>
        <h2>报告不只给排名，还解释“为什么”</h2>
        <p class="sub">免费结果用于判断方向；完整报告展示分项得分、归因、差距路线与决策建议。下面是界面示意，不代表真实评估结论。</p>
        <ul class="checks">
          <li>硬约束通过 / 淘汰与具体原因</li>
          <li>四层得分与 37 维明细</li>
          <li>差距补齐顺序和预计周期</li>
          <li>什么时候可以停止比较</li>
        </ul>
      </div>
      <div class="report" aria-label="报告界面示意">
        <div class="report-head"><span>ASSESSMENT SNAPSHOT</span><span>DEMO</span></div>
        <h3>示例匹配结果</h3>
        <div class="note">界面示意 · 非真实国家推荐</div>
        <div class="rows">
          <div class="row"><span>示例项目 A</span><div class="bar"><i style="width:86%"></i></div><b>86</b></div>
          <div class="row"><span>示例项目 B</span><div class="bar"><i style="width:79%"></i></div><b>79</b></div>
          <div class="row"><span>示例项目 C</span><div class="bar"><i style="width:72%"></i></div><b>72</b></div>
        </div>
        <div class="locked">完整版：四层分项得分、37 维明细、差距补齐路线与决策建议。</div>
        <div class="note">所有示例数据仅用于展示界面结构。</div>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap">
      <div class="kicker">04 / HOW IT WORKS</div>
      <h2>三步完成第一轮判断</h2>
      <div class="steps">
        <div class="step reveal"><b>STEP 01</b><h3>填写基本条件</h3><p>不采集证件号，只用评估必需字段。</p></div>
        <div class="step reveal"><b>STEP 02</b><h3>看硬约束结果</h3><p>先知道自己能申请多少项目、覆盖哪些国家。</p></div>
        <div class="step reveal"><b>STEP 03</b><h3>再决定是否深入</h3><p>有可行方向后，再进入差距分析与长期规划。</p></div>
      </div>
    </div>
  </section>

  <section id="contact">
    <div class="wrap">
      <div class="cta">
        <div><h2>先做一次免费评估</h2><p>__CONTACT__</p></div>
        <a class="btn" href="__CTA_URL__">立即预约 →</a>
      </div>
    </div>
  </section>
</main>
<footer>
  <div class="wrap">
    <p class="disclaimer"><b>演示模板说明：</b>本页面由免费 Skill 生成，仅用于产品展示和获客原型。示例国家、项目、分数与报告均为界面示意，不构成留学、移民、法律或投资建议；正式上线前请替换为可核验的数据与文案，并遵守所在地法律及平台规则。</p>
    <p>© __YEAR__ __BRAND__ · 本页面不包含完整评估引擎与真实支付能力。</p>
  </div>
</footer>
<script>
(function(){
  var menu=document.getElementById('menu'),links=document.getElementById('links');
  if(menu&&links){menu.addEventListener('click',function(){
    var open=links.classList.toggle('open');menu.setAttribute('aria-expanded',String(open));
  });links.addEventListener('click',function(e){if(e.target.closest('a')){links.classList.remove('open');menu.setAttribute('aria-expanded','false');}});}
  var items=document.querySelectorAll('.reveal');
  if(!('IntersectionObserver' in window)){items.forEach(function(x){x.classList.add('in')});return;}
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{threshold:.12});
  items.forEach(function(x){io.observe(x)});
})();
</script>
</body>
</html>
'''


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="生成留学评估站免费起步页")
    p.add_argument("--out", default="study-abroad-site", help="输出目录")
    p.add_argument("--brand", default="远见评估", help="品牌名")
    p.add_argument("--headline", default="先弄清楚你能不能去，再谈去哪里", help="主标题")
    p.add_argument("--subhead", default="填写基本条件，先看硬约束结果，再比较长期落地与身份路径。", help="副标题")
    p.add_argument("--contact", default="微信：请替换为你的联系方式", help="联系方式")
    p.add_argument("--cta-url", default="#contact", help="预约按钮链接")
    p.add_argument("--countries", default="12", help="示例国家数量")
    p.add_argument("--programs", default="24", help="示例项目数量")
    p.add_argument("--force", action="store_true", help="允许覆盖已有 index.html")
    return p.parse_args()


def main() -> int:
    args = parse_args()
    out = Path(args.out).expanduser().resolve()
    index = out / "index.html"
    if index.exists() and not args.force:
        print(f"拒绝覆盖：{index} 已存在。确认后加 --force")
        return 1
    out.mkdir(parents=True, exist_ok=True)
    values = {
        "__BRAND__": html.escape(args.brand),
        "__HEADLINE__": html.escape(args.headline),
        "__SUBHEAD__": html.escape(args.subhead),
        "__CONTACT__": html.escape(args.contact),
        "__CTA_URL__": html.escape(args.cta_url, quote=True),
        "__COUNTRIES__": html.escape(str(args.countries)),
        "__PROGRAMS__": html.escape(str(args.programs)),
        "__YEAR__": "2026",
    }
    page = TEMPLATE
    for key, value in values.items():
        page = page.replace(key, value)
    index.write_text(page, encoding="utf-8")
    print(f"已生成：{index}")
    print("打开方式：双击 index.html，或运行 python -m http.server 8080")
    print("上线前请替换联系方式、示例数据和免责声明。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
