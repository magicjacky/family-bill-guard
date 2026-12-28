---
name: family-bill-guard
display_name: "家庭钱袋子大体检"
display_name_en: "Family Bill Guard · Offline Visual Subscription Auditor"
version: "1.0.0"
license: MIT
author: "丰泽AI"
category: lifestyle
visibility: "public"
homepage: https://github.com/magicjacky/family-bill-guard
description_zh: "纯本地断网运行的微信+支付宝年度/季度账单可视化体检网页生成器：严守真账单绝不上传云端铁律，一键生成拔网线双击即开的离线单文件 HTML，内置卡通聚光灯捉贼剧场、全年资金流向动态桑基图（自动退回还信用卡/存零钱通/退款/红包假支出）、12 月双坐标柱线走势与罗盘、频次×金额四象限气泡坐标（绿区护水电物业不误杀，红区锁定两头重扣与首月低价涨价会员）、24 小时极坐标花钱生物钟、内嵌迷你走势微图的可排序动态图标排行榜表格、断网一键存竖版体检海报发配偶、12315 退费申诉话术以及 3 个月增量复查对比，支持三口之家、独居上班族、帮父母查乱扣费三套预设与自定义换算物。"
description_en: "Generate a 100% offline, zero-upload single-file HTML visual bill auditor for WeChat Pay and Alipay CSV statements: features a cartoon spotlight thief-catcher theater, animated Sankey cashflow diagram (filtering out credit card repayments, savings transfers, refunds, and family red packets), 12-month dual-axis bar/line trend chart, frequency-vs-amount bubble quadrant shielding utilities while exposing dual-platform duplicate and bait-and-jump subscriptions, 24-hour polar spending radar clock, sortable icon table with 12-month mini sparklines, offline shareable PNG poster export, refund scripts, and quarterly re-check diff."
examples_zh:
  - "用「家庭钱袋子大体检」技能，在当前文件夹生成一份默认三口之家版的断网查账单文件网页，帮我把续费小偷金额换算成 200 元一顿的家庭大火锅"
  - "用「家庭钱袋子大体检」技能，给我定制一份独居上班族版断网查账网页：排除公司报销垫付和花呗还款，把房租和地铁通勤月卡放进绿区保护，换算物改成 30 元一杯的手冲咖啡"
  - "用「家庭钱袋子大体检」技能，帮我父母定制一份防手机乱扣费断网查账网页：剔除儿女转生活费和定期存款，把有线电视和老人机话费护在绿区，换算物改成 100 元一趟的菜场买菜钱"
examples_en:
  - "Use Family Bill Guard to generate the default family offline single-file HTML bill auditor converting hidden subscriptions into 200 CNY hotpot dinners"
  - "Build a solo commuter edition of Family Bill Guard excluding work reimbursements, shielding rent and subway passes, and converting subscription leaks into 30 CNY pour-over coffees"
  - "Build a parents anti-hidden-charge edition of Family Bill Guard excluding family allowance transfers, shielding cable TV and phone bills, and converting leaks into 100 CNY grocery trips"
description: >
  零安装、100% 纯本地断网运行的微信+支付宝账单可视化体检单文件网页生成器（家庭钱袋子大体检）：
  严禁读取或上传用户真实账单，采用壳机分离纯 Python 标准库一键定制生成断网双击即开的 HTML 单文件，内置卡通聚光灯捉贼剧场、动态桑基图、12 月双坐标柱线与消费罗盘、四象限气泡坐标（红区抓两头重扣/首月涨价小偷，绿区护水电物业不误杀）、24 小时极坐标花钱雷达钟、可排序动态图标排行榜表格、断网一键存竖版海报发配偶、12315 退费话术与 3 个月后复查对比。
  触发词：家庭钱袋子大体检、查账单、年度账单、自动续费、续费刺客、续费小偷、微信账单、支付宝账单、两头重扣、断网查账、账单可视化、帮父母查扣费、family-bill-guard。
---

# 家庭钱袋子大体检（family-bill-guard · v1.0）

本技能采用**「隐私隔离 + 壳机分离」**架构，专为 **WorkBuddy**、**DeepSeek** 等桌面端与智能体环境打造：

