import telebot
from datetime import datetime
import json
import os

now = datetime.now()
TOKEN = "Bot TOKEN"

bot = telebot.TeleBot(TOKEN)

# /date load [[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]
DB_FILE = 'password.json'

if os.path.exists(DB_FILE):
    with open(DB_FILE, 'r', encoding='utf-8') as f:
        date = json.load(f)
else:
    date = {}

def save_to_json():
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(date, f, ensure_ascii=False, indent=4)
# /date load [[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]


# /start [[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]
@bot.message_handler(commands=['start'])
def hello_niga(message):
    chat_id = message.chat.id
    bot.reply_to(message , "hello my niga")
    bot.send_animation(chat_id , 'https://media3.giphy.com/media/v1.Y2lkPTc5MGI3NjExdm9sdHZ4MjdycjQ3cmR0ZHk1eHkzbGl0dmxkY201eHZ5cXdzNWJudCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/ld28D1eniDy5W/giphy.gif')
    show_commands(chat_id)
# /start [[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]
 
# /show_commands [[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]
def show_commands(chat_id):
    bot.send_message( chat_id ,'''<b>commands</b>\n
🆔 /info  - show info about you\n
🗝/show - show all date(passwords)\n
📌/save - for saved password\n
🔎/search - for serch info in date\n
''' , parse_mode="HTML")
# /show_commands [[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]

# /save [[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]
@bot.message_handler(commands=['save'])
def save_account(message):
    try:
        _, service, email, password = message.text.split(maxsplit = 3)
        user_id = str(message.from_user.id)
        service = service.lower()

        if user_id not in date:
            date[user_id] = {}
        
        date[user_id][service] = {
            "email": email,
            "password": password,
            # 'time': f'{now.year}/{month}/{now.day} || {hour}:{now.minute}'
        }

        save_to_json()

        bot.reply_to(message, f'✅ date for <b>{service}</b> saved!' ,parse_mode="HTML" )
    except ValueError:
        bot.reply_to(message, "❌ format:  /save Netflix  example@gmail.com  pass1234")

# /save [[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]

# /serach [[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]
@bot.message_handler(commands=['search'])
def search_service(message):
    try:
        _, service = message.text.split(maxsplit = 1)
        user_id = str(message.from_user.id)
        service = service.lower()

        if user_id in date and service in date[user_id]:
            info = date[user_id][service]
            text = f'🔎 <b>{service.capitalize()}</b>\n'
            text += f'📧 <code>{info['email']}</code>\n'
            text += f'🔑 <code>{info['password']}</code>\n'
            # text += f'⏳ <b>{info['time']}</b>\n'
            bot.send_message(user_id, text, parse_mode="HTML")
        else:
            bot.reply_to(message, f"❌ not find **{service}**", parse_mode="Markdow")
    except:
        bot.reply_to(message, "❌ format: /search service(Netflix)")
# /save [[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]


# /ID [[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]
@bot.message_handler(commands=['info'])
def show_info(message):
    chat_id = message.chat.id
    user_id = message.from_user.id
    first_name = message.from_user.first_name
    user_name = message.from_user.username
    last_name = message.from_user.last_name

    # user_language = None -- you not have languagae
    # user_language = am -- Armenia
    # user_language = ru -- Russia
    # user_language = us -- Unated uska stake of AMERIKAAA!!!!!!!!  AEAEEAEAEAEAEEA!!!!!   
    user_language = message.from_user.language_code
    
    # is_premium = True -- you have premium niga!!! 
    is_premium = message.from_user.is_premium

    text = '<b>User info</b>\n'
    text += f'🆔<b>Chat ID</b> - <code>{chat_id}</code>\n'
    text += f'👤🆔<b>User ID</b> - <code>{user_id}</code>\n'
    text += f'👤<b>Name:</b> <code>{first_name}</code>\n'
    if user_name:
        text += f'🪪<b>User name:</b> <code>{user_name}</code>\n' 
    if last_name:
        text += f'👤<b>Last name:</b> <code>{last_name}</code>\n'
    if user_language == "us":
        text += f'<b>Language:</b> 🇺🇸\n'
        bot.send_animation(chat_id, 'https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExN3J2bXRobjdqaDNzbDlsc3M2NnExNmVjdWE1MjZ3bjI0Y2s0Z2w3YiZlcD12MV9naWZzX3NlYXJjaCZjdD1n/d7vbmoGrHfmuc/giphy.gif')
        bot.send_animation(chat_id,'https://media.giphy.com/media/v1.Y2lkPWVjZjA1ZTQ3bHE2Z2xnM21xYzlvejR3bWUxY3k2ODJ1dWxtY3RkNjBkcXRsZzB4NSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/H1ZQcOE0TheEbNPcTR/giphy.gif' )       
    elif user_language == 'ru':
        text += f'<b>Language:</b> 🇷🇺\n'
        bot.send_animation(chat_id , 'https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExbTFxbDU2b3MyOGV0dXI4cWN2cmJ0dWwzYTg4emFvM2cwMXlxOGw3aiZlcD12MV9naWZzX3NlYXJjaCZjdD1n/Of35X575BJlle/giphy.gif')
    elif user_language == 'am':
        text += f'<b>Language:</b> 🇦🇲\n'
        bot.send_animation(chat_id , 'https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExd3JxZHZ6ZXV3ZzdzcHZodGNiY2I5OHZxeHFjdzVraDdpNmpkamcybyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/idhdxMJCgbY74B0Qkc/giphy.gif')
    else:
        text += f'<b>Language:</b> 🏴‍☠️\n'
        bot.send_animation(chat_id , 'https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExaDd5c25ueWo5aDA5czl5bmdoYzBmdGZsbmFmanFoMXdzc2k0ajMwdyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/FGbeYTiFyLYmQ/giphy.gif') 

    if is_premium:
        bot.send_animation(chat_id , 'https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExNWljNXF0aW1rMHd2aTFjNHozOWp1Mmh4cG5jcDViN2VkZGd3NG5icSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/IgpsRT6FdinjrDWzNu/giphy.gif')
        text += f'<b>you have premium!🥇</b>'

    bot.send_message(chat_id , text , parse_mode="HTML")
# /ID [[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]

# echo [[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]
@bot.message_handler(func=lambda meesage: True)
def echo(message):
    bot.send_message(message.chat.id, message.text)
# echo [[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]

print("\033[32m=\033[0m"*50 + "\n")
print(f'\033[32m🤖 bot is run!\033[0m')

# for time 0 ni ni gaga nini gaga ni ga ni ga gaga ga ga gagagagaaaaa
month = now.month
hour = now.hour
if month < 10:
    month = '0' + str(now.month)
if hour < 10:
    hour = '0' + str(now.hour)
    
# for time 0 ni ni gaga nini gaga ni ga ni ga gaga ga ga gagagagaaaaa

print(f'\033[33m{now.year}/{month}/{now.day} || {hour}:{now.minute}:{now.second}\033[0m')
print("\033[32m=\033[0m"*50)

bot.infinity_polling()
