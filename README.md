<div align="center">

# ChatGPT Plus / Pro 代充安全核验、Session 边界与国内报销实战手册（2026）

**买前防骗红黑榜 · 临时 Session 机制与 30 秒撤销 · 30 秒到账验收 · 4 类退款边界 · 国内普票 / 高校公务卡 / 3% 专票「三流合一」 · 离线本地自检脚本**

[![Last Verified](https://img.shields.io/badge/Last%20Verified-2026--12--16-0f766e?style=flat-square)](#)
[![Language](https://img.shields.io/badge/Docs-中文%20%7C%20English-1d4ed8?style=flat-square)](./README.en.md)
[![Offline Script](https://img.shields.io/badge/Local%20Checker-Zero%20Network%20Python-059669?style=flat-square)](./scripts/check_session_json.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-475569?style=flat-square)](./LICENSE)

[简体中文主手册](./README.md) · [English Full Guide](./README.en.md) · [离线自检脚本](./scripts/check_session_json.py) · [可下载模板](./templates/)

</div>

---

> **30 秒核心结论（TL;DR）**
> 1. **第三方代充不是零风险，也不存在“100% 绝对安全 / 永不封号”**；凡是敢口头承诺“绝对不封号、封号无条件包赔”或远低于官方汇率的渠道，请直接绕开。
> 2. **“免密码”不等于“零凭证”**：不交账号密码和邮箱密码是底线，但原号免密开通通常需要一次性临时 Session JSON。提交前必须用离线工具自检且**绝不入库/绝不发公开群**，确认到账后 **30 秒内务必在 `Settings → Security` 点击「退出所有设备」** 撤销旧会话（不会取消已生效会员）。
> 3. **能官方直付优先官方直付**：如果你持有可用的海外信用卡或美区 Apple ID，且**不需要国内企业/高校报销发票**，官方直付永远是最干净的选择；需要无外币卡通道或国内数电普票（0 加点）/ 3% 专票时，再按本手册核验下单。

---

## 仓库内容总览 / Repository Map

| 模块 | 文件路径 | 解决什么具体问题 |
|---|---|---|
| **总览与 8 张高清图解** | [`README.md`](./README.md) / [`README.en.md`](./README.en.md) | 一页看懂 5 大渠道成本、红黑榜、Session 防线、选档树、报销净成本与降智恢复 |
| **专题 1：Session 安全与撤销** | [`guides/01-session-security-and-revoke.md`](./guides/01-session-security-and-revoke.md) | 拆解 `/api/auth/session` JSON 脱敏字段、4 条防骗红线、30 秒撤销全步骤 |
| **专题 2：到账验收与排障树** | [`guides/02-verify-and-troubleshoot.md`](./guides/02-verify-and-troubleshoot.md) | 30 秒三处核验真到账、开通仍显示 Free 排查、付款被拒与 IP 降智 5 步恢复 |
| **专题 3：退款与售后留证边界** | [`guides/03-refund-and-dispute-evidence.md`](./guides/03-refund-and-dispute-evidence.md) | 4 类退款场景判定标准、退款时限、脱敏留证包怎么留 |
| **专题 4：国内开票与报销合规** | [`guides/04-china-invoice-reimbursement.md`](./guides/04-china-invoice-reimbursement.md) | 个人数电普票 0 加点、高校科研公务卡、企业 5 席起 3% 专票「三流合一」避退单 |
| **离线 Python 自检工具** | [`scripts/check_session_json.py`](./scripts/check_session_json.py) | **纯本机零联网运行**：自动校验 Session JSON 完整性、过期时间、是否已有订阅冲突并脱敏输出 |
| **拿来即用的模板包** | [`templates/`](./templates/) | 买前核验与留证记录单、高校/企业采购情况说明与验收单、Excel CSV 渠道成本测算表 |

---

## 一、下单前先选对渠道：5 类路径红黑榜与真实成本

很多用户踩坑不是因为“没砍价”，而是**一开始就选错了渠道类型**。官方 ChatGPT Plus 定价为 **$20/月**，Pro 为 **$100 / $200 / $500 / 月**。先看渠道类型红黑榜，再算包含卡费、汇损、余额沉淀和报销抵扣在内的真实账本：

![ChatGPT 代充渠道风险总览：正规原号 vs 共享号 / 黑卡](./assets/01-recharge-channels-risk-matrix.png)

![2026 ChatGPT Plus 五大购买渠道真实成本与隐性坑点全景表](./assets/02-plus-5channels-real-cost.png)

### 一分钟买前决策树（Mermaid）

```mermaid
flowchart TD
    A["准备开通 ChatGPT Plus / Pro / Codex"] --> B{"有可用海外信用卡 / 美区 Apple ID？"}
    B -- "是，且不需要国内报销发票" --> C["✅ 优先官方直付 chatgpt.com / App Store"]
    B -- "否，或需要国内普票/3%专票报销" --> D{"对方是否要求交账号密码 / 卖极低价共享号？"}
    D -- "是" --> E["❌ 立即停止：共享拼车/黑卡高发封号与数据泄露"]
    D -- "否（给本人独立原号按月开通）" --> F{"能否接受提交一次性临时 Session JSON？"}
    F -- "不能接受" --> G["转走海外银行卡 / 亲友代付 / 礼品卡自充路径"]
    F -- "能接受" --> H["先核对唯一域名 + 退款边界 + 开票通道（付款前确认）"]
    H --> I["开通后 30 秒官方三处验收 → 立即点击「退出所有设备」"]
```

> 可直接下载并用 Excel 打开自定义测算：[渠道真实成本与报销净支出对比表 (`templates/03-channel-cost-comparison.csv`)](./templates/03-channel-cost-comparison.csv)

---

## 二、选档不花冤枉钱：5 道自测题锁定 Plus / Pro 100 / 200 / 500

升级前务必按真实卡脖子瓶颈逐级选择，避免买了高档位用不满，或者买低档位每周撞限耽误开发交付：

![不花冤枉钱：5 道自测题精准锁定 Plus / Pro 100 / 200 / 500](./assets/05-pro-5question-decision-tree.png)

| 场景 | 建议档位 | 避坑红线 |
|---|---|---|
| 日常写作、翻译、查资料、轻度脚本 | **Plus（$20/月）** | 没频繁撞 5 小时冷却窗口前，不必盲目升级 Pro |
| 每天半天以上 Codex / 大仓库代码重构 | **Pro 100（部分站称 5x / 10x）** | 核清商家商品名与官方档位对照，最终以官方账号页权益为准 |
| 重度高频 Codex + Ultrafast 加速 | **Pro 200（部分站称 20x）** | Ultrafast 消耗速度远高于 Standard，日常简单问答切勿常开 |
| 企业/科研团队 5 人以上集中采购 | **走对公签约 + 3% 专票** | 严禁个人私账直接付款再找单位事后补抬头（99% 财务退单） |

---

## 三、讲透行业大实话：「免密码 ≠ 零凭证」与三道安全防线

市面上几乎所有“免密码原号代充”，虽然**不需要你的账号密码、邮箱密码和 2FA 验证码**，但在当前通道下需要用户配合提供有时效的临时 Session JSON（来自官方端点 `https://chatgpt.com/api/auth/session`）。

**不要听信“什么都不用给就能原号直充”的模糊话术，也不要把临时 Session 随便粘贴到公开群聊或订单备注里。** 正确的操作必须守住三道防线：

![ChatGPT Session JSON / Access Token 三步获取图解与字段解析](./assets/03-session-json-3steps.png)

![提交前本地零上传自检 + 开通后一键撤销旧会话全流程](./assets/04-session-security-revoke.png)

### 本机零联网自检脚本（推荐开发者直接运行）

在把 Session JSON 交给任何核单通道之前，可以用本仓库附带的纯离线 Python 脚本 [`scripts/check_session_json.py`](./scripts/check_session_json.py) 在**本机断网状态**下校验完整性、检查是否过期以及是否已有未到期订阅（脚本绝不联网、不落盘、自动脱敏 token）：

```bash
# 方式 1：读取本地临时文件自检（检完建议 rm 删除该临时文件）
python3 scripts/check_session_json.py /path/to/session.json

# 方式 2：macOS 直接从剪贴板管道离线自检（不落磁盘）
pbpaste | python3 scripts/check_session_json.py
```

输出示例（所有敏感信息自动脱敏）：
```text
=== ChatGPT Session JSON 离线安全自检报告（零联网） ===
[OK] JSON 结构完整（未缺少首尾花括号）
[OK] 目标账号邮箱（脱敏）：y***e@example.com
[OK] 凭证过期时间：2026-12-20T08:00:00Z（剩余约 12.8 天，仍在有效期内）
[OK] 当前订阅状态：free（无现有 App Store / 网页有效订阅冲突）
[WARN] 安全提醒：accessToken 属于敏感临时凭证，请勿粘贴到公开群聊或订单备注；
       确认订阅到账后，请务必在 30 秒内前往 Settings -> Security 点击「Log out of all devices」。
```

> 完整字段拆解、4 条防骗红线与 30 秒撤销步骤，详见专题手册：[`guides/01-session-security-and-revoke.md`](./guides/01-session-security-and-revoke.md)

---

## 四、开通后 30 秒三处核验 + 降智 / 验证循环 5 步恢复

**千万不要只看对方发来的“已开通”截图就结束！** 开通完成后，立刻在自己常用浏览器按顺序做完这 3 件事：

1. **第 1 处（10 秒）**：强制刷新 `chatgpt.com`（Mac `Cmd+Shift+R` / Win `Ctrl+F5`），确认左下角邮箱与下单一致 → 进入 `Settings → Subscription`，核对付费计划标签与完整 1 个月到期日。
2. **第 2 处（10 秒）**：新建空白对话，切换顶部付费模型并实际发出 1 条测试消息，确认无升级弹窗拦截。
3. **第 3 处（10 秒）**：核对无误后，进入 `Settings → Security` → 点击 **`Log out of all devices`（退出所有设备）**，再用自己的密码或 OAuth 重新登录（*退出所有设备只作废旧会话，不会取消已生效会员*）。

如果后续使用中遇到 **模型变笨（降智）/ 频繁 Cloudflare 质询 / 无法加载付款表单**，不要盲目重买账号，按以下 5 步恢复路线排查：

![遇到 ChatGPT 降智 / 验证循环？30 秒免费自检 + 5 步恢复路线图](./assets/08-ip-check-5step-recovery.png)

> 详细排查树（含“网页显示 Plus 但手机 App 仍显示 Free”“`payment was not approved`”等高频报错），见 [`guides/02-verify-and-troubleshoot.md`](./guides/02-verify-and-troubleshoot.md)

---

## 五、可报销用户必看：为什么「标价低但无票」反而更贵？

对于职场研发、高校硕博课题组与企业采购而言，**能否合规入账报销**往往直接决定了个人实际自付成本。OpenAI 官方英文 Receipt 没有国内纳税人识别号和税务监制章，大多数国内财务系统会直接退单：

![为什么「标价低但无票」反而更贵？可报销用户净成本对比图](./assets/06-plus-invoice-net-cost.png)

![高校科研经费报销：3 条合规路径 vs 2 个退单红线](./assets/07-academic-reimbursement-paths.png)

### 财务不退单的 3 条铁律
1. **先核通道，再付款**：需要开单位/学校抬头时，付款前必须确认走公务卡、对公转账还是个人抬头通道；个人私账直接付款无法事后强行改开单位抬头。
2. **核清三流合一要素**：企业采购满 5 席需开 **3% 增值税专用发票**时，确保「合同主体 / 对公打款账户 / 发票抬头」三者一致。
3. **备齐内部审批材料**：可直接使用本仓库提供的 [`templates/02-enterprise-procurement-acceptance.md`](./templates/02-enterprise-procurement-acceptance.md) 采购情况说明与验收单模板。

> 完整国内普票 / 公务卡 / 3% 专票核对清单，见 [`guides/04-china-invoice-reimbursement.md`](./guides/04-china-invoice-reimbursement.md)

---

## 六、退款与售后边界：4 种场景怎么判、提前留哪 4 项证据

```mermaid
flowchart LR
    S["遇到未到账 / 异常"] --> Q1{"是否先在原站 /order 核对过状态？"}
    Q1 -- "已扣款未交付 / 开通失败" --> R1["✅ 核实流水后补开或全额原路退回（1-24h / 对公 1-3 工作日）"]
    Q1 -- "充错档位 / 交付与订单不符" --> R2["✅ 核验订阅页脱敏截图后免费补正或全额退"]
    Q1 -- "有效期内非违规异常掉档" --> R3["🔍 凭原订单号与官方截图核查，交付侧问题按条款补开或按比例退"]
    Q1 -- "已生效后改变主意 / 自身账号违规风控" --> R4["⚠️ 协助排查与给官方申诉路径，不承诺无理由退款或包赔"]
```

- 下单时请直接复制填写：[`templates/01-order-evidence-log.md`](./templates/01-order-evidence-log.md)（只留订单号、支付尾号、脱敏对比图；**绝不记录账号密码与查单密码明文**）。
- 完整 4 类售后边界与红字冲销说明，见 [`guides/03-refund-and-dispute-evidence.md`](./guides/03-refund-and-dispute-evidence.md)。

---

## 七、透明披露与延伸参考 / Disclosure & Related Repositories

> **独立第三方声明（Transparency Disclosure）**：本开源手册由独立第三方 AI 订阅与国内合规开票服务站 [PayForGPT](https://payforgpt.com) 交付与风控核验组基于真实核单与排障案例整理维护。PayForGPT 与 OpenAI、Google、Anthropic、xAI **均无任何官方隶属、代理或授权关系**。官方政策与定价始终以 [OpenAI Terms of Use](https://openai.com/policies/terms-of-use/) 与 [chatgpt.com/pricing](https://chatgpt.com/pricing) 为准。

### 站内对应权威边界页与免费在线自检工具
- **信任与售后中心**：[安全全景 (`/trust/safe`)](https://payforgpt.com/trust/safe) · [Session 边界与撤销 (`/trust/session`)](https://payforgpt.com/trust/session) · [退款受理标准 (`/trust/refund`)](https://payforgpt.com/trust/refund) · [30 秒到账核验 (`/trust/verify`)](https://payforgpt.com/trust/verify)
- **开票与企业采购**：[国内普票 0 加点与报销中心 (`/invoices`)](https://payforgpt.com/invoices) · [企业采购与 3% 专票 (`/qiye-caigou`)](https://payforgpt.com/qiye-caigou)
- **免费在线自检工具（浏览器本地运行）**：[Session 本地自检 (`/tools/session-inspector`)](https://payforgpt.com/tools/session-inspector) · [降智与 PoW 检测 (`/tools/jiangzhi-check`)](https://payforgpt.com/tools/jiangzhi-check) · [订阅成本测算器 (`/tools/subscription-cost-calculator`)](https://payforgpt.com/tools/subscription-cost-calculator) · [实时价格对照 (`/price`)](https://payforgpt.com/price)

### 2026-12 口径更新与延伸入口

> **2026-12 开票口径更新**：国内合规企业主体开具的增值税专用发票已统一为 **3% 小规模/小微企业增值税专用发票**（1–4 席数电普票 0 加点当天开；5 席起或企业/高校对公支持 3% 专票、对公转账与盖章合同），旧版“6% 专票”表述已停用。开票与企业采购请付款前加专线微信 `siuserxiaowei`（小伟）核对抬头与付款方式（普通个人订单核单与售后维持客服微信 `TokenBuddy`）。

- 开通前核对服务边界、临时 Session 处理方式与售后规则：[PayForGPT 信任与安全说明](https://payforgpt.com/trust)
- Codex 额度、Plus / Pro 5x / Pro 20x 档位怎么选：[Codex 充值与档位说明](https://payforgpt.com/codex)

### 相关开源项目矩阵
- [`siuserxiaowei/ai-subscription-codex-invoice-handbook`](https://github.com/siuserxiaowei/ai-subscription-codex-invoice-handbook) — 2026 AI 订阅档位、Codex CLI 配置模板、国内专票与港澳台付款排障手册
- [`siuserxiaowei/payforgpt-env-pow-checker`](https://github.com/siuserxiaowei/payforgpt-env-pow-checker) — 浏览器插件：ChatGPT 网络环境与 PoW 降智状态本地检测
- [`siuserxiaowei/payforgpt-ai-sub-reimburse`](https://github.com/siuserxiaowei/payforgpt-ai-sub-reimburse) — 浏览器插件：AI 订阅账单整理与报销辅助工具
- [`siuserxiaowei/payforgpt-ai-clean-copy`](https://github.com/siuserxiaowei/payforgpt-ai-clean-copy) — 浏览器插件：AI 对话干净复制与 Markdown 整理工具

---

## 🔐 账号底层归属核验：远离一次性接码号，绑定本人可控实体 SIM

即使订阅付款渠道合规、Session 也已及时撤销，如果账号底层绑定的手机号来自**公共接码平台或他人代收号**，依然会在触发二次风控验证或账号找回时失去控制权。下单或自建主力账号前建议一并核对：

- [AI 平台注册海外实体卡选型与临时接码号 4 步安全换绑清单](https://getgiffgaff.com/guides/ai-sim-card-choice/) — 对比一次性接码号与本人独立实体卡的风控差异，并附已有接码号的安全换绑排查步骤。
- [giffgaff 6 个自然月保号日历 `.ics` 零登录生成器](https://getgiffgaff.com/tools/keep-number-reminder/) — 纯本地生成 180 天（约 6 个自然月）保号提醒日程文件，避免长期只收验证码忘记触发计费动作而导致停号。

---

## 🏢 Enterprise & Cross-Border Team Physical SIM Verification + China Digital VAT Fapiao（`数电普票 / 专票`）

当研发团队、高校课题组或跨境出海企业为 **5 名以上成员**配置独立 ChatGPT / Codex / Claude Code 席位、海外云平台或美港跨境银行账户时，除了订阅本身的发票合规，**底层验证号码的独立归属台账与通信采购报销闭环**同样是内审重点（严禁多人混用同一张接码卡或员工离职带走主验证号）：

| 企业 / 跨境研发高频场景 | 核查要点与财务合规边界 | 配套指南与零登录工具入口 |
|---|---|---|
| **团队一人一卡独立号源与交接台账** | 按席位分配未激活全新海外实体 SIM（英国 `+44` / 美国 `+1` / 香港 `+852`），建立「卡号 ICCID ↔ 绑定账号 ↔ 6 个月保号责任人」台账，离职交接无需换绑全部 AI 与代码托管账号 | [企业与跨境团队海外实体 SIM 批量采购与独立号源方案 (`/enterprise/`)](https://getgiffgaff.com/enterprise/) |
| **海外通信卡国内数电普票 / 专票报销** | 支持国内企业对公转账、高校科研公务卡与单位抬头**数电普票 / 增值税专票**，满足「订单明细 · 支付流水 · 发票抬头」三流合一入账核对 | [海外手机卡国内数电普票 / 专票说明与对公/公务卡报销核对 (`/invoices/`)](https://getgiffgaff.com/invoices/) |
| **华美银行（East West Bank）与美股/美元账户 `+1` 收码边界** | 区分 VoIP 虚拟号（Google Voice 等常被美资银行与券商短信网关拦截）与原生美国运营商实体 `+1` SIM 在开户 OTP、电汇二次核验与长期漫游收码中的实测边界 | [2026 华美银行与美股/跨境账户美国 `+1` 实体卡收码边界指南](https://getgiffgaff.com/guides/east-west-bank-us-stock-sim-card-2026/) |
| **11 款免登录海外 SIM & eSIM 纯前端工具箱（英文版）** | 含 9 地区国行/外版机型 eSIM 兼容性速查、英国 BS 7666 邮编校验、`+44` E.164 号码格式化、APN 生成器、漫游资费测算与 180 天 `.ics` 保号提醒（零登录、零上传） | [11 Free No-Login Overseas SIM & eSIM Browser Tools (`/en/tools/`)](https://getgiffgaff.com/en/tools/) |
