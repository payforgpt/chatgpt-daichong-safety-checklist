# 专题 2：30 秒到账三处核验 + 付款报错 / 仍显示 Free / 降智完整排障树

> 返回总览：[`README.md`](../README.md) ｜ 对应在线权威页：[`payforgpt.com/trust/verify`](https://payforgpt.com/trust/verify)

---

## 一、30 秒官方三处验收（不要只看口头通知或对方截图）

| 耗时 | 检查位置 | 合格标准 | 异常时做什么 |
|---|---|---|---|
| **前 10 秒** | 强刷新 `chatgpt.com`（`Cmd+Shift+R` / `Ctrl+F5`）→ 左下角账号 → `Settings → Subscription` | 邮箱与下单目标完全一致；计划标签为对应 Plus / Pro，且显示完整 1 个月周期到期日 | 先检查是否登错 Google/Apple 一键登录号，切勿立刻重复下单 |
| **中 10 秒** | 新建空白对话 → 顶部模型下拉菜单 | 可选中对应付费模型并正常发出 1 条实测对话，无升级拦截弹窗 | 如网页正常、手机 App 仍显示 Free，把 App 退出重登即可同步 |
| **后 10 秒** | 核对 Workspace（Personal / Team）→ `Settings → Security` | 确认工作区正确后，点击 **`Log out of all devices`** 撤销临时会话并重新登录 | 保留验收前后脱敏截图归档 |

---

## 二、4 类高频报错快速排障树

### 场景 A：开通后仍显示 Free（最常见假性未到账）
1. **核对登录方式**：90% 的“没到账”是因为下单提交的是邮箱+密码账号，但验收时点了 `Continue with Google` 进了另一个空号；
2. **核对多工作区**：如果账号同时加入过 Team/Business 工作区，点左下角头像确认当前处于正确的 Workspace；
3. **跨端缓存延迟**：iOS/Android 客户端经常延迟同步，优先以电脑网页端 `chatgpt.com` 为准，App 端彻底退出账号再重新登录；
4. **仍未生效**：截屏 `Settings → Subscription`（脱敏隐私）+ 原站订单号提交核单，详见 [`payforgpt.com/help/chatgpt-paid-still-free-restore`](https://payforgpt.com/help/chatgpt-paid-still-free-restore)。

### 场景 B：官网自付报 `Payment was not approved` / `无法加载付款表单。请重试。`
1. **原因定位**：通常由发卡行风控（国内双币卡常被 Stripe 拦截）、账单地址与出口 IP 跨区不一致、或节点机房 IP 被风控导致；
2. **排查顺序**：先确认出口 IP 归属与账单国家一致 → 更换干净浏览器无痕模式重试 1 次（切忌短时间连续狂点触发银行锁卡）→ 若仍拒付，换支持的美区 Apple 礼品卡内购或合规第三方通道。

### 场景 C：ChatGPT 突然变笨（降智）、失去联网/推理或无限 Cloudflare 验证循环

![遇到 ChatGPT 降智 / 验证循环？30 秒免费自检 + 5 步恢复路线图](../assets/08-ip-check-5step-recovery.png)

按图中 5 步依次恢复：
1. **切独享干净出口**：停用共享机房脏 IP 与频繁切换国家；
2. **清理站点缓存**：清除 `chatgpt.com` 的 Cookie / LocalStorage，临时关闭冲突浏览器扩展；
3. **核验 DNS / 分流**：确保 `chatgpt.com`、`oaistatic.com`、`auth0.com` 走同一条稳定分流规则；
4. **干净 Profile 复测**：用全新无插件浏览器配置文件重新登录，测试联网与深度思考；
5. **排查额度见底**：在 Codex CLI 运行 `/status` 或网页端查看是否触发 5 小时/周滚动限额，不要把“用满冷却”误判为封号。

### 场景 D：如何判断是否该从 Plus 升级到 Pro 100 / 200 / 500？

![不花冤枉钱：5 道自测题精准锁定 Plus / Pro 100 / 200 / 500](../assets/05-pro-5question-decision-tree.png)

> 免费在线自检工具：[`/ip`](https://payforgpt.com/ip)（IP/ASN 检测） · [`/tools/jiangzhi-check`](https://payforgpt.com/tools/jiangzhi-check)（降智与 PoW 自检） · [`/tools/codex-pro-roi-calculator`](https://payforgpt.com/tools/codex-pro-roi-calculator)（Pro 升级回本测算）
