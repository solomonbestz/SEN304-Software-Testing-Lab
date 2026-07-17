"""
SEN 304 Software Testing and Quality Assurance
Transaction Processing System

This file intentionally contains bugs for debugging practice.
"""


def calculate_fee(amount: int) -> int:
    """
    Calculates transaction fee.

    Fee rules:
    - Below ₦10,000  -> ₦50
    - ₦10,000-₦100,000 -> ₦100
    - Above ₦100,000 -> ₦200
    """

    # Fix 1: Logical error
    if amount < 10_000:
        return 50

    elif amount <= 100_000:
        return 100

    else:
        return 200


def validate_amount(amount: int) -> bool:
    """
    Checks if transaction amount is valid.
    """

    # Fix 2: Logical error
    if amount <= 0:
        return False

    return True


def process_transfer(balance: int, amount: int) -> int:
    """
    Processes money transfer.
    """

    if not validate_amount(amount):
        raise ValueError("Invalid transaction amount")

    if amount > balance:
        return "Insufficient funds"


    # FIX 3: Runtime error Fix
    fee = calculate_fee(amount)


    new_balance = balance - amount - fee

    return new_balance


def generate_receipt(account: str, amount: int):
    """
    Generates transaction receipt.
    """

    # BUG 4: Syntax error will be introduced during debugging
    receipt = (
        f"Account: {account}\n"
        f"Amount: ₦{amount}\n"
        f"Status: Successful"
    )

    return receipt

