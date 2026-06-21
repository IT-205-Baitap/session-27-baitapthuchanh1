class VNPayGateway:

    def execute_pay(self, account, amount):

        print(
            f"[VNPay] Đang kết nối tới tài khoản "
            f"{account.account_number}..."
        )

        account.withdraw(amount)

        print(
            "Xác thực thanh toán bằng Duck Typing thành công!"
        )


class ViettelMoneyGateway:

    def execute_pay(self, account, amount):

        print(
            f"[Viettel Money] Đang kết nối tới tài khoản "
            f"{account.account_number}..."
        )

        account.withdraw(amount)

        print(
            "Xác thực thanh toán bằng Duck Typing thành công!"
        )