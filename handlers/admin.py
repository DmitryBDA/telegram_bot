def register_admin(bot):

    @bot.callback_query_handler(func=lambda c: c.data.startswith("confirm_"))
    def confirm(callback):

        user_id = int(callback.data.split("_")[1])

        bot.send_message(
            user_id,
            "✅ Оплата подтверждена!"
        )

        bot.edit_message_reply_markup(
            callback.message.chat.id,
            callback.message.message_id,
            reply_markup=None
        )

        bot.reply_to(
            callback.message,
            "✅ Заявка обработана"
        )