class DigitalPremiumMixin:
    """
    Mixin bổ sung tính năng hoàn tiền.
    Không kế thừa BaseAccount.
    """

    def cashback_reward(self, amount):
        """
        Hoàn tiền 1% cho giao dịch trên 5 triệu.
        """

        if amount > 5_000_000:
            cashback = amount * 0.01

            self._set_balance(
                self.balance + cashback
            )

            print(
                f"[Ưu đãi Premium] Bạn được hoàn tiền "
                f"{cashback:,.0f} VNĐ."
            )

            return cashback

        return 0