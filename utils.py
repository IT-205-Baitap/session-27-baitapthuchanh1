def format_money(amount):
    return f"{amount:,.0f} VNĐ"


def show_account(account):

    print("\n--- THÔNG TIN TÀI KHOẢN HIỆN TẠI ---")

    print(
        f"Loại tài khoản: "
        f"{type(account).__name__}"
    )

    print(
        f"Ngân hàng: "
        f"{account.bank_name}"
    )

    print(
        f"Số tài khoản: "
        f"{account.account_number}"
    )

    print(
        f"Chủ tài khoản: "
        f"{account.owner_name}"
    )

    print(
        f"Số dư: "
        f"{format_money(account.balance)}"
    )

    if hasattr(account, "interest_rate"):

        print(
            f"Lãi suất: "
            f"{account.interest_rate * 100:.1f}% / năm"
        )

    if hasattr(account, "credit_limit"):

        print(
            f"Hạn mức tín dụng: "
            f"{format_money(account.credit_limit)}"
        )


def show_mro(account):

    print("\nMRO của lớp:")

    for cls in type(account).mro():
        print(cls.__name__)


def choose_account(accounts):

    if len(accounts) == 0:
        return None

    print("\n--- DANH SÁCH TÀI KHOẢN ---")

    for index, account in enumerate(accounts):

        print(
            f"{index + 1}. "
            f"{account.account_number} - "
            f"{account.owner_name}"
        )

    try:

        choice = int(
            input(
                "Chọn tài khoản: "
            )
        )

        if 1 <= choice <= len(accounts):
            return accounts[choice - 1]

    except:
        pass

    return None