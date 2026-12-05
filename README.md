# 留学评估网站免费起步包

一个 Qoder Skill：用一条命令生成**零依赖、可双击打开**的留学 / 全球定居评估落地页，附带 37 维评估模型说明、暗色科技风设计规范与上线安全检查清单。

适合留学咨询获客页、评估问卷入口、报告预览页、教育机构落地页，或在上线前快速验证产品方向。

![生成效果](preview/site-home.jpg)

## 快速开始

### 方式一：安装 Skill

下载 [`dist/study-abroad-assessment-starter.skill`](dist/study-abroad-assessment-starter.skill)，在 Qoder 中导入后直接对话，例如：

> 用 study-abroad-assessment-starter 生成一个留学评估落地页，品牌叫「XX 留学」，联系方式是微信 xxx。

### 方式二：直接运行脚本

只需要 Python 3.10+，不需要任何第三方依赖：

```bash
python study-abroad-assessment-starter/scripts/scaffold_site.py \
  --out ./my-site \
  --brand "你的品牌名" \
  --headline "先弄清楚你能不能去，再谈去哪里" \
  --subhead "填写基本条件，先看硬约束结果，再比较长期落地与身份路径。" \
  --contact "微信：你的联系方式" \
  --cta-url "https://你的预约链接"
```

打开生成的 `index.html` 即可预览。仓库里的 [`examples/demo-site/index.html`](examples/demo-site/index.html) 就是默认输出。

### 参数

| 参数 | 说明 |
| --- | --- |
| `--out` | 输出目录 |
| `--brand` | 品牌名 |
| `--headline` | 主标题 |
| `--subhead` | 副标题 |
| `--contact` | 联系方式 |
| `--cta-url` | 预约 / 咨询链接 |
| `--countries` | 示例国家数量 |
| `--programs` | 示例项目数量 |
| `--force` | 覆盖已有输出目录 |

## 生成内容

- 深色决策区 + 浅色内容区的响应式单页，适配 1440px 与 390px。
- 首屏价值主张、关键指标、三张能力卡。
- 「资格 / 生存 / 路径 / 成本」四层评估模型展示。
- 示例报告预览区、三步流程、咨询 CTA。
- 内置免责声明与「演示数据」标注。

![移动端报告](preview/site-report-mobile.jpg)

## 包含的参考文档

- `references/assessment-model.md`：四层 37 维模型、计算顺序与表达边界。
- `references/design-system.md`：配色、排版、间距、组件与克制动效规范。
- `references/security-checklist.md`：部署、隐私、鉴权、支付、文件路由与上线前检查。

## 边界：免费包不包含什么

这个仓库只解决「把产品讲清楚」和「把获客页搭起来」，不是完整评估系统：

- 不做 37 维实际计算、硬约束淘汰与四层加权评分。
- 不生成免费 / 完整报告，不提供差距补齐路线与决策建议。
- 不包含报告会话归属、订单、CSRF、HMAC 解锁凭据。
- 不包含支付链路（演示支付也没有），示例仍是静态内容。
- 页面中的国家、项目、分数均为界面示意，不构成录取、签证、移民或投资建议。

完整源码版另行提供，包含评估引擎、报告渲染与安全解锁链路。本仓库不包含其代码。

## 完整流程演示

下面的视频展示的是**完整源码版**的流程（问卷 → 免费报告 → 演示支付解锁 → 完整报告），用于说明产品形态，不代表免费 Skill 具备这些能力。

[`preview/gci-demo.mp4`](preview/gci-demo.mp4)

## 使用与合规

- 可自由用于个人和商业项目，也可修改后分发。
- 不要用它承诺录取、签证、永居或移民成功。
- 不要编造通过率、官方合作或用户评价。
- 正式上线前替换联系方式、隐私说明、服务条款和免责声明。
- 页面中所有示例数据必须标注为演示数据。

## License

MIT，详见 [LICENSE](LICENSE)。仅覆盖本仓库内容，不覆盖完整源码版。
