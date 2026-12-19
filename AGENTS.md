# AGENTS.md

## Project
- **Name:** Chai Corner Cafe — Refund Decision Tool
- **Type:** Python CLI (single-file, standard library only)
- **Entry point:** `refund.py`
- **Source of truth:** `Cafe refund SOP.pdf` (all logic must match the SOP)

## Repository Layout
```text
refund-checker/
├── AGENTS.md            # Agent/project instructions (this file)
├── Cafe refund SOP.pdf  # SOP (authoritative spec)
└── refund.py            # CLI implementation
```

## SOP (Authoritative)

### Purpose
Tell staff when a customer gets a refund.

### Refund Rules
1. A refund is allowed only within **7 days** of purchase.
2. The customer must show the **bill**.
3. Food or drink that has been **opened** gets **no refund**.
4. Refunds above **₹500** need **manager approval**.

### Decision
- If any of rules **1–3** fails: **Reject**.
- If rules **1–3** pass and the amount is above **₹500**: **Ask manager**.
- Otherwise: **Approve**.

### Payment
- Refunds are paid back the **same way** the customer paid (**cash** or **UPI**).

## Implementation Contract (`refund.py`)

### Inputs (CLI prompts)
| Field | Prompt | Expected values |
|---|---|---|
| `days_since_purchase` | `Days since purchase:` | non-negative integer |
| `has_bill` | `Customer has bill? (y/n):` | `y/n` |
| `is_opened` | `Item opened? (y/n):` | `y/n` |
| `amount` | `Refund amount (Rs):` | non-negative number |
| `payment_method` | `Original payment method (cash/upi):` | `cash` or `upi` |

### Output
- Prints `Decision: <Reject|Ask manager|Approve>` and a short reason.
- When approved/manager-approved, refund is issued via the original payment method (cash/UPI).

### Decision Mapping
| Condition | Decision |
|---|---|
| Days since purchase > 7 | Reject (rule 1) |
| No bill | Reject (rule 2) |
| Item opened | Reject (rule 3) |
| Rules 1–3 pass, amount > 500 | Ask manager (rule 4) |
| Rules 1–3 pass, amount <= 500 | Approve |

## Development Guidelines
- Python **3.9+**; no external dependencies.
- Keep the solution as a **single-file** script unless requirements change.
- Preserve SOP parity: any logic change must be reflected against `Cafe refund SOP.pdf`.
- Do not add secrets, credentials, or network calls.
- Keep CLI behavior simple and clear; prefer small, testable functions (e.g., `decide_refund`).

## Run
```bash
python3 refund.py
```

## Manual Verification
Use these cases after any change:
- `3 days, bill=y, opened=n, Rs 200, cash` -> **Approve** (refund via CASH)
- `8 days, bill=y, opened=n, Rs 200, cash` -> **Reject** (rule 1)
- `3 days, bill=n, opened=n, Rs 200, cash` -> **Reject** (rule 2)
- `3 days, bill=y, opened=y, Rs 200, cash` -> **Reject** (rule 3)
- `3 days, bill=y, opened=n, Rs 600, upi` -> **Ask manager** (rule 4, refund via UPI if approved)
- `7 days, bill=y, opened=n, Rs 500, cash` -> **Approve** (boundary: within 7 days, not above 500)
