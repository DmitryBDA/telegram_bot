from telebot.types import InlineKeyboardMarkup
from telebot.types import InlineKeyboardButton


def main_menu():

    kb = InlineKeyboardMarkup()

    kb.add(
        InlineKeyboardButton(
            "💳 Купить / продлить",
            callback_data="buy"
        )
    )

    return kb