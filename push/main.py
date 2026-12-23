import random

from logger.logger import AdvLogger
from src import db_methods, markup
from dotenv import load_dotenv
from datetime import datetime
from telebot import TeleBot, types
import json
import time
import os

load_dotenv()

logger = AdvLogger('mari.push_service')
db = db_methods.Database(
    host='147.45.103.115',
    port=5432,
    database='queue',
    user='postgres',
    password=os.getenv('POSTGRES_PASSWORD')
)
bot = TeleBot(token=os.getenv('BOT_TOKEN'))
m = markup.Markup()
PAYMASTER_TOKEN = os.getenv('PAYMASTER_TOKEN')


def delete_push(push):
    db.execute_query(f"""DELETE FROM queue.queue WHERE id = {push[0]}""")


def get_random_picture():
    path = './media/'
    images = os.listdir(path)
    random_image = random.choice(images)
    return open(path + random_image, 'rb')


def main():
    queue = db.select_query(f"""SELECT 
        q.id, 
        q.chat_id, 
        q.message_text, 
        q.message_date,
        q.markup_name
    FROM queue.queue q
    WHERE q.message_date < '{datetime.now()}';""")
    logger.info(f'На очереди {len(queue)} пушей')
    img = get_random_picture()
    for push in queue:
        try:
            if not push[4].startswith('invoice'):
                bot.send_photo(chat_id=push[1],
                               photo=img,
                               caption=push[2],
                               reply_markup=m.markup_dict.get(push[4], None))
                delete_push(push)
                logger.info(f'Отправил пуш: {push[0]}, {push[1]}')
            else:
                bot.send_photo(chat_id=push[1],
                               photo=img,
                               caption=push[2],
                               )
                provider_data = json.dumps({"receipt": {"items": [
                    {"description": "Оплата за видеокурс", "quantity": "1",
                     "amount": {"value": "290.00", "currency": "RUB"}, "vat_code": 1}],
                    "customer": {"email": "masha99988@list.ru"}}})
                price = types.LabeledPrice(label='Видео', amount=29000)
                bot.send_invoice(chat_id=push[1],
                                 title='Получи самые важные видео!',
                                 description='В них ты узнаешь, что означает твоё число судьбы и получишь советы по укреплению отношений!',
                                 invoice_payload='invoice_payload',
                                 prices=[price],
                                 provider_token=PAYMASTER_TOKEN,
                                 currency='RUB',
                                 provider_data=provider_data
                                 )
                delete_push(push)
                logger.info(f'Отправил пуш: {push[0]}, {push[1]}')

        except Exception as e:
            logger.debug(f'Ошибка отправки пуша {push[0]} {push[1]} {e}')


if __name__ == '__main__':
    while True:
        try:
            main()
            time.sleep(3)
        except Exception as e:
            print(f'Ошибка в основном цикле: {e}')
