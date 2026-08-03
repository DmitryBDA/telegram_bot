from services.user_service import (
    register_user,
    user_data,
    save_first_name,
    save_last_name,
)

from keyboards.menu import main_menu


def register_start(bot):

    @bot.message_handler(commands=["start"])
    def start(message):

        register_user(message)

        user = user_data(message)

        # user:
        # 0=id
        # 1=tg_id
        # 2=first_name
        # 3=last_name
        # 4=username

        if not user[2]:
            msg = bot.send_message(
                message.chat.id,
                "Введите ваше имя:"
            )
            bot.register_next_step_handler(msg, get_first_name)
            return

        if not user[3]:
            msg = bot.send_message(
                message.chat.id,
                "Введите вашу фамилию:"
            )
            bot.register_next_step_handler(msg, get_last_name)
            return

        bot.send_message(
            message.chat.id,
            "💎 Добро пожаловать!",
            reply_markup=main_menu()
        )


    def get_first_name(message):

        save_first_name(message, message.text)

        user = user_data(message)

        if not user[3]:
            msg = bot.send_message(
                message.chat.id,
                "Введите вашу фамилию:"
            )
            bot.register_next_step_handler(msg, get_last_name)
            return

        bot.send_message(
            message.chat.id,
            "💎 Добро пожаловать!",
            reply_markup=main_menu()
        )


    def get_last_name(message):

        save_last_name(message, message.text)

        bot.send_message(
            message.chat.id,
            "💎 Добро пожаловать!",
            reply_markup=main_menu()
        )