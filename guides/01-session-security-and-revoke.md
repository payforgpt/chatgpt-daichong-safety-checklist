# 专题 1：免密码 ≠ 零凭证——临时 Session JSON 机制、安全边界与 30 秒撤销全指南

> 返回总览：[`README.md`](../README.md) ｜ 对应在线权威页：[`payforgpt.com/trust/session`](https://payforgpt.com/trust/session)

## 核心结论

- **不需要账号密码 ≠ 什么凭证都不交**：给原号代办订阅时，为避免接触你的登录密码、绑定邮箱密码和 2FA 恢复码，通道通常使用有时效的临时 Session JSON（来自 `https://chatgpt.com/api/auth/session`）。
- **必须守住三道防线**：提交前本地零上传自检 → 确认对方系统不入库保存 → **确认到账后 30 秒内主动点击「退出所有设备」撤销旧会话**。
- **可替代边界**：如果你无法接受提供临时 Session，且不需要国内增值税报销发票，请直接走本人海外信用卡或美区 Apple ID 官方直付。

---

## 一、三步获取与脱敏字段解析

![ChatGPT Session JSON / Access Token 三步获取图解与字段解析](../assets/03-session-json-3steps.png)

### 常见字段含义（为什么它不包含密码）

| JSON 字段 | 实际用途 | 是否包含密码/密保 |
|---|---|---|
| `user.email` | 核对本次开通的目标账号邮箱，防充错号 | 不含密码 |
| `expires` | 该临时会话的自动过期时间（ISO UTC） | 不含密码 |
| `accessToken` | 当前浏览器的临时 JWT 会话令牌（有时效，可随时吊销） | **敏感临时凭证**，不可公开传播，但无法修改你的邮箱密码或 2FA |
| `account.planType` | 核对账号当前是否为 `free`，提前拦截已有 Apple 内购/Team 订阅冲突 | 不含密码 |

### 常见获取报错速查

| 浏览器显示结果 | 真实原因 | 10 秒解决 |
|---|---|---|
| `{}`（一对空花括号） | 当前浏览器未登录 ChatGPT，或在无痕窗口访问 | 切回已登录 `chatgpt.com` 的普通标签页再打开端点 |
| `403 Forbidden` / Cloudflare 拦截 | 当前出口 IP 污染或触发质询 | 切稳定支持区节点，刷新 `chatgpt.com` 能正常对话后再获取 |
| 复制后校验报 JSON 语法错误 | 鼠标拖动漏掉了开头 `{` 或结尾 `}` | 在页面直接按 `Ctrl+A` / `Cmd+A` 全选复制，再用本仓 [`scripts/check_session_json.py`](../scripts/check_session_json.py) 离线验证 |

---

## 二、三道安全防线：提交前 → 开通中 → 开通后

![提交前本地零上传自检 + 开通后一键撤销旧会话全流程](../assets/04-session-security-revoke.png)

### 防线 1：提交前离线本地自检（零联网）

```bash
# macOS 直接读取剪贴板，不落地保存文件
pbpaste | python3 scripts/check_session_json.py
```

或使用纯前端浏览器本地工具（不上传服务器）：[`payforgpt.com/tools/session-inspector`](https://payforgpt.com/tools/session-inspector)

### 防线 2：核验 4 条绝对红线（遇到任意一条立即停止）

1. 对方不是从官网核验页（`/verify`）或登录后工作台展示的官方唯一入口联系你；
2. 对方以“风控验证”为由索取你的 **ChatGPT 密码、邮箱密码、短信验证码或 2FA 动态码**；
3. 对方要求你在**网站公开页面、订单备注栏或微信群/论坛**粘贴 Session JSON；
4. 开通完成后对方以“保修/防掉线”为由**阻止你点击退出所有设备**。

### 防线 3：确认到账后 30 秒内主动撤销旧会话

1. 先按 [`guides/02-verify-and-troubleshoot.md`](./02-verify-and-troubleshoot.md) 确认会员已经真实到账；
2. 在常用浏览器打开 `chatgpt.com` → **`Settings`（设置）→ `Security`（安全）**；
3. 点击 **`Log out of all devices`（退出所有设备）**；
4. 页面跳转回登录页后，用你自己的邮箱密码或 OAuth 重新登录即可（顺手开启 MFA 两步验证，并清空系统剪贴板）。

> **高频疑问：点击「退出所有设备」会把刚开通的 Plus / Pro 退掉吗？**
> **不会。**「退出所有设备」只作废旧的登录态会话（OpenAI 官方说明全端生效最长约 30 分钟，且旧 Session 到期也会自动失效），**完全不影响已生效的订阅权益与账单周期**。

---

## 参考官方政策

- [OpenAI Help Center: Enabling Multi-Factor Authentication (MFA)](https://help.openai.com/en/articles/7967234-enabling-multi-factor-authentication-mfa-with-chatgpt)
- [OpenAI Terms of Use](https://openai.com/policies/terms-of-use/)
