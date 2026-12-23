from src import markup, utils, config, db_methods
from logger.logger import AdvLogger
from telebot import TeleBot, types
import traceback
import json

from datetime import timedelta

logger = AdvLogger('mari.bot')
bot = TeleBot(token=config.token,
              colorful_logs=True,
              protect_content=True)
db = db_methods.Database(
    host='147.45.103.115',
    port=5432,
    database='queue',
    user='postgres',
    password=config.db_pwd
)

@bot.pre_checkout_query_handler(func=lambda query: True)
def process_pre_checkout_query(pre_checkout_query: types.PreCheckoutQuery):
    bot.answer_pre_checkout_query(pre_checkout_query.id, ok=True)


@bot.message_handler(content_types=['successful_payment'])
def anketa(message: types.Message):
    utils.clear_pushes(db, message.chat.id)
    video = bot.send_document(chat_id=message.chat.id,
                              document='BQACAgIAAxkBAAIDwWcsVuqOCRMBH1eqghxR9AHXoQEoAALXVwACoQJhSXA4eGGHyzvvNgQ',
                              caption=""""Спасибо за твою покупку! Теперь ты на шаг ближе к раскрытию значений своего числа судьбы и к более глубокому пониманию себя и своего партнера. Уже сейчас можешь начинать с первого платного урока — там много интересного!
                              
                              Расшифровка числа судьбы. Как оно влияет на твои отношения🫂""",
                              reply_markup=markup.get_bonus_lesson(),
                              timeout=600
                              )
    utils.update_status(db, 'client', message.chat.id)

@bot.callback_query_handler(func=lambda x: x.data == 'get_bonus_lesson')
def bonus_lesson(callback: types.CallbackQuery):
    utils.clear_pushes(db, callback.message.chat.id)
    video = bot.send_document(chat_id=callback.message.chat.id,
                              document='BQACAgIAAxkBAAIDw2csV5TJwKI8gMKNSgazjNl9RhtQAALfVwACoQJhSekW_DlbFkMDNgQ',
                              caption="Лайфхаки, как улучшить твои отношения🫶 Бонусный урок",
                              reply_markup=markup.private_consultation(),
                              timeout=600
                   )

    utils.set_push(db,
                   user_id=callback.message.chat.id,
                   message_text="""Ты сделала большой шаг, изучив свой путь через числа. Но более детальные ответы требуют более глубокого разбора. Личная консультация поможет понять нюансы, которые часто скрыты за общими значениями. Не упусти возможность получить ответы, которые нужны именно тебе! Нажимай кнопку ниже в боте для ЗАПИСИ""",
                   delta=timedelta(minutes=10),
                   markup_name='private_consultation')

    utils.set_push(db,
                   user_id=callback.message.chat.id,
                   message_text="""Каждые отношения уникальны, и только индивидуальный подход поможет раскрыть, что важно именно для тебя. На консультации мы детально разберем твои числа и их влияние на личную жизнь. Жми кнопку в боте, чтобы получить персональные рекомендации!""",
                   delta=timedelta(minutes=30),
                   markup_name='private_consultation')

    utils.set_push(db,
                   user_id=callback.message.chat.id,
                   message_text="""Только в ходе личной консультации можно глубже понять свои особенности и потенциал ваших отношений. Не позволяй важным вопросам оставаться без ответов — запись открыта, просто нажми кнопку в боте!""",
                   delta=timedelta(hours=1),
                   markup_name='private_consultation')

    utils.set_push(db,
                   user_id=callback.message.chat.id,
                   message_text="""Не упусти возможность получить точные рекомендации, которые работают именно для твоей пары. Личная консультация — это не только ответы, но и направление, как сделать отношения лучше. Записывайся сейчас, чтобы начать этот путь к гармонии.""",
                   delta=timedelta(hours=3),
                   markup_name='private_consultation')

    utils.set_push(db,
                   user_id=callback.message.chat.id,
                   message_text="""Не упусти шанс получить бесплатный прогноз на 2025 год!  После записи на личную консультацию, ты получишь уникальный прогноз от эксперта, который поможет подготовиться к важным событиям. Жми на кнопку в боте и воспользуйся этим предложением!""",
                   delta=timedelta(hours=12),
                   markup_name='private_consultation')

    utils.set_push(db,
                   user_id=callback.message.chat.id,
                   message_text="""Время почти вышло! У тебя остается всего несколько часов, чтобы получить бесплатный прогноз на 2025 год. Этот прогноз от эксперта поможет увидеть ключевые моменты и подготовиться к предстоящим изменениям. Нажми кнопку в боте, чтобы записаться на консультацию и не упустить этот подарок!""",
                   delta=timedelta(hours=20),
                   markup_name='private_consultation')

    utils.set_push(db,
                   user_id=callback.message.chat.id,
                   message_text="""Помни, что каждое число — это лишь часть целого, а понять картину полностью можно только через личный разбор. Консультация поможет раскрыть те аспекты, которые важны именно для твоих отношений. Жми кнопку в боте, чтобы записаться и узнать больше!""",
                   delta=timedelta(hours=36),
                   markup_name='private_consultation')

    utils.set_push(db,
                   user_id=callback.message.chat.id,
                   message_text="""Сейчас ты на пороге глубокого понимания себя и своих отношений. Только индивидуальная консультация позволит увидеть те тонкости, которые могут изменить вашу совместную жизнь к лучшему. Не теряй эту возможность — записывайся прямо сейчас!""",
                   delta=timedelta(days=2),
                   markup_name='private_consultation')



