import telebot

from config import TOKEN

from handlers.start import register_start
from handlers.buy import register_buy
from handlers.payment import register_payment
from handlers.admin import register_admin

bot = telebot.TeleBot(TOKEN)

register_start(bot)
register_buy(bot)
register_payment(bot)
register_admin(bot)

bot.infinity_polling()