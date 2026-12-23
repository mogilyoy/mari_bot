import json
import uuid
import requests
from src import config, utils
from logger.logger import AdvLogger

logger = AdvLogger('mari.bot.payment')


def get_payment_link(db, user_id, amount=290):
    shop_id = "258366"
    secret_key = config.youkassa_secret_key
    if not secret_key:
        raise RuntimeError("Для создания платежа задайте YOUKASSA_TOKEN в окружении")
    idempotence_key = str(uuid.uuid4())  # Генерация уникального ключа идемпотентности
    bot_payment_id = str(uuid.uuid4())
    url = "https://api.yookassa.ru/v3/payments"

    # Данные платежа
    data = {
        "amount": {
            "value": f"{amount}.00",
            "currency": "RUB"
        },
        "confirmation": {
            "type": "redirect",
            "return_url": f"https://t.me/mariadragulybot?start={bot_payment_id}"
        },
        "description": "Заказ №72",
        "capture": True
    }

    # Заголовки
    headers = {
        "Idempotence-Key": idempotence_key,
        "Content-Type": "application/json"
    }

    # Выполнение запроса
    response = requests.post(
        url,
        auth=(shop_id, secret_key),
        headers=headers,
        data=json.dumps(data)
    )

    # Обработка результата
    if response.status_code == 200:
        logger.info("Успешно создан платеж:")
        result = response.json()
        logger.info(result)
        youkassa_payment_id = result.get('id')
        confirmation_url = result.get('confirmation', {}).get('confirmation_url')
        utils.save_payment_info(db, bot_payment_id, user_id, youkassa_payment_id, confirmation_url)
        print(confirmation_url)
        return confirmation_url

    else:
        # print(response.text)
        logger.debug(f"Ошибка: {response.status_code}")
        logger.debug(response.text)


# print(get_payment_link(1, 1))
