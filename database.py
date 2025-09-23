import psycopg2


class BankDatabaseConfig:
    '''Класс конфигурации базы данных для банка'''

    def __init__(self,
                 database: str = "",
                 host: str = "",
                 user: str = "",
                 password: str = "",
                 port: int = 5432):
        self.host = host
        self.database = database
        self.user = user
        self.password = password
        self.port = port

    def get_connection_params(self):
        return {
            'host': self.host,
            'database': self.database,
            'user': self.user,
            'password': self.password,
            'port': self.port
        }


class BankDatabaseConnection:
    '''Класс подключения к базе данных банка'''

    def __init__(self, config: BankDatabaseConfig):
        self.config = config
        self._connection = None

    def get_connection(self):
        if self._connection is None or self._connection.closed:
            print("Подключение к БД с параметрами:", self.config.get_connection_params())
            self._connection = psycopg2.connect(**self.config.get_connection_params())
        return self._connection

    def close_connection(self):
        if self._connection and not self._connection.closed:
            self._connection.close()
            print("Соединение с БД закрыто.")

# Пример использования
if __name__ == "__main__":
    config = BankDatabaseConfig(
        database="bank_db",
        host="localhost",
        user="bank_user",
        password="secure_password",
        port=5432
    )

    db_connection = BankDatabaseConnection(config)
    connection = db_connection.get_connection()

    # Здесь можно выполнить операции с базой данных...

    db_connection.close_connection()