- **隐私铁律（绝对禁止读取或上传真实账单）**：本技能只负责在本地生成或按需定制纯离线运行的单文件 HTML 查账网页，**严禁要求用户把真实微信/支付宝账单 CSV 直接发进云端对话**。网页生成完毕后，由用户自己断网（拔网线 / 关 Wi-Fi）双击打开浏览器并拖入真实账单，全程 0 字节外发流量。
- **严禁从零手写整套图表前端代码**：经过逐分核算与视觉调优的完整离线可视化引擎（卡通捉贼剧场、动态桑基图、12 月双坐标柱线与罗盘、平方根缩放四象限气泡坐标、24 小时极坐标雷达钟、内嵌 12 月迷你走势微图的可排序动态图标表、HTML5 Canvas 离线竖版海报导出、3 个月新季账单对比）已固化在 `<SKILL_DIR>/assets/家庭钱袋子大体检_断网趣味版.html` 中。
- **核心职责**：直接调用 `<SKILL_DIR>/scripts/bill_guard.py`（纯 Python 3 标准库，零 `pip install` 依赖，`<0.2s` 执行）按用户场景预设与自定义关键词/换算物一键输出单文件离线网页，并运行 `verify` 核验零外链。

> 命令提示：`<SKILL_DIR>` 指本 `SKILL.md` 所在目录；Windows 优先用 `py -X utf8` 或 `python`，macOS/Linux 用 `python3`。

---

## 3 套内置场景预设（直接匹配高频需求）

| 预设 `--preset` | 适用人群 | 默认新增假支出排除 | 默认新增绿区保护 | 默认换算物 |
| :--- | :--- | :--- | :--- | :--- |
| `family`（默认） | 三口之家年底对账 | 零钱通/余额宝、还卡、退款、亲友红包 | 电费、物业、宽带、燃气、固定房租 | `200 元 / 顿 · 家庭大火锅` |
| `solo` | 独居上班族查漏水 | 叠加：公司报销、报销垫付、代付、AA收款 | 叠加：房租、地铁通勤、通勤月卡、公交卡 | `30 元 / 杯 · 日常手冲咖啡` |
| `parents` | 帮父母排查手机乱扣费 | 叠加：儿女转生活费、定期存款、医保退费、退休金 | 叠加：电视宽带、有线电视、老人机话费、固话 | `100 元 / 趟 · 菜场买菜钱` |

---

## 2 步标准执行流程

### Step 1：调用 `build` 一键生成定制版断网单文件网页

- **默认三口之家版**：
  ```bash
  py -X utf8 "<SKILL_DIR>/scripts/bill_guard.py" build \
    --preset family \
    --output "<输出路径>/家庭钱袋子大体检_断网趣味版.html"
  ```

- **按用户需求自定义换算物、排除项与绿区保护项**：
  ```bash
  py -X utf8 "<SKILL_DIR>/scripts/bill_guard.py" build \
    --preset solo \
    --title "我的 2026 独居钱袋子体检" \
    --anchor-name "手冲咖啡" --anchor-unit "杯" --anchor-price 30 --anchor-icon "☕" \
    --extra-fake "公司报销垫付,花呗还款,亲友代买" \
    --extra-utility "房租,地铁通勤月卡,健身房年卡" \
    --output "<输出路径>/我的钱袋子体检_断网版.html"
  ```

### Step 2：运行 `verify` 核验零外链与离线安全

```bash
py -X utf8 "<SKILL_DIR>/scripts/bill_guard.py" verify \
  --html "<刚才生成的HTML路径>"
```

确认输出 JSON 中 `"ok": true`、`"external_urls": []`、`"network_api_calls": []` 后交付给用户。

---

## 交付时必提醒用户的 3 件事（大白话）

1. **拔网线双击就能玩，第一次先导近 3 个月微信账单试水**：
   - 把生成的单文件 HTML 双击用 Chrome / Edge 打开（可提前关闭 Wi-Fi，右上角会亮绿灯提示「已拔网线 · 纯本机算账」）。
   - 微信导出路径：`我 → 服务 → 钱包 → 账单 → 右上角「常见问题」→ 下载账单 → 用于个人对账`（选近 3 个月填邮箱；6 位解压密码发在手机「微信支付」服务消息里；解压后原样拖进网页，**不要用表格软件打开后点保存**防中文乱码）。
   - 支付宝导出路径：`我的 → 账单 → 右上角「...」→ 开具交易流水证明 → 用于个人对账`（一次可导一整年）。
2. **断网一键存海报发配偶，再按官方入口 2 分钟手动关停**：
   - 页面底部支持断网本地直出高清竖版体检海报发微信给家人；任何网页都不能代关支付协议，请对照红榜到微信/支付宝/iPhone 订阅设置中手动关闭，遇静默续费可点表格右侧「退费」一键复制依据 2026 年 4 月 10 日施行《互联网平台价格行为规则》的 12315 申诉话术。
3. **两个真实边界**：
   - 苹果 `Apple.com/bill` 账单只显示苹果不写具体软件名，请打开 iPhone `设置 → Apple ID → 订阅` 核对；
   - 还在 7 天免费试用期尚未首次扣款的软件以及纯现金消费不在历史账单中，查完账记得进手机订阅列表补扫一眼。每过 3 个月可点页面顶部「选新季账单复查」拖入新账单自动对比新增与已省金额。
