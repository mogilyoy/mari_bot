from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup
from src import payment

def first_menu():
    button1 = InlineKeyboardButton("Получить 1 урок", callback_data='get_first_lesson')

    all_buttons = InlineKeyboardMarkup(
        [[button1]], row_width=1
    )
    return all_buttons


def second_lesson_menu():
    button1 = InlineKeyboardButton("Получить 2 урок", callback_data='get_second_lesson')

    all_buttons = InlineKeyboardMarkup(
        [[button1]], row_width=1
    )
    return all_buttons

def third_lesson_menu():
    button1 = InlineKeyboardButton("Получить 3 урок", callback_data='get_third_lesson')

    all_buttons = InlineKeyboardMarkup(
        [[button1]], row_width=1
    )
    return all_buttons


def payment_test_menu():
    button2 = InlineKeyboardButton(f"Оплачено", callback_data='successful_payment')
    all_buttons = InlineKeyboardMarkup(
        [[button2]], row_width=1
    )
    return all_buttons


def get_bonus_lesson():
    button2 = InlineKeyboardButton(f"Получить бонусный урок", callback_data='get_bonus_lesson')
    all_buttons = InlineKeyboardMarkup(
        [[button2]], row_width=1
    )
    return all_buttons


def private_consultation():
    button2 = InlineKeyboardButton(f"ХОЧУ НА КОНСУЛЬТАЦИЮ", url='https://t.me/m/Y_FBQhTFZDIy')
    all_buttons = InlineKeyboardMarkup(
        [[button2]], row_width=1
    )
    return all_buttons


def get_invoice():
    button2 = InlineKeyboardButton(f"Хочу счастливые отношения!", callback_data='get_invoice')
    all_buttons = InlineKeyboardMarkup(
        [[button2]], row_width=1
    )
    return all_buttons


def get_payment_link(db, user_id):
    payment_link = payment.get_payment_link(db, user_id, amount=290)
    button2 = InlineKeyboardButton(f"Оплатить 290 руб.", url=payment_link)
    all_buttons = InlineKeyboardMarkup(
        [[button2]], row_width=1
    )
    return all_buttons


def choose_number():
    nums = list(range(1, 10))
    button_list = []
    button_row = []
    for number in nums:
        button_row.append(
            InlineKeyboardButton(f"{number}", callback_data=f'choose_number:{number}')
        )
        if len(button_row) == 3:
            button_list.append(button_row)
            button_row = []

    all_buttons = InlineKeyboardMarkup(
        button_list, row_width=1
    )
    return all_buttons

