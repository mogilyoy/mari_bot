from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup


class Markup:
    def __init__(self):
        self.markup_dict = {
            'first_menu': self.first_menu(),
            'second_lesson_menu': self.second_lesson_menu(),
            'third_lesson_menu': self.third_lesson_menu(),
            'payment_test_menu': self.payment_test_menu(),
            'get_bonus_lesson': self.get_bonus_lesson(),
            'private_consultation': self.private_consultation(),
            "get_invoice": self.get_invoice(),
            'choose_number': self.choose_number(),
        }

    @staticmethod
    def first_menu():
        button1 = InlineKeyboardButton("Получить 1 урок", callback_data='get_first_lesson')

        all_buttons = InlineKeyboardMarkup(
            [[button1]], row_width=1
        )
        return all_buttons

    @staticmethod
    def second_lesson_menu():
        button1 = InlineKeyboardButton("Получить 2 урок", callback_data='get_second_lesson')

        all_buttons = InlineKeyboardMarkup(
            [[button1]], row_width=1
        )
        return all_buttons

    @staticmethod
    def third_lesson_menu():
        button1 = InlineKeyboardButton("Получить 3 урок", callback_data='get_third_lesson')

        all_buttons = InlineKeyboardMarkup(
            [[button1]], row_width=1
        )
        return all_buttons

    @staticmethod
    def payment_test_menu():
        button2 = InlineKeyboardButton(f"Оплачено", callback_data='successful_payment')
        all_buttons = InlineKeyboardMarkup(
            [[button2]], row_width=1
        )
        return all_buttons

    @staticmethod
    def get_bonus_lesson():
        button2 = InlineKeyboardButton(f"Получить бонусный урок", callback_data='get_bonus_lesson')
        all_buttons = InlineKeyboardMarkup(
            [[button2]], row_width=1
        )
        return all_buttons

    @staticmethod
    def private_consultation():
        button2 = InlineKeyboardButton(f"ХОЧУ НА КОНСУЛЬТАЦИЮ", url='https://t.me/mari_draguly')
        all_buttons = InlineKeyboardMarkup(
            [[button2]], row_width=1
        )
        return all_buttons

    @staticmethod
    def get_invoice():
        button2 = InlineKeyboardButton(f"Хочу счастливые отношения!", callback_data='get_invoice')
        all_buttons = InlineKeyboardMarkup(
            [[button2]], row_width=1
        )
        return all_buttons

    @staticmethod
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



