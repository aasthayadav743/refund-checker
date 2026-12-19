#!/usr/bin/env python3
"""Chai Corner Cafe - Refund Decision Tool (per SOP)."""

from dataclasses import dataclass


@dataclass
class RefundRequest:
    days_since_purchase: int
    has_bill: bool
    is_opened: bool
    amount: float
    payment_method: str  # "cash" or "upi"


def decide_refund(req: RefundRequest) -> tuple[str, str]:
    """Return (decision, message) based on SOP rules."""
    if req.days_since_purchase > 7:
        return "Reject", "Refund not allowed: purchase is more than 7 days old."
    if not req.has_bill:
        return "Reject", "Refund not allowed: customer must show the bill."
    if req.is_opened:
        return "Reject", "Refund not allowed: opened food/drink is not refundable."

    method = req.payment_method.strip().lower()
    if method not in {"cash", "upi"}:
        return "Reject", "Refund not allowed: payment method must be cash or UPI."

    if req.amount > 500:
        return "Ask manager", (
            f"Rules 1-3 passed but amount is above Rs 500. "
            f"Manager approval required. If approved, refund via {method.upper()}."
        )

    return "Approve", f"Refund approved. Pay back via {method.upper()} (same as original payment)."


def _prompt_bool(prompt: str) -> bool:
    while True:
        val = input(prompt).strip().lower()
        if val in {"y", "yes"}:
            return True
        if val in {"n", "no"}:
            return False
        print("Please enter y or n.")


def _prompt_int(prompt: str) -> int:
    while True:
        val = input(prompt).strip()
        try:
            n = int(val)
            if n < 0:
                raise ValueError
            return n
        except ValueError:
            print("Please enter a non-negative whole number.")


def _prompt_float(prompt: str) -> float:
    while True:
        val = input(prompt).strip().replace(",", "")
        try:
            n = float(val)
            if n < 0:
                raise ValueError
            return n
        except ValueError:
            print("Please enter a non-negative amount.")


def _prompt_payment(prompt: str) -> str:
    while True:
        val = input(prompt).strip().lower()
        if val in {"cash", "upi"}:
            return val
        print("Please enter 'cash' or 'upi'.")


def main() -> None:
    print("Chai Corner Cafe - Refund Decision Tool")
    print("-" * 40)
    req = RefundRequest(
        days_since_purchase=_prompt_int("Days since purchase: "),
        has_bill=_prompt_bool("Customer has bill? (y/n): "),
        is_opened=_prompt_bool("Item opened? (y/n): "),
        amount=_prompt_float("Refund amount (Rs): "),
        payment_method=_prompt_payment("Original payment method (cash/upi): "),
    )
    decision, message = decide_refund(req)
    print()
    print(f"Decision: {decision}")
    print(message)


if __name__ == "__main__":
    main()
