from accounts import (
    BaseAccount,
    SavingsAccount,
    CreditAccount,
    HybridAccount
)

from gateways import (
    VNPayGateway,
    ViettelMoneyGateway
)

from payment import process_payment

from utils import (
    show_account,
    show_mro,
    choose_account,
    format_money
)

accounts = []
current_account = None


while True:

    print("\n===== VIETCOMBANK DIGIBANK PRO SIMULATOR =====")
    print("1. Mở tài khoản mới")
    print("2. Xem thông tin & MRO")
    print("3. Giao dịch Nạp / Rút tiền")
    print("4. Áp dụng lãi suất")
    print("5. Gộp & So sánh tài khoản")
    print("6. Thanh toán hóa đơn")
    print("7. Thoát")
    print("==============================================")

    choice = input("Chọn chức năng (1-7): ")

    if choice == "1":

        print("\n--- CHỌN LOẠI TÀI KHOẢN ---")
        print("1. Savings Account")
        print("2. Credit Account")
        print("3. Hybrid Account")

        account_type = input(
            "Chọn loại tài khoản (1-3): "
        )

        account_number = input(
            "Nhập số tài khoản 10 chữ số: "
        )

        if not BaseAccount.validate_account_number(
                account_number):

            print(
                "Số tài khoản không hợp lệ!"
            )
            continue

        owner_name = input(
            "Nhập tên chủ tài khoản: "
        )

        try:

            if account_type == "1":

                interest_rate = float(
                    input(
                        "Nhập lãi suất năm: "
                    )
                )

                current_account = SavingsAccount(
                    account_number,
                    owner_name,
                    interest_rate
                )

            elif account_type == "2":

                credit_limit = float(
                    input(
                        "Nhập hạn mức tín dụng: "
                    )
                )

                current_account = CreditAccount(
                    account_number,
                    owner_name,
                    credit_limit
                )

            elif account_type == "3":

                interest_rate = float(
                    input(
                        "Nhập lãi suất năm: "
                    )
                )

                current_account = HybridAccount(
                    account_number,
                    owner_name,
                    interest_rate
                )

            else:
                print("Loại tài khoản không hợp lệ.")
                continue

            accounts.append(
                current_account
            )

            print("\nMở tài khoản thành công!")

            print(
                "Chủ tài khoản:",
                current_account.owner_name
            )

        except Exception as error:
            print(error)

 
    elif choice == "2":

        if current_account is None:

            print(
                "Hệ thống chưa có thông tin tài khoản."
            )

        else:

            show_account(
                current_account
            )

            show_mro(
                current_account
            )

   
    elif choice == "3":

        if current_account is None:

            print(
                "Vui lòng mở tài khoản trước."
            )

            continue

        print("\n1. Nạp tiền")
        print("2. Rút tiền")

        transaction = input(
            "Chọn giao dịch: "
        )

        try:

            amount = float(
                input(
                    "Nhập số tiền: "
                )
            )

            if transaction == "1":

                current_account.deposit(
                    amount
                )

                print(
                    f"Số dư mới: "
                    f"{format_money(current_account.balance)}"
                )

            elif transaction == "2":

                current_account.withdraw(
                    amount
                )

            else:
                print("Lựa chọn không hợp lệ.")

        except Exception as error:
            print(error)

    elif choice == "4":

        if current_account is None:

            print(
                "Vui lòng mở tài khoản."
            )

            continue

        if isinstance(
                current_account,
                (SavingsAccount,
                 HybridAccount)
        ):

            old_balance = (
                current_account.balance
            )

            interest = (
                current_account
                .apply_interest()
            )

            print("\n--- TÍNH LÃI ---")

            print(
                f"Số dư trước: "
                f"{format_money(old_balance)}"
            )

            print(
                f"Lãi nhận được: "
                f"{format_money(interest)}"
            )

            print(
                f"Số dư mới: "
                f"{format_money(current_account.balance)}"
            )

        else:

            print(
                "Tài khoản này không hỗ trợ tính lãi."
            )

   
    elif choice == "5":

        if len(accounts) < 2:

            print(
                "Cần tối thiểu 2 tài khoản."
            )

            continue

        print(
            "\nTài khoản hiện tại:"
        )

        print(
            current_account.owner_name,
            "-",
            format_money(
                current_account.balance
            )
        )

        another_account = choose_account(
            accounts
        )

        if (
                another_account is None
                or another_account ==
                current_account
        ):

            print(
                "Không hợp lệ."
            )

            continue

        try:

            if current_account < another_account:

                print(
                    "Tài khoản hiện tại "
                    "nhỏ hơn tài khoản kia."
                )

            else:

                print(
                    "Tài khoản hiện tại "
                    "lớn hơn hoặc bằng."
                )

            total = (
                current_account
                + another_account
            )

            print(
                f"Tổng số dư: "
                f"{format_money(total)}"
            )

        except Exception as error:
            print(error)

  
    elif choice == "6":

        if current_account is None:

            print(
                "Chưa có tài khoản."
            )

            continue

        print(
            "\n1. VNPay"
        )

        print(
            "2. Viettel Money"
        )

        gateway_choice = input(
            "Chọn cổng thanh toán: "
        )

        amount = float(
            input(
                "Nhập số tiền hóa đơn: "
            )
        )

        if gateway_choice == "1":

            gateway = VNPayGateway()

        elif gateway_choice == "2":

            gateway = ViettelMoneyGateway()

        else:

            gateway = object()

        process_payment(
            gateway,
            current_account,
            amount
        )

   
    elif choice == "7":

        print(
            "\nCảm ơn đã sử dụng "
            "Vietcombank Digibank Pro!"
        )

        break

    else:

        print(
            "Chức năng không hợp lệ."
        )