from datetime import datetime, timedelta
from telebot.types import Message
from logger.logger import AdvLogger

logger = AdvLogger('mari.bot.utils')


def set_push(db, user_id, message_text, delta, markup_name=None):
    message_date = datetime.now() + delta
    query = """
            INSERT INTO queue.queue (chat_id, message_text, message_date, markup_name)
            VALUES (%s, %s, %s, %s);
        """
    db.execute_query(query, (user_id, message_text, message_date, markup_name))
    logger.info(f'Вставил в бд пуш {user_id} {message_date}')


def clear_pushes(db, user_id):
    db.execute_query(f"""DELETE FROM queue.queue WHERE chat_id = {user_id};""")


def insert_user(db, message: Message):
    name = message.from_user.first_name + ' ' + message.from_user.last_name if message.from_user.last_name else message.from_user.first_name
    name = name.replace("'", '')
    query = """
                INSERT INTO queue.users (user_id, name, join_date, status)
                VALUES (%s, %s, %s, %s);
            """
    db.execute_query(query, (message.chat.id, name, datetime.fromtimestamp(message.date), 'new'))
    logger.info(f'Вставил в бд юзера {message.chat.id}, {name}, {message.date}, new')


def save_personal_number(db, number, user_id):
    query = """
            UPDATE queue.users 
            SET personal_number = %s
            WHERE user_id = %s;
            """
    db.execute_query(query, (number, user_id))


def save_payment_info(db, bot_payment_id, user_id, youkassa_payment_id, confirmation_url):
    query = f"""
    INSERT INTO queue.orders (bot_payment_id, user_id, youkassa_payment_id, confirmation_url)
    VALUES (%s, %s, %s, %s);
    """
    db.execute_query(query, (bot_payment_id, user_id, youkassa_payment_id, confirmation_url))
    logger.info(f'Вставил платеж: {bot_payment_id}, {youkassa_payment_id}, {confirmation_url}')


def update_status(db, status, user_id):
    query = """
                UPDATE queue.users 
                SET status = %s
                WHERE user_id = %s;
                """
    db.execute_query(query, (status, user_id))


     