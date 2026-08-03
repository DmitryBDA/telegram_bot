from config import ADMIN_ID

from telebot.types import InlineKeyboardMarkup
from telebot.types import InlineKeyboardButton


def register_payment(bot):

    @bot.callback_query_handler(func=lambda c: c.data == "paid")
    def paid(callback):

        kb = InlineKeyboardMarkup()

        kb.add(
            InlineKeyboardButton(
                "✅ Подтвердить",
                callback_data=f"confirm_{callback.from_user.id}"
            )
        )

        username = (
            f"@{callback.from_user.username}"
            if callback.from_user.username
            else "Нет username"
        )

        bot.send_message(
            ADMIN_ID,
            f"""
💰 Новая заявка

🆔 {callback.from_user.id}

👤 {callback.from_user.first_name}

{username}
""",
            reply_markup=kb
        )

        bot.answer_callback_query(
            callback.id,
            "Заявка отправлена."
        )

        bot.send_message(
            callback.message.chat.id,
            "⏳ Ожидайте подтверждения."
        )