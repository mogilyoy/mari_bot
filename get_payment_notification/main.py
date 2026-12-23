
from fastapi.responses import PlainTextResponse
from fastapi import FastAPI, Request, BackgroundTasks
from telebot import TeleBot, types
from dotenv import load_dotenv
import uvicorn
import db
import os

load_dotenv()

bot_token = os.getenv('BOT_TOKEN')
bot = TeleBot(token=bot_token)
app = FastAPI()
db = db.Database(
    host='147.45.103.115',
    port=5432,
    database='queue',
    user='postgres',
    password=os.getenv('POSTGRES_PASSWORD')
)


def get_user_id_by_transaction_id(transaction_id):
    query = f"""SELECT o.user_id from queue.orders o where o.youkassa_payment_id = '{transaction_id}'"""
    chat_id = db.select_query(query)
    if chat_id:
        return chat_id[0][0]


def clear_pushes(chat_id):
    db.execute_query(f"""DELETE FROM queue.queue WHERE chat_id = {chat_id};""")


def get_bonus_lesson():
    button2 = types.InlineKeyboardButton(f"Получить бонусный урок", callback_data='get_bonus_lesson')
    all_buttons = types.InlineKeyboardMarkup(
        [[button2]], row_width=1
    )
    return all_buttons


def send_message(chat_id):
    clear_pushes(chat_id)
    bot.send_message(chat_id=chat_id,
                     text="""Спасибо за твою покупку! Теперь ты на шаг ближе к раскрытию значений своего числа судьбы и к более глубокому пониманию себя и своего партнера. Уже сейчас можешь начинать с первого платного урока — там много интересного!""")
    video = bot.send_document(chat_id=chat_id,
                              document='BQACAgIAAxkBAAIDwWcsVuqOCRMBH1eqghxR9AHXoQEoAALXVwACoQJhSXA4eGGHyzvvNgQ',
                              caption=""""Расшифровка числа судьбы. Как оно влияет на твои отношения🫂""",
                              reply_markup=get_bonus_lesson(),
                              timeout=600
                              )


@app.api_route('/', methods=["GET", "POST", "PUT", "DELETE"], response_class=PlainTextResponse)
async def lead(request: Request):
    # Печатаем query параметры
    print("Query Params:", request.query_params)

    # Печатаем заголовки
    print("Headers:", request.headers)

    # Если JSON тело, можно так:
    try:
        json_body = await request.json()
        print("JSON Body:", json_body)

        event = json_body.get('event')
        if event == 'payment.succeeded':
            transaction_id = json_body.get('object').get('id')
            chat_id = get_user_id_by_transaction_id(transaction_id)
            if chat_id:
                send_message(chat_id)




    except:
        print("No JSON Body found")

    return 'ok'


if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8000)
