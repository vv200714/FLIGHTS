from dataclasses import dataclass
from typing import Optional

@dataclass
class BankAccount:
    id: Optional[int] = None
    account_number: str = ""
    balance: float = 0.0
    account_holder: str = ""

# Пример использования
if __name__ == "__main__":
    # Создание нового банковского счета
    account = BankAccount(account_number="123456789", balance=1000.0, account_holder="Иван Иванов")
    print(account)