@bot.message_handler(commands=['start'])
def start(message):
    if len(message.text) == 6:
        with open('media/img.jpg', 'rb') as f:
            bot.send_photo(
                chat_id=message.chat.id,
                photo=f,
                caption="""Привет, рада тебе ❤️
    
    Я — Мария Драгуля, квалифицированный цифровой психолог и гештальт-терапевт.
    
    Добро пожаловать в пространство, где ты сможешь взглянуть на свои отношения совершенно по-новому✨ 
    
    Числа могут раскрыть удивительные секреты вашей совместимости и помочь построить гармонию в паре💑
    
    Нажимай «Получить 1 урок» и начни свое захватывающее путешествие к лучшему пониманию себя и партнера 💫""",
                parse_mode='Markdown',
                reply_markup=markup.first_menu()

            )
        utils.insert_user(db, message)



@bot.callback_query_handler(func=lambda x: x.data == 'get_first_lesson')
def get_first_lesson(callback: types.CallbackQuery):
    video = bot.send_document(chat_id=callback.message.chat.id,
                              document='BQACAgIAAxkBAAIDu2csVXT5M3yqQvnoKTf5BLgyZmLmAALLVwACoQJhSci_GTDswHA9NgQ',
                              caption="""Почему твои отношения рушатся?! Вводный урок💔""",
                              reply_markup=markup.second_lesson_menu(),
                              timeout=600)
    utils.set_push(db,
                   user_id=callback.message.chat.id,
                   message_text="""Как тебе первый урок? Знаешь, у каждой пары есть свой особенный код отношений. Во втором уроке ты узнаешь, что значат ваши цифры: кармические или судьбоносные отношения. Нажми, чтобы узнать больше о вашем союзе!""",
                   delta=timedelta(minutes=10),
                   markup_name='second_lesson_menu')

    utils.set_push(db,
                   user_id=callback.message.chat.id,
                   message_text="""Иногда один взгляд на цифры может многое рассказать о вашей связи. Остался всего один шаг, чтобы понять, что предначертано именно вашим отношениям. Забирай второй урок и раскрывай эти тайны.""",
                   delta=timedelta(hours=1),
                   markup_name='second_lesson_menu')

    utils.set_push(db,
                   user_id=callback.message.chat.id,
                   message_text="""Твои отношения заслуживают внимания. Во втором уроке я расскажу, почему каждая пара встречается не случайно и как понять твою особенную связь с партнером. Нажми, чтобы открыть этот важный урок!""",
                   delta=timedelta(hours=3),
                   markup_name='second_lesson_menu')


@bot.callback_query_handler(func=lambda x: x.data == 'get_second_lesson')
def get_second_lesson(callback: types.CallbackQuery):
    utils.clear_pushes(db, callback.message.chat.id)
    video = bot.send_document(chat_id=callback.message.chat.id,
                              document='BQACAgIAAxkBAAIDvWcsVfvY_h3Pi1MOxeyE683AaOgyAALPVwACoQJhSQVymjfT4-t6NgQ',
                              caption="""Определи свой тип отношений: Кармические или по судьбе👩‍❤️‍👨""",
                              timeout=600)
    # utils.set_push(db,
    #                user_id=callback.message.chat.id,
    #                message_text="""ЖДУ ТВОЕ ЧИСЛО СУДЬБЫ, СКОРЕЕ ОТПРАВЛЯЙ ЕГО В БОТ🫶""",
    #                delta=timedelta(minutes=2))

    utils.set_push(db,
                   user_id=callback.message.chat.id,
                   message_text="""Готова узнать, что скрыто за твоим числом судьбы? Просто отправь его сюда, и я помогу тебе раскрыть его значение!""",
                   delta=timedelta(minutes=10),
                   markup_name='choose_number')

    utils.set_push(db,
                   user_id=callback.message.chat.id,
                   message_text="""Твое число судьбы — это ключ к пониманию многих моментов в жизни. Отправь его в бот, и ты узнаешь, что оно говорит о тебе и твоих отношениях""",
                   delta=timedelta(hours=1),
                   markup_name='choose_number')

    utils.set_push(db,
                   user_id=callback.message.chat.id,
                   message_text="""Пропустить такое — значит упустить возможность глубже понять себя и свои отношения. Отправь число судьбы, и я расскажу тебе о его значении!""",
                   delta=timedelta(hours=3),
                   markup_name='choose_number')
    bot.send_message(chat_id=callback.message.chat.id,
                     text="""Нажмите на свое число судьбы!""",
                     reply_markup=markup.choose_number())


    text = """"""


