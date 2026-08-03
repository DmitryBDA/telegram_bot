from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton


def register_buy(bot):

    @bot.callback_query_handler(func=lambda c: c.data == "buy")
    def buy(callback):

        kb = InlineKeyboardMarkup()

        kb.add(
            InlineKeyboardButton(
                "✅ Я оплатил",
                callback_data="paid"
            )
        )

        text = """
        💎 <b>Подписка Premium</b>
        
        💰 <b>200₽ / 30 дней</b>
        
        💳 СБП
        
        📱 +7XXXXXXXXXX
        👤 Белоусова Кристина
        🏦 Яндекс Банк
        """

        bot.edit_message_text(
            text,
            callback.message.chat.id,
            callback.message.message_id,
            parse_mode="HTML",
            reply_markup=kb
        )

        bot.answer_callback_query(callback.id)