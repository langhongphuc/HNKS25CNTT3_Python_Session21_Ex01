import logging
import os

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class InvalidAmountError(Exception):
    """Raised when transaction amount is less than or equal to zero."""


class InsufficientBalanceError(Exception):
    """Raised when balance is insufficient."""


class Wallet:
    """Represent a MoMo wallet."""

    def __init__(self):
        """Initialize wallet with zero balance."""
        self.balance = 0

    def deposit(self, amount):
        if amount <= 0:
            logging.error("InvalidAmountError: Attempted to process %s VND.", amount)
            raise InvalidAmountError

        self.balance += amount

        logging.info("Deposit successful: +%s VND. Current Balance: %s", amount, self.balance)

    def transfer(self, phone, amount):
        if amount <= 0:
            logging.error("InvalidAmountError: Attempted to process %s VND.", amount)
            raise InvalidAmountError

        if amount > self.balance:
            logging.error("InsufficientBalanceError: Attempted to transfer %s VND with balance %s VND.", amount, self.balance)
            raise InsufficientBalanceError

        if amount >= 10_000_000:
            logging.warning("High value transaction detected: %s VND to %s", amount, phone)

        self.balance -= amount

        logging.info("Transfer successful: -%s VND to %s. Current Balance: %s", amount, phone, self.balance)

    def get_balance(self):
        return self.balance


def display_menu():
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem lịch sử hệ thống")
    print("4. Xem số dư tài khoản")
    print("5. Thoát chương trình")
    print("====================================")


def validate_phone(phone):
    return phone.isdigit() and len(phone) == 10


def deposit_money(wallet):
    print("\n--- NẠP TIỀN VÀO VÍ ---")

    while True:
        try:
            amount = int(input("Nhập số tiền cần nạp: ").strip())

            wallet.deposit(amount)

            print(f"\nNạp tiền thành công: +{amount:,} VND")

            print(f"Số dư hiện tại: {wallet.get_balance():,} VND")
            break

        except ValueError:
            logging.error("ValueError: Invalid numeric input for deposit.")

            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")

        except InvalidAmountError:
            print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
            break


def transfer_money(wallet):
    print("\n--- CHUYỂN TIỀN ---")

    phone = input("Nhập số điện thoại người nhận: ").strip()

    if not validate_phone(phone):
        print("Lỗi: Số điện thoại phải gồm đúng 10 chữ số.")
        return

    try:
        amount = int(input("Nhập số tiền cần chuyển: ").strip())

        wallet.transfer(phone, amount)

        print(f"\nChuyển tiền thành công tới số điện thoại {phone}.")

        print(f"Số tiền đã chuyển: {amount:,} VND")

        print(f"Số dư còn lại: {wallet.get_balance():,} VND")

    except ValueError:
        logging.error("ValueError: Invalid numeric input for transfer.")

        print("Lỗi: Vui lòng nhập số tiền hợp lệ.")

    except InvalidAmountError:
        print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")

    except InsufficientBalanceError:
        print("\nGiao dịch thất bại: Số dư của bạn không đủ.")
        print(f"Số dư hiện tại: {wallet.get_balance():,} VND")


def read_logs():
    print("\n--- 5 SỰ KIỆN GẦN NHẤT TRONG HỆ THỐNG ---")

    if not os.path.exists("momo_transactions.log"):
        print("Chưa có lịch sử giao dịch nào trong hệ thống.")
        return

    with open(
        "momo_transactions.log",
        "r",
        encoding="utf-8"
    ) as file:
        logs = file.readlines()

    if not logs:
        print("Chưa có lịch sử giao dịch nào trong hệ thống.")
        return

    latest_logs = logs[-5:]

    for index, log in enumerate(latest_logs, start=1):
        print(f"{index}. {log.strip()}")


def show_balance(wallet):
    print("\n--- SỐ DƯ VÍ MOMO ---")
    print(f"Số dư hiện tại: {wallet.get_balance():,} VND")

    logging.info("Balance checked. Current Balance: %s", wallet.get_balance())


def main():
    wallet = Wallet()

    while True:
        display_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                deposit_money(wallet)
            case "2":
                transfer_money(wallet)
            case "3":
                read_logs()
            case "4":
                show_balance(wallet)
            case "5":
                logging.info("System shutdown")
                print("Cảm ơn bạn đã sử dụng dịch vụ.")
                break
            case _:
                print("Lựa chọn không hợp lệ.")

if __name__ == "__main__":
    main()