import asyncio
import random
import time
import requests


from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


TOKEN = "8942517341:AAFt8Sujjq0J1ebSzkqQ-5kayGVucllNhnE"


bot = Bot(token=TOKEN)
dp = Dispatcher()


chars = "abcdefghijklmnopqrstuvwxyz0123456789_"


running = False
stop_flag = False
last_request = 0




# клавиатура
kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="4"), KeyboardButton(text="5"), KeyboardButton(text="6")],
        [KeyboardButton(text="🎯 без спама")],
        [KeyboardButton(text="⛔ stop")]
    ],
    resize_keyboard=True
)




def gen(n):
    return "".join(random.choice(chars) for _ in range(n))




# реальная проверка Telegram username
def check_username(username):
    try:
        r = requests.get(f"https://t.me/{username}", timeout=5)
        return "If you have Telegram" not in r.text
    except:
        return False




def save(username):
    with open("found.txt", "a") as f:
        f.write(username + "\n")




@dp.message(Command("start"))
async def start(msg: types.Message):
    await msg.answer("Меню 👇", reply_markup=kb)




@dp.message()
async def handler(msg: types.Message):
    global running, stop_flag, last_request


    text = (msg.text or "").lower()


    # STOP
    if text == "⛔ stop":
        stop_flag = True
        running = False
        await msg.answer("⛔ остановлено")
        return


    # режим без спама
    if text == "🎯 без спама":
        stop_flag = False
        running = True


        await msg.answer("🎯 режим без спама включён")


        while not stop_flag:
            # анти-бан (1 запрос в 2 сек)
            if time.time() - last_request < 2:
                await asyncio.sleep(1)
                continue


            username = gen(5)
            last_request = time.time()


            if check_username(username):
                save(username)
                await msg.answer(f"🔥 FREE: @{username}")
                await asyncio.sleep(2)
            else:
                await asyncio.sleep(1)


        return


    # обычный режим
    if text in ["4", "5", "6"]:
        n = int(text)
        stop_flag = False
        running = True


        await msg.answer(f"🔎 старт {n}-символьных username")


        for _ in range(100):
            if stop_flag:
                await msg.answer("⛔ остановлено")
                return


            username = gen(n)


            await msg.answer(f"@{username}")
            await asyncio.sleep(0.5)




async def main():
    print("Bot started...")
    await dp.start_polling(bot)




if __name__ == "__main__":
    asyncio.run(main())
