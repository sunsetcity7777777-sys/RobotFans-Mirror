import telebot
from telebot import types

bot= telebot.TeleBot('8245784791:AAEmNVn-PNqmWYvAsYMAZQJgeGa4vZ-wGac')
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id," سلام خوش اومدی 😊")

@bot.message_handler(func=lambda message:True)
def varone_message(message):
   bot.send_message(message.chat.id,f"you said=  {message.text} 😊")
    
bot.infinity_polling() 