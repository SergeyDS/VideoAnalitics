
import asyncio
import logging
import json
import time

from aiofiles import os
from aiogram import Bot
from aiogram import Dispatcher
from aiogram import types
from aiogram.enums import ChatAction
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import message, InputFile, FSInputFile, InputMediaPhoto
import os
import config


logging.basicConfig(level=logging.INFO)
bot = Bot(token=config.BOT_TOKEN)
dp = Dispatcher()
HELP_COMMAND = """
    <b>/start</b> - начало нашей работы
    <b>/activate</b> -  Ввод кода активации
   """
CHAT_ID = []
file_name_id = 'id_user.txt'
file_name_activate = 'access_code.txt'


@dp.message(Command('start'))
async def start(message: types.Message):
    user_id = message.from_user.id
    # print(type(user_id))

    # await message.answer(message.text)
    await bot.send_message(chat_id=user_id, text=str(f"Введите код активации, который вам выдали ранее..."))



@dp.message()
async def echo(message: types.Message):
    # await message.answer(message.text)
    user_id = message.from_user.id
    print(message.text)
    with open(file_name_activate, 'r+', encoding='utf-8') as access_file:
        content = access_file.read()
        print(content)
        if str(message.text)  in content:
            print("Запись кода активации есть!")
            access_file.close()
            with open(file_name_id, 'r+', encoding='utf-8') as my_file_id:
                content = my_file_id.read()
                if str(user_id)  in content:
                    print(f"Запись id пользователя уже есть {user_id}")
                    my_file_id.close()
                else:
                    await bot.send_message(chat_id=message.chat.id,
                                   text=str(f"Добро пожаловать! Ваш Id: {user_id}  активирован"), parse_mode='HTML')
                    with open(file_name_id, "a+") as file_id:
                         file_id.write(str(user_id))
                         file_id.write("\n")
                         file_id.close()

        else:
            await bot.send_message(chat_id=user_id, text=str(f"У вас нет,кода доступа..."))

async def main():
    logging.basicConfig(level=logging.INFO)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
