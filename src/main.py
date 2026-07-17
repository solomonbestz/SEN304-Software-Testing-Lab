
from src.transaction_system import process_transfer, generate_receipt


if __name__ == "__main__":

    balance = 50000
    amount = 10000

    try:
        result = process_transfer(balance, amount)

        print(f"Balance: {result}")

        print(generate_receipt("ACC001", amount))

    except ValueError as error:
        print(f"Transaction failed: {error}")
    except Exception as error:
        print(f"An unexpected error occurred: {error}")