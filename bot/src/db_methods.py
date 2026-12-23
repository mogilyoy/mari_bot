from time import sleep
import psycopg2
from logger.logger import AdvLogger

logger = AdvLogger('mari.bot.db_methods')


class Database:
    """
    Класс, представляющий соединение с базой данных.

    Аргументы:
        host (str): Имя хоста или IP-адрес сервера базы данных.
        port (int): Номер порта сервера базы данных. По умолчанию 5432.
        database (str): Имя базы данных.
        user (str): Имя пользователя для соединения с базой данных.
        password (str): Пароль для соединения с базой данных
    Атрибуты:
        host (str): Имя хоста или IP-адрес сервера базы данных.
        port (int): Номер порта сервера базы данных.
        database (str): Имя базы данных.
        user (str): Имя пользователя для соединения с базой данных.
        password (str): Пароль для соединения с базой данных.
        connection: Объект соединения с базой данных.

    """

    def __init__(self, host, port, database, user, password=''):
        self.host = host
        self.port = port
        self.database = database
        self.user = user
        self.password = password
        self.connection = None

    def connect(self):
            """
            Устанавливает соединение с базой данных.

            :return: None
            """
            for i in range(3):
                try:
                    self.connection = psycopg2.connect(
                        host=self.host,
                        port=self.port,
                        database=self.database,
                        user=self.user,
                        password=self.password
                    )
                    return
                except psycopg2.Error as e:
                    logger.error(f'Ошибка подключения попытка {i+1}/3 {e}')
                    sleep(15)

    def disconnect(self):
            """
            Отключается от базы данных, закрывая соединение.
            """
            if self.connection is not None:
                self.connection.close()

    def select_query(self, query):
            """
            Выполняет SELECT-запрос к базе данных.

            Аргументы:
            - query (str): SQL-запрос для выполнения.

            Возвращает:
            - result (list): Результат выполнения запроса.

            Исключения:
            - psycopg2.Error: Возникает при ошибке выполнения запроса.

            """
            self.connect()
            try:
                cursor = self.connection.cursor()
                cursor.execute(query)
                result = cursor.fetchall()
                self.disconnect()
                return result
            except psycopg2.Error as e:
                self.disconnect()
                logger.error(f'Ошибка выполнения выражениия {query}, {e}')
                raise(e)

    def execute_query(self, query, values=None):
            """
            Выполняет SQL-запрос и фиксирует изменения в базе данных.

            Аргументы:
            query (str): SQL-запрос, который нужно выполнить.

            Исключения:
            psycopg2.Error: Возникает, если произошла ошибка при выполнении запроса.

            """
            self.connect()
            try:
                cursor = self.connection.cursor()
                if values is None:
                    cursor.execute(query)
                else:
                    cursor.execute(query, values)
                self.connection.commit()
                self.disconnect()
            except psycopg2.Error as e:
                self.disconnect()
                logger.error(f'Ошибка выполнения выражениия {query}, {e}')
                raise(e)

    def insert_query(self, table: str, columns: list, values: list):
        """
        Вставляет новую запись в таблицу базы данных.

        Аргументы:
        - table (str): Имя таблицы, в которую будет вставлена запись.
        - columns (list): Список столбцов, в которые будут вставлены значения.
        - values (list): Список значений, которые будут вставлены в столбцы.

        Возвращает:
        - None
        """
        query = f"INSERT INTO {table} ({', '.join(columns)}) VALUES ({','.join(values)});"
        self.execute_query(query)

    def update_query(self, table:str, columns:list, values:list, condition:str):
        """
        Обновляет записи в таблице базы данных.

        Аргументы:
        - table (str): Имя таблицы, в которой нужно обновить записи.
        - columns (list): Список имен столбцов, которые нужно обновить.
        - values (list): Список значений, которыми нужно обновить соответствующие столбцы.
        - condition (str): Условие, определяющее, какие записи нужно обновить.

        Возвращает:
        Ничего.

        Пример использования:
        update_query('users', ['name', 'age'], ['John', 25], 'id=1')
        """
        query = f"UPDATE {table} SET {','.join([f'{column}={value}' for column, value in zip(columns, values)])} WHERE {condition};"
        self.execute_query(query)

    def delete_query(self, table:str, condition:str):
            """
            Выполняет запрос на удаление указанных строк из таблицы с заданным условием.

            Аргументы:
                table (str): Название таблицы, из которой нужно удалить строки.
                condition (str): Условие, определяющее какие строки нужно удалить.

            Возвращает:
                None
            """
            query = f"DELETE FROM {table} WHERE {condition};"
            self.execute_query(query)

    def get_db_func_result(self, func_name, params: list):
            """
            Получает результат выполнения функции базы данных.

            Args:
                func_name (str): Имя функции базы данных.
                params (list): Список параметров функции.

            Returns:
                list: Результат выполнения функции базы данных.
            """
            arr = []
            for param in params:
                if isinstance(param, int):

                    arr.append(f"{param}")

                if isinstance(param, str):
                    arr.append(f"'{param}'")

            query = f"SELECT * FROM {func_name}({','.join(arr)});"
            result = self.select_query(query)
            return result