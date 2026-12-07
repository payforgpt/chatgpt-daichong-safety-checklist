#!/usr/bin/env python3
"""Offline ChatGPT Session JSON local inspector (Zero Network, Read-Only).

Helps users verify the structural integrity, expiration timestamp, redacted
email, and existing subscription conflict of a temporary Session JSON locally
before any third-party onboarding step.

Security guarantees:
- Standard library only; makes ZERO network requests.
- Never prints raw accessToken or full email addresses.
- Never writes credentials to disk.
"""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def mask_email(email: str) -> str:
    if "@" not in email:
        return "***"
    local, domain = email.split("@", 1)
    if len(local) <= 2:
        masked_local = local[0] + "*" if local else "*"
    else:
        masked_local = f"{local[0]}***{local[-1]}"
    return f"{masked_local}@{domain}"


def parse_iso_utc(raw: str) -> datetime | None:
    try:
        normalized = raw.replace("Z", "+00:00")
        dt = datetime.fromisoformat(normalized)
        return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def inspect_payload(raw_text: str) -> int:
    text = raw_text.strip()
    print("=== ChatGPT Session JSON 离线安全自检报告（纯本地 · 零联网） ===")

    if not text:
        print("[FAIL] 输入为空。请先登录 chatgpt.com，再访问 https://chatgpt.com/api/auth/session 复制完整内容。")
        return 1

    if text == "{}":
        print("[FAIL] 返回空对象 {}：说明当前浏览器未登录 ChatGPT，或你打开了无痕/隐私窗口。")
        return 1

    if not (text.startswith("{") and text.endswith("}")):
        print("[FAIL] 缺少首尾花括号：复制可能不完整，请回到页面按 Ctrl+A / Cmd+A 全选后重新复制。")
        return 1

    try:
        data: dict[str, Any] = json.loads(text)
    except json.JSONDecodeError as exc:
        print(f"[FAIL] JSON 解析失败（第 {exc.lineno} 行第 {exc.colno} 列）：请确认没有多复制前后文字或漏字符。")
        return 1

    if not isinstance(data, dict):
        print("[FAIL] JSON 根节点不是对象，请确认来源为 https://chatgpt.com/api/auth/session。")
        return 1

    print("[OK]   JSON 语法与结构完整")

    user = data.get("user") if isinstance(data.get("user"), dict) else {}
    email = user.get("email") if isinstance(user.get("email"), str) else ""
    if email:
        print(f"[OK]   目标账号邮箱（已脱敏）：{mask_email(email)}")
    else:
        print("[WARN] 未检测到 user.email 字段，请确认当前已正常登录目标账号。")

    token = data.get("accessToken")
    has_token = isinstance(token, str) and len(token) > 20
    if has_token:
        print(f"[OK]   检测到临时 accessToken（长度 {len(token)} 字符，脚本已自动屏蔽明文）")
    else:
        print("[FAIL] 缺少有效的 accessToken 字段，无法用于正常会话核验。")

    expires_raw = data.get("expires")
    expired = False
    if isinstance(expires_raw, str):
        dt = parse_iso_utc(expires_raw)
        if dt is None:
            print(f"[WARN] expires 时间格式异常：{expires_raw}")
        else:
            now = datetime.now(timezone.utc)
            delta = dt - now
            hours = delta.total_seconds() / 3600
            if hours <= 0:
                expired = True
                print(f"[FAIL] 临时凭证已过期（expires={expires_raw}），请重新登录 chatgpt.com 后刷新获取。")
            elif hours < 2:
                print(f"[WARN] 临时凭证即将过期（剩余约 {hours:.1f} 小时），建议刷新会话后再操作。")
            else:
                print(f"[OK]   凭证有效期正常（expires={expires_raw}，剩余约 {hours / 24:.1f} 天）")
    else:
        print("[WARN] 未检测到 expires 字段。")

    account = data.get("account") if isinstance(data.get("account"), dict) else {}
    plan_type = account.get("planType") or data.get("planType")
    if isinstance(plan_type, str) and plan_type:
        if plan_type.lower() == "free":
            print("[OK]   当前套餐状态：free（无冲突中的有效订阅）")
        else:
            print(f"[WARN] 当前账号已存在订阅档位：{plan_type}。下单前请先核对是否处于有效周期或 App Store 内购冲突，避免重复扣费！")
    else:
        print("[INFO] 未在 JSON 顶层发现 planType 字段，请在 chatgpt.com -> Settings -> Subscription 手动确认当前档位。")

    print("\n--- 安全红线提醒 ---")
    print("1. 临时 Session JSON 依然属于敏感会话凭证（免密码 != 零凭证），绝不要发到公开群聊、论坛或订单备注。")
    print("2. 正规渠道绝不会同时索要你的 ChatGPT 密码、邮箱密码或 2FA 验证码。")
    print("3. 确认会员到账后，请务必在 30 秒内打开 Settings -> Security 点击「Log out of all devices」立即撤销旧会话。")

    return 0 if (has_token and not expired) else 2


def main() -> int:
    if len(sys.argv) > 1:
        if sys.argv[1] in ("-h", "--help"):
            print("Usage: python3 scripts/check_session_json.py [session.json]\n"
                  "Reads a ChatGPT /api/auth/session JSON file or stdin completely offline.")
            return 0
        raw = Path(sys.argv[1]).read_text(encoding="utf-8")
    else:
        if sys.stdin.isatty():
            print("请传入文件路径或通过管道输入，例如：\n"
                  "  python3 scripts/check_session_json.py /path/to/session.json\n"
                  "  pbpaste | python3 scripts/check_session_json.py")
            return 1
        raw = sys.stdin.read()
    return inspect_payload(raw)


if __name__ == "__main__":
    raise SystemExit(main())
