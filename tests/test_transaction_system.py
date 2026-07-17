"""
SEN 304 Software Testing and Quality Assurance

PyTest Unit Tests
Testing:
- Equivalence Partitioning
- Boundary Value Analysis
- Statement Coverage
- Branch Coverage
- Path Coverage
- Exception Handling
"""


import pytest

from src.transaction_system import (
    calculate_fee,
    validate_amount,
    process_transfer,
    generate_receipt
)



# ===============================
# BLACK BOX TESTING
# Equivalence Partitioning
# ===============================


def test_negative_amount_is_invalid():
    """
    Invalid partition:
    amount < 0
    """

    assert validate_amount(-500) is False



def test_zero_amount_is_invalid():
    """
    Invalid partition:
    amount = 0
    """

    assert validate_amount(0) is False



def test_valid_transaction_amount():
    """
    Valid partition:
    amount > 0
    """

    assert validate_amount(5000) is True



# ===============================
# Boundary Value Analysis
# ===============================


def test_fee_boundary_below_10000():

    assert calculate_fee(9999) == 50



def test_fee_boundary_exactly_10000():

    assert calculate_fee(10000) == 100



def test_fee_boundary_above_10000():

    assert calculate_fee(10001) == 100



def test_fee_boundary_exactly_100000():

    assert calculate_fee(100000) == 100



def test_fee_boundary_above_100000():

    assert calculate_fee(100001) == 200



# ===============================
# UNIT TESTING
# Testing individual functions
# ===============================


def test_successful_transfer():

    result = process_transfer(
        balance=50000,
        amount=10000
    )

    assert result == 39900



def test_insufficient_balance():

    result = process_transfer(
        balance=5000,
        amount=10000
    )

    assert result == "Insufficient funds"



def test_invalid_transaction_exception():

    with pytest.raises(ValueError):

        process_transfer(
            balance=50000,
            amount=-100
        )



# ===============================
# WHITE BOX TESTING
# Branch / Path Coverage
# ===============================


def test_small_transaction_path():

    result = process_transfer(
        balance=20000,
        amount=5000
    )

    assert result == 14950



def test_large_transaction_path():

    result = process_transfer(
        balance=500000,
        amount=200000
    )

    assert result == 299800



# ===============================
# Receipt Testing
# ===============================


def test_receipt_generation():

    receipt = generate_receipt(
        "ACC001",
        5000
    )

    assert "ACC001" in receipt
    assert "5000" in receipt