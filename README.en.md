# ChatGPT Plus / Pro Third-Party Recharge Safety, Session Boundary & China VAT Invoice Handbook (2026)

[简体中文主手册](./README.md) · [Offline Session Checker (`scripts/check_session_json.py`)](./scripts/check_session_json.py) · [Templates](./templates/)

> **30-Second TL;DR**
> 1. **Official direct billing comes first**: If you have a working international card or US Apple ID and do **not** need a mainland China VAT invoice (普票 / 6% 专票), paying directly on `chatgpt.com` or the App Store is always the cleanest option.
> 2. **No third-party recharge is 100% risk-free**: Avoid shared/pooled accounts, ultra-cheap carded accounts, and any vendor claiming "guaranteed never banned".
> 3. **Passwordless ≠ Zero-credential**: Never share your OpenAI password, email password, or 2FA codes. If a recharge uses a temporary Session JSON, inspect it locally offline first, never paste it in public chats or order notes, verify your subscription in `Settings → Subscription`, and click **`Log out of all devices`** under `Settings → Security` within 30 seconds.

---

## 1. Channel Risk & Real Cost Comparison

![Recharge Channel Risk Matrix](./assets/01-recharge-channels-risk-matrix.png)

![2026 ChatGPT Plus Five Channels Real Cost](./assets/02-plus-5channels-real-cost.png)

| Channel | Typical Cost (Plus) | Account Ownership | Mainland China VAT Invoice | Primary Risk |
|---|---|---|---|---|
| **Official Card Billing** | $20/mo + 1.5–3% FX fee | Your own account | No (English Receipt only) | Stripe decline for CN/HK cards |
| **US App Store Gift Card** | ~$20–21.5 + gift card markup | Your own account | No | Apple ID lock / tainted gift cards |
| **Shared / Carded Accounts** | ¥30–110/mo | Shared / stolen | No | High ban rate & chat privacy leak |
| **Independent Third-Party Recharge** | Transparent RMB rate | Your own independent account | Yes (0-markup 普票 / 6% 专票 for B2B) | Temporary session credential + OpenAI ToS risk |

---

## 2. Temporary Session JSON: Three-Layer Safety Defense

![Session JSON 3-Step Extraction & Redacted Fields](./assets/03-session-json-3steps.png)

![Three-Layer Defense: Local Inspection, Non-Persistence, Immediate Revocation](./assets/04-session-security-revoke.png)

### Run the Offline Zero-Network Session Inspector
Verify JSON syntax, expiration timestamp, and existing subscription conflicts **entirely offline** before submitting anything:

```bash
python3 scripts/check_session_json.py /path/to/session.json
# or on macOS without writing a file to disk:
pbpaste | python3 scripts/check_session_json.py
```

### 30-Second Post-Activation Verification & Revocation
1. Hard refresh `chatgpt.com` (`Cmd+Shift+R` / `Ctrl+F5`) and verify the email address matches your target account.
2. Open **`Settings → Subscription`** and confirm the active plan badge and next billing/expiration date.
3. Open a new chat, select a paid model tier, and send one test prompt.
4. Immediately open **`Settings → Security`** and click **`Log out of all devices`**. Re-login with your own credentials. *(Logging out of all devices invalidates old sessions and does NOT cancel an active subscription.)*

---

## 3. Plan Selection & IP / PoW Degradation Recovery

![5-Question Plan Selection Tree](./assets/05-pro-5question-decision-tree.png)

![IP & PoW Degradation 5-Step Recovery](./assets/08-ip-check-5step-recovery.png)

---

## 4. Mainland China & Cross-Border B2B Invoice Reimbursement

![Invoice Net Cost Comparison](./assets/06-plus-invoice-net-cost.png)

![University & Research Lab 3 Compliant Paths](./assets/07-academic-reimbursement-paths.png)

- **Individual / Employee**: Domestic digital general VAT invoice (数电普票, 0% markup) — verify header and payment channel **before paying**.
- **University / Research Lab**: Public official card (公务卡) or institutional bank transfer with contract + acceptance sheet ([template](./templates/02-enterprise-procurement-acceptance.md)).
- **Enterprise (5+ Pro seats)**: Corporate bank transfer + contract + **6% special VAT invoice (专票)** ensuring matching contract, payer, and invoice entity ("三流合一").

---

## 5. Disclosure & Official References

> Maintained by the independent third-party storefront [PayForGPT](https://payforgpt.com) Delivery & Risk Review Team. PayForGPT is **not** affiliated with, endorsed by, or an authorized reseller of OpenAI, Google, Anthropic, or xAI. Always refer to [OpenAI Terms of Use](https://openai.com/policies/terms-of-use/) and [ChatGPT Pricing](https://chatgpt.com/pricing).

- Trust Center: [Safety Overview](https://payforgpt.com/trust/safe) · [Session Boundary](https://payforgpt.com/trust/session) · [Refund Policy](https://payforgpt.com/trust/refund) · [30-Second Verify](https://payforgpt.com/trust/verify)
- Invoice & Enterprise Procurement: [Domestic VAT Invoice Hub](https://payforgpt.com/invoices) · [B2B 6% Special VAT](https://payforgpt.com/qiye-caigou)
- Sister Open-Source Repos:
  - [`ai-subscription-codex-invoice-handbook`](https://github.com/siuserxiaowei/ai-subscription-codex-invoice-handbook)
  - [`payforgpt-env-pow-checker`](https://github.com/siuserxiaowei/payforgpt-env-pow-checker)
  - [`payforgpt-ai-sub-reimburse`](https://github.com/siuserxiaowei/payforgpt-ai-sub-reimburse)
