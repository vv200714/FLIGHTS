from repository import BankAccountRepository
from bank_account import BankAccount


class BankAccountService:
    def __init__(self, repository: BankAccountRepository):
        self.repository = repository

    def create_account(self, account: BankAccount):
        """Создание нового банковского счета"""
        return self.repository.create_account(account)

    def get_all_accounts(self):
        '''Получить все банковские счета'''
        return self.repository.get_all_accounts()

    def get_account_by_id(self, account_id: int):
        '''Получить банковский счет по ID'''
        return self.repository.get_account_by_id(account_id)

    def update_account(self, account: BankAccount):
        """Изменить существующий банковский счет.
           Если счета не существует, ничего не делать."""
        return self.repository.update_account(account)

    def delete_account(self, account_id: int):
        """Удалить существующий банковский счет.
           Если счета не существует, ничего не делать."""
        return self.repository.delete_account(account_id)
