from account import Account
from database import DatabaseConnection


class AccountRepository:
    '''Класс-репозиторий для доступа к БД счетов'''

    def __init__(self, connection: DatabaseConnection):
        self.connection = connection

    def create_account(self, account: Account):
        """Добавление нового счета"""

        conn = self.connection.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO accounts (account_number, balance, account_holder)
            VALUES (%s, %s, %s)
            RETURNING id
            ''', (account.account_number, account.balance, account.account_holder))

        account.id = cursor.fetchone()[0]
        conn.commit()

        cursor.close()
        conn.close()

        return account

    def get_all(self):
        """Получить все счета"""
        conn = self.connection.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM accounts ORDER BY id")
        rows = cursor.fetchall()

        accounts = []
        for row in rows:
            accounts.append(Account(
                id=row[0],
                account_number=row[1],
                balance=row[2],
                account_holder=row[3]
            ))

        cursor.close()
        conn.close()
        return accounts

    def get_by_id(self, account_id: int):
        """Получить счет по идентификатору"""
        conn = self.connection.get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM accounts WHERE id = %s", (account_id,))
        row = cursor.fetchone()

        cursor.close()
        conn.close()

        if row:
            return Account(
                id=row[0],
                account_number=row[1],
                balance=row[2],
                account_holder=row[3]
            )
        return None

    def update_account(self, account: Account):
        """Изменить существующий счет.
           Если счета не существует, ничего не делать."""
        conn = self.connection.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            UPDATE accounts
            SET balance = %s, account_holder = %s
            WHERE id = %s
            ''', (account.balance, account.account_holder, account.id))

        conn.commit()

        cursor.close()
        conn.close()

        return account

    def delete_account(self, account_id: int):
        """Удалить существующий счет.
           Если счета не существует, ничего не делать."""
        conn = self.connection.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            DELETE FROM accounts WHERE id = %s
            ''', (account_id,))

        conn.commit()
        deleted = cursor.rowcount

        cursor.close()
        conn.close()

        return deleted > 0
