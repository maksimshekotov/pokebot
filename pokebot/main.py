import telebot 
from config import token
from random import randint
from logic import *
bot = telebot.TeleBot(token) 

@bot.message_handler(commands=['go'])
def start(message):
    if message.from_user.id not in Pokemon.pokemons.keys():
        chance = randint(1, 8)
        if chance <= 6:
            pokemon = Pokemon(message.from_user.id)
        elif chance == 7:
            pokemon = Mage(message.from_user.id)
            clss = 'маг'
            cc = 5
            vv = 'магический щит'
        elif chance == 8:
            pokemon = Warrior(message.from_user.id)
            clss = 'боец'
            cc = 3
            vv = 'супер атаку'
        bot.send_message(message.chat.id, pokemon.info())
        bot.send_photo(message.chat.id, pokemon.show_img())
        if chance == 7 or chance == 8:
            bot.send_message(message.chat.id, f"класс твоего покемона: {clss}, с шансом 1 из {cc} он использует {vv}.")
        else:
            bot.send_message(message.chat.id, "У вашего покемона нету класса")
    else:
        bot.reply_to(message, "Ты уже создал себе покемона")


@bot.message_handler(commands=['attack'])
def attack_pok(message):
    if message.reply_to_message:
        if message.reply_to_message.from_user.id in Pokemon.pokemons and message.from_user.id in Pokemon.pokemons:
            enemy = Pokemon.pokemons[message.reply_to_message.from_user.id]
            pok = Pokemon.pokemons[message.from_user.id]
            res = pok.attack(enemy)
            bot.send_message(message.chat.id, res)
        else:
            bot.send_message(message.chat.id, "Сражаться можно только с покемонами")
    else:
        bot.send_message(message.chat.id, "Чтобы атаковать, нужно ответить на сообщения того, кого хочешь атаковать")
@bot.message_handler(commands=['feed'])
def fed(message):
    pokemon = Pokemon(message.from_user.id)
    try: #подстраховка 
        if message.from_user.id in Pokemon.pokemons.keys():
            bot.send_message(message.chat.id, "Вы пытаетесь покормить вашего покемона")
            bot.send_message(message.chat.id, pokemon.feed())
        elif message.from_user.id not in Pokemon.pokemons.keys():
            bot.send_message(message.chat.id, "Пожалуйста, создадите покемона прежде тем как кормить его")
    except ValueError:
            bot.send_message(message.chat.id, "Произошла ошибка")
bot.infinity_polling(none_stop=True)
