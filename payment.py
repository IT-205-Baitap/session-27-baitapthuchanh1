def process_payment(
        payment_gateway,
        account,
        amount):
    """
    Duck Typing:
    Không quan tâm payment_gateway thuộc lớp nào.

    Chỉ cần có execute_pay().
    """

    try:
        payment_gateway.execute_pay(
            account,
            amount
        )

        print(
            f"Tài khoản đã thanh toán "
            f"{amount:,.0f} VNĐ."
        )

        print(
            f"Số dư mới: "
            f"{account.balance:,.0f} VNĐ"
        )

    except AttributeError:

        print(
            "Cổng thanh toán không hợp lệ "
            "hoặc chưa được tích hợp."
        )

    except Exception as error:

        print("Lỗi:", error)