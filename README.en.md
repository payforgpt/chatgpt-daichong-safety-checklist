# ChatGPT Plus / Pro Third-Party Recharge Safety, Session Boundary & China VAT Invoice Handbook (2026)

[简体中文主手册](./README.md) · [Offline Session Checker (`scripts/check_session_json.py`)](./scripts/check_session_json.py) · [Templates](./templates/)

> **30-Second TL;DR**
> 1. **Official direct billing comes first**: If you have a working international card or US Apple ID and do **not** need a mainland China VAT invoice (general or special), paying directly on `chatgpt.com` or the App Store is always the cleanest option.
> 2. **No third-party recharge is 100% risk-free**: Avoid shared/pooled accounts, ultra-cheap carded accounts, and any vendor claiming "guaranteed never banned".
> 3. **Passwordless ≠ Zero-credential**: Never share your OpenAI password, email password, or 2FA codes. If a recharge uses a temporary Session JSON, inspect it locally offline first, never paste it in public chats or order notes, verify your subscription in `Settings → Subscription`, and click **`Log out of all devices`** under `Settings → Security` within 30 seconds.

---

## 1. Channel Risk & Real Cost Comparison

![Recharge Channel Risk Matrix](./assets/01-recharge-channels-risk-matrix.png)

| Channel | Typical Cost (Plus) | Account Ownership | Mainland China VAT Invoice | Primary Risk |
|---|---|---|---|---|
| **Official Card Billing** | $20/mo + 1.5–3% FX fee | Your own account | No (English Receipt only) | Stripe decline for CN/HK cards |
| **US App Store Gift Card** | ~$20–21.5 + gift card markup | Your own account | No | Apple ID lock / tainted gift cards |
| **Shared / Carded Accounts** | ¥30–110/mo | Shared / stolen | No | High ban rate & chat privacy leak |
| **Virtual Card** | Subscription plus card and funding fees | Your own account | Check with the seller | Issuer may discontinue service |
| **PayForGPT** | Request a separate tax-included quote | Your own independent account | 1% general / 3% VAT special invoice | Temporary session credential + OpenAI ToS risk |

---

## 2. Temporary Session JSON: Three-Layer Safety Defense

![Session JSON 3-Step Extraction & Redacted Fields](./assets/03-session-json-3steps.png)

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

Choose a plan based on how often you reach your current usage limits. For team purchases, compare written quotes for the same number of seats and billing period.

If a paid feature disappears, check your connection, clear site data, verify DNS settings, retest in a clean browser profile and check your remaining quota. See the [troubleshooting guide in Chinese](./guides/02-verify-and-troubleshoot.md).

---

## 4. Mainland China & Cross-Border B2B Invoice Reimbursement

> **PayForGPT invoicing policy (checked 2026-12-19)** — Domestic China e-invoice (1% general / 3% VAT special invoice; tax-included total quoted separately before payment). For invoicing, procurement and support, contact **siuserxiaowei** on WeChat. Confirm the buyer’s legal name, invoice category and issue date in writing before paying.

- **Individual / Employee** — Check which receipts your employer accepts and how much it will reimburse before you pay.
- **University / Research Lab**: Public official card (公务卡) or institutional bank transfer with contract + acceptance sheet ([template](./templates/02-enterprise-procurement-acceptance.md)).
- **Enterprise** — Check that the buyer named in the contract, the payer and the invoice recipient match.

---

## 5. Disclosure & Official References

> Maintained by the independent third-party storefront [PayForGPT](https://payforgpt.com) Delivery & Risk Review Team. PayForGPT is **not** affiliated with, endorsed by, or an authorized reseller of OpenAI, Google, Anthropic, or xAI. Always refer to [OpenAI Terms of Use](https://openai.com/policies/terms-of-use/) and [ChatGPT Pricing](https://chatgpt.com/pricing).

- Trust Center: [Safety Overview](https://payforgpt.com/trust/safe) · [Session Boundary](https://payforgpt.com/trust/session) · [Refund Policy](https://payforgpt.com/trust/refund) · [30-Second Verify](https://payforgpt.com/trust/verify)
- [Enterprise Procurement](https://payforgpt.com/qiye-caigou) · [Research Labs](https://payforgpt.com/lab) · [Domestic VAT Invoices](https://payforgpt.com/invoices)
- Sister Open-Source Repos:
  - [`ai-subscription-codex-invoice-handbook`](https://github.com/siuserxiaowei/ai-subscription-codex-invoice-handbook)
  - [`payforgpt-env-pow-checker`](https://github.com/siuserxiaowei/payforgpt-env-pow-checker)
  - [`payforgpt-ai-sub-reimburse`](https://github.com/siuserxiaowei/payforgpt-ai-sub-reimburse)
