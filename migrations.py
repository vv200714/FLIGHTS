from database import DatabaseConfig, DatabaseConnection


class MigrationManager:

    def __init__(self, config: DatabaseConfig):
        self.config = config
        self.connection = DatabaseConnection(self.config)

    def create_tables(self):
        # Initialize
        conn = self.connection.get_connection()
        cursor = conn.cursor()

        # Execution: Создание таблицы для аккаунтов
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS accounts (
                id SERIAL PRIMARY KEY,
                account_number VARCHAR(20) NOT NULL UNIQUE,
                balance DECIMAL(10, 2) NOT NULL DEFAULT 0.00,
                account_holder VARCHAR(100) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # Execution: Создание таблицы для транзакций
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS transactions (
                id SERIAL PRIMARY KEY,
                account_id INT NOT NULL,
                transaction_type VARCHAR(10) NOT NULL CHECK (transaction_type IN ('deposit', 'withdrawal')),
                amount DECIMAL(10, 2) NOT NULL,
                transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (account_id) REFERENCES accounts(id) ON DELETE CASCADE
            )
        ''')

        # Commit changes
        conn.commit()

        # Deinitialize
        cursor.close()
        conn.close()