@bot.callback_query_handler(func=lambda x: x.data.startswith('choose_number'))
def handle_number(callback: types.CallbackQuery):
    bot.delete_message(chat_id=callback.message.chat.id,
                       message_id=callback.message.message_id)
    number = callback.data.split(':')[-1]
    bot.send_message(chat_id=callback.message.chat.id,
                     text="""Спасибо, что поделился своим числом судьбы! Это важный шаг к пониманию себя и своих отношений. Давай узнаем, что значит твое число судьбы 🫶""",
                     reply_markup=markup.third_lesson_menu())
    utils.save_personal_number(db, number, callback.message.chat.id)



@bot.callback_query_handler(func=lambda x: x.data == 'get_third_lesson')
def get_third_lesson(callback: types.CallbackQuery):
    utils.clear_pushes(db, callback.message.chat.id)
    video = bot.send_document(chat_id=callback.message.chat.id,
                              document='BQACAgIAAxkBAAIDv2csVkHtMTlPC4MgTsyqC8JrVvZCAALTVwACoQJhSR6_3kUIBElKNgQ',
                              caption="""Значение твоего числа судьбы️""",
                              timeout=600,
                              reply_markup=markup.get_invoice()
                    )
    utils.set_push(db,
                   user_id=callback.message.chat.id,
                   message_text="""Без знания чисел судьбы ты можешь так и не понять, что скрыто за вашими отношениями. Это шанс открыть для себя важные подсказки и избежать типичных ошибок в отношениях. Не упусти эту возможность!""",
                   delta=timedelta(minutes=10),
                   markup_name='get_invoice')

    utils.set_push(db,
                   user_id=callback.message.chat.id,
                   message_text="""Отказаться от этого шага — значит оставить вопросы о своих отношениях без ответов. Всего за 290₽ ты сможешь разобраться, что значит твое число судьбы и какие секреты оно раскрывает для гармонии в паре. Не теряй эту возможность!""",
                   delta=timedelta(hours=1),
                   markup_name='get_invoice')

    utils.set_push(db,
                   user_id=callback.message.chat.id,
                   message_text="""Не вложив немного в знания, ты можешь упустить шанс изменить свою личную жизнь. За 290₽ ты получишь не только расшифровку своего числа, но и советы, которые помогут избежать недопониманий с партнером. Нажми, чтобы не потерять эту возможность!""",
                   delta=timedelta(hours=3),
                   markup_name='get_invoice')

    utils.set_push(db,
                   user_id=callback.message.chat.id,
                   message_text="""Без этих знаний ты рискуешь оставить отношения на том же уровне, упуская шанс на улучшение. Этот недорогой продукт может стать твоим путеводителем к более глубокому пониманию себя и партнера. Не упускай это — нажми и получи доступ сейчас!""",
                   delta=timedelta(days=1),
                   markup_name='get_invoice')

@bot.callback_query_handler(func=lambda x: x.data == 'get_invoice')
def send_invoice(callback: types.CallbackQuery):
    bot.send_message(chat_id=callback.message.chat.id,
                     text="""Получи самые важные видео!
В них ты узнаешь, что означает твоё число судьбы и получишь советы по укреплению отношений!""",
                     reply_markup=markup.get_payment_link(db, callback.message.chat.id))
    # provider_data = json.dumps({"receipt": {"items": [
    #     {"description": "Оплата за видеокурс", "quantity": "1",
    #      "amount": {"value": "290.00", "currency": "RUB"}, "vat_code": 1}],
    #      "customer": {"email": "masha99988@list.ru"}}})
    # price = types.LabeledPrice(label='Видео', amount=29000)
    # bot.send_invoice(chat_id=callback.from_user.id,
    #                  title='Получи самые важные видео!',
    #                  description='В них ты узнаешь, что означает твоё число судьбы и получишь советы по укреплению отношений!',
    #                  invoice_payload='invoice_payload',
    #                  prices=[price],
    #                  provider_token=config.paymaster_token,
    #                  currency='RUB',
    #                  provider_data=provider_data
    #                  )

@bot.message_handler(content_types=['document'])
def log_messages(message: types.Message):
    bot.send_message(chat_id=message.chat.id,
                     text=message.document.file_id)


@bot.callback_query_handler(func=lambda x: True)
def log_messages(callback: types.CallbackQuery):
    logger.info(f'{callback.message.from_user} {callback.data}')

if __name__ == '__main__':
    while True:
        try:
            bot.polling(non_stop=True)
        except Exception as e:
            logger.error(f'Ошибка: {e} {traceback.format_exc()}')
