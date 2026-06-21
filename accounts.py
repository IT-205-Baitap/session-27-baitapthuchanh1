from abc import ABC, abstractmethod
from mixins import DigitalPremiumMixin


class BaseAccount(ABC):

    bank_name = "Vietcombank"

    def __init__(
            self,
            account_number,
            owner_name,
            balance=0):

        self.account_number = account_number
        self.owner_name = owner_name.strip().upper()
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def _set_balance(self, amount):
        self.__balance = amount

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    def __add__(self, other):

        if isinstance(other, BaseAccount):
            return self.balance + other.balance

        return NotImplemented

    def __lt__(self, other):

        if isinstance(other, BaseAccount):
            return self.balance < other.balance

        return NotImplemented

    @staticmethod
    def validate_account_number(
            account_number):

        return (
            account_number.isdigit()
            and len(account_number) == 10
        )

    @classmethod
    def update_bank_name(
            cls,
            new_name):

        cls.bank_name = new_name

    def __str__(self):

        return (
            f"Số tài khoản: "
            f"{self.account_number}\n"
            f"Chủ tài khoản: "
            f"{self.owner_name}\n"
            f"Số dư: "
            f"{self.balance:,.0f} VNĐ"
        )


class SavingsAccount(BaseAccount):

    def __init__(
            self,
            account_number,
            owner_name,
            interest_rate,
            balance=0):

        super().__init__(
            account_number,
            owner_name,
            balance
        )

        self.interest_rate = interest_rate

    def deposit(self, amount):

        if amount <= 0:
            raise ValueError(
                "Số tiền nạp phải lớn hơn 0."
            )

        self._set_balance(
            self.balance + amount
        )

        print(
            f"Nạp tiền thành công "
            f"{amount:,.0f} VNĐ."
        )

    def withdraw(self, amount):

        if amount <= 0:
            raise ValueError(
                "Số tiền không hợp lệ."
            )

        penalty = amount * 0.02

        total = amount + penalty

        if total > self.balance:
            raise ValueError(
                "Không đủ số dư."
            )

        self._set_balance(
            self.balance - total
        )

        print("\nRút tiền thành công!")

        print(
            f"Số tiền rút: "
            f"{amount:,.0f} VNĐ"
        )

        print(
            f"Phí rút trước hạn: "
            f"{penalty:,.0f} VNĐ"
        )

        print(
            f"Số dư còn lại: "
            f"{self.balance:,.0f} VNĐ"
        )

    def apply_interest(self):

        interest = (
            self.balance *
            self.interest_rate
        )

        self._set_balance(
            self.balance + interest
        )

        return interest


class CreditAccount(BaseAccount):

    def __init__(
            self,
            account_number,
            owner_name,
            credit_limit,
            balance=0):

        super().__init__(
            account_number,
            owner_name,
            balance
        )

        self.credit_limit = credit_limit

    def deposit(self, amount):

        if amount <= 0:
            raise ValueError(
                "Số tiền nạp không hợp lệ."
            )

        self._set_balance(
            self.balance + amount
        )

        print(
            f"Nạp tiền thành công "
            f"{amount:,.0f} VNĐ."
        )

    def withdraw(self, amount):

        if amount <= 0:
            raise ValueError(
                "Số tiền không hợp lệ."
            )

        new_balance = (
            self.balance - amount
        )

        if new_balance < -self.credit_limit:

            raise ValueError(
                "Vượt quá hạn mức thấu chi cho phép."
            )

        self._set_balance(
            new_balance
        )

        print(
            "\nRút tiền thành công!"
        )

        print(
            f"Số tiền rút: "
            f"{amount:,.0f} VNĐ"
        )

        print(
            f"Số dư hiện tại: "
            f"{self.balance:,.0f} VNĐ"
        )


class HybridAccount(
        SavingsAccount,
        DigitalPremiumMixin):

    def deposit(self, amount):

        super().deposit(amount)

        self.cashback_reward(amount)